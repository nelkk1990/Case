"""Strict licence re-check of every Freesound file: reads the licence link on the sound page, saves the page to licences/."""
import json,re,subprocess,concurrent.futures as cf
rows=[json.loads(l) for l in open('fs_manifest.jsonl')]
def chk(r):
    h=subprocess.run(['curl','-sL','-m','60','-A','Mozilla/5.0',r['page']],capture_output=True).stdout.decode('utf8','ignore')
    open(f"licences/fs_{r['id']}.html",'w').write(h)
    m=re.search(r'title="Go to the full license text" href="([^"]+)"[^>]*>([^<]+)<',h)
    return r['id'],(m.group(1),m.group(2)) if m else None
with cf.ThreadPoolExecutor(6) as ex:
    res=dict(ex.map(chk,rows))
for r in rows:
    r['licence_check']=res[r['id']]; print(r['id'],res[r['id']])
open('fs_manifest.jsonl','w').write(''.join(json.dumps(r)+'\n' for r in rows))
