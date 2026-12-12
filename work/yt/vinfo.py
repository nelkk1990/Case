import re,json,sys,concurrent.futures as cf
from yt import get
def info(vid):
    try:
        h=get(f'https://www.youtube.com/watch?v={vid}')
        m=re.search(r'var ytInitialPlayerResponse = (\{.*?\});(?:var|</script>)',h)
        p=json.loads(m.group(1))
        vd=p['videoDetails']; mf=p.get('microformat',{}).get('playerMicroformatRenderer',{})
        return dict(id=vid,title=vd['title'],channel=vd['author'],views=int(vd['viewCount']),len_min=round(int(vd['lengthSeconds'])/60,1),publish=mf.get('publishDate','')[:10],cat=mf.get('category'),country=None,desc=vd.get('shortDescription','')[:300])
    except Exception as e: return dict(id=vid,err=str(e))
ids=sys.argv[1:]
with cf.ThreadPoolExecutor(10) as ex: res=list(ex.map(info,ids))
json.dump(res,open('vinfo_'+str(len(ids))+'.json','w'),indent=1)
for r in sorted(res,key=lambda r:-r.get('views',0)): print(r.get('views'),r.get('publish'),r.get('len_min'),r.get('channel'),'|',r.get('title'),r.get('id'),r.get('err',''))
