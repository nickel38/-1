#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
if ./run.sh --vfs examples/tree.xml --startup examples/error.cmd; then
    exit 1
fi
