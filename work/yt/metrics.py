import json,glob,re,statistics as st
from digest import parse
def fmt(v):
    if v is None: return '?'
    v=float(v)
    if v>=1e6: return f"{v/1e6:.1f}M".replace('.0M','M')
    if v>=1e3: return f"{v/1e3:.0f}K"
    return str(int(v))
M={}
for f in glob.glob('_*.json'):
    d=json.load(open(f))
    if 'about' not in d: continue
    L=[(v['title'],*parse(v),v['id']) for v in d.get('latest',[])]
    P=[(v['title'],*parse(v),v['id']) for v in d.get('popular',[])] or sorted(L,key=lambda x:-(x[1] or 0))
    ages=[x[2] for x in L if x[2] is not None]
    oldest=max(ages) if ages else None
    n=len(L)
    # cadence: videos in last 90 days / 13 weeks if >=3, else videos in last 365/52
    n90=len([a for a in ages if a<=90]); n365=len([a for a in ages if a<=365])
    if n==30 and oldest and oldest<90: cad=f"~{30/(max(oldest,7)/7):.0f}/wk"
    elif n90>=3: cad=f"~{n90/13:.1f}/wk"
    elif n365>=2: cad=f"~{n365/12:.1f}/mo"
    else: cad="dormant/rare"
    durs=[x[3] for x in L if x[3]]
    vs=[x[1] for x in L if x[1]]
    med=st.median(vs) if vs else None
    outl=[x for x in L if med and x[1] and x[1]>=3*med and x[2] is not None and x[2]<=365]
    a=d['about']
    M[d['handle']]=dict(name=d['name'],subs=a['subscriberCountText'].replace(' subscribers',''),views=a['viewCountText'].replace(' views',''),videos=a['videoCountText'].replace(' videos',''),joined=a['joinedDateText'].replace('Joined ',''),country=a.get('country'),cad=cad,len=(f"{st.median(durs)/60:.0f} min" if durs else '?'),med=fmt(med),
      top=[(t,fmt(v)) for t,v,ag,du,i in P[:3]],outl=[(t,fmt(v),ag) for t,v,ag,du,i in outl[:3]])
json.dump(M,open('metrics.json','w'),indent=1)
for h,m in M.items(): print(h,m['subs'],m['joined'],m['cad'],m['len'],m['med'])
