#!/bin/bash
# v2 chunked render (same settings as v1: bundle once, 2 workers, 300-frame chunks, CRF 12, stream-copy concat)
cd "$(dirname "$0")"; O=out_v2; mkdir -p $O; : > $O/list.txt
T=1347; S=300; i=0; t00=$(date +%s)
for ((a=0; a<T; a+=S)); do b=$((a+S-1)); [ $b -ge $T ] && b=$((T-1))
  f=$O/chunk_$(printf %02d $i).mp4
  if [ ! -s $f ]; then t0=$(date +%s); mkdir -p /tmp/pc2; npx remotion render build Pilot /tmp/pc2/c.mp4 --frames=$a-$b --concurrency=2 --crf=12 --log=error >> $O/render.log 2>&1 && cp /tmp/pc2/c.mp4 $f && rm /tmp/pc2/c.mp4; echo "chunk $i $a-$b $(( $(date +%s)-t0 ))s" >> $O/render.log; fi
  echo "file '$(basename $f)'" >> $O/list.txt; i=$((i+1))
done
ffmpeg -y -loglevel error -f concat -safe 0 -i $O/list.txt -c copy $O/pilot_raw.mp4 && echo "DONE total $(( $(date +%s)-t00 ))s" >> $O/render.log
