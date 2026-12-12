import json,re,sys,os,concurrent.futures as cf
from yt import get
cache=json.load(open('subs_cache.json')) if os.path.exists('subs_cache.json') else {}
def subs(url):
    if url in cache: return cache[url]
    try:
        h=get('https://www.youtube.com'+url)
        m=re.search(r'"content":"([\d\.,]+[KMB]?) subscribers"',h)
        cache[url]=m.group(1) if m else None
    except Exception as e: cache[url]=None
    return cache[url]
def n(s):
    if not s: return None
    m=re.match(r'([\d\.,]+)([KMB]?)',s); v=float(m.group(1).replace(',',''))
    return v*{'':1,'K':1e3,'M':1e6,'B':1e9}[m.group(2)]
if __name__=='__main__':
    rows=json.load(open(sys.argv[1]))
    def views(s):
        m=re.search(r'([\d,]+)',s or ''); return int(m.group(1).replace(',','')) if m else 0
    rows=[r for r in rows if views(r[4])>=int(sys.argv[2])]
    urls=list({r[3] for r in rows if r[3]})
    with cf.ThreadPoolExecutor(12) as ex: list(ex.map(subs,urls))
    json.dump(cache,open('subs_cache.json','w'))
    for r in rows:
        s=cache.get(r[3]); 
        if n(s) is not None and n(s)<float(sys.argv[3]):
            print('\t'.join(str(x) for x in [s]+list(r)))
