# Same Case File scene drawn with Pillow, raw RGB frames piped into ffmpeg (libx264). Static layers pre-rendered once.
import subprocess, sys, math, time
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,FPS,N=1920,1080,30,450
F='public/fonts/'
anton=lambda s: ImageFont.truetype(F+'Anton.ttf',s)
mono=lambda s: ImageFont.truetype(F+'IBMPlexMono-Medium.ttf',s)
inter=lambda s: ImageFont.truetype(F+'Inter-var.ttf',s)
INK=(14,17,22);SLATE=(26,32,41);PAPER=(237,230,214);MUTED=(139,149,165);RED=(229,72,77);AMBER=(245,165,36);CYAN=(76,201,240)
def clamp(x,a,b): return max(a,min(b,x))
def lin(f,a,b,v0=0,v1=1): return v0+(v1-v0)*clamp((f-a)/(b-a),0,1)
def ease(t): return t*t*(3-2*t)
# static desk (1.06x oversize for camera drift)
DW,DH=int(W*1.06),int(H*1.06)
desk=Image.new('RGB',(DW,DH),INK); d=ImageDraw.Draw(desk)
for r in range(1200,0,-12):
    c=tuple(int(INK[i]+(n-INK[i])*(1-r/1200)) for i,n in enumerate((24,32,43))); d.ellipse([DW/2-r*1.3,DH*0.45-r*0.8,DW/2+r*1.3,DH*0.45+r*0.8],fill=c)
for x in range(0,DW,48): d.line([x,0,x,DH],fill=(22,26,33))
for y in range(0,DH,48): d.line([0,y,DW,y],fill=(22,26,33))
sheet=Image.new('RGBA',(560,720),(217,209,192,28)); sd=ImageDraw.Draw(sheet); sd.rectangle([44,48,330,70],fill=(42,42,42,40))
for i in range(14): sd.rectangle([44,100+i*26,44+(230 if i%5==4 else 470),109+i*26],fill=(85,85,85,40))
desk.paste(sheet.rotate(8,expand=True,resample=Image.BICUBIC),(1180,600),sheet.rotate(8,expand=True,resample=Image.BICUBIC))
s2=sheet.resize((480,620)).rotate(-6,expand=True,resample=Image.BICUBIC); desk.paste(s2,(120,660),s2)
# fonts
fA150,fA64,fA46=anton(150),anton(64),anton(46); fM26,fM40,fM88,fM34,fM22=mono(26),mono(40),mono(88),mono(34),mono(22); fI24,fI30=inter(24),inter(30)
L1='JAN 2024 · 10:12 HKT'; L2='"We need a confidential transaction.'; L3=' Join the video call. The CFO is on it."'
pin=Image.new('RGBA',(90,130),(0,0,0,0)); pd=ImageDraw.Draw(pin); pd.line([45,50,45,128],fill=(201,201,201),width=5); pd.ellipse([13,6,77,70],fill=AMBER); pd.ellipse([26,19,44,37],fill=(255,255,255,90))
stamp=Image.new('RGBA',(400,90),(0,0,0,0)); st=ImageDraw.Draw(stamp); st.rectangle([2,2,397,87],outline=AMBER,width=4); st.text((20,8),'RED FLAG 1/5',font=fA46,fill=AMBER); stamp=stamp.rotate(6,expand=True,resample=Image.BICUBIC)
def spring_drop(t):  # damped bounce 0->1
    if t<=0: return 0
    return 1-math.exp(-5*t)*math.cos(9*t)
def frame(f):
    cam=1+0.045*f/450
    cw,ch=int(W/cam),int(H/cam); ox=(DW-cw)//2+int(f*0.04); oy=(DH-ch)//2
    im=desk.crop((ox,oy,ox+cw,oy+ch)).resize((W,H),Image.BILINEAR)
    d=ImageDraw.Draw(im,'RGBA')
    s=ease(clamp(f/25,0,1)); x=96-60*(1-s); a=int(255*s)
    d.text((x,72),'CASE 014 · DEEPFAKE CFO',font=fM26,fill=MUTED+(a,)); d.text((x,105),'THE VIDEO CALL',font=fA150,fill=PAPER+(a,)); d.text((x,280),'EXHIBIT A',font=fA64,fill=AMBER+(a,))
    op=lin(f,35,50)
    if op>0:
        d.rounded_rectangle([96,430,1226,656],radius=10,fill=SLATE+(int(255*op),)); d.rectangle([96,430,102,656],fill=RED+(int(255*op),))
        budget=max(0,(f-50)*1.6)
        for txt,fn,col,y in ((L1,fM26,MUTED,466),(L2,fM40,PAPER,506),(L3,fM40,PAPER,562)):
            n=int(min(len(txt),budget)); budget-=len(txt)
            if n>0: d.text((142,y),txt[:n],font=fn,fill=col)
        uw=lin(f,150,175)*12*24
        if uw>0: d.rectangle([142+11*24,560,142+11*24+uw,564],fill=AMBER)
    if f>=175:
        y=-420*(1-spring_drop((f-175)/30)); im.paste(pin,(1000,int(330+y)),pin)
        ss=clamp((f-189)/10,0,1)
        if ss>0:
            sc=1.8-0.8*ease(ss); sm=stamp.resize((int(stamp.width*sc),int(stamp.height*sc))); al=sm.split()[3].point(lambda v:int(v*ss)); im.paste(sm,(1092,348-int((sc-1)*30)),al)
    o=lin(f,230,250)
    if o>0:
        x0,x2,cx,cy,y0=490,1330,910,600,880
        t=ease(lin(f,255,330)); steps=int(t*120)
        for i in range(0,steps):
            u=i/120; px=(1-u)**2*x0+2*(1-u)*u*cx+u*u*x2; py=(1-u)**2*y0+2*(1-u)*u*cy+u*u*y0
            if (i+f//3)%3==0: d.ellipse([px-3,py-3,px+3,py+3],fill=CYAN)
        if 0<t<1:
            px=(1-t)**2*x0+2*(1-t)*t*cx+t*t*x2; py=(1-t)**2*y0+2*(1-t)*t*cy+t*t*y0; d.ellipse([px-10,py-10,px+10,py+10],fill=CYAN)
        for (nx,lab,sub,col,oo) in ((340,'COMPANY ACCT','Hong Kong',MUTED,o),(1480,'5 MULE ACCTS','HK banks · ****4417',RED,lin(f,240,260))):
            A=int(255*oo); d.rounded_rectangle([nx-150,825,nx+150,935],radius=12,fill=SLATE+(A,),outline=col+(A,),width=2)
            d.text((nx,862),lab,font=fI30,fill=PAPER+(A,),anchor='mm'); d.text((nx,900),sub,font=fM22,fill=MUTED+(A,),anchor='mm')
        if f>=300: d.text((910,690),'15 transfers →',font=fM34,fill=CYAN+(int(255*lin(f,300,320)),),anchor='mm')
    oc=lin(f,40,55)
    if oc>0:
        p=lin(f,60,330); p=p*p*(3-2*p); v=round(25600000*p)
        d.text((1824,88),'TOTAL LOST',font=fM26,fill=MUTED+(int(255*oc),),anchor='ra'); d.text((1824,120),f'${v:,}',font=fM88,fill=RED+(int(255*oc),),anchor='ra')
    d.text((96,1022),'RECONSTRUCTION · based on Hong Kong Police briefing, Feb 2024 (Pillow test)',font=fI24,fill=MUTED)
    fo=lin(f,430,450)
    if fo>0: im=Image.blend(im,Image.new('RGB',(W,H),INK),fo)
    return im
if __name__=='__main__':
    out=sys.argv[1]; t0=time.time()
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',out],stdin=subprocess.PIPE)
    for f in range(N): ff.stdin.write(frame(f).tobytes())
    ff.stdin.close(); ff.wait(); print('pil secs',round(time.time()-t0,1))
