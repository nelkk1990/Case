#!/bin/bash
# Benchmark the upscalers on the three test stills, one process at a time, 2 threads, tile 256 (rerun 12 Dec 2026).
# Run detached (shell calls are capped at ~2 min):  nohup bash bench.sh > bench_log.txt 2>&1 &
# Each record in bench.jsonl gets the 1-min load average at start so contention is visible.
cd "$(dirname "$0")"; P=../../cinematic-test/.venv/bin/python; S=../../cinematic-test/stills
: > bench.jsonl
for m in lanczos x4v3 x2plus x4plus; do
  for s in arup_01_wide arup_02_screen arup_03_click; do
    echo "$(date +%T) start $m $s load=$(cut -d' ' -f1 /proc/loadavg)"
    $P upscale.py $S/$s.png --model $m
  done
done
echo DONE $(date +%T)
