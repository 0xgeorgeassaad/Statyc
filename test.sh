#!/usr/bin/env bash

set -e
set -x

cd "$(dirname "$0")/src" # return the directory of where test.sh lives no matter where it's called

uv run -m unittest discover -s tests
