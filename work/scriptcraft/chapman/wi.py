import re,sys
sys.path.insert(0,'..')
from script_lint import spoken
n=0
for ln in open(sys.argv[1]):
    t=ln.strip()
    if not t or t.startswith('#') or (t.startswith('[') and t.endswith(']')): continue
    sp=spoken(t); w=len(sp.split()); 
    print(f"{n+1:>4}-{n+w:<4} {sp}"); n+=w
