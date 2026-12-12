import json,re,csv,statistics as st
from PIL import Image, ImageStat
rows={r['id']:r for r in json.load(open('yt/all_rows.json'))}
# search-sourced extras (views from search result 11 Dec 2026, subs from channel page)
extra={'RUhdmIFpb-w':dict(ch='The Wall Street Journal',title='The North Korean Operatives Hiding Inside U.S. Companies | WSJ Documentary',views=10504499,subs=None,mult=None,age='3 months ago'),
       'PSHQ_MuxxNw':dict(ch='fern',title='The Bank Heist of the Century',views=6776417,subs=5.77e6,mult=6776417/4.75e6,age='8 months ago'),
       'oc8G53Tbsvs':dict(ch='fern',title='How the Internet Exposed a $10,000,000 Scam',views=7071737,subs=5.77e6,mult=7071737/4.75e6,age='1 month ago')}
# manual codes from looking at thumbnails: face(real/censored/mannequin/illus/none), thumb_text_words, evidence(real artefact in thumb y/n), accent, frame
codes={
'kIFbYPYo4kY':('real',6,'y','yellow/red','forensic detail (what X found)'),
'F-dcFpbgZKY':('real',5,'y','yellow/red','forensic detail'),
'V6-3wqQoxT0':('illus',2,'n','red','what happened to [brand]'),
'ktZkBA3VNKI':('real',2,'n','red','fall of [brand]'),
'IbRizya_h1w':('none',3,'n','pink/red','why everyone X, and why they stopped'),
'q0tC0w3h4qo':('real',4,'y','red','role + stole $N + contrast'),
'-HmwmXAfxnc':('real',3,'y','red','role + paid $N + detail'),
'dXx1RnZ2Nlo':('real',0,'y','none','the [person] who stole $N'),
'L-n4ZvCJTd8':('real',0,'y','none','the [person] who stole $N'),
'JpH7k7iVbNc':('real',4,'y','red','the [role] who + shock end'),
'5eZj1OnC1C4':('mannequin',3,'n','red/blue/gold','how X lost $N in [time]'),
'rtLViB2ggP0':('mannequin',2,'n','yellow','the [X] so perfect it fooled [authority] for [time]'),
'f5D_FWgyF3Y':('none',3,'y','red','authority found N things. twist sentence'),
'QAn-mhN2K5Y':('real',7,'y','red/yellow','authority found her. sitting on $N'),
'OyMzW1NYB84':('real',1,'y','red','the fall of [field]\'s biggest fraud'),
'WGtFVeoU7lI':('real',3,'n','red','the worst scam I\'ve ever uncovered'),
'ucMy401nn1Y':('none',2,'n','green','how [authority] caught [famous]'),
'VCCnnD3oHSQ':('mannequin',2,'n','green','authority did absurd thing to catch X'),
'oKKgCJa7Qo4':('real',2,'y','red','paradox: most wanted worked for FBI'),
'XgIo6SrSxS4':('illus',3,'n','yellow/blue','every X explained'),
'zQVroZez7Oc':('none',0,'n','red','what happened to [brand]'),
'VVhiiHbdBO8':('real',6,'y','red/fire','rise & fall of [place/brand]'),
'KPZnnpFmaF8':('none',3,'n','sepia','[place]: the world\'s biggest scam'),
'NphGAZhzt9k':('real',0,'y','none','the CEO who built a fake [X]'),
'8Zb15QlCiFs':('none',0,'n','red','the secret [object] running [whole thing]'),
'osu8-WGsCLc':('censored',3,'y','red','the [person] the FBI can\'t catch'),
'w7Feo2f-O98':('mannequin',3,'n','red/green','the most genius X ever'),
'pnrjTjuX9Hk':('mannequin',1,'n','red','the hacker who took down [country]'),
'EQfRO09j_3E':('mannequin',5,'n','red','the man who outsmarted every [authority]'),
'zQfOUUxJvJM':('mannequin',0,'n','red/green','he outsmarted X and stole $N using a $5 tool'),
'28-HpaX0wv0':('illus',0,'n','none','paradox + so how did they get caught?'),
'jyyZR4H8N6g':('mannequin',1,'n','red/green','the [nationality] hacker who stole $N using math'),
'vc4yL3YTwWk':('real',2,'n','red','exposing the X scam'),
'PmtFtWVrxFE':('censored',1,'y','red','the kids who hacked [agency]'),
'gq01C2kjMiM':('censored',1,'y','red','the hunt for the king of X'),
'oc8G53Tbsvs':('none',5,'y','red','how the internet exposed a $N scam'),
'a4EcjsnM6ro':('real',1,'y','red','the insane hunt for [country]\'s biggest scammer'),
'PSHQ_MuxxNw':('none',9,'y','red','the X of the century'),
'cMIgyS34MxA':('real',4,'y','none','[person] accidentally exposes the scam'),
'srr0rRgF2Fw':('real',0,'n','red','investigating X'),
'04FRAsU0za0':('real',0,'n','yellow','exposing a $N scam'),
'LgDQG-ZKRFg':('illus',3,'n','green/purple','[name]: the financial idiot who scammed the world'),
'51fWzJ-A5w4':('illus',0,'n','red/green','the secret [nationality] company that owns everything'),
'fsfoqdqyykI':('none',2,'n','green/magenta','the most illegal business in the world: X'),
'0fC1uf1vYuA':('real',0,'n','red','why X always turn to Y'),
't7STD2ESmWg':('real',0,'n','red','X is worse than you thought'),
'I2O7blSSzpI':('none',2,'n','red','X: an internet mystery'),
'kd2KEHvK-q8':('none',0,'n','none','the vanishing of X'),
'GpMP6Nh3FvU':('none',0,'n','none','the dark side of X'),
'6zLCZ_Ic1hI':('real',0,'n','red','the internet\'s deepest X'),
'RUhdmIFpb-w':('censored',2,'n','red','the [enemy] hiding inside [familiar]'),
'88fWUZhYb04':('real',3,'n','none','how to lie your way to $N [name]'),
'64xcgvEJ3Ys':('real',6,'n','yellow','\'fake X\' - how this woman scammed the world, then vanished'),
'uVPoq1Svz7g':('none',0,'n','red','the most mysterious file on the internet'),
'w3EYKuFGJ5c':('real',0,'n','red','the fake genius: a $N fraud'),
}
ids=[l.split() for l in open('ids.txt') if l.strip()]
out=[]
for i,tag in ids:
    r=rows.get(i) or extra.get(i)
    if not r: print('missing',i); continue
    im=Image.open(f'thumbs/{i}.jpg').convert('RGB')
    if im.size==(640,480): im=im.crop((0,60,640,420))
    im=im.resize((320,180))
    L=im.convert('L'); hsv=im.convert('HSV')
    lum=st.median(L.getdata()); sat=ImageStat.Stat(hsv).mean[1]/255*100
    px=list(hsv.getdata()); red=sum(1 for h,s,v in px if (h<12 or h>242) and s>120 and v>90)/len(px)*100
    dark=sum(1 for v in L.getdata() if v<50)/len(px)*100
    t=re.sub(r'\s*\|.*$','',r['title'])  # main title before '|'
    words=len(t.split()); chars=len(r['title'])
    c=codes.get(i,('?','?','?','?','?'))
    out.append(dict(tag=tag,id=i,channel=r['ch'],title=r['title'],views=int(r['views']),subs=r.get('subs'),
        x_channel_median=round(r['mult'],1) if r.get('mult') else None, x_subs=round(r['views']/r['subs'],1) if r.get('subs') else None,
        age=r.get('age'),title_words=words,title_chars=chars,has_number=bool(re.search(r'\d',t)),has_money=('$' in t or 'Million' in t or 'Billion' in t),
        question=t.strip().endswith('?'),face=c[0],thumb_text_words=c[1],real_evidence_in_thumb=c[2],accent=c[3],title_frame=c[4],
        median_luma=lum,sat_pct=round(sat,1),red_px_pct=round(red,1),dark_px_pct=round(dark,1)))
with open('outliers.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
W=[o for o in out if o['tag']=='W']; Lz=[o for o in out if o['tag']=='L']
def pct(xs,f): return round(100*sum(1 for x in xs if f(x))/len(xs))
print('winners',len(W),'losers',len(Lz))
for nm,g in [('W',W),('L',Lz)]:
    print(nm,'median title words',st.median(o['title_words'] for o in g),'chars',st.median(o['title_chars'] for o in g),
      'number%',pct(g,lambda o:o['has_number']),'money%',pct(g,lambda o:o['has_money']),'question%',pct(g,lambda o:o['question']),
      'luma',st.median(o['median_luma'] for o in g),'sat',round(st.median(o['sat_pct'] for o in g),1),'red%',round(st.median(o['red_px_pct'] for o in g),1),'dark%',round(st.median(o['dark_px_pct'] for o in g),1))
from collections import Counter
print('face',Counter(o['face'] for o in W))
print('text words',Counter(min(o['thumb_text_words'],7) for o in W), 'median',st.median(o['thumb_text_words'] for o in W))
print('real evidence',Counter(o['real_evidence_in_thumb'] for o in W))
print('red accent',pct(W,lambda o:'red' in o['accent']))
# recent small-channel subset
S=[o for o in W if o['subs'] and o['subs']<50000]
print('small-channel winners',len(S),'median x_subs',st.median(o['x_subs'] for o in S),'median words',st.median(o['title_words'] for o in S),'chars',st.median(o['title_chars'] for o in S),'number%',pct(S,lambda o:o['has_number']),'money%',pct(S,lambda o:o['has_money']), 'face',Counter(o['face'] for o in S),'evidence',Counter(o['real_evidence_in_thumb'] for o in S),'txt median',st.median(o['thumb_text_words'] for o in S),'luma',st.median(o['median_luma'] for o in S))
