import urllib.request,urllib.parse,re,json,sys,concurrent.futures as cf
H={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36","Accept-Language":"en-US,en;q=0.9","Cookie":"CONSENT=YES+1"}
def fetch(u):
    return urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=25).read().decode("utf-8","ignore")
def initdata(html):
    i=html.find("ytInitialData = ")
    if i<0: i=html.find('ytInitialData"] = ')
    j=html.find("{",i)
    return json.JSONDecoder().raw_decode(html[j:])[0]
def search(q,sp=""):
    u="https://www.youtube.com/results?search_query="+urllib.parse.quote(q)+"&hl=en&gl=US"+sp
    try: d=initdata(fetch(u))
    except Exception as e: return [("ERR",str(e))]
    out=[]
    def walk(o):
        if isinstance(o,dict):
            if "videoRenderer" in o:
                v=o["videoRenderer"]
                t="".join(r.get("text","") for r in v.get("title",{}).get("runs",[]))
                vc=v.get("viewCountText",{}).get("simpleText","") or "".join(r.get("text","") for r in v.get("viewCountText",{}).get("runs",[]))
                runs=v.get("ownerText",{}).get("runs",[{}])
                ch="".join(r.get("text","") for r in runs)
                cid=runs[0].get("navigationEndpoint",{}).get("browseEndpoint",{}).get("browseId","") if runs else ""
                out.append(dict(t=t,views=vc,ch=ch,cid=cid,pub=v.get("publishedTimeText",{}).get("simpleText",""),len=v.get("lengthText",{}).get("simpleText",""),id=v.get("videoId")))
            else:
                for x in o.values(): walk(x)
        elif isinstance(o,list):
            for x in o: walk(x)
    walk(d); return out
subs_cache={}
def subs(cid):
    if not cid: return ""
    try:
        h=fetch("https://www.youtube.com/channel/"+cid+"?hl=en")
        m=re.search(r'"([\d\.,]+[KMB]?) subscribers"',h)
        return m.group(1) if m else "?"
    except Exception: return "?"
def views_n(s):
    m=re.search(r'([\d,\.]+)\s*([KMB]?)',s.replace("No views","0"))
    if not m: return 0
    n=float(m.group(1).replace(",",""));return int(n*{"":1,"K":1e3,"M":1e6,"B":1e9}[m.group(2)])
if __name__=="__main__":
    # input: json file of {key:[query, [keywords...]]}
    spec=json.load(open(sys.argv[1])); res={}
    jobs=[(k,q,sp) for k,(q,kw) in spec.items() for sp in ("","&sp=CAM%253D")]
    with cf.ThreadPoolExecutor(10) as ex:
        outs=list(ex.map(lambda j: search(j[1],j[2]),jobs))
    for (k,q,sp),o in zip(jobs,outs):
        kw=[w.lower() for w in spec[k][1]]
        rel=[v for v in o if isinstance(v,dict) and any(w in v["t"].lower() for w in kw)]
        res.setdefault(k,{})["rel" if sp=="" else "relv"]=rel
    cids={v["cid"] for k in res for s in res[k].values() for v in s[:6] if v["cid"]}
    with cf.ThreadPoolExecutor(12) as ex:
        for c,s in zip(cids,ex.map(subs,cids)): subs_cache[c]=s
    for k in res:
        seen={};
        for s in res[k].values():
            for v in s: v["subs"]=subs_cache.get(v["cid"],""); seen[v["id"]]=v
        allv=sorted(seen.values(),key=lambda v:-views_n(v["views"]))
        res[k]={"query":spec[k][0],"n_relevant":len(allv),"top":allv[:6]}
    json.dump(res,open(sys.argv[2],"w"),indent=1)
    for k,r in res.items():
        print("\n###",k,"|",r["query"],"| relevant:",r["n_relevant"])
        for v in r["top"]: print(f"  {v['views']:>16} | {v['pub']:>14} | {v['len']:>8} | {v['ch']} ({v['subs']}) | {v['t'][:80]}")
