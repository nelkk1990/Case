import json,re,time,urllib.request,sys
sys.path.insert(0,'../packaging/yt')
H=['TheColdBrewFiles','filexdocss','cybernews_kernel','Gloamdocs','ytcaser','TheEmptyChair-z4l','VANTAGEOFFICIALYT','Hadalogy','Folio-Explores','Falsumdoc','RochesAwake','fireballseries','FortuneFall-c4u','Proxy-b8u','Fault_Liness','ByPandemonium']
out={}
for h in H:
    cid=json.load(open(f'../packaging/yt/_{h}.json'))['channelId']
    try:
        x=urllib.request.urlopen(urllib.request.Request(f"https://www.youtube.com/feeds/videos.xml?channel_id={cid}",headers={"User-Agent":"Mozilla/5.0"}),timeout=30).read().decode()
    except Exception as e:
        print(h,'ERR',e); time.sleep(5); continue
    ents=re.findall(r'<entry>(.*?)</entry>',x,re.S); rows=[]
    for e in ents:
        rows.append(dict(id=re.search(r'<yt:videoId>(.*?)<',e).group(1),title=re.search(r'<title>(.*?)</title>',e).group(1),pub=re.search(r'<published>(.*?)<',e).group(1)[:10],views=int(re.search(r'views="(\d+)"',e).group(1)) if re.search(r'views="(\d+)"',e) else None))
    out[h]=rows[::-1]; print(h,len(rows)); time.sleep(2)
json.dump(out,open('rss.json','w'),indent=1)
