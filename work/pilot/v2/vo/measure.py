import sys,numpy as np
from kokoro_onnx import Kokoro
k=Kokoro("/workspace/work/ep15/kokoro.onnx","/tmp/voices.bin")
for t in sys.stdin.read().strip().split('\n'):
    a,sr=k.create(t,voice='am_michael',speed=1.04,lang='en-us')
    idx=np.where(np.abs(a)>0.01)[0]; a=a[max(0,idx[0]-240):idx[-1]+480]
    print(round(len(a)/sr,2),t)
