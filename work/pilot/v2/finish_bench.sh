#!/bin/bash
# Finishing-pass benchmark on a 5-s excerpt (150 frames from 29.07 s: S14-S15 desk documents).
# A = current v1/v2 finish (full-res gbrp bloom, preset medium, tune grain, CRF 19)
# B = same look, cheaper: bloom + lens-dirt multiply computed at 1/4 res then upscaled; still full-res grain/flicker/dust/vignette
# C = B + x264 preset veryfast CRF 17 (no tune grain): mezzanine for YouTube, which re-encodes anyway
set -e; cd "$(dirname "$0")/.."; O=../kit/overlays/out; X=/tmp/bench; mkdir -p $X
ffmpeg -y -v error -ss 29.07 -i rm/out_v2/pilot_raw.mp4 -t 5 -c copy $X/in.mp4
IN="-i $X/in.mp4 -loop 1 -i $O/lens_dirt.png -stream_loop -1 -i $O/grain_35mm.mp4 -stream_loop -1 -i $O/dust_motes.mp4 -stream_loop -1 -i $O/flicker_film.mp4"
TAIL="[4:v]format=gbrp,scale=1920:1080[fl];[b2][fl]blend=all_mode=softlight:all_opacity=0.22:shortest=1[b3];[2:v]format=gbrp,scale=1920:1080[gr];[b3][gr]blend=all_mode=softlight:all_opacity=0.45:shortest=1[b4];[b4]rgbashift=rh=-1:bh=1,colorbalance=rm=0.025:bm=-0.02:rs=-0.01:bs=0.02,vignette=angle=PI/5:mode=forward,format=yuv420p[v]"
A="[0:v]format=gbrp,split=2[base][hl];[hl]curves=all='0/0 0.62/0 0.85/0.55 1/1',gblur=sigma=28,format=gbrp[glow];[1:v]format=gray,scale=1920:1080,format=gbrp,eq=brightness=0.06:contrast=1.6[dirt];[glow][dirt]blend=all_mode=multiply:shortest=1[gd];[base][gd]blend=all_mode=screen:all_opacity=0.65:shortest=1[b1];[3:v]format=gbrp,scale=1920:1080[dust];[b1][dust]blend=all_mode=screen:all_opacity=0.55:shortest=1[b2];$TAIL"
B="[0:v]format=gbrp,split=2[base][hl];[hl]scale=480:270,curves=all='0/0 0.62/0 0.85/0.55 1/1',gblur=sigma=7,format=gbrp[glow];[1:v]format=gray,scale=480:270,format=gbrp,eq=brightness=0.06:contrast=1.6[dirt];[glow][dirt]blend=all_mode=multiply:shortest=1,scale=1920:1080:flags=bilinear[gd];[base][gd]blend=all_mode=screen:all_opacity=0.65:shortest=1[b1];[3:v]format=gbrp,scale=1920:1080[dust];[b1][dust]blend=all_mode=screen:all_opacity=0.55:shortest=1[b2];$TAIL"
run(){ t0=$(date +%s%N); ffmpeg -y -v error $IN -filter_complex "$2" -map "[v]" -t 5 $3 $X/$1.mp4; echo "$1 $(( ($(date +%s%N)-t0)/1000000 )) ms"; }
#run A "$A" "-c:v libx264 -preset medium -crf 19 -tune grain -pix_fmt yuv420p"
#run B "$B" "-c:v libx264 -preset medium -crf 19 -tune grain -pix_fmt yuv420p"
run C "$B" "-c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p"
for k in B C; do echo -n "$k vs A SSIM "; ffmpeg -i $X/$k.mp4 -i $X/A.mp4 -lavfi ssim -f null - 2>&1 | grep -o "All:[0-9.]*"; done
ls -la $X/*.mp4
# --- part 2: where does the time go?
run Anull "$A" "-f null"
t0=$(date +%s%N); ffmpeg -y -v error -i $X/A.mp4 -c:v libx264 -preset medium -crf 19 -tune grain $X/encA.mp4; echo "encode-only medium/grain $(( ($(date +%s%N)-t0)/1000000 )) ms"
t0=$(date +%s%N); ffmpeg -y -v error -i $X/A.mp4 -c:v libx264 -preset veryfast -crf 17 $X/encVF.mp4; echo "encode-only veryfast $(( ($(date +%s%N)-t0)/1000000 )) ms"
ls -la $X/*.mp4
