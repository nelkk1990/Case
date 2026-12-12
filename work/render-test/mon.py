# usage: python3 mon.py OUTFILE -- cmd...   runs cmd, samples RSS of whole process tree + system MemAvailable every 0.5s
import sys, subprocess, time, os, json
out=sys.argv[1]; cmd=sys.argv[3:]
def tree_rss(pid):
    kids={}
    for p in os.listdir('/proc'):
        if not p.isdigit(): continue
        try:
            st=open(f'/proc/{p}/stat').read().rsplit(')',1)[1].split()
            kids.setdefault(int(st[1]),[]).append(int(p))
        except: pass
    tot=0; stack=[pid]
    while stack:
        q=stack.pop()
        try:
            for l in open(f'/proc/{q}/status'):
                if l.startswith('VmRSS'): tot+=int(l.split()[1]); break
        except: pass
        stack+=kids.get(q,[])
    return tot//1024
def memavail():
    for l in open('/proc/meminfo'):
        if l.startswith('MemAvailable'): return int(l.split()[1])//1024
t0=time.time(); p=subprocess.Popen(cmd); peak=0; minav=10**9; cpu0=os.times()
while p.poll() is None:
    peak=max(peak,tree_rss(p.pid)); minav=min(minav,memavail()); time.sleep(0.5)
el=time.time()-t0
r=dict(cmd=' '.join(cmd),rc=p.returncode,wall_s=round(el,1),peak_tree_rss_mb=peak,min_memavailable_mb=minav,end=time.strftime('%H:%M:%S'))
open(out,'a').write(json.dumps(r)+'\n'); print(r)
