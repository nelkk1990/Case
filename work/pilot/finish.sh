#!/bin/bash
# Global "lens" pass over the Remotion render: grade, highlight bloom through lens dirt, dust (desk/room shots only),
# film flicker, 35mm grain (soft light), slight edge CA, vignette. Then two-pass loudnorm (-14 LUFS / -1 dBTP) and mux.
set -e; cd "$(dirname "$0")"
IN=${1:-rm/out/pilot_raw.mp4}; OUT=${2:-chapman_coldopen_v1.mp4}; O=../kit/overlays/out
mkdir -p /tmp/fin
DUST="between(t,0,5.48)+between(t,13.8,19.7)+between(t,33.6,46.1)"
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
 -map "[v]" -t 51 -c:v libx264 -preset medium -crf 19 -tune grain -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 /tmp/fin/v.mp4
# two-pass loudness
J=$(ffmpeg -hide_banner -i audio/mix_pre.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/{/,/}/p')
gi(){ echo "$J" | python3 -c "import sys,json;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -y -loglevel error -i audio/mix_pre.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(gi input_i):measured_TP=$(gi input_tp):measured_LRA=$(gi input_lra):measured_thresh=$(gi input_thresh):offset=$(gi target_offset):linear=true,aresample=48000" -ar 48000 /tmp/fin/a.wav
ffmpeg -y -loglevel error -i /tmp/fin/v.mp4 -i /tmp/fin/a.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -shortest -movflags +faststart /tmp/fin/out.mp4
cp /tmp/fin/out.mp4 $OUT; echo FIN_DONE
