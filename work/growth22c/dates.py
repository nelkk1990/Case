import sys,json,re,time
sys.path.insert(0,'../packaging/yt')
from yt import get
out={}
for c in ['blackfiles-hd','lume-channel']:
    it=json.load(open(f'pl_{c}.json'))[::-1][:12]; rows=[]
    for x in it:
        try:
            h=get('https://www.youtube.com/watch?v='+x['id'])
            pd=re.search(r'"publishDate":"([^"]+)"',h); vc=re.search(r'"viewCount":"(\d+)"',h)
            rows.append(dict(id=x['id'],title=x['title'],dur=x['dur'][0] if x.get('dur') else None,date=pd.group(1)[:10] if pd else None,views=int(vc.group(1)) if vc else x['meta']))
        except Exception as e: rows.append(dict(id=x['id'],title=x['title'],err=str(e)))
        time.sleep(3)
    out[c]=rows
json.dump(out,open('big_first.json','w'),indent=1)
for c,r in out.items():
    print('\n',c)
    for x in r: print(x.get('date'),x.get('views'),x.get('dur'),x['title'][:70],x.get('err',''))
