import urllib.request,urllib.parse,json,sys,datetime,concurrent.futures as cf
def q(t):
    u="https://www.justice.gov/api/v1/press_releases.json?pagesize=6&sort=date&direction=DESC&parameters%5Btitle%5D="+urllib.parse.quote(t)
    try:
        d=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=40).read())
        return t,[(datetime.datetime.utcfromtimestamp(int(r["date"])).date().isoformat(),r["title"][:150],r["url"]) for r in d.get("results",[])]
    except Exception as e: return t,[("ERR",str(e),"")]
with cf.ThreadPoolExecutor(6) as ex:
    for t,res in ex.map(q,sys.argv[1:]):
        print("\n##",t)
        for r in res: print(" ",*r)
