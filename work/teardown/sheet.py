import os,glob
from PIL import Image,ImageDraw
def frames(vid):
    w,h,n,iv=map(int,open(f'sb/{vid}/meta.txt').read().split())
    out=[]
    for i in range(n):
        im=Image.open(f'sb/{vid}/M{i}.jpg').convert('RGB')
        W,H=im.size; cw,ch=W//5,H//5
        for r in range(5):
            for c in range(5):
                t=im.crop((c*cw,r*ch,(c+1)*cw,(r+1)*ch))
                if t.getbbox() is None or max(t.convert('L').getextrema())<3 and len(out)>3: pass
                out.append(t)
    return out,iv
for vid in [d for d in os.listdir('sb') if os.path.isdir('sb/'+d) and d!='fern']:
    fr,iv=frames(vid)
    # trim trailing blank tiles
    while fr and fr[-1].convert('L').getextrema()[1]<5: fr.pop()
    first=list(range(min(12,len(fr))))
    rest=len(fr)-12
    sel=first+[12+int(k*rest/24) for k in range(24)] if rest>24 else list(range(len(fr)))[:36]
    TW,TH=240,135
    S=Image.new('RGB',(6*TW,6*(TH+14)),'white');d=ImageDraw.Draw(S)
    for k,i in enumerate(sel):
        x,y=(k%6)*TW,(k//6)*(TH+14)
        S.paste(fr[i].resize((TW,TH)),(x,y+14))
        s=i*iv//1000;d.text((x+2,y+1),f'{s//60}:{s%60:02d}',fill='black')
    S.save(f'sb/sheet_{vid}.jpg',quality=85)
    print(vid,len(fr),'frames')
