#!/usr/bin/env python3
"""Procedural brand sounds (no samples, so no third-party rights). 48 kHz / 24-bit WAV, sample peak -1 dBFS, true peak <= -1 dBTP.
  brand_sting_softdtmf.wav   1.7 s  DTMF S-O-F-T = keys 7-6-3-8 over a low hit (title card / final stamp)
  brand_sting_softdtmf_short.wav  0.75 s  tones only, phone-line filtered (chapter cards)
  brand_hit_low.wav          1.3 s  the low hit alone
  counter_tick.wav           0.05 s single mechanical tick to repeat while a number rolls
  counter_land.wav           0.9 s  the number lands: tick + latch clack + sub thump + short metallic ring
run: ../../../cinematic-test/.venv/bin/python gen_brand_sfx.py"""
import numpy as np, subprocess, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SR=48000; rng=np.random.default_rng(7638)
t_=lambda d: np.arange(int(d*SR))/SR
DTMF={'7':(852,1209),'6':(770,1477),'3':(697,1477),'8':(852,1336)}
def onepole_lp(x,fc):
    a=np.exp(-2*np.pi*fc/SR); y=np.empty_like(x); s=0.0
    for i,v in enumerate(x): s=(1-a)*v+a*s; y[i]=s
    return y
def biquad(x,kind,f0,q=0.707):
    w=2*np.pi*f0/SR; al=np.sin(w)/(2*q); c=np.cos(w)
    if kind=='lp': b=[(1-c)/2,1-c,(1-c)/2]; a=[1+al,-2*c,1-al]
    elif kind=='hp': b=[(1+c)/2,-(1+c),(1+c)/2]; a=[1+al,-2*c,1-al]
    else: b=[al,0,-al]; a=[1+al,-2*c,1-al]
    b=np.array(b)/a[0]; a=np.array(a)/a[0]; y=np.zeros_like(x); x1=x2=y1=y2=0.0
    for i,v in enumerate(x):
        o=b[0]*v+b[1]*x1+b[2]*x2-a[1]*y1-a[2]*y2; x2,x1,y2,y1=x1,v,y1,o; y[i]=o
    return y
def env_ar(n,att,rel):
    e=np.ones(n); a=int(att*SR); r=int(rel*SR)
    e[:a]=np.linspace(0,1,a); e[-r:]*=np.linspace(1,0,r)**2; return e
def tone(key,d=0.115):
    t=t_(d); lo,hi=DTMF[key]
    x=0.5*np.sin(2*np.pi*lo*t)+0.5*np.sin(2*np.pi*hi*t)
    x+=0.04*np.sin(2*np.pi*2*lo*t)     # tiny 2nd harmonic: sounds like a real handset, not a test tone
    return x*env_ar(len(t),0.004,0.02)
def phone_line(x):
    x=biquad(biquad(x,'hp',320,0.8),'lp',3300,0.8); x=np.tanh(1.6*x)/np.tanh(1.6)  # band-limit + soft saturation
    return x
def low_hit(d=1.3):
    t=t_(d)
    f=38+22*np.exp(-t/0.06)                          # 60 -> 38 Hz pitch drop
    sub=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/0.38)
    body=np.sin(2*np.pi*np.cumsum(90+60*np.exp(-t/0.02))/SR)*np.exp(-t/0.09)*0.5
    n=rng.standard_normal(len(t)); click=biquad(n,'bp',2200,0.9)*np.exp(-t/0.006)*0.6
    thud=biquad(n,'lp',400)*np.exp(-t/0.05)*0.8      # paper/stamp-ish thud layer
    x=sub+body+click+thud
    return np.tanh(1.3*x)
def room(x,mix=0.18):
    # cheap dark room: a few damped comb taps
    y=x.copy()
    for dl,g in ((0.031,0.5),(0.047,0.4),(0.071,0.3),(0.113,0.22),(0.167,0.15)):
        k=int(dl*SR); z=np.zeros_like(x); z[k:]=x[:-k]*g; y+=onepole_lp(z,2500)*mix/0.5
    return y
def stereo(x,w=0.0,dly_ms=0.0):
    k=int(dly_ms*SR/1000); r=np.concatenate([np.zeros(k),x])[:len(x)] if k else x
    return np.stack([x,(1-w)*r+w*x],1)
def place(buf,x,at):
    i=int(at*SR); buf[i:i+len(x)]+=x[:len(buf)-i]
def write(name,st):
    tmp=name+'.f32'; st.astype(np.float32).tofile(tmp)
    raw=name+'.raw.wav'
    subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac',str(st.shape[1]),'-i',tmp,'-c:a','pcm_s24le',raw]); os.remove(tmp)
    # peak to -1 dBFS then guarantee true peak <= -1 dBTP
    e=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',raw,'-af','ebur128=peak=true+sample','-f','null','-'],capture_output=True,text=True).stderr
    s=e[e.rfind('Summary'):]; sp=float(re.search(r'Sample peak[\s\S]*?Peak:\s+([-\d.]+)',s).group(1)); tp=float(re.search(r'True peak[\s\S]*?Peak:\s+([-\d.]+)',s).group(1))
    g=min(-1-sp,-1.05-tp)
    subprocess.run(['ffmpeg','-y','-v','error','-i',raw,'-af',f'volume={g:.2f}dB','-c:a','pcm_s24le',name]); os.remove(raw)
    print(name, f'{len(st)/SR:.2f}s')

# --- sting: 7-6-3-8 (S-O-F-T), 115 ms tones, 45 ms gaps, hit lands on the 4th tone's tail
keys='7638'; step=0.16
tones=np.zeros(int(0.75*SR))
for i,k in enumerate(keys): place(tones,tone(k),0.02+i*step)
line=phone_line(tones)
hiss=biquad(rng.standard_normal(len(line)),'bp',1800,0.5)*0.012*env_ar(len(line),0.02,0.1)   # faint line noise, so it reads as a real handset
short=room(line+hiss,0.12)
write('brand_sting_softdtmf_short.wav',stereo(short*0.8,0.85,0.35))
hit=low_hit(1.3)
full=np.zeros(int(1.72*SR)); place(full,line*0.55+hiss,0.0); place(full,hit,0.02+3*step+0.10)
full=room(full,0.2); fade=np.ones(len(full)); fade[-int(0.08*SR):]=np.linspace(1,0,int(0.08*SR)); full*=fade
write('brand_sting_softdtmf.wav',stereo(full,0.9,0.25))
write('brand_hit_low.wav',stereo(room(hit,0.2),0.95,0.2))
# --- counter
def tick(d=0.05,f=3200,amp=1.0):
    t=t_(d); n=rng.standard_normal(len(t))
    x=biquad(n,'bp',f,4.0)*np.exp(-t/0.004)+0.5*np.sin(2*np.pi*f*1.47*t)*np.exp(-t/0.006)
    return amp*x
write('counter_tick.wav',stereo(tick(),1.0))
t=t_(0.9); land=np.zeros(len(t))
place(land,tick(0.05,3000,0.6),0.0)
clack=biquad(rng.standard_normal(int(0.08*SR)),'bp',1400,2.0)*np.exp(-t_(0.08)/0.012)*1.2   # latch
place(land,clack,0.012)
th=np.sin(2*np.pi*np.cumsum(70+50*np.exp(-t/0.015))/SR)*np.exp(-t/0.12)*0.9                    # sub thump
place(land,th,0.012)
ring=sum(np.sin(2*np.pi*f*t)*np.exp(-t/dk)*a for f,dk,a in ((1840,0.18,0.10),(2710,0.12,0.06),(4120,0.08,0.03)))  # brief metallic settle
place(land,ring[:len(land)-int(0.015*SR)],0.015)
land=np.tanh(1.2*room(land,0.12))
write('counter_land.wav',stereo(land,0.9,0.15))
