# tone a 300-dpi court page render to the desk-paper look used in v1 (paper 214,206,187; ink ~34,29,24) + half-res blurred copy
import sys, numpy as np
from PIL import Image, ImageFilter
src,dst=sys.argv[1],sys.argv[2]
g=np.asarray(Image.open(src).convert('L').resize((2550,3300)),np.float32)/255
rng=np.random.default_rng(7); n=rng.normal(0,1,(330,255)).astype(np.float32)
n=np.asarray(Image.fromarray(n).resize((2550,3300),Image.BICUBIC))*0.6
paper=np.array([214,206,187],np.float32); ink=np.array([34,29,24],np.float32)
out=ink+(paper-ink)*g[...,None]+n[...,None]
im=Image.fromarray(np.clip(out,0,255).astype(np.uint8))
im.save(f'{dst}.jpg',quality=90)
im.resize((1275,1650),Image.LANCZOS).filter(ImageFilter.GaussianBlur(5)).save(f'{dst}_blur.jpg',quality=88)
