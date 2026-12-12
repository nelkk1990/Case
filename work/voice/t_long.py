import sys,time,re,numpy as np,soundfile as sf
eng=sys.argv[1]; txt=open('longform.txt').read().strip()
paras=[p for p in txt.split('\n') if p.strip()]
t0=time.time(); out=[]
if eng=='pocket':
    from pocket_tts import TTSModel
    m=TTSModel.load_model(); st=m.get_state_for_audio_prompt(sys.argv[2]); sr=m.sample_rate; t0=time.time()
    for p in paras:
        a=m.generate_audio(st,p).numpy(); out+=[a,np.zeros(int(sr*0.55),dtype=a.dtype)]
elif eng=='supertonic':
    from supertonic import TTS
    m=TTS(model='supertonic-3',intra_op_num_threads=2); stl=m.get_voice_style(sys.argv[2]); sr=44100; t0=time.time()
    for p in paras:
        a,_=m.synthesize(p,stl,total_steps=10,speed=1.0,lang='en'); a=np.asarray(a,dtype=np.float32).squeeze(); out+=[a,np.zeros(int(sr*0.55),dtype=np.float32)]
elif eng=='kokoro':
    from kokoro_onnx import Kokoro
    m=Kokoro('/workspace/work/ep15/kokoro.onnx','/workspace/work/ep15/voices.bin'); t0=time.time()
    for p in paras:
        a,sr=m.create(p,voice=sys.argv[2],speed=1.0,lang='en-us'); out+=[a,np.zeros(int(sr*0.55),dtype=a.dtype)]
y=np.concatenate(out); el=time.time()-t0; d=len(y)/sr
fn=f'long_{eng}_{sys.argv[2]}.wav'; sf.write(fn,y,sr); print(f'{fn}: audio {d:.1f}s gen {el:.1f}s RTF {el/d:.2f}')
