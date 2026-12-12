"""v2 cold-open mix (44.9 s). Same cue palette as v1 (audio/mix.py), re-timed to the v2 cut list.
Changes: S13 cues dropped; index-card typing dropped; the 2-s silence is hard-gated so only the room-tone bed
(and the VO stem's own faint noise floor) remains: no shutter, no low hit, no fan, no music tails."""
import numpy as np, soundfile as sf, subprocess, json, os
SR=48000; FPS=30
V2=[0,79,161,212,268,351,409,472,583,623,661,760,872,937,1009,1061,1151,1215,1347]
T=V2[-1]/FPS; N=int(round(T*SR))
c=lambda i: V2[i]/FPS            # v2 shot i start (0-based, 18 shots)
VO0=0.5; SIL0=VO0+13.108; SIL1=SIL0+2.0
K='../kit/sound/norm/'; B='../kit/sound/brand/'
def load(p):
    raw=subprocess.run(['ffmpeg','-v','error','-i',p,'-ar',str(SR),'-ac','2','-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.float32).reshape(-1,2).copy()
fx=np.zeros((N,2),np.float32); mus=np.zeros((N,2),np.float32); bed=np.zeros((N,2),np.float32); vo=np.zeros((N,2),np.float32); log=[]
STEM=os.environ.get('STEM')
def put(buf,p,at,db,dur=None,src=0.0,fi=0.0,fo=0.0):
    a=load(p)[int(src*SR):]
    if dur: a=a[:int(dur*SR)]
    n=len(a)
    if fi>0: a[:int(fi*SR)]*=np.linspace(0,1,int(fi*SR))[:,None]
    if fo>0 and n>int(fo*SR): a[n-int(fo*SR):]*=np.linspace(1,0,int(fo*SR))[:,None]
    i0=int(at*SR); i1=min(N,i0+n); buf[i0:i1]+=a[:i1-i0]*10**(db/20)
    log.append(dict(file=p.split('/')[-1],at=round(at,3),db=db,dur=round((i1-i0)/SR,2)))
# voice
put(vo,'v2/vo/vo_master.wav',VO0,0)
# music (cue 1 to the silence, cue 2 from it to the map fall, cue 3 under the map fall)
put(mus,K+'music/music_op_menacing_otherworld.wav',0.0,-23,dur=SIL0,fi=1.5,fo=0.3)
put(mus,K+'music/music_op_the_creep.wav',SIL1,-24,src=4.0,dur=c(17)+0.2-SIL1,fi=0.6,fo=0.4)
put(mus,K+'music/music_op_pondering_the_cosmos.wav',c(17)-0.1,-25,src=19.0,dur=T-c(17)+0.1,fi=0.4,fo=1.2)
# bed: room tone only (this is all that plays in the silence, besides the VO stem's noise floor)
put(bed,K+'roomtone_office/roomtone_office_fr135097_room_tone_office_quiet_distant_traffic_w.wav',0,-6,dur=T,fi=0.5,fo=1.0)
# sfx (offsets inside each shot kept from v1)
S=lambda p,at,db,**k: put(fx,p,at,db,**k)
S(K+'laptop_fan/laptop_fan_fr184565_computer_fan.wav',c(1)+0.013,-6,dur=2.9,fi=0.2,fo=0.3)
S(K+'typing/typing_fr346589_laptop_keyboard.wav',c(2)+0.033,-4,dur=3.4,fi=0.1,fo=0.3)
S(K+'laptop_fan/laptop_fan_fr184565_computer_fan.wav',c(5),-4,dur=SIL0-c(5)-0.05,fi=0.1,fo=0.1)
S(K+'impact/impact_fr408141_cinematic_low_pitch_impact.wav',0.0,-14)
S(K+'paper/paper_mi1530_paper_slide.wav',0.15,-20)
S(K+'stamp/stamp_fr470710_traditional_stamp_wav.wav',1.0,-17)
S(K+'whoosh/whoosh_fr449996_whoosh_short_mid_wav.wav',c(1)-0.117,-24)
S(K+'glitch/glitch_mi2595_small_electric_glitch.wav',c(2),-22)
S(K+'notify/notify_mi2356_dry_pop_up_notification_alert.wav',c(2)+0.743,-24)
S(K+'whoosh/whoosh_fr423799_little_whoosh_2.wav',c(3)-0.08,-24)
S(K+'notify/notify_mi2356_dry_pop_up_notification_alert.wav',c(3)+0.87,-26)
S(K+'notify/notify_mi2356_dry_pop_up_notification_alert.wav',c(3)+1.33,-24)
S(K+'whoosh/whoosh_mi1486_cinematic_tunnel_reverb_woosh.wav',c(4)-0.25,-20)
S(B+'counter_tick.wav',c(4)+0.47,-18)
S(K+'mouse/mouse_fr213004_mouse_click_wav.wav',c(5)+0.55,-16)
S(K+'riser/riser_mi786_cinematic_suspense_swell.wav',c(5)+0.05,-22,dur=SIL0-c(5)-0.1,fo=0.15)
S(K+'paper/paper_mi2386_pages_of_paper_moving.wav',c(7)+0.017,-24)
S(K+'shutter/shutter_mi1432_camera_digital_shutter.wav',c(8),-15)
S(K+'glitch/glitch_mi1457_glitch_static.wav',c(8)+0.02,-26,dur=0.5,fo=0.2)
S(K+'whoosh/whoosh_fr449996_whoosh_short_mid_wav.wav',c(9)-0.083,-22)
for k in range(6,58,3): S(B+'counter_tick.wav',c(10)+k/FPS,-24)
S(B+'counter_land.wav',c(10)+58/FPS,-16)
S(K+'paper/paper_mi1530_paper_slide.wav',c(11)-0.05,-22)
S(K+'whoosh/whoosh_mi1486_cinematic_tunnel_reverb_woosh.wav',c(11)+0.8,-22)
S(B+'brand_hit_low.wav',c(11)+1.9,-17)
S(K+'paper/paper_mi2368_signing_on_a_paper.wav',c(11)+0.5,-26,dur=0.8,fo=0.3)
S(K+'paper/paper_mi2380_paper_quick_movement.wav',c(12)-0.067,-22)
S(K+'stamp/stamp_fr683031_thump_mp3.wav',c(12)+39/FPS,-12)
S(B+'brand_hit_low.wav',c(12)+39/FPS,-16)
S(K+'paper/paper_fr464302_paperslide_wav.wav',c(13)-0.067,-22,dur=1.0,fo=0.3)
S(K+'paper/paper_mi2368_signing_on_a_paper.wav',c(13)+0.2,-28,dur=0.7,fo=0.3)
S(K+'paper/paper_fr464302_paperslide_wav.wav',c(14)-0.05,-20,dur=1.0,fo=0.3)
S(K+'paper/paper_mi2379_papers_being_moved_or_wrinkling.wav',c(15)-0.05,-24)
S(K+'paper/paper_mi2386_pages_of_paper_moving.wav',c(16)-0.033,-25)
S(K+'whoosh/whoosh_mi2630_terror_sweep_of_darkness.wav',c(17)-0.2,-18)
S(K+'impact/impact_mi2299_short_bass_hit.wav',c(17)+52/FPS,-16)
STING=VO0+42.209+0.2
S(B+'brand_sting_softdtmf.wav',STING,-9)
# hard gate: fx + music fully out for the silence (30 ms ramps just outside the window)
t=np.arange(N)/SR; r=0.03
g=np.clip(np.maximum((SIL0-t)/r,(t-SIL1)/r),0,1).astype(np.float32)[:,None]
fx*=g; mus*=g
# room-tone bed dips 20 dB for the silence (150 ms down, 300 ms back up) so the gap reads as near-silence, not traffic
lo=10**(-20/20)
down=np.clip((t-(SIL0-0.05))/0.15,0,1); up=np.clip((t-SIL1)/0.30,0,1)
gb=(1-down*(1-lo))*(t<SIL1)+(lo+(1-lo)*up)*(t>=SIL1)
bed*=gb.astype(np.float32)[:,None]
stems=dict(vo=vo,music=mus,fx=fx,bed=bed)
mix=vo+mus+fx+bed
os.makedirs('v2/audio',exist_ok=True)
sf.write('v2/audio/mix_pre.wav',mix,SR,subtype='FLOAT')
for k,v in stems.items(): sf.write(f'v2/audio/stem_{k}.wav',v,SR,subtype='FLOAT')
json.dump(dict(T=T,SIL0=SIL0,SIL1=SIL1,STING=STING,cues=log),open('v2/audio/cues.json','w'),indent=0)
print('T',T,'SIL',round(SIL0,3),round(SIL1,3),'sting',round(STING,3),'peak',float(np.abs(mix).max()),'cues',len(log))
