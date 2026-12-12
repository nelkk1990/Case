import json,glob,re,statistics as st
def vn(s):
    if not s: return None
    m=re.match(r'([\d\.,]+)\s*([KMB]?)',s.replace(' views','').replace(' view',''))
    if not m: return None
    return float(m.group(1).replace(',',''))*{'':1,'K':1e3,'M':1e6,'B':1e9}[m.group(2)]
def age_days(s):
    if not s: return None
    m=re.search(r'(\d+)\s*(second|minute|hour|day|week|month|year|h|d|w|mo|y)',s)
    if not m: return None
    n=int(m.group(1));u=m.group(2)
    return n*{'second':0,'minute':0,'hour':0,'h':0,'day':1,'d':1,'week':7,'w':7,'month':30,'mo':30,'year':365,'y':365}[u]
def dur_s(d):
    if not d or not d[0] or ':' not in d[0]: return None
    p=[int(x) for x in d[0].split(':')]; s=0
    for x in p: s=s*60+x
    return s
def parse(v):
    m=v['meta']; views=None;age=None
    for x in m:
        if x is None: continue
        if 'ago' in x: age=age_days(x)
        elif vn(x) is not None and views is None: views=vn(x)
    return views,age,dur_s(v.get('dur'))
out={}
for f in sorted(glob.glob('_*.json')):
    d=json.load(open(f))
    if 'about' not in d: continue
    L=[(v['title'],*parse(v),v['id']) for v in d.get('latest',[])]
    P=[(v['title'],*parse(v),v['id']) for v in d.get('popular',[])] or sorted(L,key=lambda x:-(x[1] or 0))
    durs=[x[3] for x in L if x[3]]
    vs=[x[1] for x in L if x[1]]
    med=st.median(vs) if vs else None
    in90=[x for x in L if x[2] is not None and x[2]<=90]
    in365=[x for x in L if x[2] is not None and x[2]<=365]
    oldest=max([x[2] for x in L if x[2] is not None],default=None)
    outl=[x for x in L if med and x[1] and x[1]>=3*med and x[2] is not None and x[2]<=365]
    print('=====',d['name'],d['handle'],d['about'])
    print('  desc:',(d.get('desc') or '')[:220].replace('\n',' '))
    print(f"  latest{len(L)} oldest_age_d={oldest} uploads<=90d={len(in90)} <=365d={len(in365)} median_dur_min={round(st.median(durs)/60,1) if durs else None} median_views_latest={med}")
    print('  TOP:',' | '.join(f"{t} [{int(v) if v else v} / {a}d / {round(du/60) if du else '?'}m] ({i})" for t,v,a,du,i in P[:3]))
    print('  RECENT:',' | '.join(f"{t} [{int(v) if v else v} / {a}d]" for t,v,a,du,i in L[:5]))
    print('  OUTLIERS(<=1y, >=3x median):',' | '.join(f"{t} [{int(v)} / {a}d] ({i})" for t,v,a,du,i in outl[:4]))
