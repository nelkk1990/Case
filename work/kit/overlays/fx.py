"""Evidence Room overlay library (procedural, CPU, numpy + OpenCV). All generators are periodic in their loop length T,
so exported clips loop seamlessly. Every function returns float32 images in [0,1] (H, W, 3) unless noted.
Used by gen_overlays.py (exports MP4/PNG overlays) and composite_test.py (in-pipeline compositing).
Licence: our own code and output (procedural) -> no third-party rights; treat as CC0 for the channel.
"""
import math
import numpy as np, cv2

W, H, FPS = 1920, 1080, 30
TAU = 2 * math.pi

# ---------------------------------------------------------------- dust motes
class Dust:
    """Floating dust motes in three depth layers. Motion = sums of sines with whole cycles per loop -> seamless."""
    def __init__(self, T=12.0, n=(170, 70, 16), seed=3, w=W, h=H):
        self.T, self.w, self.h = T, w, h
        r = np.random.default_rng(seed); self.layers = []
        # (count, radius range px, blur sigma, alpha range, amplitude px)
        specs = [(n[0], (0.8, 1.6), 0.6, (0.25, 0.75), (10, 45)),      # far: tiny, sharp-ish
                 (n[1], (1.8, 3.2), 1.6, (0.20, 0.55), (25, 90)),      # mid
                 (n[2], (7.0, 15.0), 7.0, (0.05, 0.14), (50, 160))]    # near: out-of-focus bokeh discs
        for cnt, rr, blur, aa, amp in specs:
            P = dict(x=r.uniform(-0.05, 1.05, cnt) * w, y=r.uniform(-0.05, 1.05, cnt) * h, rad=r.uniform(*rr, cnt),
                     a=r.uniform(*aa, cnt), ax=r.uniform(*amp, cnt), ay=r.uniform(*amp, cnt) * 0.7,
                     kx=r.integers(1, 3, cnt), ky=r.integers(1, 3, cnt), px=r.uniform(0, TAU, cnt), py=r.uniform(0, TAU, cnt),
                     jk=r.integers(3, 7, cnt), jp=r.uniform(0, TAU, cnt), tk=r.integers(2, 6, cnt), tp=r.uniform(0, TAU, cnt), blur=blur)
            self.layers.append(P)

    def frame(self, t, beam=None):
        """t in seconds. beam: optional (H,W) float mask that lights the motes (dust only glows inside light)."""
        out = np.zeros((self.h, self.w), np.float32); ph = TAU * t / self.T
        for P in self.layers:
            lay = np.zeros((self.h, self.w), np.float32)
            x = P["x"] + P["ax"] * np.sin(P["kx"] * ph + P["px"]) + 4 * np.sin(P["jk"] * ph + P["jp"])
            y = P["y"] + P["ay"] * np.sin(P["ky"] * ph + P["py"]) + 3 * np.cos(P["jk"] * ph + P["jp"])
            tw = 0.55 + 0.45 * np.sin(P["tk"] * ph + P["tp"]) ** 2          # motes glint as they tumble
            for xi, yi, ri, ai in zip(x, y, P["rad"], P["a"] * tw):
                cv2.circle(lay, (int(xi * 4), int(yi * 4)), max(1, int(ri * 4)), float(ai), -1, cv2.LINE_AA, shift=2)
            out += cv2.GaussianBlur(lay, (0, 0), P["blur"])
        if beam is not None: out *= beam
        return np.repeat(out[..., None], 3, 2) * np.array([1.0, 0.97, 0.92], np.float32)   # faintly warm-white

def beam_mask(w=W, h=H, origin=(0.92, -0.05), angle=118, spread=13, soft=0.5):
    """Soft volumetric light wedge (for dust or haze) from origin (fractions) pointing at angle (deg, 0=right, 90=down)."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    ox, oy = origin[0] * w, origin[1] * h
    ang = np.degrees(np.arctan2(yy - oy, xx - ox)); d = np.abs((ang - angle + 180) % 360 - 180)
    m = np.clip(1 - d / spread, 0, 1) ** (1 + soft); dist = np.hypot(xx - ox, yy - oy) / max(w, h)
    m *= np.clip(1.2 - dist, 0, 1)
    return cv2.GaussianBlur(m, (0, 0), 25)

# ---------------------------------------------------------------- rain on glass
class Rain:
    """Raindrops on a window: static beads + drips that slide down leaving bead trails.
    Produces (a) a refraction field so drops bend whatever is behind them (the realistic way to composite) and
    (b) a highlight layer for screen-blend use on any footage."""
    def __init__(self, T=10.0, w=W, h=H, scale=1.0, n_beads=2200, n_drips=16, seed=11):
        self.T, self.w, self.h, self.s = T, w, h, scale
        r = np.random.default_rng(seed); self.r = r
        # static beads: mostly tiny, a few bigger
        rad = np.concatenate([r.uniform(0.8, 2.2, int(n_beads * 0.82)), r.uniform(2.2, 4.5, int(n_beads * 0.15)), r.uniform(4.5, 8, int(n_beads * 0.03))]) * scale
        self.beads = dict(x=r.uniform(0, w, rad.size), y=r.uniform(0, h, rad.size), r=rad, e=r.uniform(1.0, 1.35, rad.size))
        self.static_h = self._height(self.beads["x"], self.beads["y"], self.beads["r"], self.beads["e"])
        D = []
        for i in range(n_drips):
            v = r.uniform(160, 420) * scale; y0 = r.uniform(-0.05, 0.55) * h
            D.append(dict(ts=r.uniform(0, T), x0=r.uniform(0.02, 0.98) * w, y0=y0, v=v, rad=r.uniform(3.0, 6.0) * scale,
                          stut=r.uniform(0.25, 0.6), per=r.uniform(0.5, 1.3), ph1=r.uniform(0, TAU), ph2=r.uniform(0, TAU),
                          fall=(h + 40 - y0) / v, fade=r.uniform(1.6, 2.6)))
        self.drips = [d for d in D if d["fall"] + d["fade"] < T - 0.1]   # life shorter than the loop -> seamless wrap

    def _height(self, xs, ys, rs, es, canvas=None):
        """Height field of hemispherical drops (sum, clipped)."""
        hmap = np.zeros((self.h, self.w), np.float32) if canvas is None else canvas
        for x, y, rr, e in zip(xs, ys, rs, es):
            R = int(math.ceil(rr * e)) + 1; x0, y0 = int(x), int(y)
            xa, xb, ya, yb = max(x0 - R, 0), min(x0 + R + 1, self.w), max(y0 - R, 0), min(y0 + R + 1, self.h)
            if xa >= xb or ya >= yb: continue
            yy, xx = np.mgrid[ya:yb, xa:xb].astype(np.float32)
            d2 = ((xx - x) / rr) ** 2 + ((yy - y) / (rr * e)) ** 2
            hm = np.sqrt(np.clip(1 - d2, 0, 1)) * rr
            hmap[ya:yb, xa:xb] = np.maximum(hmap[ya:yb, xa:xb], hm)
        return hmap

    def _drip_pos(self, d, tau):
        y = d["y0"] + d["v"] * (tau + d["stut"] * d["per"] / TAU * np.sin(TAU * tau / d["per"] + d["ph1"]) - d["stut"] * d["per"] / TAU * np.sin(d["ph1"]))
        x = d["x0"] + 5 * self.s * np.sin(y / (37 * self.s) + d["ph2"]) + 2.5 * self.s * np.sin(y / (11 * self.s) + 2 * d["ph2"])
        return x, y

    def height(self, t):
        hmap = self.static_h.copy(); xs, ys, rs, es = [], [], [], []
        for d in self.drips:
            tau = (t - d["ts"]) % self.T
            life = d["fall"] + d["fade"]
            if tau > life: continue
            tf = min(tau, d["fall"]); age_fade = 1.0 if tau <= d["fall"] else 1 - (tau - d["fall"]) / d["fade"]
            # trail: beads left behind along the path (older parts thinner), fading after the head leaves
            n = int(tf * 14) + 1
            for k in range(n):
                tk = tf * k / max(n, 1)
                x, y = self._drip_pos(d, tk)
                frac = (tf - tk) / max(tf, 1e-3)
                rr = d["rad"] * (0.28 + 0.12 * math.sin(k * 2.3)) * (1 - 0.4 * frac) * age_fade
                if rr > 0.5: xs.append(x); ys.append(y); rs.append(rr); es.append(1.3)
            if tau <= d["fall"]:
                x, y = self._drip_pos(d, tau)
                xs += [x, x]; ys += [y, y - d["rad"] * 0.9]; rs += [d["rad"], d["rad"] * 0.7]; es += [1.25, 1.6]
        if xs: self._height(np.array(xs), np.array(ys), np.array(rs), np.array(es), hmap)
        return hmap

    @staticmethod
    def fields(hmap, strength=2.2):
        """Height field -> refraction offsets (dx, dy) and coverage mask."""
        gx = cv2.Sobel(hmap, cv2.CV_32F, 1, 0, ksize=3) / 8; gy = cv2.Sobel(hmap, cv2.CV_32F, 0, 1, ksize=3) / 8
        cover = np.clip(hmap * 1.5, 0, 1)
        return -gx * strength * 6, -gy * strength * 6, cover, gx, gy

    @staticmethod
    def composite(plate, hmap, mask=None, strength=2.2, blur_behind=2.0, hl=0.55, light=(-0.6, -0.8)):
        """Refract `plate` (float RGB) through the drops in hmap; `mask` limits the effect to glass areas."""
        h, w = hmap.shape
        dx, dy, cover, gx, gy = Rain.fields(hmap, strength)
        if mask is not None: cover = cover * mask; dx *= mask; dy *= mask
        xx, yy = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
        behind = cv2.GaussianBlur(plate, (0, 0), blur_behind) if blur_behind > 0 else plate
        ref = cv2.remap(behind, xx + dx, yy + dy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        # drops are slightly darker at their lower rim and catch a specular glint from the light direction
        lx, ly = light; nl = np.clip(-(gx * lx + gy * ly), 0, None)
        spec = (nl ** 3) * cover; rim = np.clip(gy, 0, None) * cover
        local = cv2.GaussianBlur(plate.mean(2), (0, 0), 6)[..., None]            # glints scale with nearby light
        out = plate * (1 - cover[..., None]) + ref * cover[..., None]
        out = out * (1 - 0.25 * rim[..., None]) + spec[..., None] * hl * (0.25 + 2.5 * local)
        return np.clip(out, 0, 1)

    def highlights(self, t, base=0.06):
        """Screen-blend overlay version (no plate available): glints + faint body on black."""
        hmap = self.height(t); dx, dy, cover, gx, gy = Rain.fields(hmap)
        nl = np.clip(-(gx * -0.6 + gy * -0.8), 0, None)
        v = cover * base + (nl ** 3) * cover * 0.9 + np.clip(gy, 0, None) * cover * 0.05
        v = cv2.GaussianBlur(v, (0, 0), 0.6)
        return np.repeat(np.clip(v, 0, 1)[..., None], 3, 2) * np.array([0.92, 0.97, 1.0], np.float32)

# ---------------------------------------------------------------- screen flicker / light wrap
def flicker_signal(T=6.0, fps=FPS, seed=5, depth=0.06):
    """Per-frame brightness multiplier (~1.0) for a monitor: slow breathing + irregular shimmer + 2 short dips. Periodic in T."""
    r = np.random.default_rng(seed); n = int(T * fps); t = np.arange(n) / n
    s = np.zeros(n)
    for k, a in [(1, .25), (3, .2), (7, .15), (13, .12), (29, .1), (47, .08)]:
        s += a * np.sin(TAU * k * t + r.uniform(0, TAU))
    s = s / np.abs(s).max() * depth
    for c in r.uniform(0.1, 0.9, 2):                       # brief content-change dips
        d = np.minimum(np.abs(t - c), 1 - np.abs(t - c)); s -= 0.12 * np.exp(-(d * n / 1.5) ** 2)
    return (1 + s).astype(np.float32)

def light_wrap(frame, src_mask, strength=0.35, radius=40, tint=(0.75, 0.95, 1.0)):
    """Spill a bright source (screen) over its surroundings: blur the source's light outward and screen-add it."""
    src = frame * src_mask[..., None]
    glow = cv2.GaussianBlur(src, (0, 0), radius) * strength * np.array(tint, np.float32)
    return 1 - (1 - frame) * (1 - np.clip(glow, 0, 1))

def screen_glow_frame(gain, w=W, h=H, centre=(0.5, 0.5), size=0.42, tint=(0.62, 0.86, 1.0)):
    """Generic exported overlay: soft cool monitor glow whose brightness follows `gain`."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.hypot((xx / w - centre[0]) * w / h, yy / h - centre[1]) / size
    g = np.exp(-d ** 2 * 2.2) * 0.55 * gain
    return np.repeat(g[..., None], 3, 2) * np.array(tint, np.float32)

# ---------------------------------------------------------------- film grain
def grain_plate(n=48, w=W, h=H, size=1.0, seed=21):
    """Luma grain frames centred on 0.5 (for overlay / soft-light blend). size ~1 = 35 mm-ish, 2 = 16 mm-ish."""
    r = np.random.default_rng(seed); out = []
    for i in range(n):
        sw, sh = int(w / size), int(h / size)
        g = r.standard_normal((sh, sw)).astype(np.float32)
        g = cv2.GaussianBlur(g, (0, 0), 0.55)
        if size != 1.0: g = cv2.resize(g, (w, h), interpolation=cv2.INTER_CUBIC)
        g = g / (g.std() + 1e-6) * 0.085
        out.append(np.clip(0.5 + g, 0, 1))
    return out

def apply_grain(frame, g, amount=1.0):
    """Mid-tone weighted grain (less in deep blacks/whites, like film)."""
    l = frame.mean(2, keepdims=True); wgt = 4 * l * (1 - l) * 0.8 + 0.2
    return np.clip(frame + (g[..., None] - 0.5) * amount * wgt, 0, 1)

# ---------------------------------------------------------------- light leaks
def leak_frame(t, T=10.0, w=W, h=H, palette="cool", seed=8):
    r = np.random.default_rng(seed); lw, lh = 384, 216; img = np.zeros((lh, lw, 3), np.float32)
    cols = {"cool": [(0.55, 0.8, 1.0), (0.85, 0.95, 1.0), (0.35, 0.6, 0.75)],
            "red": [(0.9, 0.29, 0.30), (1.0, 0.55, 0.5), (0.55, 0.15, 0.2)]}[palette]
    ph = TAU * t / T; yy, xx = np.mgrid[0:lh, 0:lw].astype(np.float32)
    for i in range(5):
        cx = (r.uniform(-0.1, 0.3) if i % 2 == 0 else r.uniform(0.7, 1.1)) * lw + 40 * math.sin(ph * r.integers(1, 3) + r.uniform(0, TAU))
        cy = r.uniform(0.0, 1.0) * lh + 30 * math.cos(ph + r.uniform(0, TAU))
        sx, sy = r.uniform(40, 110), r.uniform(60, 160)
        a = (0.5 + 0.5 * math.sin(ph * r.integers(1, 3) + r.uniform(0, TAU))) * r.uniform(0.25, 0.6)
        img += np.exp(-(((xx - cx) / sx) ** 2 + ((yy - cy) / sy) ** 2))[..., None] * np.array(cols[i % 3], np.float32) * a
    img = cv2.GaussianBlur(img, (0, 0), 6)
    return np.clip(cv2.resize(img, (w, h), interpolation=cv2.INTER_CUBIC), 0, 1)

# ---------------------------------------------------------------- lens dirt
def lens_dirt(w=W, h=H, seed=4):
    """Static dirt/smudge plate (grey, 0..1). Use: frame += blur(highlights(frame)) * dirt * k (see apply_lens_dirt)."""
    r = np.random.default_rng(seed); d = np.zeros((h, w), np.float32)
    specks = np.zeros((h, w), np.float32)
    for _ in range(700):
        cv2.circle(specks, (int(r.uniform(0, w)), int(r.uniform(0, h))), int(r.uniform(1, 4)), float(r.uniform(0.2, 0.8)), -1, cv2.LINE_AA)
    d += cv2.GaussianBlur(specks, (0, 0), 1.2) * 0.6
    big = np.zeros((h, w), np.float32)
    for _ in range(60):
        cv2.circle(big, (int(r.uniform(0, w)), int(r.uniform(0, h))), int(r.uniform(8, 30)), float(r.uniform(0.15, 0.45)), -1, cv2.LINE_AA)
    d += cv2.GaussianBlur(big, (0, 0), 9)
    smear = np.zeros((h, w), np.float32)                                    # greasy smudges + finger arcs
    for _ in range(9):
        cx, cy = r.uniform(0.1, 0.9) * w, r.uniform(0.1, 0.9) * h
        for k in range(int(r.uniform(6, 14))):
            ax_, ay_ = int(r.uniform(60, 220) * (1 - k / 20)), int(r.uniform(40, 160) * (1 - k / 20))
            cv2.ellipse(smear, (int(cx), int(cy)), (max(ax_, 4), max(ay_, 4)), r.uniform(0, 180), r.uniform(0, 200), r.uniform(200, 360), float(r.uniform(0.15, 0.4)), int(r.uniform(2, 5)), cv2.LINE_AA)
    noise = cv2.GaussianBlur(r.random((h // 8, w // 8)).astype(np.float32), (0, 0), 2)
    noise = cv2.resize(noise, (w, h)); noise = (noise - noise.min()) / (np.ptp(noise) + 1e-6)
    d += cv2.GaussianBlur(smear, (0, 0), 5) * noise * 1.2
    for _ in range(3):                                                    # out-of-focus hairs
        pts = [(r.uniform(0, w), r.uniform(0, h))]
        ang = r.uniform(0, TAU)
        for i in range(40):
            ang += r.normal(0, 0.15); pts.append((pts[-1][0] + 6 * math.cos(ang), pts[-1][1] + 6 * math.sin(ang)))
        hair = np.zeros((h, w), np.float32)
        cv2.polylines(hair, [np.int32(pts)], False, 0.5, 2, cv2.LINE_AA); d += cv2.GaussianBlur(hair, (0, 0), 2.5)
    d += cv2.GaussianBlur(noise, (0, 0), 30) * 0.12                       # overall haze
    return np.clip(d / max(d.max(), 1e-6), 0, 1)

def apply_lens_dirt(frame, dirt, k=0.5, thresh=0.55, radius=60):
    """Dirt only shows where light hits the lens: lights are bloomed and modulated by the dirt plate."""
    l = frame.max(2); hi = np.clip((l - thresh) / (1 - thresh), 0, 1)
    bloom = cv2.GaussianBlur(frame * hi[..., None], (0, 0), radius) * 3
    return np.clip(frame + bloom * dirt[..., None] * k, 0, 1)

# ---------------------------------------------------------------- CRT / monitor scanlines
def scanline_frame(t, T=4.0, w=W, h=H, period=3, depth=0.22, band=0.10, seed=2):
    """Multiply-blend plate (white = no change): fine scanlines + a soft rolling refresh band + slight flicker."""
    y = np.arange(h, dtype=np.float32)
    lines = 1 - depth * (0.5 - 0.5 * np.cos(TAU * y / period))
    ph = (t / T) % 1.0; by = (y / h - ph) % 1.0
    roll = 1 - band * np.exp(-((by - 0.5) / 0.06) ** 2) + 0.04 * np.exp(-((by - 0.56) / 0.02) ** 2)
    fl = 1 + 0.012 * math.sin(TAU * 5 * t / T) + 0.008 * math.sin(TAU * 13 * t / T)
    col = np.clip(lines * roll * fl, 0, 1)[:, None]
    img = np.repeat(np.repeat(col, w, 1)[..., None], 3, 2)
    # faint aperture-grille RGB stripe
    stripe = np.stack([np.where(np.arange(w) % 3 == c, 1.0, 0.94) for c in range(3)], 1).astype(np.float32)
    return img * stripe[None]
