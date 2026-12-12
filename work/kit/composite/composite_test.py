#!/usr/bin/env python3
"""Composite test: 8 s slow push on arup_01_wide with rain refracted ONLY through the window glass, lit dust, film grain, vignette.
Rain and laptop flicker live in scene space (applied to the 2560x1440 plate before the camera move, so drops stay stuck to the glass);
dust is mid-air (scene space, slight parallax by scaling a touch faster than the plate); grain + vignette are camera/lens (screen space).

run (chunked + resumable because shell calls are capped at ~2 min):
  ../../cinematic-test/.venv/bin/python composite_test.py [--budget 100]
outputs: out/arup_01_push8s.mp4, out/contact_arup_01.jpg, out/mask_glass.png, out/frames/f###.png (check frames)
"""
import os, sys, time, glob, json, math, argparse, shutil, subprocess
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "overlays"))
import fx
ROOT = os.path.join(HERE, "..", "..", "cinematic-test")
PLATE = os.path.join(HERE, "plate", "arup_01_wide_x4v3_2560.png")   # made by ../upscale/upscale.py --model x4v3 --width 2560 --height 1440
DEPTH = os.path.join(ROOT, "depth", "arup_01_wide.png")             # Depth Anything V2 Small, 1376x768, near = high
OUT = os.path.join(HERE, "out"); SEG = os.path.join(OUT, "_seg"); os.makedirs(SEG, exist_ok=True); os.makedirs(os.path.join(OUT, "frames"), exist_ok=True)
PW, PH = 2560, 1440; W, H, FPS, DUR = 1920, 1080, 30, 8.0; N = int(FPS * DUR); CHUNK = 30
SX, OX = 1.875, 10.0                  # source(1376x768) -> plate: x*1.875-10 (cover-crop), y*1.875

# ---------------------------------------------------------------- glass mask (hand-measured on the 1376x768 still, 12 Dec)
def glass_mask():
    m = np.zeros((768, 1376), np.float32)
    # back wall: glass y 178..500, mullions ~8 px wide centred at 643, 799, 958, 1097, 1283 (column-minimum search)
    edges = [512, 643, 799, 958, 1097, 1283, 1376]
    for a, b in zip(edges[:-1], edges[1:]):
        cv2.rectangle(m, (a + (5 if a != 512 else 0), 179), (b - 5, 499 if a < 1283 else 446), 1.0, -1)
    # left wall: vertical mullions, top/bottom follow perspective lines y_top = max(0,(x-275)*.68), y_bot = 745-.47x
    panes = [(2, 110), (165, 248), (290, 343), (370, 404), (430, 448), (470, 502)]
    for a, b in panes:
        poly = np.array([[a, max(0, (a - 275) * .68) + 2], [b, max(0, (b - 275) * .68) + 2], [b, 745 - .47 * b - 3], [a, 745 - .47 * a - 3]], np.int32)
        cv2.fillPoly(m, [poly], 1.0)
    # remove foreground (man, laptop, chair, desk) using depth: glass is far (<~9000 on the back wall, <~30000 on the near left panes)
    d = cv2.imread(DEPTH, -1).astype(np.float32)
    xx = np.arange(1376)[None, :].repeat(768, 0)
    lim = np.where(xx < 510, 33000, 9500)
    fg = (d > lim).astype(np.float32)
    fg = cv2.dilate(fg, np.ones((5, 5), np.uint8))            # keep a hair off silhouettes so drops never sit on the man
    m *= 1 - fg
    m = cv2.GaussianBlur(m, (0, 0), 1.0)                       # anti-alias, not a feather: glass edges are hard
    big = cv2.resize(m, (2580, 1440), interpolation=cv2.INTER_LINEAR)[:, 10:2570]
    # zones by distance from camera (drops shrink with distance): left-wall panes A, B, C, D, E-G, back wall
    zone = np.zeros((768, 1376), np.uint8)
    for z, (a, b) in enumerate([(0, 160), (160, 290), (290, 368), (368, 428), (428, 512)]):   # 0 = nearest
        zone[:, a:b] = z
    zone[:, 512:] = 5
    zbig = cv2.resize(zone, (2580, 1440), interpolation=cv2.INTER_NEAREST)[:, 10:2570]
    return np.clip(big, 0, 1), zbig

def rain_comp(plate, hmap, mask, strength=2.0, wet=0.35, glint=0.5, edge_dark=0.55, gain=1.12):
    """Night-window rain (tuned 12 Dec after the first test read as 'pearls'): drops are lenses showing a minified, inverted,
    SHARP view of the city lights (+ a little light gathering), with dark rims (total internal reflection) and glints only where
    there is light nearby. Between drops the wet film softens the view slightly."""
    h, w = hmap.shape
    hmap = cv2.GaussianBlur(hmap, (0, 0), 0.9)          # drops sit slightly in front of the focal plane: soften edges a touch
    dx, dy, cover, gx, gy = fx.Rain.fields(hmap, strength)
    cover = cover * mask; dx *= mask; dy *= mask
    soft = cv2.GaussianBlur(plate, (0, 0), 2.2)
    base = plate * (1 - wet * mask[..., None]) + soft * (wet * mask[..., None])           # wet glass film
    xx, yy = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    ref = cv2.remap(plate, xx + dx, yy + dy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT) * gain
    gm = np.sqrt(gx * gx + gy * gy); edge = np.clip(gm / 1.2, 0, 1) * cover
    nl = np.clip(-(gx * -0.5 + gy * -0.85), 0, None); spec = np.clip(nl / 1.5, 0, 1) ** 6 * cover
    local = cv2.GaussianBlur(plate.max(2), (0, 0), 10)[..., None]
    out = base * (1 - cover[..., None]) + ref * cover[..., None]
    out = out * (1 - edge_dark * edge[..., None]) + spec[..., None] * glint * np.clip(local * 2.2, 0, 1)
    return np.clip(out, 0, 1)

def ease(u): return u * u * (3 - 2 * u)          # smoothstep

def build():
    plate = cv2.imread(PLATE).astype(np.float32)[..., ::-1] / 255.0
    mask, zone = glass_mask()
    cv2.imwrite(os.path.join(OUT, "mask_glass.png"), (mask * 255).astype(np.uint8))
    # one rain sheet per distance zone so drop size follows perspective (first test had equal drops on near and receding panes):
    # (zones, drop scale, beads per full frame, drips per full frame, refraction strength, wet film, glint, rim darkening)
    sheets = []
    for k, (zs, sc, nb, nd, st, wet, gl, ed) in enumerate([((0,), 1.5, 5200, 70, 2.2, 0.35, 0.45, 0.42),     # drips raised 12 Dec: at 18 the check crops read as static beads
                                                           ((1,), 1.25, 7000, 60, 2.1, 0.33, 0.42, 0.42),
                                                           ((2,), 0.95, 10000, 50, 2.0, 0.30, 0.40, 0.40),
                                                           ((3,), 0.72, 14000, 40, 1.8, 0.25, 0.35, 0.38),
                                                           ((4,), 0.55, 19000, 30, 1.6, 0.22, 0.30, 0.36),
                                                           ((5,), 0.45, 5200, 22, 1.4, 0.15, 0.25, 0.32)]):
        zm = np.isin(zone, zs).astype(np.float32) * mask
        ys, xs = np.where(zm > 0.01); y0, y1, x0, x1 = max(ys.min() - 24, 0), min(ys.max() + 24, PH), max(xs.min() - 24, 0), min(xs.max() + 24, PW)
        frac = (y1 - y0) * (x1 - x0) / (PW * PH)
        R = fx.Rain(T=DUR, w=int(x1 - x0), h=int(y1 - y0), scale=sc, n_beads=int(nb * frac), n_drips=max(2, int(round(nd * frac ** 0.5))), seed=11 + k)
        sheets.append(dict(R=R, box=(y0, y1, x0, x1), m=zm[y0:y1, x0:x1], st=st, wet=wet, gl=gl, ed=ed))
    dust = fx.Dust(T=12.0, w=W, h=H, n=(110, 40, 8), seed=3)
    # dust is only visible where light passes: backlit by the windows + the laptop spill
    lum = plate.mean(2); lit = cv2.GaussianBlur(lum, (0, 0), 45)
    lit = np.clip((lit - 0.06) / 0.35, 0, 1) ** 1.2
    lap = np.zeros((768, 1376), np.float32); cv2.fillPoly(lap, [np.array([[606, 474], [778, 471], [795, 578], [622, 586]], np.int32)], 1)
    lap_p = cv2.resize(lap, (2580, 1440))[:, 10:2570]
    lap_glow = cv2.GaussianBlur(lap_p, (0, 0), 90)
    sig = fx.flicker_signal(T=DUR, depth=0.035, seed=9)
    grains = fx.grain_plate(24, w=W, h=H, size=1.0, seed=77)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); dd = np.hypot((xx / W - .5) * 1.25, yy / H - .5)
    vign = (1 - 0.42 * np.clip((dd - 0.28) / 0.55, 0, 1) ** 1.6)[..., None]
    return dict(plate=plate, mask=mask, sheets=sheets, dust=dust, lit=lit, lap_p=lap_p, lap_glow=lap_glow, sig=sig, grains=grains, vign=vign)

def frame(S, i):
    t = i / FPS; u = ease(i / (N - 1))
    p = S["plate"].copy()
    # laptop screen flicker + its spill on the desk/face (scene space)
    g = float(S["sig"][i % len(S["sig"])]); p = p * (1 + (g - 1) * S["lap_p"][..., None]) ; p = p + (g - 1) * 0.6 * S["lap_glow"][..., None] * np.array([0.5, 0.8, 1.0], np.float32) * 0.12
    # rain through glass only. Near glass: stronger refraction, slightly defocused behind; far glass: subtle.
    for sh in S["sheets"]:
        y0, y1, x0, x1 = sh["box"]
        p[y0:y1, x0:x1] = rain_comp(p[y0:y1, x0:x1], sh["R"].height(t), sh["m"], strength=sh["st"], wet=sh["wet"], glint=sh["gl"], edge_dark=sh["ed"])
    # camera: slow push 1.00 -> 1.085 towards the laptop/man (centre drifts from frame centre to ~ (0.56, 0.53))
    z = 1.0 + 0.085 * u; cx = PW * (0.5 + 0.06 * u); cy = PH * (0.5 + 0.03 * u)
    cw, ch = PW / z * (W / W), PH / z
    cw = min(cw, PW); ch = min(ch, PH)
    x0 = np.clip(cx - cw / 2, 0, PW - cw); y0 = np.clip(cy - ch / 2, 0, PH - ch)
    M = np.array([[W / cw, 0, -x0 * W / cw], [0, H / ch, -y0 * H / ch]], np.float32)
    f = cv2.warpAffine(p, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    # dust (mid-air): scales 30% faster than the plate for a hint of parallax, then lit by the light map
    dz = 1 + 0.11 * u; Dm = cv2.getRotationMatrix2D((W / 2, H / 2), 0, dz)
    dmap = cv2.warpAffine(S["dust"].frame(t), Dm, (W, H)); lit = cv2.warpAffine(S["lit"], M, (W, H), flags=cv2.INTER_LINEAR)
    f = 1 - (1 - f) * (1 - np.clip(dmap * (0.12 + 0.9 * lit[..., None]) * 0.55, 0, 1))
    # lens: vignette, then grain (mid-tone weighted), then a tiny highlight roll-off
    f = f * S["vign"]
    f = fx.apply_grain(f, S["grains"][i % len(S["grains"])], amount=0.26)
    f = np.where(f > 0.85, 0.85 + (f - 0.85) * 0.6, f)
    return (np.clip(f, 0, 1) * 255 + 0.5).astype(np.uint8)

def enc(path):
    return ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
            "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
            "-g", str(CHUNK), "-threads", "2", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-an", path]

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--budget", type=float, default=100); a = ap.parse_args()
    end = time.time() + a.budget; final = os.path.join(OUT, "arup_01_push8s.mp4")
    t0 = time.time(); S = build(); print(f"build {time.time()-t0:.1f}s", flush=True)
    CHECK = {0, 60, 120, 180, 239}
    for s in range(0, N, CHUNK):
        seg = os.path.join(SEG, f"seg_{s:04d}.mp4")
        if os.path.exists(seg): continue
        if time.time() > end: print("budget reached; rerun"); sys.exit(0)
        t1 = time.time(); pr = subprocess.Popen(enc(seg + ".part.mp4"), stdin=subprocess.PIPE)
        for i in range(s, min(s + CHUNK, N)):
            fr = frame(S, i); pr.stdin.write(fr.tobytes())
            if i in CHECK: cv2.imwrite(os.path.join(OUT, "frames", f"f{i:03d}.png"), fr[..., ::-1])
        pr.stdin.close(); pr.wait(); os.replace(seg + ".part.mp4", seg)
        dt = time.time() - t1; print(f"frames {s}-{min(s+CHUNK,N)-1}: {dt:.1f}s ({CHUNK/dt:.2f} fps)", flush=True)
        open(os.path.join(OUT, "timing.jsonl"), "a").write(json.dumps(dict(seg=s, seconds=round(dt, 1), fps=round(CHUNK / dt, 2))) + "\n")
    segs = sorted(glob.glob(os.path.join(SEG, "seg_*.mp4"))); lst = os.path.join(SEG, "list.txt")
    open(lst, "w").write("".join(f"file '{x}'\n" for x in segs)); tmp = "/tmp/_comp.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-movflags", "+faststart", tmp], check=True)
    shutil.move(tmp, final)
    for x in segs: os.remove(x)
    os.remove(lst)
    # contact sheet: 6 frames across the 8 s
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", final, "-vf", "select='not(mod(n\\,48))',scale=640:360,tile=3x2:padding=4", "-frames:v", "1", os.path.join(OUT, "contact_arup_01.jpg")], check=True)
    print("DONE", final)
