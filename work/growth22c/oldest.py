import sys,json,re,time
sys.path.insert(0,'../packaging/yt')
from yt import get,post,walk,CTX,lockups
def playlist_all(cid,maxpages=6):
    h=get(f"https://www.youtube.com/playlist?list=UU{cid[2:]}")
    d=json.loads(re.search(r'var ytInitialData = (\{.*?\});</script>',h).group(1))
    items=[]
    def grab(d):
        for r in walk(d,'playlistVideoRenderer',[]):
            items.append(dict(id=r['videoId'],title=''.join(x['text'] for x in r['title']['runs']),dur=r.get('lengthText',{}).get('simpleText'),meta=' '.join(x.get('text','') for x in r.get('videoInfo',{}).get('runs',[]))))
        for x in lockups(d): items.append(x)
        c=[x for x in walk(d,'continuationCommand',[]) if isinstance(x,dict) and 'token' in x]
        return c[0]['token'] if c else None
    tok=grab(d); p=0
    while tok and p<maxpages:
        time.sleep(2); p+=1
        d=post({"context":CTX,"continuation":tok},None); tok=grab(d)
    return items
if __name__=="__main__":
    it=playlist_all(sys.argv[1])
    json.dump(it,open(f"pl_{sys.argv[2]}.json","w"),indent=0)
    print(len(it))
    for x in it[::-1][:14]: print(x)
