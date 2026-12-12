import sys, json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro("/workspace/work/ep15/kokoro.onnx","/tmp/voices.bin")
voice=sys.argv[1]; speed=float(sys.argv[2]); lang='en-gb' if voice.startswith('b') else 'en-us'
# lines: (id, text, gap_after_s). '|' = short pause (0.3 s) inside a line
L=json.load(open('lines.json'))
out=[]; t=0.0; sr=24000; marks=[]
for lid,txt,gap in L:
    parts=txt.split('|'); seg=[]
    for i,p in enumerate(parts):
        a,sr=k.create(p.strip(),voice=voice,speed=speed,lang=lang)
        # trim leading/trailing silence
        idx=np.where(np.abs(a)>0.01)[0]; a=a[max(0,idx[0]-240):idx[-1]+480]
        seg.append(a)
        if i<len(parts)-1: seg.append(np.zeros(int(sr*0.3),np.float32))
    a=np.concatenate(seg); d=len(a)/sr
    marks.append(dict(id=lid,start=round(t,3),end=round(t+d,3),text=txt))
    out+= [a, np.zeros(int(sr*gap),np.float32)]; t+=d+gap
y=np.concatenate(out); sf.write(f'vo_{voice}_{speed}.wav',y,sr)
json.dump(marks,open(f'marks_{voice}_{speed}.json','w'),indent=1)
words=sum(len(x[1].replace('|',' ').split()) for x in L)
print(voice,speed,'dur',round(len(y)/sr,2),'speech-wpm',round(words/((len(y)/sr - sum(x[2] for x in L))/60),1))
for m in marks: print(m['start'],m['end'],m['text'][:60])
