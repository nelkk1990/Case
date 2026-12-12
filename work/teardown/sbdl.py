import re,subprocess,os,sys
from concurrent.futures import ThreadPoolExecutor
t=open('/workspace/web/notes/0d24d0f1-af4d-4253-bb2c-bb4c3a66b522/yt-teardown-1-tu_22eik5n6oiozkajasyam72rm6v/storyboards.md').read()
jobs=[]
for m in re.finditer(r'L2 \((\d+)x(\d+), 5x5, (\d+) sheets, interval (\d+)ms\):\s*\n?(https://i\.ytimg\.com/sb/([\w-]+)/storyboard3_L2/M\$M\.jpg\?\S+)',t):
    w,h,n,iv,url,vid=m.groups()
    os.makedirs(f'sb/{vid}',exist_ok=True)
    open(f'sb/{vid}/meta.txt','w').write(f'{w} {h} {n} {iv}\n')
    for i in range(int(n)):
        jobs.append((url.replace('M$M',f'M{i}'),f'sb/{vid}/M{i}.jpg'))
def dl(j):
    u,p=j
    r=subprocess.run(['curl','-s','-o',p,'-w','%{http_code}',u],capture_output=True,text=True)
    return r.stdout
with ThreadPoolExecutor(8) as ex: res=list(ex.map(dl,jobs))
print(len(jobs),{x:res.count(x) for x in set(res)})
