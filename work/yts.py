import urllib.request,urllib.parse,re,json,sys,concurrent.futures as cf
import os
SP=os.environ.get("SP","")
def search(q):
    u="https://www.youtube.com/results?search_query="+urllib.parse.quote(q)+"&hl=en&gl=US"+SP
    h={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36","Accept-Language":"en-US,en;q=0.9","Cookie":"CONSENT=YES+1"}
    try: html=urllib.request.urlopen(urllib.request.Request(u,headers=h),timeout=20).read().decode("utf-8","ignore")
    except Exception as e: return q,[("ERR",str(e))]
    m=re.search(r"var ytInitialData = (\{.*?\});</script>",html)
    if not m: return q,[("NOJSON",len(html))]
    d=json.loads(m.group(1))
    out=[]
    def walk(o):
        if isinstance(o,dict):
            if "videoRenderer" in o:
                v=o["videoRenderer"]
                t="".join(r.get("text","") for r in v.get("title",{}).get("runs",[]))
                vc=v.get("viewCountText",{}).get("simpleText","") or "".join(r.get("text","") for r in v.get("viewCountText",{}).get("runs",[]))
                ch="".join(r.get("text","") for r in v.get("ownerText",{}).get("runs",[]))
                pub=v.get("publishedTimeText",{}).get("simpleText","")
                ln=v.get("lengthText",{}).get("simpleText","")
                out.append((t,vc,ch,pub,ln,v.get("videoId")))
            else:
                for x in o.values(): walk(x)
        elif isinstance(o,list):
            for x in o: walk(x)
    walk(d)
    return q,out
import os
qs=sys.argv[1:]
with cf.ThreadPoolExecutor(8) as ex:
    for q,res in ex.map(search,qs):
        print("\n###",q)
        for r in res[:8]: print(" | ".join(map(str,r)))
