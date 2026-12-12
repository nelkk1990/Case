import json,urllib.request,urllib.parse,sys,concurrent.futures as cf
seeds=["scam","scams","pig butchering","romance scam","ai voice scam","voice cloning scam","deepfake scam","crypto scam","tech support scam","how scammers","biggest scam","fraud documentary","scam documentary","investment scam","sim swap","business email compromise","grandparent scam","phishing scam","toll scam","sextortion","job scam","task scam","online shopping scam","fake check scam","scammer","scam call","hack documentary","hacker documentary","biggest hack","ransomware attack","data breach","identity theft","ponzi scheme","elder fraud","hi mum scam","bank impersonation scam","government impersonation scam","real estate wire fraud","lottery scam","celebrity deepfake","scam compound","catfish","ftx","how hackers","cyber attack documentary","social security scam","amazon scam","paypal scam","zelle scam","gift card scam","fake investment app","rental scam","puppy scam","sugar daddy scam","scam baiting"]
def get(q,hl="en",gl="US"):
    u="https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&hl=%s&gl=%s&q=%s"%(hl,gl,urllib.parse.quote(q))
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=15).read()
        return json.loads(r.decode("utf-8","ignore"))[1]
    except Exception as e: return ["ERR "+str(e)]
out={}
with cf.ThreadPoolExecutor(10) as ex:
    for s,res in zip(seeds,ex.map(get,seeds)): out[s]=res
json.dump(out,open("ac_us.json","w"),indent=1)
for s in seeds: print(s,"=>"," | ".join(out[s]))
