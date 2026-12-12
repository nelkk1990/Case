import time, sys, soundfile as sf
from kittenml.get_model import KittenTTS
txt=open('coldopen.txt').read().strip()
t0=time.time(); m=KittenTTS("KittenML/kitten-tts-2-mini"); print('load',round(time.time()-t0,1))
vs=m.voices('en'); print([(v['name'],v['description']) for v in vs])
for v in [x['name'] for x in vs]:
    t0=time.time(); a=m.generate(txt, voice=v); el=time.time()-t0; d=len(a)/m.sample_rate
    sf.write(f'kitten2mini_{v.lower()}.wav',a,m.sample_rate); print(f'kitten2mini {v}: audio {d:.1f}s gen {el:.1f}s RTF {el/d:.2f}',flush=True)
