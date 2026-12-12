"""AI reconstruction shots: 2.5D depth parallax + DOF + in-frame motion (screen flicker, webcam LED), no global finishing
(grain/vignette/lens dirt are applied once to the whole film in finish). usage: python recon.py room|macro"""
import sys, math, subprocess, numpy as np, cv2
W,H,FPS=1920,1080,30
which=sys.argv[1]
rng=np.random.default_rng(11)
def ease(t): return 4*t**3 if t<.5 else 1-(-2*t+2)**3/2
if which=='room':
    src,dep,secs='plates/recon_room_laptop_x4v3_2560.png','depth/recon_room_laptop_x4v3_2560.png',3.4
    P=dict(zoom=(1.00,1.09),truck=(26,-34),ped=(4,-6),focus=(0.40,0.40),dof=0.30,center=(0.47,0.52))
    led=(779,473); screen_box=(414,473,736,537)
else:
    src,dep,secs='plates/recon_webcam_macro_x4v3_2560.png','depth/recon_webcam_macro_x4v3_2560.png',2.6
    P=dict(zoom=(1.10,1.24),truck=(-10,14),ped=(3,-3),focus=(0.9,0.9),dof=0.45,center=(0.555,0.50))
    led=(1476,711); screen_box=None
img=cv2.imread(src).astype(np.float32)/255
d=cv2.imread(dep,cv2.IMREAD_UNCHANGED).astype(np.float32)/65535
d=cv2.GaussianBlur(cv2.dilate(d,np.ones((7,7),np.uint8)),(0,0),3)
SH,SW=img.shape[:2]
# LED: remove original LED (inpaint) so we control it
ledmask=np.zeros((SH,SW),np.uint8); cv2.circle(ledmask,led,26 if which=='macro' else 9,255,-1)
base=cv2.inpaint((img*255).astype(np.uint8),ledmask,5,cv2.INPAINT_TELEA).astype(np.float32)/255
yy,xx=np.mgrid[0:SH,0:SW].astype(np.float32)
rled=np.sqrt((xx-led[0])**2+(yy-led[1])**2)
core=np.clip(1-rled/(9 if which=='macro' else 4.5),0,1)**1.5
halo=np.exp(-(rled/(60 if which=='macro' else 22))**2)
# screen mask (bright pixels in the screen component)
lum=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
if screen_box:
    x,y,w,h=screen_box; sm=np.zeros((SH,SW),np.float32); sm[y:y+h,x:x+w]=(lum[y:y+h,x:x+w]>0.40)
    sm=cv2.GaussianBlur(sm,(0,0),2)
    spill=cv2.GaussianBlur(sm,(0,0),120); spill/=spill.max()+1e-6
else:
    sm=np.clip((lum-0.35)*3,0,1)*(yy>SH*0.6); spill=cv2.GaussianBlur(sm,(0,0),80); spill/=spill.max()+1e-6
n=int(secs*FPS)
oy,ox=np.mgrid[0:H,0:W].astype(np.float32); cx,cy=W/2,H/2
ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','medium','-crf','14','-pix_fmt','yuv420p',f'clips/{which}.mp4'],stdin=subprocess.PIPE)
sc=SW/W  # source px per output px at zoom 1
for i in range(n):
    u=ease(i/(n-1)); t=i/FPS
    # in-frame motion on the source
    fl=1+0.035*math.sin(t*23)+0.02*math.sin(t*61+1)+(0.05 if (i%37)<2 else 0)
    band=np.exp(-((yy-( (t*420)%SH))/60)**2)*0.06
    fr=base*(1+(fl-1+band)[...,None]*sm[...,None]*1.0)+ (fl-1)*0.5*spill[...,None]*base
    if which=='room':
        on=0.75+0.25*(0.5+0.5*math.sin(t*2*math.pi*0.9))   # steady glow, slow breathe
    else:
        on=0.0 if t<0.55 else min(1,(t-0.55)/0.08)*(0.92+0.08*math.sin(t*40))  # LED switches ON
    col=np.array([0.80,1.0,0.80],np.float32)  # BGR soft green-white
    fr=fr+ (core*1.6+halo*0.55)[...,None]*on*col
    z=P['zoom'][0]+(P['zoom'][1]-P['zoom'][0])*u
    tx=P['truck'][0]+(P['truck'][1]-P['truck'][0])*u; ty=P['ped'][0]+(P['ped'][1]-P['ped'][0])*u
    sx=1.2*math.sin(t*1.3)+0.6*math.sin(t*2.9); sy=1.0*math.cos(t*1.7)+0.5*math.sin(t*3.3)
    X=(ox-cx)*sc/z+SW*P['center'][0]+sx; Y=(oy-cy)*sc/z+SH*P['center'][1]+sy
    dd=cv2.remap(d,X,Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    px=X-tx*(dd-0.5)*2*sc; py=Y-ty*(dd-0.5)*2*sc
    sharp=cv2.remap(np.clip(fr,0,4),px,py,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    f=P['focus'][0]
    lvl=np.clip(np.abs(dd-f)*9*P['dof'],0,2.999)
    h2=cv2.resize(sharp,(W//2,H//2),interpolation=cv2.INTER_AREA)
    b1=cv2.resize(cv2.GaussianBlur(h2,(0,0),1.3),(W,H)); h4=cv2.resize(h2,(W//4,H//4),interpolation=cv2.INTER_AREA)
    b2=cv2.resize(cv2.GaussianBlur(h4,(0,0),1.6),(W,H)); b3=cv2.resize(cv2.GaussianBlur(h4,(0,0),3.0),(W,H))
    o=sharp*np.clip(1-lvl,0,1)[...,None]
    for j,b in ((1,b1),(2,b2),(3,b3)): o+=b*np.clip(1-np.abs(lvl-j),0,1)[...,None]
    # bloom of highlights (LED + screen) so they read as light
    br=np.clip(o-0.7,0,None); g=cv2.resize(cv2.GaussianBlur(cv2.resize(br,(W//4,H//4)),(0,0),5),(W,H))
    o=o+g*0.8
    ff.stdin.write((np.clip(o,0,1)*255+0.5).astype(np.uint8).tobytes())
ff.stdin.close(); ff.wait(); print(which,'done',n)
