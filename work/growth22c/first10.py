import re, json, sys, urllib.request, concurrent.futures as cf
UA={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36","Accept-Language":"en-US,en;q=0.9","Cookie":"CONSENT=YES+1"}
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40).read().decode("utf-8","ignore")
def init_data(html):
    m=re.search(r"var ytInitialData = (\{.*?\});</script>",html,re.S)
    return json.loads(m.group(1)) if m else None
def walk(o,key):
    if isinstance(o,dict):
        for k,v in o.items():
            if k==key: yield v
            yield from walk(v,key)
    elif isinstance(o,list):
        for i in o: yield from walk(i,key)
def channel(handle):
    h=get(f"https://www.youtube.com/@{handle}/about")
    cid=re.search(r'"externalId":"(UC[^"]+)"',h).group(1)
    subs=re.search(r'"([\d\.KM]+ subscribers)"',h)
    joined=re.search(r'Joined ([A-Z][a-z]{2} \d+, \d{4})',h)
    nvid=re.search(r'"([\d,]+ videos)"',h)
    return cid,(subs.group(1) if subs else None),(joined.group(1) if joined else None),(nvid.group(1) if nvid else None)
def uploads(cid):
    pl="UU"+cid[2:]
    h=get(f"https://www.youtube.com/playlist?list={pl}")
    d=init_data(h); ids=[]
    for r in walk(d,"playlistVideoRenderer"):
        ids.append(r["videoId"])
    # also lockups
    for r in walk(d,"lockupViewModel"):
        if r.get("contentId"): ids.append(r["contentId"])
    seen=[];[seen.append(i) for i in ids if i not in seen]
    return seen
def vid(v):
    h=get(f"https://www.youtube.com/watch?v={v}")
    pd=re.search(r'"publishDate":"([^"]+)"',h); vc=re.search(r'"viewCount":"(\d+)"',h)
    ls=re.search(r'"lengthSeconds":"(\d+)"',h); t=re.search(r'"title":"((?:[^"\\]|\\.)*)","lengthSeconds"',h)
    short = '"isShortsEligible":true' in h  # weak
    return dict(id=v,date=pd.group(1)[:10] if pd else None,views=int(vc.group(1)) if vc else None,len=int(ls.group(1)) if ls else None,title=json.loads('"'+t.group(1)+'"') if t else None)
if __name__=="__main__":
    out={}
    for handle in sys.argv[1:]:
        try:
            cid,subs,joined,nv=channel(handle)
            ids=uploads(cid)
            ids=list(reversed(ids))  # oldest first (only accurate if <=100)
            with cf.ThreadPoolExecutor(8) as ex: vs=list(ex.map(vid,ids[:12]))
            out[handle]=dict(cid=cid,subs=subs,joined=joined,nvideos=nv,n_listed=len(ids),first=vs)
            print(handle,subs,joined,nv,len(ids),file=sys.stderr)
        except Exception as e:
            print(handle,"ERR",e,file=sys.stderr)
    json.dump(out,open("first10_%s.json"%sys.argv[1],"w"),indent=1)
