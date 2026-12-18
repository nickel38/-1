#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
./run.sh --vfs examples/tree.xml --startup examples/config.cmd
for image in empty files tree; do
    ./run.sh --vfs "examples/$image.xml" --startup examples/config.cmd
done
