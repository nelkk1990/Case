import os, sys, numpy as np, json
os.environ.setdefault('HF_HOME','/workspace/projects/0d24d0f1-af4d-4253-bb2c-bb4c3a66b522/work/.hf')
from kokoro_onnx import Kokoro
from faster_whisper import WhisperModel
k=Kokoro("/workspace/work/ep15/kokoro.onnx","/workspace/work/ep15/voices.bin"); m=WhisperModel('base.en',device='cpu',compute_type='int8')
tests=json.loads(sys.argv[1])
for t in tests:
    y,sr=k.create(t,voice='am_michael',speed=1.04,lang='en-us')
    y16=np.interp(np.linspace(0,len(y)-1,int(len(y)*2/3)),np.arange(len(y)),y).astype(np.float32)
    segs,_=m.transcribe(y16,beam_size=5,language='en')
    ph=k.tokenizer.phonemize(t,'en-us') if hasattr(k,'tokenizer') else ''
    print(f"{t!r:45} -> {' '.join(s.text for s in segs).strip()!r:40} {ph}")
