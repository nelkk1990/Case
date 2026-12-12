#!/usr/bin/env python3
"""Iterative gain + 4x-oversampled limiter for beds that two-pass loudnorm can't land (very peaky/sparse). usage: python3 fix_beds.py file.wav ..."""
import sys,subprocess,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from verify_norm import meas  # noqa
for f in sys.argv[1:]:
    I_t,TP_t=-23.0,-2.0
    for it in range(5):
        m=meas(f)
        if abs(m['I']-I_t)<=0.5 and m['TP']<=TP_t+0.05: break
        g=I_t-m['I']; lim=10**((TP_t-0.4)/20)
        subprocess.run(['ffmpeg','-y','-v','error','-i',f,'-af',f'volume={g:.2f}dB,aresample=192000,alimiter=limit={lim:.4f}:attack=1:release=50:level=false,aresample=48000','-c:a','pcm_s24le',f+'.t.wav'])
        os.replace(f+'.t.wav',f)
    print(f,meas(f))
