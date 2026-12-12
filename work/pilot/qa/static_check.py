"""Static-frame check on the pre-grain render: per-frame mean |diff| (luma, 480x270). Flags any run >2 s below threshold,
except the deliberate silence window. Also reports per-shot mean motion."""
import sys, subprocess, numpy as np, json
src=sys.argv[1]; W,H=480,270; thr=float(sys.argv[2]) if len(sys.argv)>2 else 0.08
raw=subprocess.run(['ffmpeg','-v','error','-i',src,'-vf',f'scale={W}:{H},format=gray','-f','rawvideo','-'],capture_output=True).stdout
fr=np.frombuffer(raw,np.uint8).reshape(-1,H,W).astype(np.float32)
d=np.abs(np.diff(fr,axis=0)).mean(axis=(1,2)); n=len(fr)
runs=[];s=None
for i,v in enumerate(d):
    if v<thr and s is None: s=i
    if (v>=thr or i==len(d)-1) and s is not None:
        if i-s>60: runs.append((s/30,i/30))
        s=None
CUTS=[0,80,164,216,273,357,415,478,591,631,672,825,933,1010,1076,1149,1227,1318,1383,1530]
shots=[dict(shot=k+1,start=CUTS[k]/30,mean_diff=round(float(d[CUTS[k]:CUTS[k+1]-1].mean()),3),min_diff=round(float(d[CUTS[k]+1:CUTS[k+1]-1].min()),3)) for k in range(len(CUTS)-1)]
out=dict(frames=n,threshold=thr,static_runs_over_2s=runs,shots=shots)
print(json.dumps(out,indent=1)); json.dump(out,open('qa/static_check.json','w'),indent=1)
