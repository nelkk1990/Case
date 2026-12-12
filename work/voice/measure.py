# Objective proxies only: Whisper word error rate (intelligibility), F0 spread (prosody liveliness), speaking rate.
import glob, json, sys, re, numpy as np, librosa, jiwer
from faster_whisper import WhisperModel
ref=open('coldopen.txt').read().strip()
norm=lambda s: re.sub(r"[^a-z0-9' ]"," ",s.lower().replace('-',' ')).split()
wm=WhisperModel("base.en",device="cpu",compute_type="int8",cpu_threads=2)
out={}
try: out=json.load(open('metrics.json'))
except Exception: pass
files=sorted(f for f in glob.glob('*.wav') if not f.startswith('qwen_part'))
for f in files:
    if f in out: continue
    y,sr=librosa.load(f,sr=16000)
    segs,_=wm.transcribe(y,language='en',beam_size=1)
    hyp=' '.join(s.text for s in segs)
    wer=jiwer.wer(' '.join(norm(ref)),' '.join(norm(hyp)))
    f0,vf,_=librosa.pyin(y,fmin=60,fmax=400,sr=sr,frame_length=1024)
    f0=f0[~np.isnan(f0)]; st=12*np.log2(f0/np.median(f0))
    dur=len(y)/sr; words=len(ref.split())
    out[f]=dict(dur=round(dur,1),wpm=round(words/dur*60),wer=round(wer,3),f0_med=round(float(np.median(f0))),f0_sd_semitones=round(float(np.std(st)),2),hyp=hyp.strip())
    print(f,out[f]['dur'],out[f]['wpm'],out[f]['wer'],out[f]['f0_sd_semitones'],flush=True)
    json.dump(out,open('metrics.json','w'),indent=1)
