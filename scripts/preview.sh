#!/bin/sh
set -eu

CDPATH= cd "$(dirname "$0")/.."

uv sync --locked --only-group book
uv run --locked --only-group book jupyter book build --html
exec uv run --locked --only-group book jupyter book start
