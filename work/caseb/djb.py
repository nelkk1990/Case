import urllib.request,urllib.parse,json,sys,re,html,datetime,concurrent.futures as cf
def q(t):
    u="https://www.justice.gov/api/v1/press_releases.json?pagesize=3&sort=date&direction=DESC&parameters%5Btitle%5D="+urllib.parse.quote(t)
    try:
        d=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=50).read())
    except Exception as e: return t,[]
    out=[]
    for r in d.get("results",[])[:1]:
        b=html.unescape(re.sub(r'<[^>]+>',' ',r.get("body",""))); b=re.sub(r'\s+',' ',b)
        out.append((datetime.datetime.fromtimestamp(int(r["date"])).date().isoformat(),r["title"],r["url"],b))
    return t,out
with cf.ThreadPoolExecutor(8) as ex:
    for t,res in ex.map(q,sys.argv[1:]):
        for d,ti,u,b in res:
            fn="b_"+re.sub(r'\W+','_',t)[:40]+".txt"; open(fn,"w").write(f"{d} {ti}\n{u}\n{b}")
            print("\n##",t,"|",d,ti,"\n",u,"\n",b[:int(__import__('os').environ.get('N','2500'))])
