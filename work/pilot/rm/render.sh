#!/bin/bash
# chunked render: bundle once, 2 workers, ~300-frame chunks, then stream-copy concat (19d settings)
cd "$(dirname "$0")"; mkdir -p out; : > out/list.txt
T=1530; S=300; i=0
for ((a=0; a<T; a+=S)); do b=$((a+S-1)); [ $b -ge $T ] && b=$((T-1))
  f=out/chunk_$(printf %02d $i).mp4
  if [ ! -s $f ]; then t0=$(date +%s); mkdir -p /tmp/pc; npx remotion render build Pilot /tmp/pc/c.mp4 --frames=$a-$b --concurrency=2 --crf=12 --log=error >> out/render.log 2>&1 && cp /tmp/pc/c.mp4 $f && rm /tmp/pc/c.mp4; echo "chunk $i $a-$b $(( $(date +%s)-t0 ))s" >> out/render.log; fi
  echo "file '$(basename $f)'" >> out/list.txt; i=$((i+1))
done
ffmpeg -y -loglevel error -f concat -safe 0 -i out/list.txt -c copy out/pilot_raw.mp4 && echo DONE >> out/render.log
