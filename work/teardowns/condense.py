import re, sys, pathlib, json
def parse(p):
    txt=pathlib.Path(p).read_text(errors='ignore')
    cues=[]
    for b in re.split(r"\n\s*\n", txt.strip()):
        L=b.strip().splitlines()
        if len(L)<3: continue
        m=re.match(r"(\d+):(\d+):(\d+)[,.](\d+) --> (\d+):(\d+):(\d+)[,.](\d+)",L[1])
        if not m: continue
        g=list(map(int,m.groups()))
        s=g[0]*3600+g[1]*60+g[2]+g[3]/1000; e=g[4]*3600+g[5]*60+g[6]+g[7]/1000
        t=" ".join(re.sub(r"<[^>]+>","",x) for x in L[2:]).strip()
        cues.append([s,e,t])
    # dedupe rolling captions: remove words already at end of previous text
    out=[];prev=""
    for s,e,t in cues:
        if not t: continue
        if t==prev: continue
        if prev and t.startswith(prev): t2=t[len(prev):].strip()
        else:
            # overlap of suffix/prefix
            pw=prev.split(); tw=t.split(); k=0
            for n in range(min(len(pw),len(tw)),0,-1):
                if pw[-n:]==tw[:n]: k=n;break
            t2=" ".join(tw[k:])
        prev=t
        if t2: out.append([s,e,t2])
    return out
def fmt(s): return f"{int(s//60)}:{int(s%60):02d}"
p=sys.argv[1]; bin_=float(sys.argv[2]) if len(sys.argv)>2 else 20
c=parse(p)
end=c[-1][1]; words=sum(len(t.split()) for _,_,t in c)
print(f"# duration {fmt(end)} words {words} wpm {words/(end/60):.0f}")
cur=None;buf=[]
for s,e,t in c:
    b=int(s//bin_)
    if b!=cur:
        if buf: print(f"[{fmt(cur*bin_)}] "+" ".join(buf))
        cur=b;buf=[]
    buf.append(t)
if buf: print(f"[{fmt(cur*bin_)}] "+" ".join(buf))
# per-minute wpm
pm={}
for s,e,t in c: pm[int(s//60)]=pm.get(int(s//60),0)+len(t.split())
print("# per-minute words:",json.dumps(pm))
