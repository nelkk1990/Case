import sys,glob
from PIL import Image, ImageDraw
d=sys.argv[1]; out=sys.argv[2]; cols=int(sys.argv[3]) if len(sys.argv)>3 else 4; w=int(sys.argv[4]) if len(sys.argv)>4 else 480
fs=sorted(glob.glob(d+'/*.png'))+sorted(glob.glob(d+'/*.jpg')); h=w*9//16
rows=(len(fs)+cols-1)//cols; s=Image.new('RGB',(cols*w,rows*h),'black'); dr=ImageDraw.Draw(s)
for i,f in enumerate(fs):
    im=Image.open(f).convert('RGB').resize((w,h)); x,y=(i%cols)*w,(i//cols)*h; s.paste(im,(x,y)); dr.text((x+6,y+4),f.split('/')[-1],fill='yellow')
s.save(out,quality=88)
