import urllib.request,urllib.parse,json,sys,re,html,datetime
def q(t,n=4):
    u="https://www.justice.gov/api/v1/press_releases.json?pagesize=%d&sort=date&direction=DESC&parameters%%5Btitle%%5D="%n+urllib.parse.quote(t)
    d=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=40).read())
    return d.get("results",[])
for arg in sys.argv[1:]:
    t,_,filt=arg.partition("|")
    for r in q(t,8):
        if filt and filt.lower() not in r["title"].lower(): continue
        txt=re.sub(r"\s+"," ",html.unescape(re.sub("<[^>]+>"," ",r["body"]))).strip()
        print("\n##",datetime.datetime.utcfromtimestamp(int(r["date"])).date(),r["title"][:140],"\n",r["url"],"\n",txt[:1100])
        break
