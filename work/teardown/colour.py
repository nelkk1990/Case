import os,numpy as np
from PIL import Image
names={'vAis3lOIwf8':'fern dark web','a4EcjsnM6ro':'fern China scammer','WyLRb7KI1Bk':'Blackfiles UFO hacker','w7Feo2f-O98':'Blackfiles bank heist','dXx1RnZ2Nlo':'Caser $230M','F-dcFpbgZKY':'Hadalogy Challenger','OBJZw3bF0dg':'Coffeezilla UFC','dsDcQmJHwQc':'Magnates OpenAI','q0tC0w3h4qo':'Cold Brew Crundwell','jVpsLMCIB0Y':'LEMMiNO Kryptos','YEEpwhTlPj8':'Barely Sociable Informant','6zLCZ_Ic1hI':'Nexpo Rabbit Hole','PptRrzYY61w':'ColdFusion NVIDIA','0fC1uf1vYuA':'Moon Civilisations','gLkbK8h_9fc':'Wendover Chunnel','V6-3wqQoxT0':'Fortune&Fall Labubu'}
import colorsys
rows=[]
for vid,n in names.items():
    w,h,ns,iv=map(int,open(f'sb/{vid}/meta.txt').read().split())
    L=[];S=[];dark=0;tot=0;diffs=[];prev=None
    for i in range(ns):
        im=np.asarray(Image.open(f'sb/{vid}/M{i}.jpg').convert('RGB')).astype(float)
        H,W,_=im.shape;ch,cw=H//5,W//5
        for r in range(5):
            for c in range(5):
                t=im[r*ch:(r+1)*ch,c*cw:(c+1)*cw]
                if t.max()<8: continue
                lum=(0.2126*t[...,0]+0.7152*t[...,1]+0.0722*t[...,2])
                mx=t.max(-1);mn=t.min(-1);sat=np.where(mx>0,(mx-mn)/np.maximum(mx,1),0)
                L.append(lum.mean());S.append(sat.mean());tot+=1
                if lum.mean()<50: dark+=1
                small=np.asarray(Image.fromarray(t.astype('uint8')).resize((16,9))).astype(float)
                if prev is not None: diffs.append(np.abs(small-prev).mean())
                prev=small
    rows.append((n,np.mean(L),np.median(L),100*dark/tot,np.mean(S)*100,np.mean(np.array(diffs)>25)*100,tot))
print(f"{'video':28s} meanLuma medLuma %dark(<50) meanSat% %frames-changed(10s) n")
for r in sorted(rows,key=lambda r:r[1]): print(f"{r[0]:28s} {r[1]:7.0f} {r[2]:7.0f} {r[3]:8.0f} {r[4]:8.0f} {r[5]:8.0f} {r[6]}")
