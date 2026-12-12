#!/bin/bash
# usage: bench.sh COMP CONC OUT [extra]
cd /workspace/projects/0d24d0f1-af4d-4253-bb2c-bb4c3a66b522/work/render-test
python3 mon.py bench.jsonl -- npx remotion render build $1 $3 --concurrency=$2 ${@:4} > logs/$(basename $3).log 2>&1
