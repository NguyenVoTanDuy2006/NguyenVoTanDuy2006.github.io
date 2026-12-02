"""Pinned Sentence Transformer inference and a content-addressed local cache."""

from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path
from tempfile import NamedTemporaryFile
from time import perf_counter

from filelock import FileLock
import numpy as np
from sklearn.model_selection import train_test_split

MODEL_ID = "sentence-transformers/all-MiniLM-L6-v2"
MODEL_REVISION = "1110a243fdf4706b3f48f1d95db1a4f5529b4d41"
# A fixed CPU inference batch cap to bound per-call encoder activations. It is
# a throughput/memory setting, not a validation-tuned experiment parameter;
# include it in the cache key so a changed setting cannot reuse stale shards.
BATCH_SIZE = 64


def stratified_sample(indices, labels, size, seed):
    """Select `size` rows from `indices`, stratifying by the aligned array `labels[indices]`.

    The seed controls the split. Return the selected row indices as a sorted array.
    """
    selected, _ = train_test_split(
        indices,
        train_size=size,
        random_state=seed,
        stratify=labels[indices],
    )
    return np.sort(selected)


def encode_minilm(model, documents, cache_dir):
    """Encode an ordered sequence of strings using the configured MiniLM model.

    Read or store results in `cache_dir`. Return a float32 matrix with one unit
    vector per document in input order and the encoding time in seconds. Time is
    None if any of the requested embeddings came from cache.

    Requests up to 12,000 documents stay in one cache artifact; larger requests
    are encoded in 6,000-document slices to cap each encoding call and cache
    shard. The returned matrix is still assembled for every input document.
    These limits bound per-call work and artifact size; they do not select a
    model or change the requested document order.
    """
    if len(documents) > 12_000:
        # Handle large requests in slices of at most 6,000 texts to bound each
        # cache and encode operation. The final matrix still covers every row.
        partitions = [
            encode_minilm(model, documents[start : start + 6000], cache_dir)
            for start in range(0, len(documents), 6000)
        ]
        matrices, times = zip(*partitions)
        elapsed = sum(times) if all(time is not None for time in times) else None
        return np.vstack(matrices), elapsed

    dimension = model.get_embedding_dimension()
    path = _embedding_cache_path(model, documents, cache_dir)
    path.parent.mkdir(parents=True, exist_ok=True)
    with FileLock(path.with_suffix(".lock")):
        elapsed = None
        if path.is_file():
            embeddings = np.load(path, allow_pickle=False)
            _validate_embeddings(embeddings, len(documents), dimension)
        else:
            start = perf_counter()
            embeddings = model.encode(
                documents,
                batch_size=BATCH_SIZE,
                normalize_embeddings=True,
                convert_to_numpy=True,
                show_progress_bar=False,
                precision="float32",
            )
            elapsed = perf_counter() - start
            _validate_embeddings(embeddings, len(documents), dimension)
            with NamedTemporaryFile(
                dir=cache_dir, suffix=".npy", delete=False
            ) as stream:
                np.save(stream, embeddings, allow_pickle=False)
            Path(stream.name).replace(path)
    return embeddings, elapsed


def _embedding_cache_path(model, documents, cache_dir):
    """Return a .npy Path under `cache_dir` for the configured model and input strings.

    The digest includes encoder settings and library versions, then each UTF-8
    document in order with a length prefix to preserve boundaries.
    """
    dimension = model.get_embedding_dimension()
    config = {
        "id": MODEL_ID,
        "revision": MODEL_REVISION,
        "max_seq_length": model.max_seq_length,
        "dimension": dimension,
        "normalized": True,
        "backend": "torch",
        "precision": "float32",
        "device": str(model.device),
        "batch_size": BATCH_SIZE,
        **{
            lib: version(lib)
            for lib in ("torch", "transformers", "sentence-transformers")
        },
    }
    key = sha256(json.dumps(config, sort_keys=True).encode())
    for document in documents:
        payload = document.encode("utf-8")
        key.update(len(payload).to_bytes(8, "big"))
        key.update(payload)
    return Path(cache_dir) / f"{key.hexdigest()}.npy"


def _validate_embeddings(matrix, rows, dimensions):
    """Check an array against the expected document count and embedding width.

    Return None on success. Raise ValueError for a shape or dtype mismatch,
    non-finite values, or rows whose L2 norms fail the unit-norm check.
    """
    if matrix.shape != (rows, dimensions) or matrix.dtype != np.float32:
        raise ValueError("Embedding matrix has unexpected dimensions or dtype.")
    if not np.isfinite(matrix).all() or not np.allclose(
        np.linalg.norm(matrix, axis=1), 1, atol=1e-5
    ):
        raise ValueError("Embedding matrix contains non-finite or non-unit vectors.")


def untruncated_lengths(model, documents):
    """Return one untruncated WordPiece length per input string, in order.

    Count special tokens using the model's tokenizer and restore its original
    maximum length after the measurement.
    """
    original_limit = model.tokenizer.model_max_length
    model.tokenizer.model_max_length = int(1e12)
    try:
        lengths = []
        # Bound each tokenizer call to 256 strings to limit the temporary list
        # of untruncated token IDs. This operational cap does not limit the
        # length counted for any one document.
        for offset in range(0, len(documents), 256):
            tokenized = model.tokenizer(
                documents[offset : offset + 256],
                truncation=False,
                add_special_tokens=True,
                return_length=True,
            )
            lengths.extend(tokenized["length"])
    finally:
        model.tokenizer.model_max_length = original_limit
    return np.asarray(lengths)
