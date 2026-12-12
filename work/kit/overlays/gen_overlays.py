#!/usr/bin/env python3
"""Export the Evidence Room overlay pack (procedural; our own output, no third-party rights).
All loops are 1920x1080, 30 fps, H.264 High, yuv420p, BT.709, CRF ~20, and loop seamlessly: every generator in fx.py is periodic
in its loop length and frame t = i/fps for i in [0, N) so frame N would equal frame 0.

  name                    loop   blend in the editor            what
  rain_highlights          10 s  Screen / Add                   glints + bodies of raindrops on glass, sliding drips with trails
  dust_motes               12 s  Screen / Add                   three depth layers of drifting dust, near layer out of focus
  flicker_monitor_glow      6 s  Screen                         cool monitor spill that breathes / dips like a real screen
  flicker_film              4 s  Overlay / Soft light (grey=0)  whole-frame exposure flicker + breathing vignette (projector feel)
  grain_35mm                3 s  Overlay / Soft light (grey=0)  fine luma grain, 90 unique frames
  grain_16mm                3 s  Overlay / Soft light (grey=0)  coarser, clumpier grain + faint chroma, 90 unique frames
  light_leak_cool          10 s  Screen                         drifting cool cyan leaks from the frame edges
  light_leak_red           10 s  Screen                         drifting red leaks (danger / alarm beats)
  scanlines                 4 s  Multiply (white=0)             fine scanlines, rolling refresh band, faint RGB grille
  lens_dirt.png          static  see note                       16-bit grey dirt/smudge plate. Use: add bloom(highlights) x dirt (fx.apply_lens_dirt)

usage (shell commands are capped at ~2 min, so rendering is chunked and resumable):
  ../../cinematic-test/.venv/bin/python gen_overlays.py [names...] [--budget 100]   # renders chunks until the time budget, rerun to continue
  ../../cinematic-test/.venv/bin/python gen_overlays.py --status
Outputs: out/<name>.mp4, out/lens_dirt.png, out/sheet_<name>.jpg (3-frame check strip incl. frame 0 vs last frame).
"""
import os, sys, time, json, subprocess, glob, math, argparse, shutil
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import fx
OUT = os.path.join(HERE, "out"); SEG = os.path.join(HERE, "out", "_seg"); os.makedirs(SEG, exist_ok=True)
W, H, FPS = 1920, 1080, 30
CHUNK = 30          # frames per segment
CRF = {"default": 20, "grain_35mm": 25, "grain_16mm": 25}   # grain is pure noise: CRF 20 = ~115 Mbit/s. 25 keeps it ~30 MB per loop; 30 smears into flat blotches (tested 12 Dec)

# ------------------------------------------------------------------ generators: return (render(i)->uint8 RGB HxWx3, n_frames)
_cache = {}
def G(name):
    if name in _cache: return _cache[name]
    if name == "rain_highlights":
        T = 10.0; R = fx.Rain(T=T)
        f = lambda i: R.highlights(i / FPS)
    elif name == "dust_motes":
        T = 12.0; D = fx.Dust(T=T)
        f = lambda i: np.clip(D.frame(i / FPS) * 1.6, 0, 1)
    elif name == "flicker_monitor_glow":
        T = 6.0; sig = fx.flicker_signal(T=T)
        f = lambda i: np.clip(fx.screen_glow_frame(float(sig[i % len(sig)])) , 0, 1)
    elif name == "flicker_film":
        T = 4.0; n = int(T * FPS); r = np.random.default_rng(31)
        s = np.zeros(n); tt = np.arange(n) / n
        for k, a in [(3, .3), (7, .25), (11, .2), (17, .15), (23, .1)]: s += a * np.sin(fx.TAU * k * tt + r.uniform(0, fx.TAU))
        s = s / np.abs(s).max()
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); d = np.hypot((xx / W - .5) * W / H, yy / H - .5)
        vig = np.clip(d / 0.95, 0, 1) ** 2.2
        def f(i):
            i = i % n; v = 0.5 + 0.035 * s[i] - vig * (0.10 + 0.025 * math.sin(fx.TAU * 2 * i / n))
            return np.repeat(v[..., None], 3, 2)
    elif name in ("grain_35mm", "grain_16mm"):
        T = 3.0; n = int(T * FPS); size = 1.0 if name == "grain_35mm" else 2.1
        def f(i, size=size, name=name):
            g = fx.grain_plate(1, size=size, seed=1000 + i + (0 if name == "grain_35mm" else 5000))[0]
            if name == "grain_16mm":           # clumping + a little colour noise, like reversal stock
                r = np.random.default_rng(9000 + i)
                g = 0.5 + (g - 0.5) * 1.1
                c = cv2.resize(r.standard_normal((H // 3, W // 3, 3)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC) * 0.012
                return np.clip(g[..., None] + c, 0, 1)
            return np.repeat(g[..., None], 3, 2)
    elif name in ("light_leak_cool", "light_leak_red"):
        T = 10.0; pal = name.split("_")[-1]
        f = lambda i, pal=pal: fx.leak_frame(i / FPS, T=T, palette=pal, seed=8 if pal == "cool" else 12)
    elif name == "scanlines":
        T = 4.0; f = lambda i: fx.scanline_frame(i / FPS, T=T)
    else:
        raise SystemExit("unknown overlay " + name)
    n = int(round(T * FPS))
    out = (lambda i: (np.clip(f(i), 0, 1) * 255 + 0.5).astype(np.uint8)), n
    _cache[name] = out; return out

NAMES = ["rain_highlights", "dust_motes", "flicker_monitor_glow", "flicker_film", "grain_35mm", "grain_16mm", "light_leak_cool", "light_leak_red", "scanlines"]

def enc_cmd(path, crf):
    return ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
            "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", str(crf),
            "-profile:v", "high", "-g", str(CHUNK), "-bf", "2", "-threads", "2",
            "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-color_range", "tv", "-an", path]

def render(name, budget_end):
    final = os.path.join(OUT, name + ".mp4")
    if os.path.exists(final): return True
    f, n = G(name); crf = CRF.get(name, CRF["default"])
    for a in range(0, n, CHUNK):
        seg = os.path.join(SEG, f"{name}_{a:05d}.mp4")
        if os.path.exists(seg): continue
        if time.time() > budget_end: return False
        t0 = time.time(); p = subprocess.Popen(enc_cmd(seg + ".part.mp4", crf), stdin=subprocess.PIPE)
        for i in range(a, min(a + CHUNK, n)): p.stdin.write(f(i).tobytes())
        p.stdin.close(); p.wait(); os.replace(seg + ".part.mp4", seg)
        print(f"{name} frames {a}-{min(a+CHUNK,n)-1}/{n} {time.time()-t0:.1f}s", flush=True)
    segs = sorted(glob.glob(os.path.join(SEG, f"{name}_*.mp4"))); lst = os.path.join(SEG, name + ".txt")
    open(lst, "w").write("".join(f"file '{s}'\n" for s in segs))
    tmp = "/tmp/_ov_" + name + ".mp4"   # +faststart rewrites the file in place, which fails on the JuiceFS mount -> mux on local disk, then move
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-movflags", "+faststart", tmp], check=True)
    shutil.move(tmp, final)
    for s in segs: os.remove(s)
    os.remove(lst); sheet(name, n); return True

def sheet(name, n):
    """frame 0 | middle | last frame, plus |last - first| loop-seam error printed in the label."""
    path = os.path.join(OUT, name + ".mp4"); fr = []
    for idx in (0, n // 2, n - 1):
        b = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", f"select=eq(n\\,{idx}),scale=640:360", "-vframes", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        fr.append(np.frombuffer(b, np.uint8).reshape(360, 640, 3).copy())
    f, _ = G(name); a0 = f(0).astype(np.float32); aN = f(n).astype(np.float32); aL = f(n - 1).astype(np.float32)
    seam = float(np.abs(aN - a0).mean()); step = float(np.abs(aL - a0).mean())
    img = np.concatenate(fr, 1)
    if name.startswith(("rain", "dust", "light", "flicker_monitor")):            # lift for viewing: these are mostly black
        img = np.clip(img.astype(np.float32) * 2.5, 0, 255).astype(np.uint8)
    cv2.putText(img, f"{name}  frame0 | mid | last   seam(N vs 0)={seam:.3f}  last->first step={step:.2f}", (10, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 1, cv2.LINE_AA)
    cv2.imwrite(os.path.join(OUT, f"sheet_{name}.jpg"), img[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 85])
    rec = dict(name=name, frames=n, seconds=n / FPS, seam_err=round(seam, 4), last_to_first_step=round(step, 3), mb=round(os.path.getsize(path) / 1e6, 1))
    open(os.path.join(OUT, "overlays.jsonl"), "a").write(json.dumps(rec) + "\n"); print(rec)

def dirt_png():
    p = os.path.join(OUT, "lens_dirt.png")
    if os.path.exists(p): return
    d = fx.lens_dirt(); cv2.imwrite(p, (d * 65535).astype(np.uint16))
    prev = (np.clip(d * 1.4, 0, 1) * 255).astype(np.uint8); cv2.imwrite(os.path.join(OUT, "sheet_lens_dirt.jpg"), cv2.resize(prev, (960, 540)))
    print("lens_dirt.png written")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("names", nargs="*"); ap.add_argument("--budget", type=float, default=100); ap.add_argument("--status", action="store_true")
    a = ap.parse_args()
    if a.status:
        for nm in NAMES: print(nm, "done" if os.path.exists(os.path.join(OUT, nm + ".mp4")) else f"{len(glob.glob(os.path.join(SEG, nm + '_*.mp4')))} segs")
        sys.exit()
    end = time.time() + a.budget; dirt_png()
    for nm in (a.names or NAMES):
        if not render(nm, end): print("budget reached; rerun to continue"); break
    else: print("ALL DONE")
