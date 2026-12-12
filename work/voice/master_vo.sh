#!/bin/sh
# Usage: master_vo.sh in.wav out.wav [tempo]
# VO stem chain: resample 48k -> optional tempo -> HPF 70 Hz -> tame 250 Hz mud -> presence +2 dB @3.5k -> de-ess -> gentle 2:1 comp -> faint room tone -> loudnorm -16 LUFS / -1.5 dBTP (stem; final mix is mastered to -14 LUFS)
IN=$1; OUT=$2; T=${3:-1.0}
ffmpeg -hide_banner -loglevel error -y -i "$IN" -f lavfi -i "anoisesrc=color=pink:amplitude=0.0012:sample_rate=48000" -filter_complex \
"[0:a]aresample=48000,atempo=$T,highpass=f=70,equalizer=f=250:t=q:w=1.2:g=-2,equalizer=f=3500:t=q:w=1.0:g=2,deesser=i=0.4,acompressor=threshold=-20dB:ratio=2:attack=8:release=120:makeup=2[v];[1:a]highpass=f=200,lowpass=f=6000[n];[v][n]amix=inputs=2:duration=first:weights='1 1':normalize=0,loudnorm=I=-16:TP=-1.5:LRA=7[o]" -map "[o]" -ar 48000 -c:a pcm_s24le "$OUT"
