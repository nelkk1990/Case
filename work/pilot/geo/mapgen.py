"""Stylised dark 'evidence room' maps from Natural Earth (public domain). Writes textures + JSON (points, highlight paths in texture px)."""
import json, math, sys, numpy as np, cv2
G='geo/'
def merc(lon,lat): 
    return lon, math.degrees(math.log(math.tan(math.pi/4+math.radians(max(-85,min(85,lat)))/2)))
C10=json.load(open(G+'ne_10m_admin_0_countries.geojson'))['features']
C50=json.load(open(G+'ne_50m_admin_0_countries.geojson'))['features']
S50=json.load(open(G+'ne_50m_admin_1_states_provinces.geojson'))['features']
def rings(geom):
    t=geom['type']; cs=geom['coordinates']
    if t=='Polygon': return cs
    if t=='MultiPolygon': return [r for p in cs for r in p]
    return []
def make(name, bbox, W, H, feats, hi=None, pts={}, hiline=None, seed=1, extra=[]):
    lon0,lat0,lon1,lat1=bbox
    x0,y0=merc(lon0,lat0); x1,y1=merc(lon1,lat1)
    # keep aspect: expand bbox to W/H
    sx=W/(x1-x0); sy=H/(y1-y0); s=min(sx,sy); cxm=(x0+x1)/2; cym=(y0+y1)/2
    def P(lon,lat):
        x,y=merc(lon,lat); return ((x-cxm)*s+W/2, H/2-(y-cym)*s)
    rng=np.random.default_rng(seed)
    img=np.zeros((H,W,3),np.float32)
    # ocean: near-black with low-freq noise
    n=cv2.resize(rng.normal(0,1,(H//64+2,W//64+2)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
    img[:]=np.array([0.040,0.034,0.026])  # BGR
    img+= (n*0.006)[...,None]
    land=np.zeros((H,W),np.uint8)
    polys=[]
    for f in feats:
        for r in rings(f['geometry']):
            pts_=np.array([P(a,b) for a,b in r],np.float64)
            if (pts_[:,0].max()<-50) or (pts_[:,0].min()>W+50) or (pts_[:,1].max()<-50) or (pts_[:,1].min()>H+50): continue
            polys.append((pts_*16).astype(np.int32))
    cv2.fillPoly(land,polys,255,lineType=cv2.LINE_AA,shift=4)
    L=(land.astype(np.float32)/255)[...,None]
    # land base + inner relief noise
    n2=cv2.resize(rng.normal(0,1,(H//16+2,W//16+2)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
    landcol=np.array([0.150,0.135,0.110])+ (n2*0.010)[...,None]
    img=img*(1-L)+landcol*L
    # halftone dot texture on land
    step=max(6,W//520); dots=np.zeros((H,W),np.float32)
    yy,xx=np.mgrid[0:H,0:W]
    dmask=((xx%step)<2)&((yy%step)<2)
    dots[dmask]=1; dots=cv2.GaussianBlur(dots,(0,0),0.6)
    img+= (dots*0.13)[...,None]*L*np.array([1.0,0.95,0.85])
    # graticule (every 5 deg) on ocean, faint
    for lo in range(-180,181,5):
        a=P(lo,lat0-20); b=P(lo,lat1+20)
        cv2.line(img,(int(a[0]),int(a[1])),(int(b[0]),int(b[1])),(0.075,0.065,0.052),1,cv2.LINE_AA)
    for la in range(-80,81,5):
        a=P(lon0-20,la); b=P(lon1+20,la)
        cv2.line(img,(int(a[0]),int(a[1])),(int(b[0]),int(b[1])),(0.075,0.065,0.052),1,cv2.LINE_AA)
    img=img*(1-L*0.0)
    # coastline + glow
    edge=np.zeros((H,W),np.float32)
    lw=max(1,W//2400)
    cv2.polylines(edge,polys,True,1.0,lw,cv2.LINE_AA,shift=4)
    glow=cv2.GaussianBlur(edge,(0,0),W/900)
    img+= (edge*0.30)[...,None]*np.array([1.0,0.95,0.85]) + (glow*0.22)[...,None]*np.array([1.0,0.88,0.7])
    xp=[]
    for f in extra:
        for r in rings(f['geometry']):
            q=np.array([P(a,b) for a,b in r]); xp.append((q*16).astype(np.int32))
    e2=np.zeros((H,W),np.float32); cv2.polylines(e2,xp,True,1.0,lw,cv2.LINE_AA,shift=4)
    img+= (e2*0.12)[...,None]*np.array([1.0,0.95,0.85])
    # state/province lines if provided
    out=dict(name=name,W=W,H=H,s=s,points={k:P(*v) for k,v in pts.items()},paths={})
    def svgpath(r): return 'M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in (P(a,b) for a,b in r))+' Z'
    if hi:
        for key,feat in hi.items():
            out['paths'][key]=' '.join(svgpath(r) for r in rings(feat['geometry']))
    if hiline:
        for key,lines in hiline.items():
            out['paths'][key]=' '.join('M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in (P(a,b) for a,b in ln)) for ln in lines)
    img=np.clip(img,0,1)
    cv2.imwrite(f'rm/public/maps/{name}.jpg',(img*255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,92])
    json.dump(out,open(f'rm/public/maps/{name}.json','w'))
    print(name,'ok')

def feat(coll,key,val): return next(f for f in coll if f['properties'].get(key)==val)
which=sys.argv[1:]
if 'sey' in which:
    make('seychelles',(30,-28,80,22),4800,2700,C50,pts={'victoria':(55.45,-4.62)})
if 'az' in which:
    states=[f for f in S50 if f['properties'].get('admin')=='United States of America']
    az=feat(states,'name','Arizona')
    make('arizona',(-128,22,-96,46),4800,2700,C50,extra=states,hi={'az':az},pts={'az':(-111.7,34.3),'lv':(-115.14,36.17)})
if 'dd' in which:
    cn=feat(C10,'NAME','China'); nk=feat(C10,'NAME','North Korea')
    # shared border: NK ring points near China polygon
    from shapely.geometry import shape
    b=shape(nk['geometry']).boundary.intersection(shape(cn['geometry']).buffer(0.02))
    lines=[list(g.coords) for g in getattr(b,'geoms',[b]) if g.geom_type=='LineString']
    make('dandong_wide',(95,15,150,55),4800,2700,C50,pts={'dd':(124.39,40.13),'pyongyang':(125.75,39.03)},seed=3)
    make('dandong_close',(118,36.5,132,44),4800,2700,C10,hiline={'border':lines},pts={'dd':(124.39,40.13),'pyongyang':(125.75,39.03)},seed=4)
