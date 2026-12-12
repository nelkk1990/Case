import re,json,sys,urllib.request,urllib.parse
UA={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36','Accept-Language':'en-US,en;q=0.9','Cookie':'CONSENT=YES+1; SOCS=CAI'}
def get(url):
    return urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=40).read().decode('utf-8','ignore')
def post(body,key):
    r=urllib.request.Request('https://www.youtube.com/youtubei/v1/browse?prettyPrint=false',data=json.dumps(body).encode(),headers={**UA,'Content-Type':'application/json'})
    return json.loads(urllib.request.urlopen(r,timeout=40).read())
CTX={"client":{"clientName":"WEB","clientVersion":"2.20251201.00.00","hl":"en","gl":"US"}}
def walk(o,key,out):
    if isinstance(o,dict):
        for k,v in o.items():
            if k==key: out.append(v)
            walk(v,key,out)
    elif isinstance(o,list):
        for x in o: walk(x,key,out)
    return out
def lockups(d):
    res=[]
    for l in walk(d,'lockupViewModel',[]):
        try:
            t=l['metadata']['lockupMetadataViewModel']['title']['content']
            rows=walk(l['metadata'],'metadataParts',[])
            parts=[p.get('text',{}).get('content') for r in rows for p in r]
            dur=[b.get('text') for b in walk(l,'thumbnailBadgeViewModel',[])]
            res.append({'id':l.get('contentId'),'title':t,'meta':parts,'dur':dur[:1]})
        except Exception as e: pass
    for v in walk(d,'videoRenderer',[]):
        try:
            res.append({'id':v['videoId'],'title':v['title']['runs'][0]['text'],'meta':[v.get('viewCountText',{}).get('simpleText'),v.get('publishedTimeText',{}).get('simpleText')],'dur':[v.get('lengthText',{}).get('simpleText')]})
        except: pass
    return res
def channel(handle):
    h=get(f'https://www.youtube.com/{handle}/videos')
    d=json.loads(re.search(r'var ytInitialData = (\{.*?\});</script>',h).group(1))
    out={'handle':handle}
    md=walk(d,'channelMetadataRenderer',[])
    if md: out['name']=md[0].get('title'); out['channelId']=md[0].get('externalId'); out['desc']=md[0].get('description','')[:300]
    meta=walk(walk(d,'pageHeaderViewModel',[{}])[0].get('metadata',{}),'contentMetadataViewModel',[])
    if meta:
        out['header']=[p.get('text',{}).get('content') for r in meta[0].get('metadataRows',[]) for p in r.get('metadataParts',[])]
    out['latest']=lockups(d)[:30]
    # popular chip
    s=json.dumps(d)
    chips=walk(d,'chipViewModel',[])
    tok=None
    for c in chips:
        if c.get('text')=='Popular':
            tok=c['tapCommand']['innertubeCommand']['continuationCommand']['token']
    if not tok:
        for li in walk(d,'listItemViewModel',[]):
            if li.get('title',{}).get('content')=='Popular':
                cc=walk(li,'continuationCommand',[])
                if cc: tok=cc[0]['token']
    if tok:
        try:
            p=post({"context":CTX,"continuation":tok},None)
            out['popular']=lockups(p)[:10]
        except Exception as e: out['popular_err']=str(e)
    # about
    try:
        dp=walk(d,'descriptionPreviewViewModel',[])
        tk=re.findall(r'"token": "([^"]+)"',json.dumps(dp))
        a=post({"context":CTX,"continuation":tk[0]},None)
        av=walk(a,'aboutChannelViewModel',[])
        if av:
            av=av[0]
            out['about']={k:(av.get(k,{}).get('content') if isinstance(av.get(k),dict) else av.get(k)) for k in ['subscriberCountText','viewCountText','videoCountText','joinedDateText','country']}
            out['desc']=av.get('description','')[:400]
    except Exception as e: out['about_err']=str(e)
    return out
if __name__=='__main__':
    res=[]
    import concurrent.futures as cf
    def one(hnd):
        try: r=channel(hnd)
        except Exception as e: r={'handle':hnd,'err':str(e)}
        fn=re.sub(r'[^A-Za-z0-9_-]','_',hnd)+'.json'
        json.dump(r,open(fn,'w'),indent=1)
        return f"{hnd} | {r.get('name')} | {r.get('about')} | {r.get('err')} | {len(r.get('latest',[]))} | {len(r.get('popular',[]))}"
    with cf.ThreadPoolExecutor(8) as ex:
        for line in ex.map(one,sys.argv[1:]): print(line)
