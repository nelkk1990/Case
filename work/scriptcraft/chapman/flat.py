import re,sys
sys.path.insert(0,'/workspace/projects/0d24d0f1-af4d-4253-bb2c-bb4c3a66b522/work/scriptcraft')
from script_lint import spoken
raw=open(sys.argv[1]).read(); raw=re.sub(r"<!--.*?-->","",raw,flags=re.S)
ss=[]
for ln in raw.splitlines():
    t=ln.strip()
    if not t or t.startswith('#') or t.startswith('>') or (t.startswith('[') and t.endswith(']')): continue
    for x in re.split(r"(?<=[.!?])\s+", spoken(t)):
        if x.strip(): ss.append(x)
n=[len(x.split()) for x in ss]
for i in range(len(n)-2):
    a,b,c=n[i:i+3]
    if max(a,b,c)-min(a,b,c)<=2 and a>6:
        print(f"#{i+1}-{i+3}:", " | ".join(f"({n[j]}) {ss[j]}" for j in range(i,i+3)))
