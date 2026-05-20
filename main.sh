#!/usr/bin/env bash

set -e
set -x
set -u

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR/src"

uv run -m statyc.main "$SCRIPT_DIR"
cd "$SCRIPT_DIR/docs" && uv run -m http.server 8888
