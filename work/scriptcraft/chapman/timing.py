import sys,re
sys.path.insert(0,'..')
from script_lint import spoken
def run(p,wpm=160):
    t=0.0; out=[]
    for ln in open(p):
        s=ln.strip()
        if not s or s.startswith('#'): continue
        m=re.match(r'\[SILENCE (\d+)s\]',s)
        if m: out.append((t,f'[silence {m.group(1)}s]')); t+=int(m.group(1)); continue
        if s.startswith('['): out.append((t,s[:70])); continue
        sp=spoken(s); n=len(sp.split()); out.append((t,sp)); t+=n/wpm*60
    out.append((t,'END'))
    for a,b in out: print(f"{int(a//60)}:{a%60:04.1f}  {b}")
for p in sys.argv[1:]: print('==',p); run(p)
