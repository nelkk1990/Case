import json,glob,re,statistics as st
def num(s):
    if not s: return None
    s=s.replace(',','').replace(' views','').replace('views','').strip()
    m=re.match(r'([\d\.]+)\s*([KMB]?)',s)
    if not m: return None
    return float(m.group(1))*{'':1,'K':1e3,'M':1e6,'B':1e9}[m.group(2)]
rows=[]
chans={}
for f in glob.glob('_*.json'):
    d=json.load(open(f))
    if 'latest' not in d or not d['latest']: continue
    subs=num((d.get('about') or {}).get('subscriberCountText','').replace(' subscribers',''))
    lat=[(v,num(v['meta'][0]) if v.get('meta') else None) for v in d['latest']]
    lv=[x for _,x in lat if x]
    med=st.median(lv) if lv else None
    chans[d['name']]=dict(subs=subs,med=med,n=len(lv),handle=d['handle'])
    seen=set()
    for v in d['latest']+d.get('popular',[]):
        if v['id'] in seen or not v.get('meta'): continue
        seen.add(v['id'])
        x=num(v['meta'][0]); 
        if not x: continue
        age=v['meta'][1] if len(v['meta'])>1 else ''
        rows.append(dict(ch=d['name'],id=v['id'],title=v['title'],views=x,age=age,dur=(v.get('dur') or [''])[0],subs=subs,med=med,mult=x/med if med else None,vs=x/subs if subs else None))
json.dump(rows,open('all_rows.json','w'),indent=0)
for c,i in sorted(chans.items(),key=lambda x:-(x[1]['subs'] or 0)): print(f"{c:22} subs={i['subs']:,.0f} median_latest={(i['med'] or 0):,.0f} n={i['n']}")
print()
out=[r for r in rows if r['mult'] and r['mult']>=3 and r['views']>=200000]
for r in sorted(out,key=lambda r:-r['mult']):
    print(f"{r['mult']:6.1f}x med | {r['vs']:6.1f}x subs | {r['views']:>11,.0f} | {r['age']:12} | {r['dur']:8} | {r['ch'][:16]:16} | {r['title'][:85]} | {r['id']}")
