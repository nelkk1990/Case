# Whisper round trip (22d R25): transcribe each Kokoro part, diff against the script text, report WER + proper nouns.
import sys, os, json, re, time, numpy as np, soundfile as sf
import numpy as _np
def resample_poly(y, up, down):
    n = int(len(y) * up / down); return _np.interp(_np.linspace(0, len(y) - 1, n), _np.arange(len(y)), y)
os.environ.setdefault('HF_HOME', '/workspace/projects/0d24d0f1-af4d-4253-bb2c-bb4c3a66b522/work/.hf')
from faster_whisper import WhisperModel
import jiwer
P = json.load(open('full_kokoro_parts.json')); out = 'kokoro_render/roundtrip.json'
R = json.load(open(out)) if os.path.exists(out) else {}
m = WhisperModel('base.en', device='cpu', compute_type='int8'); T0 = time.time()
NUM = {}
def norm(t):
    t = t.lower().replace('-', ' ')
    t = re.sub(r"[^a-z0-9' ]", ' ', t)
    return re.sub(r'\s+', ' ', t).strip()
for i, p in enumerate(P):
    if str(i) in R: continue
    if time.time() - T0 > 85: break
    y, sr = sf.read(f'kokoro_render/part{i:02d}.wav', dtype='float32')
    y16 = resample_poly(y, 2, 3).astype(np.float32)
    segs, _ = m.transcribe(y16, beam_size=1, language='en')
    hyp = ' '.join(s.text for s in segs)
    ref = ' '.join(s['text'] for s in p['segments'])
    R[str(i)] = {'chapter': p['chapter'], 'ref': ref, 'hyp': hyp}
    json.dump(R, open(out, 'w'), indent=1)
    print(i, 'done', round(time.time() - T0), flush=True)
print(len(R), 'of', len(P))
