import sys,re,json,urllib.request,urllib.parse,concurrent.futures as cf
def s(q):
    u="https://www.youtube.com/results?search_query="+urllib.parse.quote(q)+"&sp=EgIQAg%253D%253D"
    r=urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0","Accept-Language":"en-US"})
    h=urllib.request.urlopen(r,timeout=30).read().decode()
    m=re.search(r"var ytInitialData = (\{.*?\});</script>",h)
    if not m: return q,["(parse fail)"]
    d=json.loads(m.group(1)); out=[]
    def walk(o):
        if isinstance(o,dict):
            if "channelRenderer" in o:
                c=o["channelRenderer"]; t=c["title"]["simpleText"]
                sub=c.get("videoCountText",{}).get("simpleText","") or ""
                hd=c.get("subscriberCountText",{}).get("simpleText","")
                out.append(f"{t} [{hd} / {sub}]")
            for v in o.values(): walk(v)
        elif isinstance(o,list):
            for v in o: walk(v)
    walk(d); return q, out[:6]
qs=sys.argv[1:]
with cf.ThreadPoolExecutor(3) as ex:
    for q,o in ex.map(s,qs): print(q,"=>"," | ".join(o))
