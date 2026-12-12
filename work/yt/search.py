import json,sys,urllib.request
from yt import UA,CTX,walk
def search(q,params=None):
    body={"context":CTX,"query":q}
    if params: body['params']=params
    r=urllib.request.Request('https://www.youtube.com/youtubei/v1/search?prettyPrint=false',data=json.dumps(body).encode(),headers={**UA,'Content-Type':'application/json'})
    return json.loads(urllib.request.urlopen(r,timeout=40).read())
def txt(x):
    if not x: return None
    if 'simpleText' in x: return x['simpleText']
    return ''.join(r.get('text','') for r in x.get('runs',[]))
if __name__=='__main__':
    mode=sys.argv[1]; qs=sys.argv[2:]
    seen=set()
    for q in qs:
        if mode=='ch':
            d=search(q,"EgIQAg%3D%3D")
            for c in walk(d,'channelRenderer',[]):
                cid=c['channelId']
                if cid in seen: continue
                seen.add(cid)
                print('\t'.join(str(x) for x in [txt(c.get('title')), txt(c.get('subscriberCountText')), txt(c.get('videoCountText')), c.get('navigationEndpoint',{}).get('browseEndpoint',{}).get('canonicalBaseUrl'), q]))
        else:
            d=search(q,sys.argv[1] if mode not in('v',) else None)
            for v in walk(d,'videoRenderer',[]):
                if v['videoId'] in seen: continue
                seen.add(v['videoId'])
                print('\t'.join(str(x) for x in [v['videoId'],txt(v.get('title')),txt(v.get('ownerText')),txt(v.get('viewCountText')),txt(v.get('publishedTimeText')),txt(v.get('lengthText'))]))
