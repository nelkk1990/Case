#!/usr/bin/env python3
"""Second pass: speech/vocal probability (Silero VAD v5 onnx, MIT), loop points (32-band log-spectral sequence match),
stationarity (short-term loudness spread) and section changes (novelty peaks). Adds to music_analysis.json."""
import numpy as np, onnxruntime as ort, subprocess, json, os
H=os.path.dirname(os.path.abspath(__file__)); os.chdir(H)
def load(p,sr):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32)
so=ort.SessionOptions(); so.intra_op_num_threads=2
vad=ort.InferenceSession('silero_vad.onnx',so,providers=['CPUExecutionProvider'])
def speech(x):
    st=np.zeros((2,1,128),np.float32); ctx=np.zeros(64,np.float32); ps=[]
    for i in range(0,len(x)-512,512):
        ch=x[i:i+512]; inp=np.concatenate([ctx,ch])[None].astype(np.float32)
        o,st=vad.run(None,{'input':inp,'state':st,'sr':np.array(16000,np.int64)}); ctx=ch[-64:]; ps.append(float(o[0][0]))
    ps=np.array(ps); return float((ps>0.5).mean()), float(np.percentile(ps,99))
def bands(x,sr=22050,n=2048,h=1024,nb=32):
    fr=np.lib.stride_tricks.sliding_window_view(x,n)[::h]*np.hanning(n); P=np.abs(np.fft.rfft(fr,axis=1))**2
    f=np.fft.rfftfreq(n,1/sr); edges=np.geomspace(40,sr/2,nb+1)
    B=np.stack([P[:,(f>=edges[i])&(f<edges[i+1])].sum(1) for i in range(nb)],1); return np.log10(B+1e-10), sr/h
res=json.load(open('music_analysis.json'))
for r in res:
    p='../music_raw/'+r['file']
    sp,sp99=speech(load(p,16000)); r['speech_frac']=round(sp,3); r['speech_p99']=round(sp99,3)
    x=load(p,22050); B,fps=bands(x)
    # short-term loudness proxy (3 s) over body (skip first/last 10%)
    e=10*np.log10((x[:len(x)//22050*22050].reshape(-1,22050)**2).mean(1)+1e-10)
    st=np.convolve(e,np.ones(3)/3,'valid'); n=len(st); body=st[int(n*.1):int(n*.9)]
    r['st_spread_db']=round(float(np.percentile(body,90)-np.percentile(body,10)),1)
    # novelty (section changes): distance between 8-s means before/after each second
    sec=int(fps); M=np.array([B[i*sec:(i+1)*sec].mean(0) for i in range(len(B)//sec)])
    nov=np.array([np.linalg.norm(M[max(0,i-8):i].mean(0)-M[i:i+8].mean(0)) if 8<=i<len(M)-8 else 0 for i in range(len(M))])
    thr=np.median(nov[nov>0])*2.0; peaks=[i for i in range(1,len(nov)-1) if nov[i]>thr and nov[i]==nov[max(0,i-6):i+7].max()]
    r['section_changes_s']=peaks
    # loop: 3-s sequence correlation, candidates every 0.5 s, gap >= 20 s, within body
    W=int(3*fps); step=max(1,int(fps/2)); Z=(B-B.mean(1,keepdims=True)); Z/=np.linalg.norm(Z,axis=1,keepdims=True)+1e-9
    lo,hi=int(len(Z)*.05),int(len(Z)*.95)-W; idx=np.arange(lo,hi,step)
    seqs=np.stack([Z[i:i+W].ravel() for i in idx]); seqs/=np.linalg.norm(seqs,axis=1,keepdims=True)
    S=seqs@seqs.T; gap=int(20*fps/step); best=(-1,0,0)
    for a in range(len(idx)):
        if a+gap<len(idx):
            b=a+gap+int(np.argmax(S[a,a+gap:])); 
            if S[a,b]>best[0]: best=(float(S[a,b]),a,b)
    r['loop_seq_corr']=round(best[0],3); r['loop_in_s']=round(idx[best[1]]/fps,1); r['loop_out_s']=round(idx[best[2]]/fps,1)
    print(r['title'],sp,sp99,r['st_spread_db'],peaks,r['loop_seq_corr'],r['loop_in_s'],r['loop_out_s'],flush=True)
json.dump(res,open('music_analysis.json','w'),indent=1,default=float)
