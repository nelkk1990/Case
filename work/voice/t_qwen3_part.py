import sys, types, time, numpy as np, soundfile as sf, torch, importlib.machinery as im
ta=types.ModuleType('torchaudio'); comp=types.ModuleType('torchaudio.compliance'); k=types.ModuleType('torchaudio.compliance.kaldi')
for _m in (ta,comp,k): _m.__spec__=im.ModuleSpec(_m.__name__,None)
ta.compliance=comp; comp.kaldi=k; sys.modules.update({'torchaudio':ta,'torchaudio.compliance':comp,'torchaudio.compliance.kaldi':k})
torch.set_num_threads(2)
t0=time.time()
from qwen_tts import Qwen3TTSModel
print('import',round(time.time()-t0,1),flush=True)
spk=sys.argv[1]; part=int(sys.argv[2])
sents=[s for s in open('coldopen.txt').read().strip().replace('. ','.\n').split('\n') if s]
half=[' '.join(sents[:4]),' '.join(sents[4:])][part]
t0=time.time(); m=Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice', device_map='cpu', dtype=torch.bfloat16 if len(sys.argv)>3 else torch.float32); print('load',round(time.time()-t0,1),flush=True)
if part==0:
    try: print(m.get_supported_speakers(),flush=True)
    except Exception as e: print('spk?',e)
t0=time.time(); wavs,sr=m.generate_custom_voice(text=half, language='English', speaker=spk); el=time.time()-t0
a=np.asarray(wavs[0]).squeeze(); d=len(a)/sr; sf.write(f'qwen_part{part}_{spk}.wav',a,sr)
print(f'qwen3 {spk} part{part}: audio {d:.1f}s gen {el:.1f}s RTF {el/d:.2f}',flush=True)
