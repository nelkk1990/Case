import json,sys,re,concurrent.futures as cf
from search import search,txt
from yt import walk
qs=[l.strip() for l in open(sys.argv[1]) if l.strip()]
params=sys.argv[2:]  # list of params
rows={}
def run(qp):
    q,p=qp
    try: d=search(q,p)
    except Exception as e: return []
    out=[]
    for v in walk(d,'videoRenderer',[]):
        ch=v.get('ownerText',{}).get('runs',[{}])[0]
        url=ch.get('navigationEndpoint',{}).get('browseEndpoint',{}).get('canonicalBaseUrl')
        out.append((v['videoId'],txt(v.get('title')),txt(v.get('ownerText')),url,txt(v.get('viewCountText')),txt(v.get('publishedTimeText')),txt(v.get('lengthText')),q))
    return out
jobs=[(q,p) for q in qs for p in params]
with cf.ThreadPoolExecutor(8) as ex:
    for res in ex.map(run,jobs):
        for r in res: rows.setdefault(r[0],r)
def views(s):
    if not s: return 0
    m=re.search(r'([\d,]+)',s); return int(m.group(1).replace(',','')) if m else 0
out=sorted(rows.values(),key=lambda r:-views(r[4]))
json.dump(out,open(sys.argv[1]+'.out.json','w'))
for r in out[:400]: print('\t'.join(str(x) for x in r))
