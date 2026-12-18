"""Text policies and diagnostics for the Stack Overflow experiment."""

from html.parser import HTMLParser
import re

import numpy as np
from nltk.tokenize import TreebankWordTokenizer
from scipy import sparse

URL = re.compile(r"(?i)\b(?:https?://|ftp://|www\.)[^\s<>\"'\x60]+")
MENTION = re.compile(r"(?<![\w@./])@[A-Za-z][\w-]*")
HASHTAG = re.compile(r"(?<![\w#&])#[A-Za-z][\w-]*")
TECH = re.compile(
    r"<[a-z][\w./-]*>|(?<!\w)(?:#(?:include|define|ifdef|ifndef|endif|pragma)\b|C\+\+(?:\d+)?|C\#|F\#|\.NET|node\.js|"
    r"v?\d+(?:\.\d+)+|0x[0-9a-f]+|[a-z]+[-_]\d+[a-z0-9]*|(?:http|error) \d{3}|[a-z]+\d+[a-z0-9]*|"
    r"[a-z_][\w.]*\(\)|(?:[a-z]:[\\/]|[\\/])(?:[\w.-]+[\\/])*[\w.-]*[\w-])(?!\w)",
    re.IGNORECASE,
)
BARE_NUMBER = re.compile(r"(?<!\w)\d+(?!\w)")
HTML_WRAPPER = re.compile(
    r"^\s*<(?:p|pre|blockquote|h[1-6]|ol|ul|hr|div|table)(?=[\s>/])",
    re.I,
)
HTML_TAGS = {
    "a",
    "abbr",
    "address",
    "article",
    "aside",
    "audio",
    "b",
    "blockquote",
    "body",
    "br",
    "button",
    "caption",
    "cite",
    "code",
    "col",
    "colgroup",
    "dd",
    "del",
    "details",
    "div",
    "dl",
    "dt",
    "em",
    "fieldset",
    "figcaption",
    "figure",
    "footer",
    "form",
    "h1",
    "h2",
    "h3",
    "h4",
    "h5",
    "h6",
    "head",
    "header",
    "hr",
    "html",
    "i",
    "iframe",
    "img",
    "input",
    "ins",
    "kbd",
    "label",
    "legend",
    "li",
    "link",
    "main",
    "meta",
    "nav",
    "ol",
    "option",
    "p",
    "pre",
    "s",
    "script",
    "section",
    "select",
    "small",
    "source",
    "span",
    "strong",
    "style",
    "sub",
    "summary",
    "sup",
    "table",
    "tbody",
    "td",
    "textarea",
    "tfoot",
    "th",
    "thead",
    "time",
    "title",
    "tr",
    "u",
    "ul",
    "video",
}
HTML_TAG_SYNTAX = re.compile(
    r"</?(?:" + "|".join(sorted(HTML_TAGS)) + r")(?=[\s>/])[^>]*>",
    re.I,
)
PRE_TAG_SYNTAX = re.compile(r"<pre(?=[\s>/])[^>]*>", re.I)
CODE_TAG_SYNTAX = re.compile(r"<code(?=[\s>/])[^>]*>", re.I)
SPECIAL = re.compile(r"[^\w\s'’-]|_")
SPACE = re.compile(r"\s+")
WORD_TOKENIZER = TreebankWordTokenizer()


class QuestionBody(HTMLParser):
    """Read visible HTML text and separately count preformatted and inline code."""

    def __init__(self):
        """Initialize segment storage and markup depth counters."""
        super().__init__(convert_charrefs=True)
        self.parts = []
        self.wrapped_html = False
        self.pre_depth = 0
        self.code_depth = 0
        self.hidden_depth = 0
        self.blocks = 0
        self.inline = 0

    def handle_starttag(self, tag, attrs):
        """Track code and hidden regions, and retain unrecognized opening tags as text."""
        if tag not in HTML_TAGS:
            self.handle_data(self.get_starttag_text())
            return
        if tag == "pre":
            self.pre_depth += 1
            self.blocks += 1
        elif tag == "code":
            self.code_depth += 1
            self.inline += int(not self.pre_depth)
        elif tag in {"script", "style"}:
            self.hidden_depth += 1
        elif tag in {"p", "br", "li", "div", "tr", "blockquote", "hr", "td"}:
            self.handle_data(" ")

    def handle_endtag(self, tag):
        """Update region depths, separate blocks, and retain unrecognized closing tags."""
        if tag not in HTML_TAGS:
            self.handle_data(f"</{tag}>")
            return
        if tag == "pre":
            self.pre_depth = max(0, self.pre_depth - 1)
            self.handle_data(" ")
        elif tag == "code":
            self.code_depth = max(0, self.code_depth - 1)
        elif tag in {"script", "style"}:
            self.hidden_depth = max(0, self.hidden_depth - 1)
        elif tag in {"p", "li", "div", "tr", "blockquote", "td"}:
            self.handle_data(" ")

    def handle_data(self, data):
        """Record visible text with a flag for preformatted or inline code."""
        if not self.hidden_depth:
            self.parts.append((data, bool(self.pre_depth or self.code_depth)))

    def text(self, keep_code=True):
        """Join the visible segments, substituting spaces for code if requested."""
        return "".join(
            part if keep_code or not is_code else " " for part, is_code in self.parts
        )


def parse_body(body):
    """Parse a body string into a QuestionBody with text segments and code flags.

    Apply the HTML parser to bodies matching the wrapper heuristic. Store other
    bodies as one raw segment with no inferred code flag.
    """
    parser = QuestionBody()
    parser.wrapped_html = bool(HTML_WRAPPER.match(body))
    if parser.wrapped_html:
        parser.feed(body)
        parser.close()
    else:
        # Raw posts can contain C/C++ include headers, Java generics, or
        # pasted HTML snippets. An arbitrary angle-bracket pair is not a wrapper.
        parser.parts.append((body, False))
    return parser


def raw_text(title, body):
    """Join the title and body with a blank line."""
    return title + "\n\n" + body


def minimal_text(title, parsed):
    """Join the title and parsed body, retaining code and collapsing whitespace."""
    return SPACE.sub(" ", raw_text(title, parsed.text())).strip()


def replace_outside_tech(text, transform):
    """Apply the string-to-string transform between TECH matches and rejoin the text."""
    pieces = []
    start = 0
    for match in TECH.finditer(text):
        pieces.extend((transform(text[start : match.start()]), match.group()))
        start = match.end()
    pieces.append(transform(text[start:]))
    return "".join(pieces)


def full_stages(title, body, parsed):
    """Yield cumulative normalization stages for the raw title, body and its QuestionBody.

    Each stage is a full document string, starting with the raw joined text and
    ending with collapsed whitespace.
    """
    source = raw_text(title, body)
    yield source
    yield source.lower()
    # Parse prior to lowercasing to decode named and numeric entities correctly.
    segments = [(title.lower() + " ", False)]
    segments.extend((part.lower(), is_code) for part, is_code in parsed.parts)
    yield "".join(part for part, _ in segments)
    for pattern in (URL, MENTION, HASHTAG, SPECIAL, BARE_NUMBER):
        next_segments = []
        for part, is_code in segments:
            if not is_code:
                if pattern in {HASHTAG, SPECIAL, BARE_NUMBER}:
                    part = replace_outside_tech(
                        part, lambda value: pattern.sub(" ", value)
                    )
                else:
                    part = pattern.sub(" ", part)
            next_segments.append((part, is_code))
        segments = next_segments
        yield "".join(part for part, _ in segments)
    yield SPACE.sub(" ", "".join(part for part, _ in segments)).strip()


def word_tokens(text):
    """Return an ordered token list from a string using TECH matches and Treebank.

    Keep technical matches intact and retain tokens containing an alphanumeric character.
    """
    tokens = []
    start = 0
    for match in TECH.finditer(text):
        tokens.extend(WORD_TOKENIZER.tokenize(text[start : match.start()]))
        tokens.append(match.group())
        start = match.end()
    tokens.extend(WORD_TOKENIZER.tokenize(text[start:]))
    return [token for token in tokens if any(char.isalnum() for char in token)]


def structure_features(title, body, parsed):
    """Return markup flags, token indicators, and character ratios for one question.

    Use the raw body string for tag syntax and the QuestionBody for parsed
    markup. Measure token indicators and ratios from the joined visible text,
    with mention and hashtag candidates restricted to parsed prose.
    """
    plain = raw_text(title, parsed.text())
    code_chars = sum(len(part) for part, is_code in parsed.parts if is_code)
    prose = raw_text(title, parsed.text(keep_code=False))
    prose_without_url = URL.sub(" ", prose)
    letters = sum(char.isalpha() for char in plain)
    masked_tech = TECH.sub(" ", prose_without_url)
    return {
        "HTML wrapper": parsed.wrapped_html,
        "Cú pháp thẻ HTML": bool(HTML_TAG_SYNTAX.search(body)),
        "Cú pháp thẻ pre": bool(PRE_TAG_SYNTAX.search(body)),
        "Cú pháp thẻ code": bool(CODE_TAG_SYNTAX.search(body)),
        "Code block đã đọc": bool(parsed.blocks),
        "Inline code đã đọc": bool(parsed.inline),
        "Code / ký tự": code_chars / max(1, len(plain)),
        "URL": bool(URL.search(plain)),
        "Mention": bool(MENTION.search(prose_without_url)),
        "Hashtag": bool(HASHTAG.search(masked_tech)),
        "Chữ số": any(char.isdecimal() for char in plain),
        "Ký tự đặc biệt": bool(SPECIAL.search(plain)),
        "Hoa / chữ cái": sum(char.isupper() for char in plain) / max(1, letters),
        "Token kỹ thuật": bool(TECH.search(plain)),
    }


def corpus_vocabulary(documents, tokenizer):
    """Return a set of distinct tokens from a sequence of document strings."""
    return set(token for text in documents for token in tokenizer(text))


def tokenization_statistics(documents, tokenizer, vocabulary, unk=None):
    """Return document lengths, the unknown-token count, and the total token count.

    The tokenizer takes a document string and returns its tokens. A token is
    unknown if it equals `unk` or is absent from the supplied vocabulary.
    """
    lengths = np.empty(len(documents), dtype=np.int32)
    unknown = 0
    for idx, document in enumerate(documents):
        tokens = tokenizer(document)
        lengths[idx] = len(tokens)
        unknown += sum(token == unk or token not in vocabulary for token in tokens)
    total = int(lengths.sum())
    return lengths, unknown, total


def identity(tokens):
    """Let sklearn produce n-grams without re-tokenizing technical units."""
    return tokens


def binary_mutual_information(matrix, labels):
    """Return I(presence; Y) in nats for every sparse binary document column."""
    counts = np.asarray(matrix.sum(axis=0)).ravel()
    total = len(labels)
    present = counts / total
    answer = np.zeros_like(present, dtype=float)
    for label in np.unique(labels):
        subset = labels == label
        class_count = int(subset.sum())
        count_present = np.asarray(matrix[subset].sum(axis=0)).ravel()
        for joint_count, marginal in (
            (count_present, present),
            (class_count - count_present, 1 - present),
        ):
            joint = joint_count / total
            mask = joint > 0
            answer[mask] += joint[mask] * np.log(
                joint[mask] / (marginal[mask] * class_count / total)
            )
    return answer


def feature_shape(matrix):
    """Summarize a dense array or compressed sparse matrix in a dictionary.

    Report rows, columns, zeros, zero fraction and storage in MiB. For sparse
    input, use the stored entry count and the value, index and pointer arrays.
    """
    zeros = matrix.shape[0] * matrix.shape[1]
    nonzero = matrix.nnz if sparse.issparse(matrix) else np.count_nonzero(matrix)
    memory = (
        matrix.data.nbytes + matrix.indices.nbytes + matrix.indptr.nbytes
        if sparse.issparse(matrix)
        else matrix.nbytes
    )
    return {
        "Hàng": matrix.shape[0],
        "Chiều": matrix.shape[1],
        "Số 0": zeros - nonzero,
        "Độ thưa": 1 - nonzero / zeros,
        "MiB": memory / (1024**2),
    }


def paired_cosine(normalized, pairs):
    """Return one cosine similarity per pair of row indices in `pairs`.

    Supply a dense or sparse feature matrix with rows already L2-normalized.
    """
    left, right = normalized[pairs[:, 0]], normalized[pairs[:, 1]]
    if sparse.issparse(left):
        return np.asarray(left.multiply(right).sum(axis=1)).ravel()
    return np.einsum("ij,ij->i", left, right)


def pair_indices(labels, n_pairs, seed):
    """Sample within-class and between-class row pairs for cosine summaries.

    Parameters
    ----------
    labels : one-dimensional array-like
        Class label aligned to each row in the feature matrix. At least two
        classes are required, with at least two rows in every class.
    n_pairs : int
        Positive number of pairs to return in each category. At the notebook's
        fixed value of 500, this bounds the descriptive cosine probe to 1,000
        comparisons; it is a workload cap, not a tuned model parameter.
    seed : int
        Random seed that makes the sampled row indices repeatable across
        feature representations.

    Returns
    -------
    dict[str, numpy.ndarray]
        ``"Cùng lớp"`` and ``"Khác lớp"`` each map to an integer array of
        shape ``(n_pairs, 2)``. Within-class sampling selects classes uniformly;
        between-class sampling selects ordered pairs of distinct classes
        uniformly.
    """
    random = np.random.default_rng(seed)
    groups = [np.flatnonzero(labels == label) for label in np.unique(labels)]
    same = np.array(
        [
            random.choice(groups[i], 2, replace=False)
            for i in random.integers(len(groups), size=n_pairs)
        ]
    )
    different = []
    for _ in range(n_pairs):
        a, b = random.choice(len(groups), 2, replace=False)
        different.append([random.choice(groups[a]), random.choice(groups[b])])
    return {"Cùng lớp": same, "Khác lớp": np.asarray(different)}


def mean_word_vectors(documents, model):
    """Return one float32 row per tokenized document using a fitted Word2Vec model.

    Average the vectors of known token occurrences, or use a zero row if none
    are in the model vocabulary.
    """
    result = np.zeros((len(documents), model.vector_size), dtype=np.float32)
    for idx, tokens in enumerate(documents):
        known = [model.wv.key_to_index[token] for token in tokens if token in model.wv]
        if known:
            result[idx] = model.wv.vectors[known].mean(axis=0)
    return result


# Keep the legacy TECH/parser unchanged for the historical EDA audit.
PROTECTED_TECH = re.compile(
    r"(?<!\w)(?:@[\w.-]+(?:/[\w./-]+)*|\#[A-Za-z_][\w]*|ASP\.NET|\.NET|"
    r"C\+\+(?:\d+)?|[CF]\#)(?!\w)|" + TECH.pattern,
    re.IGNORECASE,
)
PROTECTED_STEPS = ('lowercase', 'html', 'url', 'mention', 'hashtag', 'special', 'number', 'space', 'protect_technical')


def protected_transform(text, transform):
    pieces, start = [], 0
    for match in PROTECTED_TECH.finditer(text):
        pieces.extend((transform(text[start:match.start()]), match.group()))
        start = match.end()
    return ''.join(pieces) + transform(text[start:])


def protected_full_stages(title, body, parsed, *, skip_steps=(), keep_sentence_punctuation=False):
    """Cumulative N1 policy; skip exactly named operations for controlled ablation."""
    skip = set(skip_steps)
    if skip - set(PROTECTED_STEPS):
        raise ValueError('Unknown normalization step')
    lower = (lambda x: x) if 'lowercase' in skip else str.lower
    parts = [(lower(title) + ' ', False)]
    parts += ([(lower(body), False)] if 'html' in skip else [(lower(x), code) for x, code in parsed.parts])
    yield raw_text(title, body)
    yield lower(raw_text(title, body))
    yield ''.join(x for x, _ in parts)
    patterns = [('url', URL), ('mention', MENTION), ('hashtag', HASHTAG),
                ('special', SPECIAL), ('number', BARE_NUMBER)]
    for name, pattern in patterns:
        def operation(value):
            if name == 'special' and keep_sentence_punctuation:
                return re.sub(r"[^\w\s'’\-.?!]|_", ' ', value)
            return pattern.sub(' ', value)
        next_parts = []
        for text, code in parts:
            if name not in skip and not code:
                # Remove URLs before protecting paths; otherwise the slash pattern
                # could retain the tail of a URL.
                text = operation(text) if name == 'url' or 'protect_technical' in skip else protected_transform(text, operation)
            next_parts.append((text, code))
        parts = next_parts
        yield ''.join(x for x, _ in parts)
    result = ''.join(x for x, _ in parts)
    yield result if 'space' in skip else SPACE.sub(' ', result).strip()


def protected_word_tokens(text):
    tokens, start = [], 0
    for match in PROTECTED_TECH.finditer(text):
        tokens.extend(WORD_TOKENIZER.tokenize(text[start:match.start()]))
        tokens.append(match.group()); start = match.end()
    tokens.extend(WORD_TOKENIZER.tokenize(text[start:]))
    return [x for x in tokens if any(c.isalnum() for c in x)]
