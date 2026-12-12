import time, soundfile as sf, numpy as np, re, sys
from kokoro_onnx import Kokoro
txt=open('coldopen.txt').read().strip()
t0=time.time(); k=Kokoro("/workspace/work/ep15/kokoro.onnx","/tmp/voices.bin"); load=time.time()-t0
sents=re.split(r'(?<=[.:])\s+',txt)
for v,lang in [("am_michael","en-us"),("am_fenrir","en-us"),("af_heart","en-us"),("bm_george","en-gb"),("bm_fable","en-gb")]:
    t0=time.time(); parts=[]
    for s in sents:
        a,sr=k.create(s,voice=v,speed=1.0,lang=lang); parts+= [a,np.zeros(int(sr*0.28),dtype=a.dtype)]
    y=np.concatenate(parts); el=time.time()-t0; d=len(y)/sr
    sf.write(f"kokoro_{v}.wav",y,sr); print(f"kokoro {v}: audio {d:.1f}s gen {el:.1f}s RTF {el/d:.2f} load {load:.1f}s",flush=True)
