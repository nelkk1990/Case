import urllib.request,re,sys,html,concurrent.futures as cf,hashlib,os
def get(u):
    try:
        h=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120"}),timeout=40).read().decode("utf-8","ignore")
    except Exception as e: return u,"ERR "+str(e)
    m=re.search(r'<div class="field_body"[^>]*>(.*?)</div>\s*</div>',h,re.S) or re.search(r'<article.*?>(.*?)</article>',h,re.S)
    t=m.group(1) if m else h
    t=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S)
    t=html.unescape(re.sub(r'<[^>]+>',' ',t)); t=re.sub(r'\s+',' ',t)
    return u,t
urls=sys.argv[1:]
with cf.ThreadPoolExecutor(8) as ex:
    for u,t in ex.map(get,urls):
        name=u.rstrip('/').split('/')[-1][:60]
        open(f"pr_{name}.txt","w").write(u+"\n"+t)
        print("==",u,len(t)); print(t[:1800]); print()
