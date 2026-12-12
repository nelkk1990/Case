#!/usr/bin/env python3
"""Render Kokoro parts from tts_prep_kokoro.py. One WAV per chapter + segment marks.
Resumable: every segment is cached by content (cache/<hash of text+voice+speed>.npy), so a run that hits a time limit
can simply be started again. Stops itself after --budget seconds (default 100).
Usage: python3 render_kokoro.py parts.json --outdir DIR [--chapter N ...] [--budget 100]
Model: /workspace/work/ep15/kokoro.onnx + voices.bin (Kokoro-82M ONNX, Apache-2.0). pip install kokoro-onnx soundfile numpy"""
import sys, json, os, time, hashlib, numpy as np, soundfile as sf
a = sys.argv[1:]
parts = json.load(open(a[0])); outdir = a[a.index("--outdir")+1] if "--outdir" in a else "."
budget = float(a[a.index("--budget")+1]) if "--budget" in a else 100
chs = []
if "--chapter" in a:
    for x in a[a.index("--chapter")+1:]:
        if x.startswith("--"): break
        chs.append(int(x))
else: chs = list(range(len(parts)))
cache = os.path.join(outdir, "cache"); os.makedirs(cache, exist_ok=True)
T0 = time.time(); k = None; SR = 24000
def seg_path(i, j, s, p):
    key = f"{s['text']}|{p['voice']}|{p['speed']}" + (("|" + json.dumps(s["ipa"], sort_keys=True)) if s.get("ipa") else "")
    h = hashlib.md5(key.encode()).hexdigest()[:8]
    return os.path.join(cache, f"{h}.npy")
done_all = True
for i in chs:
    p = parts[i]; complete = True
    for j, s in enumerate(p["segments"]):
        f = seg_path(i, j, s, p)
        if os.path.exists(f): continue
        if time.time() - T0 > budget: complete = False; break
        if k is None:
            from kokoro_onnx import Kokoro
            k = Kokoro("/workspace/work/ep15/kokoro.onnx", "/workspace/work/ep15/voices.bin")
        if s.get("ipa"):
            ph = k.tokenizer.phonemize(s["text"], p["lang"])
            for w, ipa in s["ipa"].items():
                wph = k.tokenizer.phonemize(w, p["lang"]).rstrip(".")
                if wph not in ph: raise SystemExit(f"IPA override failed for {w!r} in: {s['text']}")
                ph = ph.replace(wph, ipa)
            y, sr = k.create(ph, voice=p["voice"], speed=p["speed"], lang=p["lang"], is_phonemes=True)
        else:
            y, sr = k.create(s["text"], voice=p["voice"], speed=p["speed"], lang=p["lang"])
        idx = np.where(np.abs(y) > 0.01)[0]
        if len(idx): y = y[max(0, idx[0]-240): idx[-1]+480]
        np.save(f, y.astype(np.float32))
    if not complete: done_all = False; print(f"part{i:02d} incomplete (budget) - run again"); break
    out = []; marks = []; t = 0.0
    for j, s in enumerate(p["segments"]):
        y = np.load(seg_path(i, j, s, p)); d = len(y)/SR
        marks.append({"seg": j, "start": round(t,3), "end": round(t+d,3), "text": s["text"]})
        out += [y, np.zeros(int(SR*s["pause_after_s"]), np.float32)]; t += d + s["pause_after_s"]
    sf.write(os.path.join(outdir, f"part{i:02d}.wav"), np.concatenate(out), SR)
    speech = sum(m["end"]-m["start"] for m in marks)
    json.dump({"chapter": p["chapter"], "duration_s": round(t,2), "speech_s": round(speech,2), "words": p["words"],
               "speech_wpm": round(p["words"]/(speech/60),1), "marks": marks},
              open(os.path.join(outdir, f"part{i:02d}_marks.json"), "w"), indent=1)
    print(f"part{i:02d} {p['chapter'][:40]:40} dur {t:6.1f}s speech-wpm {p['words']/(speech/60):5.1f}", flush=True)
print("ALL DONE" if done_all else "")
