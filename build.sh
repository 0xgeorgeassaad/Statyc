#!/usr/bin/env bash

set -e
set -x
set -u

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
REPO_NAME_FILE="$SCRIPT_DIR/REPO_NAME.txt"
REPO_NAME="$(cat "$REPO_NAME_FILE")"
cd "$SCRIPT_DIR/src"

uv run -m statyc.main "$SCRIPT_DIR" "/${REPO_NAME}/"
