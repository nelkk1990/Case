import time, numpy as np
from supertonic import TTS
txt=open('coldopen.txt').read().strip()
t0=time.time(); tts=TTS(model='supertonic-3', intra_op_num_threads=2); print('load',round(time.time()-t0,1))
import os
for v in ['M1','M2','M3','M4','M5','F1']:
    st=tts.get_voice_style(v)
    t0=time.time(); wav,dur=tts.synthesize(txt, st, total_steps=10, speed=1.0, lang='en'); el=time.time()-t0
    w=np.asarray(wav).squeeze(); sr=44100
    tts.save_audio(wav, f'supertonic3_{v}.wav')
    import soundfile as sf; info=sf.info(f'supertonic3_{v}.wav'); d=info.duration
    print(f'supertonic3 {v}: audio {d:.1f}s gen {el:.1f}s RTF {el/d:.2f} sr {info.samplerate}', flush=True)
