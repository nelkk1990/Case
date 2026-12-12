"""Cold-open mix: VO + 2 music cues + room tone/beds + SFX + brand sting. Writes audio/mix_pre.wav (48k stereo float).
Every cue: (file, at_s, gain_db, opts). Music sits ~24-28 dB under the VO; the 2-s silence (13.81-15.81) keeps only room tone."""
import numpy as np, soundfile as sf, subprocess, json
SR=48000; T=51.0; N=int(T*SR)
K='../kit/sound/norm/'; B='../kit/sound/brand/'
def load(p):
    a,sr=sf.read(p,dtype='float32',always_2d=True)
    if sr!=SR:
        raw=subprocess.run(['ffmpeg','-v','error','-i',p,'-ar',str(SR),'-ac','2','-f','f32le','-'],capture_output=True).stdout
        a=np.frombuffer(raw,np.float32).reshape(-1,2)
    if a.shape[1]==1: a=np.repeat(a,2,1)
    return a[:,:2]
mix=np.zeros((N,2),np.float32); log=[]
import os
STEM=os.environ.get('STEM')
def put(p,at,db,dur=None,src=0.0,fi=0.0,fo=0.0,env=None):
    if STEM and STEM not in p: return
    a=load(p); s0=int(src*SR); a=a[s0:]
    if dur: a=a[:int(dur*SR)]
    a=a.copy(); n=len(a)
    if fi>0: a[:int(fi*SR)]*=np.linspace(0,1,int(fi*SR))[:,None]
    if fo>0 and n>int(fo*SR): a[n-int(fo*SR):]*=np.linspace(1,0,int(fo*SR))[:,None]
    i0=int(at*SR); i1=min(N,i0+n); a=a[:i1-i0]*10**(db/20)
    if env is not None: a*=env(np.arange(i0,i1)/SR)[:,None]
    mix[i0:i1]+=a; log.append(dict(file=p.split('/')[-1],at=at,db=db,dur=round((i1-i0)/SR,2)))
SIL0,SIL1=13.81,15.81
def duck(t):  # music envelope: out for the silence
    g=np.ones_like(t); g=np.where((t>SIL0-0.25)&(t<SIL1),np.clip(1-(t-(SIL0-0.25))/0.25,0,1),g); return g
# --- voice
put('audio/vo_master.wav',0.5,0)
# --- music: cue 1 (pre-silence) and cue 2 (post-silence, escalating pulse)
put(K+'music/music_op_menacing_otherworld.wav',0.0,-23,dur=SIL0+0.1,fi=1.5,fo=0.3,env=duck)
put(K+'music/music_op_the_creep.wav',SIL1-0.05,-24,src=4.0,dur=46.0-SIL1+0.3,fi=0.6,fo=0.4)
put(K+'music/music_op_pondering_the_cosmos.wav',46.0,-25,src=19.0,dur=4.6,fi=0.4,fo=1.2)
# --- beds
put(K+'roomtone_office/roomtone_office_fr135097_room_tone_office_quiet_distant_traffic_w.wav',0,-6,dur=T,fi=0.5,fo=1.0)
put(K+'laptop_fan/laptop_fan_fr184565_computer_fan.wav',2.68,-6,dur=2.9,fi=0.2,fo=0.3)
put(K+'typing/typing_fr346589_laptop_keyboard.wav',5.5,-4,dur=3.6,fi=0.1,fo=0.3)
put(K+'laptop_fan/laptop_fan_fr184565_computer_fan.wav',11.9,-4,dur=2.0,fi=0.1,fo=0.1)
put(K+'laptop_fan/laptop_fan_fr184565_computer_fan.wav',13.85,-12,dur=2.0,fi=0.05,fo=0.6)  # faint room under the silence
# --- sfx
put(K+'impact/impact_fr408141_cinematic_low_pitch_impact.wav',0.0,-14)
put(K+'paper/paper_mi1530_paper_slide.wav',0.15,-20)
put(K+'stamp/stamp_fr470710_traditional_stamp_wav.wav',1.0,-17)
put(K+'whoosh/whoosh_fr449996_whoosh_short_mid_wav.wav',2.55,-24)
put(K+'glitch/glitch_mi2595_small_electric_glitch.wav',5.47,-22)
put(K+'notify/notify_mi2356_dry_pop_up_notification_alert.wav',6.21,-24)
put(K+'whoosh/whoosh_fr423799_little_whoosh_2.wav',7.12,-24)
put(K+'notify/notify_mi2356_dry_pop_up_notification_alert.wav',8.07,-26)
put(K+'notify/notify_mi2356_dry_pop_up_notification_alert.wav',8.53,-24)
put(K+'whoosh/whoosh_mi1486_cinematic_tunnel_reverb_woosh.wav',8.85,-20)
put(B+'counter_tick.wav',9.57,-18)
put(K+'mouse/mouse_fr213004_mouse_click_wav.wav',12.45,-16)
put(K+'riser/riser_mi786_cinematic_suspense_swell.wav',11.95,-22,dur=1.86,fo=0.15)
put(K+'shutter/shutter_mi1430_camera_shutter_hard_click.wav',13.80,-12)
put(B+'brand_hit_low.wav',13.82,-14)
put(K+'paper/paper_mi2386_pages_of_paper_moving.wav',15.95,-24)
put(K+'shutter/shutter_mi1432_camera_digital_shutter.wav',19.70,-15)
put(K+'glitch/glitch_mi1457_glitch_static.wav',19.72,-26,dur=0.5,fo=0.2)
put(K+'whoosh/whoosh_fr449996_whoosh_short_mid_wav.wav',20.95,-22)
for k in range(8,85,3): put(B+'counter_tick.wav',22.4+k/30,-24)
put(B+'counter_land.wav',22.4+84/30,-16)
put(K+'paper/paper_mi1530_paper_slide.wav',27.45,-22)
put(K+'whoosh/whoosh_mi1486_cinematic_tunnel_reverb_woosh.wav',28.3,-22)
put(B+'brand_hit_low.wav',29.4,-17)
put(K+'paper/paper_mi2368_signing_on_a_paper.wav',28.0,-26,dur=0.8,fo=0.3)
put(K+'heartbeat/heartbeat_mi498_deep_heartbeat_impact.wav',31.1+22/30,-14)
put(K+'paper/paper_mi2380_paper_quick_movement.wav',33.6,-22)
put(K+'stamp/stamp_fr683031_thump_mp3.wav',33.65+40/30,-12)
put(B+'brand_hit_low.wav',33.65+40/30,-16)
put(K+'paper/paper_fr464302_paperslide_wav.wav',35.8,-22,dur=1.0,fo=0.3)
put(K+'typing/typing_fr685984_keyboard_typing_sounds_modded_omnikey_10.wav',36.0,-24,dur=1.6,fo=0.3)
put(K+'paper/paper_fr464302_paperslide_wav.wav',38.25,-20,dur=1.0,fo=0.3)
put(K+'typing/typing_fr685984_keyboard_typing_sounds_modded_omnikey_10.wav',38.6,-25,dur=1.0,fo=0.3)
put(K+'paper/paper_mi2379_papers_being_moved_or_wrinkling.wav',40.85,-24)
put(K+'paper/paper_mi2386_pages_of_paper_moving.wav',43.9,-25)
put(K+'whoosh/whoosh_mi2630_terror_sweep_of_darkness.wav',45.9,-18)
put(K+'impact/impact_mi2299_short_bass_hit.wav',46.1+52/30,-16)
put(B+'brand_sting_softdtmf.wav',48.62,-9)
sf.write('audio/mix_pre.wav' if not STEM else f'audio/stem_{STEM.strip("/")}.wav',mix,SR,subtype='FLOAT')
json.dump(log,open('audio/cues.json','w'),indent=0)
print('peak',float(np.abs(mix).max()),'cues',len(log))
