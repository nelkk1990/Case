import time, sys, re, numpy as np, soundfile as sf, inspect
from pocket_tts import TTSModel
txt=open('coldopen.txt').read().strip()
m=TTSModel.load_model()
print(inspect.signature(m.get_state_for_audio_prompt), inspect.signature(m.generate_audio))
for v in sys.argv[1:]:
    st=m.get_state_for_audio_prompt(v)
    t0=time.time(); a=m.generate_audio(st, txt); el=time.time()-t0
    a=a.numpy() if hasattr(a,'numpy') else np.asarray(a); d=len(a)/m.sample_rate
    sf.write(f'pocket_{v}.wav', a, m.sample_rate); print(f'pocket {v}: audio {d:.1f}s gen {el:.1f}s RTF {el/d:.2f}', flush=True)
