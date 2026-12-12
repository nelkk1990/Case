import json,re,sys,concurrent.futures as cf
from search import search,txt
from yt import walk
from subs import subs,n,cache
topics=[l.strip() for l in open(sys.argv[1]) if l.strip()]
def views(s):
    m=re.search(r'([\d,]+)',s or ''); return int(m.group(1).replace(',','')) if m else 0
def run(q):
    rows=[]
    for p in ["EgQIBRAB","CAMSBAgFEAE%3D"]:  # this year relevance, this year by views
        try: d=search(q,p)
        except: continue
        for v in walk(d,'videoRenderer',[]):
            ch=v.get('ownerText',{}).get('runs',[{}])[0]
            url=ch.get('navigationEndpoint',{}).get('browseEndpoint',{}).get('canonicalBaseUrl')
            rows.append((v['videoId'],txt(v.get('title')),txt(v.get('ownerText')),url,views(txt(v.get('viewCountText'))),txt(v.get('publishedTimeText')),txt(v.get('lengthText'))))
    u={};[u.setdefault(r[0],r) for r in rows]
    return q,list(u.values())
res={}
with cf.ThreadPoolExecutor(8) as ex:
    for q,rows in ex.map(run,topics): res[q]=rows
urls={r[3] for rows in res.values() for r in rows if r[3] and r[4]>=50000}
with cf.ThreadPoolExecutor(12) as ex: list(ex.map(subs,urls))
json.dump(cache,open('subs_cache.json','w'))
json.dump(res,open(sys.argv[1]+'.gap.json','w'))
for q,rows in res.items():
    rows=sorted(rows,key=lambda r:-r[4])
    big=[r for r in rows if r[4]>=100000]
    small=[r for r in big if cache.get(r[3]) and n(cache[r[3]])<100000]
    longf=[r for r in big if r[6] and len(r[6].split(':'))>=2 and (len(r[6].split(':'))==3 or int(r[6].split(':')[0])>=8)]
    print(f"## {q}: n={len(rows)} 100K+={len(big)} longform8m+100K={len(longf)} smallch100K={len(small)} top_views={rows[0][4] if rows else 0}")
    for r in rows[:6]: print(f"   {r[4]:>10,} | {r[1][:90]} | {r[2]} ({cache.get(r[3])}) | {r[5]} | {r[6]}")
