import json,urllib.request,sys,time
def player(v):
    body=json.dumps({"context":{"client":{"clientName":"WEB","clientVersion":"2.20241201.00.00","hl":"en","gl":"US"}},"videoId":v}).encode()
    r=urllib.request.Request("https://www.youtube.com/youtubei/v1/player?prettyPrint=false",data=body,headers={"Content-Type":"application/json","User-Agent":"Mozilla/5.0"})
    d=json.loads(urllib.request.urlopen(r,timeout=30).read())
    vd=d.get("videoDetails",{}); mf=d.get("microformat",{}).get("playerMicroformatRenderer",{})
    return dict(id=v,title=vd.get("title"),views=int(vd.get("viewCount",0) or 0),len=int(vd.get("lengthSeconds",0) or 0),date=(mf.get("publishDate") or "")[:10],ch=vd.get("author"))
if __name__=="__main__": print(player(sys.argv[1]))
