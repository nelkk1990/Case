"""2.5D 'photo animation' renderer: depth-displaced camera moves + cinematic finishing, CPU only.
Each shot: still + depth map -> per-frame remap (dolly/truck/orbit), depth-of-field (rack focus),
handheld shake, then finishing: halation/bloom, chromatic aberration, vignette, film grain, letterbox,
light-leak flashes on cuts. Raw RGB is piped into ffmpeg libx264.
usage: python parallax.py out.mp4 [--nofinish]"""
import sys, time, subprocess, math, json
import numpy as np, cv2

W, H, FPS = 1920, 1080, 30
OUT = sys.argv[1] if len(sys.argv) > 1 else "out/arup_parallax_10s.mp4"
FINISH = "--nofinish" not in sys.argv
rng = np.random.default_rng(7)

def ease(t):  # ease-in-out cubic
    return 4 * t ** 3 if t < .5 else 1 - (-2 * t + 2) ** 3 / 2

def load(name, margin=1.16, thr=None):
    img = cv2.imread(f"stills/{name}.png").astype(np.float32) / 255
    d = cv2.imread(f"depth/{name}.png", cv2.IMREAD_UNCHANGED).astype(np.float32) / 65535
    mask = None
    if thr is not None:
        # two-layer mode: soft foreground matte from depth, background inpainted behind it
        mask = np.clip((d - thr + 0.03) / 0.06, 0, 1)
        hole = (cv2.dilate((mask > 0.02).astype(np.uint8), np.ones((15, 15), np.uint8)) > 0).astype(np.uint8)
        bg8 = cv2.inpaint((img * 255).astype(np.uint8), hole * 255, 9, cv2.INPAINT_TELEA).astype(np.float32) / 255
        bg8 = cv2.GaussianBlur(bg8, (0, 0), 2)
        bgimg = img * (1 - hole[..., None]) + bg8 * hole[..., None]
        dbg = np.minimum(d, thr)
    # grow foreground edges a little so the stretch lands on background, not on the subject's outline
    d = cv2.dilate(d, np.ones((7, 7), np.uint8)); d = cv2.GaussianBlur(d, (0, 0), 3)
    sw, sh = int(W * margin), int(H * margin)
    img = cv2.resize(img, (sw, sh), interpolation=cv2.INTER_LANCZOS4)
    img = cv2.filter2D(img, -1, np.array([[0, -.25, 0], [-.25, 2, -.25], [0, -.25, 0]], np.float32))  # light sharpen after upscale
    d = cv2.resize(d, (sw, sh), interpolation=cv2.INTER_LINEAR)
    if mask is not None:
        R = lambda a: cv2.resize(a, (sw, sh), interpolation=cv2.INTER_LINEAR)
        return dict(img=np.clip(img, 0, 1), d=d, bg=R(bgimg), dbg=R(dbg), mask=R(mask), fgd=float(np.median(d[d > thr])), sw=sw, sh=sh)
    return dict(img=np.clip(img, 0, 1), d=d, bg=None, sw=sw, sh=sh)

# shot list: (still, seconds, camera params as functions of eased t in [0,1])
SHOTS = [
    ("arup_01_wide", 4.0, dict(zoom=(1.00, 1.07), truck=(-38, 30), ped=(6, -4), focus=(0.62, 0.62), dof=0.35, shake=1.2, thr=0.45)),
    ("arup_02_screen", 3.0, dict(zoom=(1.02, 1.12), truck=(30, -20), ped=(0, -8), focus=(0.15, 0.30), dof=1.0, shake=1.6, thr=0.55)),
    ("arup_03_click", 3.0, dict(zoom=(1.04, 1.10), truck=(-14, 10), ped=(4, 0), focus=(0.12, 0.48), dof=1.0, shake=1.0)),
]

ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
cx, cy = W / 2, H / 2
rr = np.sqrt(((xs - cx) / cx) ** 2 + ((ys - cy) / cy) ** 2)
vign = np.clip(1 - 0.38 * np.clip(rr - 0.35, 0, None) ** 1.6, 0, 1)[..., None].astype(np.float32)
# grain pool (24 frames, cycled) at half res, upscaled -> organic clumps
grain_pool = [cv2.resize(rng.normal(0, 1, (H // 2, W // 2)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC) for _ in range(24)]
bar = int(H * (1 - 1920 / 2.39 / 1080) / 2 * 1080 / H)  # 2.39:1 letterbox bar height

def shake(t, amp, seed):
    a = sum(math.sin(t * f + seed * p) / f for f, p in ((1.3, 1.1), (2.7, 2.3), (5.1, 0.7)))
    b = sum(math.cos(t * f + seed * p) / f for f, p in ((1.7, 0.4), (3.3, 1.9), (6.2, 2.8)))
    return a * amp * 3, b * amp * 3, a * b * amp * 0.0006

def render_shot(S, p, n, fi0):
    for i in range(n):
        u = ease(i / (n - 1)); tsec = (fi0 + i) / FPS
        z = p["zoom"][0] + (p["zoom"][1] - p["zoom"][0]) * u
        tx = p["truck"][0] + (p["truck"][1] - p["truck"][0]) * u
        ty = p["ped"][0] + (p["ped"][1] - p["ped"][0]) * u
        sx, sy, rot = shake(tsec, p["shake"], fi0)
        # sample position in source for each output pixel: centre crop, zoom, rotate,
        # then parallax offset proportional to depth (near moves more)
        X = (xs - cx) / z; Y = (ys - cy) / z
        X, Y = X * math.cos(rot) - Y * math.sin(rot), X * math.sin(rot) + Y * math.cos(rot)
        X += S["sw"] / 2 + sx; Y += S["sh"] / 2 + sy
        if S["bg"] is None:
            dd = cv2.remap(S["d"], X, Y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
            px = X - tx * (dd - 0.5) * 2;  py = Y - ty * (dd - 0.5) * 2
            sharp = cv2.remap(S["img"], px, py, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        else:
            db = cv2.remap(S["dbg"], X, Y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
            bx = X - tx * (db - 0.5) * 2; by = Y - ty * (db - 0.5) * 2
            g = (S["fgd"] - 0.5) * 2
            fx = X - tx * g; fy = Y - ty * g
            bgs = cv2.remap(S["bg"], bx, by, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
            fgs = cv2.remap(S["img"], fx, fy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
            al = cv2.remap(S["mask"], fx, fy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)[..., None]
            sharp = bgs * (1 - al) + fgs * al
            dd = cv2.remap(S["d"], fx, fy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT) * al[..., 0] + db * (1 - al[..., 0])
        # depth-of-field: blur level from distance to focus plane
        f = p["focus"][0] + (p["focus"][1] - p["focus"][0]) * u
        lvl = np.clip(np.abs(dd - f) * 3 * p["dof"] * 3, 0, 2.999)
        k = lvl.astype(np.int32); a = (lvl - k)[..., None]
        # DOF stack built in output space at reduced resolution (cheap), blended by per-pixel weights
        h2 = cv2.resize(sharp, (W // 2, H // 2), interpolation=cv2.INTER_AREA)
        b1 = cv2.resize(cv2.GaussianBlur(h2, (0, 0), 1.3), (W, H))
        h4 = cv2.resize(h2, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
        b2 = cv2.resize(cv2.GaussianBlur(h4, (0, 0), 1.6), (W, H))
        b3 = cv2.resize(cv2.GaussianBlur(h4, (0, 0), 3.0), (W, H))
        fr = sharp * np.clip(1 - lvl, 0, 1)[..., None]
        for j, b in ((1, b1), (2, b2), (3, b3)):
            wj = np.clip(1 - np.abs(lvl - j), 0, 1)[..., None]
            fr += b * wj
        yield fr

def finish(fr, fi, cut_dist):
    if not FINISH: return fr
    # halation / bloom: bright areas bleed, warm-tinted
    br = np.clip(fr - 0.55, 0, 1)
    small = cv2.resize(br, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    glow = cv2.resize(cv2.GaussianBlur(small, (0, 0), 6), (W, H))
    fr = fr + glow * np.array([0.55, 0.65, 0.95], np.float32)  # BGR: warm halo
    # chromatic aberration: scale R and B slightly about centre
    M = lambda s: np.float32([[s, 0, cx * (1 - s)], [0, s, cy * (1 - s)]])
    b, g, r = cv2.split(fr)
    b = cv2.warpAffine(b, M(0.9985), (W, H), borderMode=cv2.BORDER_REFLECT)
    r = cv2.warpAffine(r, M(1.0015), (W, H), borderMode=cv2.BORDER_REFLECT)
    fr = cv2.merge([b, g, r])
    # grade: crush to Ink, teal shadows, soft contrast curve
    fr = np.clip(fr, 0, 1); fr = fr * fr * (3 - 2 * fr) * 0.35 + fr * 0.65
    fr = fr * np.array([1.04, 1.0, 0.96], np.float32) + np.array([0.022, 0.016, 0.012], np.float32)
    fr = fr * vign
    # light leak / flash around cuts
    if cut_dist < 6:
        s = (1 - cut_dist / 6) ** 2
        leak = np.clip(1 - (((xs - W * (0.85 - 0.05 * cut_dist)) / (W * .45)) ** 2 + ((ys - H * .3) / (H * .7)) ** 2), 0, 1)[..., None]
        fr = fr + leak * s * np.array([0.30, 0.22, 0.32], np.float32) * 0.7 + s * 0.05
    # film grain, stronger in mids
    lum = fr.mean(axis=2, keepdims=True)
    fr = fr + grain_pool[fi % 24][..., None] * 0.035 * (0.4 + 2.4 * lum * (1 - lum))
    fr = np.clip(fr, 0, 1)
    fr[:bar] = 0; fr[H - bar:] = 0
    return fr

def main():
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-tune", "grain", "-pix_fmt", "yuv420p", OUT], stdin=subprocess.PIPE)
    t0 = time.time(); fi = 0; times = {}
    cuts = []; acc = 0
    for _, sec, _ in SHOTS: acc += int(sec * FPS); cuts.append(acc)
    for name, sec, p in SHOTS:
        ts = time.time(); S = load(name, thr=p.get("thr")); tl = time.time() - ts
        n = int(sec * FPS)
        for fr in render_shot(S, p, n, fi):
            cd = min(abs(fi - c) for c in cuts[:-1]) if len(cuts) > 1 else 99
            out = finish(fr, fi, cd)
            ff.stdin.write((out * 255 + 0.5).astype(np.uint8).tobytes()); fi += 1
        times[name] = dict(load_s=round(tl, 1), frames=n, wall_s=round(time.time() - ts, 1))
        print(name, times[name], flush=True)
    ff.stdin.close(); ff.wait()
    tot = time.time() - t0
    res = dict(out=OUT, frames=fi, wall_s=round(tot, 1), fps=round(fi / tot, 2), finish=FINISH, shots=times)
    print(json.dumps(res)); open("bench.jsonl", "a").write(json.dumps(res) + "\n")

main()
