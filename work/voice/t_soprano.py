import time, soundfile as sf, inspect, numpy as np
from soprano import SopranoTTS
print(inspect.signature(SopranoTTS.__init__)); print([m for m in dir(SopranoTTS) if not m.startswith('_')])
txt=open('coldopen.txt').read().strip()
t0=time.time(); m=SopranoTTS(device='cpu'); print('load',round(time.time()-t0,1))
print(inspect.signature(m.infer))
t0=time.time(); a=m.infer(txt); el=time.time()-t0
a=a.numpy() if hasattr(a,'numpy') else np.asarray(a); a=a.squeeze(); sr=32000; d=len(a)/sr
sf.write('soprano11.wav',a,sr); print(f'soprano 1.1: audio {d:.1f}s gen {el:.1f}s RTF {el/d:.2f}')
