# G5 Clean Book Environment Addendum — 2026-12-02

**Verdict: PASS for an isolated, locked, book-only render build.** This evidence supports `docs/Quality&Book.md` C.6.4, line 1194 (“no environment errors in the build”). It does not evidence notebook execution or a clean `--execute` build.

## Evidence verified

The recorded fresh environment is `/run/media/fernir/Data/.codex-tmp/individualproject-clean-book-env`. Its metadata records `uv sync --locked --only-group book` exit 0 and `uv run --locked --only-group book jupyter book build --html --strict` exit 0, with `executed_notebooks: false`. The log shows CPython 3.12.14, a successful 77-package book dependency install, four pages built, and HTTP 200 responses for `/`, `/report`, `/temporal`, and `/text-preprocessing`. The only displayed warning is Node's non-blocking `url.parse()` deprecation warning.

The root and `docs/agent_runs/qa/` copies of the log are byte-identical (SHA-256 `b6bebb1413b21c80f5cf0a2b69933c7a00019af6c871d022da2f9c36ab8a96f1`); the JSON copies are byte-identical (SHA-256 `2a1c2bb1114572614c43c1bfd6d4fef73a9b93d1de4c818a07e6d43e0cc77bc0`). Current `_build/html/{temporal,text-preprocessing,report}.json` metadata SHA values match their source files: Temporal `cc618cbe97a7dd6601dc5b983c2ab0730a93f986201cbaa1349de9a5bcb7480e`, Text `7381fbd1f0c10e24dad0a2f8e8d918e5798b54ce1aa2d10e07f3f3b42724fd15`, and report `ffc155da9bd064e2ae34c25d663d5c1fa3e1bd5ca71151c1d1908b7804bf388b`.

The current source-hash manifest still passes all 26 entries. The duplicate at `docs/agent_runs/qa/g5-source-hashes.sha256` has now been replaced by a byte-identical copy of the current manifest (both SHA-256 `c06c841d1ed61d9e5c1600ee32b46452689eb449501936c59dbb60c4647e6570`). This supersedes the stale-copy note in the earlier integrated checklist receipt; that note accurately described the prior state.

## Checklist scope

The clean environment build directly supports C.6.4 line 1194. It also corroborates the already-checked book-group dependency/lockfile and static-build evidence, including C.6.5 lines 1214, 1221, and 1222. The command installs only the `book` group, so it does not independently establish the full README `uv sync --locked` environment claim at line 1183 or test the notebook runtime dependencies and resources.

Do not mark C.6.4 line 1180 from this run: the tested environment is a new virtual environment, while that row specifically names a repository copy at `/tmp/individualproject-g5`. This build also does not support C.6.5 line 1212 (clean output directory is not established), line 1213 (no `--execute`), or C.6.4 lines 1185, 1191, 1192, or 1196 (no cold data restore, Text notebook run, metrics recheck, or end-to-end reproducibility test). The open execute-build, external-link, and below-500px limitations remain unchanged.

No checklist was edited. Recommended tickability change: C.6.4 line 1194 only; other cited rows were already checked or require additional evidence.
