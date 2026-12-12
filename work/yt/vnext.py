import json,urllib.request,sys,time
from yt import UA,CTX,walk
def nxt(vid):
    body={"context":CTX,"videoId":vid}
    r=urllib.request.Request('https://www.youtube.com/youtubei/v1/next?prettyPrint=false',data=json.dumps(body).encode(),headers={**UA,'Content-Type':'application/json'})
    d=json.loads(urllib.request.urlopen(r,timeout=30).read())
    pr=walk(d,'videoPrimaryInfoRenderer',[{}])[0]
    vc=walk(pr,'videoViewCountRenderer',[{}])
    views=vc[0].get('viewCount',{}).get('simpleText') if vc else None
    date=pr.get('dateText',{}).get('simpleText')
    title=''.join(x.get('text','') for x in pr.get('title',{}).get('runs',[]))
    own=walk(d,'videoOwnerRenderer',[{}])[0]
    ch=''.join(x.get('text','') for x in own.get('title',{}).get('runs',[]))
    subs=own.get('subscriberCountText',{}).get('simpleText')
    return dict(id=vid,title=title,channel=ch,subs=subs,views=views,date=date)
out=[]
for v in sys.argv[1:]:
    try: r=nxt(v)
    except Exception as e: r=dict(id=v,err=str(e))
    out.append(r); print(r,flush=True); time.sleep(0.4)
json.dump(out,open('vnext_out.json','w'),indent=1)
