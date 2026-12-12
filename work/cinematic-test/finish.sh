#!/bin/bash
# Adds procedural sound design (rain, drone, whooshes, sub hit) and Case File titles/labels to the parallax clip.
# usage: bash finish.sh   (expects out/arup_parallax_10s.mp4)
set -e
cd "$(dirname "$0")"
F=../render-test/public/fonts
T0=$(date +%s%N)
ffmpeg -loglevel error -y \
 -f lavfi -i "anoisesrc=c=pink:a=0.25:d=10,highpass=f=400,lowpass=f=5000,volume=0.35" \
 -f lavfi -i "sine=f=55:d=10,volume=0.5" -f lavfi -i "sine=f=82.4:d=10,volume=0.25" \
 -f lavfi -i "anoisesrc=c=white:a=0.6:d=0.7,bandpass=f=1800:w=1500,afade=t=in:d=0.55,afade=t=out:st=0.55:d=0.15" \
 -f lavfi -i "sine=f=40:d=1.2,afade=t=out:st=0.05:d=1.1,volume=1.6" \
 -i out/arup_parallax_10s.mp4 \
 -filter_complex "[1][2]amix=inputs=2,tremolo=f=0.4:d=0.4[drone];[3]asplit=2[w1][w2];[w1]adelay=3450|3450[a1];[w2]adelay=6450|6450[a2];[4]adelay=7000|7000[hit];[0][drone][a1][a2][hit]amix=inputs=5:normalize=0,afade=t=in:d=0.8,afade=t=out:st=9.2:d=0.8,loudnorm=I=-16:TP=-1.5,aresample=48000[a];\
[5:v]drawtext=fontfile=$F/IBMPlexMono-Regular.ttf:text='RECONSTRUCTION · AI-GENERATED ILLUSTRATION · NOT REAL FOOTAGE':fontsize=22:fontcolor=0x8B95A5:x=96:y=h-138-44,\
drawtext=fontfile=$F/IBMPlexMono-Medium.ttf:text='HONG KONG · JANUARY 2024':fontsize=34:fontcolor=0xEDE6D6:x=96:y=138+40:alpha='if(lt(t,0.6),0,if(lt(t,1.2),(t-0.6)/0.6,if(lt(t,3.2),1,if(lt(t,3.6),(3.6-t)/0.4,0))))',\
drawtext=fontfile=$F/Anton.ttf:text='EVERYONE ON THE CALL WAS FAKE':fontsize=86:fontcolor=0xEDE6D6:x=(w-text_w)/2:y=h-138-150:enable='between(t,4.4,6.8)':alpha='if(lt(t,4.7),(t-4.4)/0.3,1)',\
drawtext=fontfile=$F/IBMPlexMono-Medium.ttf:text='-HK\$200,000,000':fontsize=64:fontcolor=0xE5484D:x=w-text_w-96:y=138+36:enable='gte(t,7.3)'[v]" \
 -map "[v]" -map "[a]" -c:v libx264 -preset medium -crf 19 -tune grain -pix_fmt yuv420p -c:a aac -b:a 192k -shortest out/arup_parallax_10s_final.mp4
echo "finish_s=$(( ($(date +%s%N)-T0)/1000000 ))ms"
