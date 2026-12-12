#!/usr/bin/env python3
"""Measure every normalised file (EBU R128 integrated, sample peak, true peak) and fix any outside target.
oneshot: sample peak -1 dBFS AND true peak <= -1 dBTP (gain only, never boosts)
bed: -23 LUFS +/-1, TP <= -2 dBTP ; music: -16 LUFS +/-1, TP <= -1 dBTP (dynamic loudnorm re-render from source if out)
usage: python3 verify_norm.py [--fix]"""
import csv,subprocess,re,json,sys,os
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.dirname(os.path.abspath(__file__)))
rows=[r for r in csv.DictReader(open('catalog.csv')) if r['file']]
src={}
for man,pre in (('fs_manifest.jsonl','raw/'),('mx_manifest.jsonl','raw/'),('music_manifest.jsonl','music_raw/')):
    for l in open(man):
        j=json.loads(l); src[j['page']]=pre+j['file']
def meas(f):
    e=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-af','ebur128=peak=true+sample','-f','null','-'],capture_output=True,text=True).stderr
    s=e[e.rfind('Summary'):]
    g=lambda k: float(re.search(k+r'[\s\S]*?Peak:\s+([-\d.inf]+)',s).group(1))
    return dict(I=float(re.search(r'I:\s+([-\d.]+) LUFS',s).group(1)),SP=g('Sample peak'),TP=g('True peak'))
def ok(k,m):
    if k=='oneshot': return m['TP']<=-0.95 and m['SP']<=-0.95
    if k=='bed': return abs(m['I']+23)<=1 and m['TP']<=-1.95
    return abs(m['I']+16)<=1 and m['TP']<=-0.95
def fix(r,m):
    f=r['file']; k=r['kind']; tmp=f+'.fix.wav'
    if k=='oneshot':
        g=min(-1.0-m['SP'],-1.1-m['TP'])
        subprocess.run(['ffmpeg','-y','-v','error','-i',f,'-af',f'volume={g:.2f}dB','-c:a','pcm_s24le',tmp])
    else:
        I,TP=(-23,-2) if k=='bed' else (-16,-1)
        # true-peak limit first, then dynamic loudnorm (which also limits); 48k/24-bit
        subprocess.run(['ffmpeg','-y','-v','error','-i',src[r['source_url']],'-af',f'aresample=192000,alimiter=limit={10**((TP-1.5)/20):.4f}:level=false,loudnorm=I={I}:TP={TP-0.3}:LRA=15,aresample=48000','-ar','48000','-c:a','pcm_s24le',tmp])
    os.replace(tmp,f)
def one(r):
    m=meas(r['file']); fixed=False
    if not ok(r['kind'],m) and '--fix' in sys.argv:
        fix(r,m); m=meas(r['file']); fixed=True
    return dict(file=r['file'],kind=r['kind'],fixed=fixed,ok=ok(r['kind'],m),**m)
if __name__=='__main__':
  out=list(ThreadPoolExecutor(8).map(one,rows))
  json.dump(out,open('verify_norm.json','w'),indent=0)
  print(len(out),'checked; fixed',sum(o['fixed'] for o in out),'; still out:',[o for o in out if not o['ok']])
