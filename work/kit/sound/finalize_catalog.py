#!/usr/bin/env python3
"""Run after normalize.py + verify_norm.py: adds measured loudness columns, procedural brand rows, and shortlist flags to catalog.csv.
Idempotent (strips earlier brand rows/extra columns first)."""
import csv,json,os,re,subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__)))
rows=list(csv.DictReader(open('catalog.csv')))
rows=[r for r in rows if r['category']!='brand']
base=["file","category","kind","description","length_s","source_title","author","source_url","media_url","licence","normalised_to","status"]
M={o['file']:o for o in json.load(open('verify_norm.json'))}
SL={'menacing_otherworld':1,'the_creep':2,'the_stalker':3,'omen':4,'pondering_the_cosmos':5,'bleak_terminal':6,'ghosts_in_the_machine':7,'somewhere_in_the_dark':8,'creepy_piano_1':9}
def meas(f):
    e=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-af','ebur128=peak=true+sample','-f','null','-'],capture_output=True,text=True).stderr; s=e[e.rfind('Summary'):]
    return dict(I=float(re.search(r'I:\s+([-\d.]+)',s).group(1)),TP=float(re.search(r'True peak[\s\S]*?Peak:\s+([-\d.]+)',s).group(1)),SP=float(re.search(r'Sample peak[\s\S]*?Peak:\s+([-\d.]+)',s).group(1)))
for r in rows:
    m=M.get(r['file'])
    r['measured_lufs']=m and m['I']; r['true_peak_dbtp']=m and m['TP']; r['sample_peak_dbfs']=m and m['SP']
    r['music_shortlist']=''
    if r['kind']=='music':
        k=os.path.basename(r['file'])[9:-4]
        r['music_shortlist']=SL.get(k,'')
    if r['file'].endswith('typing_fr346589_laptop_keyboard.wav'):
        r['status']='ok (bed held at -25 LUFS: sparse slow typing; pushing to -23 would crush the key transients)'
    if r['file'].endswith('shutter_fr376205_camera_shutter_wav.wav'):
        r['status']='ok (hq.ogg preview 404 on 2026-12-12; re-fetched hq.mp3 preview)'
    if r['status'].startswith('excluded'): r['music_shortlist']=''
B=[('brand/brand_sting_softdtmf.wav','Brand sting: DTMF keypad tones S-O-F-T (keys 7-6-3-8, phone-line filtered) landing on a low pitch-drop hit with a short dark room. Title card / final case stamp.'),
   ('brand/brand_sting_softdtmf_short.wav','Brand motif, tones only (7-6-3-8), phone-line filtered with faint line hiss. Chapter cards. Loud by nature (pure mid tones): sit it around -20 LUFS short-term in the mix.'),
   ('brand/brand_hit_low.wav','The sting low hit alone (60->38 Hz sub drop + body + click/thud). Stamps, hard cuts.'),
   ('brand/counter_tick.wav','Single mechanical tick (50 ms) to repeat while an on-screen number rolls.'),
   ('brand/counter_land.wav','Counter lands: tick + latch clack + sub thump + brief metallic ring (0.9 s). For the final figure of a rolling counter.')]
for f,d in B:
    m=meas(f)
    rows.append(dict(file=f,category='brand',kind='oneshot',description=d,length_s=round(float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout),2),
        source_title='procedural (brand/gen_brand_sfx.py)',author='own work ([owner's site] channel kit), generated 2026-12-12',source_url='n/a: synthesised in numpy, no samples',media_url='',
        licence='Own work: no third-party rights (DTMF frequencies are an ITU-T Q.23 standard, not copyrightable)',normalised_to='peak -1 dBFS / TP <= -1 dBTP',status='ok',
        measured_lufs=m['I'],true_peak_dbtp=m['TP'],sample_peak_dbfs=m['SP'],music_shortlist=''))
cols=base+['measured_lufs','true_peak_dbtp','sample_peak_dbfs','music_shortlist']
with open('catalog.csv','w',newline='') as f:
    w=csv.DictWriter(f,cols,extrasaction='ignore'); w.writeheader(); w.writerows(rows)
print(len(rows),'rows; missing files:',[r['file'] for r in rows if r['file'] and not os.path.exists(r['file'])])
