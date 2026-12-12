#!/bin/bash
# Global "lens" pass over the Remotion render: grade, highlight bloom through lens dirt, dust (desk/room shots only),
# film flicker, 35mm grain (soft light), slight edge CA, vignette. Then two-pass loudnorm (-14 LUFS / -1 dBTP) and mux.
set -e; cd "$(dirname "$0")/.."
IN=${1:-rm/out_v2/pilot_raw.mp4}; OUT=${2:-chapman_coldopen_v2.mp4}; MIX=${3:-v2/audio/mix_pre.wav}; O=../kit/overlays/out
mkdir -p /tmp/fin2
DUST="between(t,0,5.37)+between(t,13.63,19.43)+between(t,29.07,40.5)"
ffmpeg -y -loglevel error -i $IN -loop 1 -i $O/lens_dirt.png -stream_loop -1 -i $O/grain_35mm.mp4 -stream_loop -1 -i $O/dust_motes.mp4 -stream_loop -1 -i $O/flicker_film.mp4 -filter_complex "\
[0:v]format=gbrp,split=2[base][hl];\
[hl]curves=all='0/0 0.62/0 0.85/0.55 1/1',gblur=sigma=28,format=gbrp[glow];\
[1:v]format=gray,scale=1920:1080,format=gbrp,eq=brightness=0.06:contrast=1.6[dirt];\
[glow][dirt]blend=all_mode=multiply:shortest=1[gd];\
[base][gd]blend=all_mode=screen:all_opacity=0.65:shortest=1[b1];\
[3:v]format=gbrp,scale=1920:1080[dust];[b1][dust]blend=all_mode=screen:all_opacity=0.55:shortest=1:enable='$DUST'[b2];\
[4:v]format=gbrp,scale=1920:1080[fl];[b2][fl]blend=all_mode=softlight:all_opacity=0.22:shortest=1[b3];\
[2:v]format=gbrp,scale=1920:1080[gr];[b3][gr]blend=all_mode=softlight:all_opacity=0.45:shortest=1[b4];\
[b4]rgbashift=rh=-1:bh=1,colorbalance=rm=0.025:bm=-0.02:rs=-0.01:bs=0.02,vignette=angle=PI/5:mode=forward,format=yuv420p[v]" \
 -map "[v]" -t 44.9 -c:v libx264 -preset medium -crf 19 -tune grain -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 /tmp/fin2/v.mp4
# two-pass loudness
J=$(ffmpeg -hide_banner -i $MIX -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/{/,/}/p')
gi(){ echo "$J" | python3 -c "import sys,json;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -y -loglevel error -i $MIX -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(gi input_i):measured_TP=$(gi input_tp):measured_LRA=$(gi input_lra):measured_thresh=$(gi input_thresh):offset=$(gi target_offset):linear=true,aresample=48000" -ar 48000 /tmp/fin2/a.wav
ffmpeg -y -loglevel error -i /tmp/fin2/v.mp4 -i /tmp/fin2/a.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -shortest -movflags +faststart /tmp/fin2/out.mp4
cp /tmp/fin2/out.mp4 $OUT; echo FIN_DONE
