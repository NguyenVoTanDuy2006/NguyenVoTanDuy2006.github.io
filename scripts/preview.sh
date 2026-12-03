#!/bin/sh
set -eu

CDPATH= cd "$(dirname "$0")/.."

uv sync --locked
uv run --locked jupyter book build --html
exec uv run --locked jupyter book start
