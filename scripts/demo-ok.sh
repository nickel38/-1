#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
./run.sh --vfs examples/tree.xml --startup examples/config.cmd
