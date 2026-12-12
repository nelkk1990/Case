#!/usr/bin/env python3
"""Analyse the CC0 music beds: loudness (raw), tempo (onset autocorrelation), spectral darkness, loopability, vocal-likelihood.
run with work/cinematic-test/.venv/bin/python (numpy). Writes music_analysis.json/.csv"""
import numpy as np, subprocess, json, csv, re, os, glob
H=os.path.dirname(os.path.abspath(__file__)); os.chdir(H)
SR=22050
def load(p):
    b=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(b,np.float32)
def stft(x,n=2048,h=512):
    w=np.hanning(n); fr=np.lib.stride_tricks.sliding_window_view(x,n)[::h]*w
    return np.abs(np.fft.rfft(fr,axis=1))
def loud(p):
    e=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    s=e[e.rfind('Summary'):]
    return float(re.search(r'I:\s+([-\d.]+)',s).group(1)),float(re.search(r'LRA:\s+([-\d.]+)',s).group(1)),float(re.search(r'Peak:\s+([-\d.]+)',s).group(1))
def tempo(S):
    fps=SR/512
    mel=np.log1p(S[:, :400]*10)
    flux=np.maximum(0,np.diff(mel,axis=0)).sum(1); flux-=np.convolve(flux,np.ones(16)/16,'same'); flux=np.maximum(flux,0)
    ac=np.correlate(flux,flux,'full')[len(flux)-1:]; ac/=ac[0]+1e-9
    lags=np.arange(len(ac)); bpm=60*fps/np.maximum(lags,1)
    m=(bpm>=60)&(bpm<=180)
    # weight toward 100 bpm (log-gaussian) to resolve octave errors
    wgt=np.exp(-0.5*(np.log2(bpm/100)/1.0)**2)
    sc=ac*wgt*m; L=int(np.argmax(sc))
    strength=float(ac[L])
    return round(float(bpm[L]),1), round(strength,3)
def feats(p):
    x=load(p); S=stft(x); f=np.fft.rfftfreq(2048,1/SR)
    P=S**2; tot=P.sum(1)+1e-12; act=tot>np.percentile(tot,20)
    cent=(P*f).sum(1)/tot
    low=P[:,f<250].sum(1)/tot; high=P[:,f>4000].sum(1)/tot
    # vocal-likelihood: energy share 300-3400 Hz with strong harmonic peaks + vibrato-ish pitch movement is hard; use
    # (a) mid-band share, (b) spectral flatness in 300-3400 (voiced speech/singing = low flatness, tonal), (c) 4-8 Hz modulation of mid band (syllabic rate)
    mid=P[:,(f>300)&(f<3400)]; midshare=mid.sum(1)/tot
    env=mid.sum(1); env=env/ (env.max()+1e-12); fps=SR/512
    E=np.abs(np.fft.rfft(env-env.mean())); mf=np.fft.rfftfreq(len(env),1/fps)
    syll=E[(mf>3)&(mf<8)].sum()/(E[(mf>0.2)&(mf<20)].sum()+1e-12)
    # loopability: compare last 4 s and first 4 s spectra/levels, and find best internal loop (chroma-ish band energy self-similarity at >=30 s distance)
    seg=int(4*fps); bands=np.log1p(np.stack([P[:,(f>=lo)&(f<hi)].sum(1) for lo,hi in [(0,120),(120,300),(300,800),(800,2000),(2000,5000),(5000,11025)]],1))
    def sim(a,b): a=a-a.mean(0); b=b-b.mean(0); return float((a*b).sum()/np.sqrt((a*a).sum()*(b*b).sum()+1e-12))
    rms=np.sqrt((x[:len(x)//SR*SR].reshape(-1,SR)**2).mean(1)) if len(x)>=SR else np.array([0])
    db=20*np.log10(rms+1e-9)
    head_lvl, tail_lvl, body = db[:4].mean(), db[-4:].mean(), np.median(db)
    fade_in = head_lvl < body-12; fade_out = tail_lvl < body-12
    # best internal loop: 8-s windows of band profiles, every 1 s, find pair >=30 s apart with highest similarity
    win=int(8*fps); step=int(fps); idx=list(range(0,len(bands)-win,step))
    prof=np.array([bands[i:i+win].mean(0) for i in idx]); prof=(prof-prof.mean(1,keepdims=True)); prof/=np.linalg.norm(prof,axis=1,keepdims=True)+1e-9
    lvl=np.array([db[min(len(db)-1,i//int(fps)):min(len(db),i//int(fps)+8)].mean() for i in idx])
    best=(0,0,0)
    for a in range(len(idx)):
        for b in range(a+30,len(idx)):
            s=float(prof[a]@prof[b])-0.05*abs(lvl[a]-lvl[b])
            if s>best[0]: best=(s,a,b)
    return dict(dur=round(len(x)/SR,1), centroid_hz=int(np.median(cent[act])), low_share=round(float(low[act].mean()),3), high_share=round(float(high[act].mean()),4),
                mid_share=round(float(midshare[act].mean()),3), syllabic_mod=round(float(syll),3), fade_in=bool(fade_in), fade_out=bool(fade_out),
                head_db=round(float(head_lvl),1), tail_db=round(float(tail_lvl),1), body_db=round(float(body),1),
                loop_score=round(best[0],3), loop_a_s=best[1], loop_b_s=best[2], dyn_range_db=round(float(np.percentile(db,95)-np.percentile(db,10)),1), tempo=tempo(S))
man={json.loads(l)['file']:json.loads(l) for l in open('../music_manifest.jsonl')}
os.makedirs('cache',exist_ok=True)
def one(raw):
    fn=os.path.basename(raw); c='cache/'+fn+'.json'
    if os.path.exists(c): return json.load(open(c))
    m=man[fn]; I,LRA,TP=loud(raw); F=feats(raw)
    r=dict(file=fn,title=m['title'],artist=m['artist'],page=m['page'],raw_I=I,raw_LRA=LRA,raw_TP=TP,**F); json.dump(r,open(c,'w'),default=float); print(fn,flush=True); return r
from concurrent.futures import ProcessPoolExecutor
with ProcessPoolExecutor(2) as ex: out=list(ex.map(one,sorted(glob.glob('../music_raw/*.mp3'))))
json.dump(out,open('music_analysis.json','w'),indent=1,default=float)
