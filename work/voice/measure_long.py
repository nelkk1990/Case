import re,json,jiwer,librosa,numpy as np,glob
from faster_whisper import WhisperModel
ref=open('longform.txt').read()
def n(s):
    s=s.lower().replace('-',' ')
    for a,b in [('200','two hundred'),('15','fifteen'),('25','twenty five'),('5','five')]: s=re.sub(r'\b'+a+r'\b',b,s)
    return ' '.join(re.sub(r"[^a-z0-9' ]",' ',s).split())
wm=WhisperModel("base.en",device="cpu",compute_type="int8",cpu_threads=2)
res={}
for f in sorted(glob.glob('long_*.wav')):
    y,sr=librosa.load(f,sr=16000); segs,_=wm.transcribe(y,language='en',beam_size=1); hyp=' '.join(s.text for s in segs)
    f0,_,_=librosa.pyin(y,fmin=60,fmax=400,sr=sr,frame_length=1024); f0=f0[~np.isnan(f0)]
    res[f]=dict(dur=round(len(y)/sr,1),wpm=round(278/(len(y)/sr)*60),wer=round(jiwer.wer(n(ref),n(hyp)),3),f0_sd=round(float(np.std(12*np.log2(f0/np.median(f0)))),2))
    print(f,res[f],flush=True)
json.dump(res,open('metrics_long.json','w'),indent=1)
