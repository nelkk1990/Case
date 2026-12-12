#!/usr/bin/env python3
"""Search Freesound (HTML, CC0 filter only), verify CC0 on each sound page, download the HQ OGG preview.
No API key needed. Output: raw/fs_<cat>_<id>.ogg and fs_manifest.jsonl (one line per file).
usage: python3 fetch_freesound.py            (runs the CATS list below; skips files already present)
"""
import re, json, html, os, sys, time, urllib.parse, subprocess
UA = "Mozilla/5.0 (X11; Linux aarch64) kit-builder"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "raw"); os.makedirs(RAW, exist_ok=True)
MAN = os.path.join(HERE, "fs_manifest.jsonl")

# category, query, min_dur, max_dur, how many to keep
CATS = [
 ("counter", "split flap", 0.2, 10, 2),
 ("counter", "flip clock", 0.2, 10, 1),
 ("counter", "tally counter", 0.1, 5, 1),
 ("typing", "keyboard typing", 5, 120, 3),
 ("typing", "laptop keyboard typing", 5, 120, 1),
 ("mouse", "mouse click", 0.1, 15, 2),
 ("phone_buzz", "phone vibrate", 0.5, 15, 2),
 ("notify", "notification synth", 0.1, 3, 2),
 ("roomtone_office", "office room tone", 30, 400, 2),
 ("server_hum", "server room", 20, 400, 2),
 ("rain_glass", "rain window", 30, 400, 2),
 ("city_night", "city night ambience", 30, 400, 2),
 ("paper", "paper slide", 0.3, 20, 2),
 ("paper", "paper handling", 0.5, 30, 2),
 ("stamp", "rubber stamp", 0.1, 6, 2),
 ("shutter", "camera shutter", 0.1, 5, 2),
 ("whoosh", "whoosh", 0.3, 4, 3),
 ("riser", "riser", 2, 15, 3),
 ("boom", "cinematic boom", 1, 12, 3),
 ("impact", "low impact", 0.5, 8, 2),
 ("glitch", "glitch", 0.1, 5, 3),
 ("heartbeat", "heartbeat", 2, 40, 2),
 ("tape", "packing tape", 0.5, 20, 2),
 ("cardboard", "cardboard box", 0.5, 20, 2),
 ("laptop_fan", "laptop fan", 10, 300, 2),
 ("counter", "mechanical counter", 0.1, 6, 2),
 ("counter", "cash register", 0.2, 5, 1),
]

def get(url):
    r = subprocess.run(["curl", "-sL", "-m", "60", "-A", UA, url], capture_output=True)
    return r.stdout.decode("utf-8", "ignore")

def search(q, sort):
    qs = urllib.parse.urlencode({"q": q, "f": 'license:"Creative Commons 0"', "s": sort})
    h = get("https://freesound.org/search/?" + qs)
    out = []
    for m in re.finditer(r'data-sound-id="(\d+)"\s+data-username="([^"]*)".*?data-mp3="([^"]+)".*?data-title="([^"]*)"\s+data-duration="([\d.]+)".*?data-num-downloads="(\d+)"', h, re.S):
        sid, user, mp3, title, dur, dl = m.groups()
        seg = h[m.end():m.end() + 3000]
        rat = re.search(r'Average rating of ([\d.]+)', seg)
        out.append(dict(id=sid, user=html.unescape(user), title=html.unescape(title), dur=float(dur), downloads=int(dl),
                        rating=float(rat.group(1)) if rat else 0.0, prev=mp3))
    return out

def verify_cc0(user, sid):
    url = f"https://freesound.org/people/{user}/sounds/{sid}/"
    h = get(url)
    ok = "publicdomain/zero" in h or "Creative Commons 0" in h
    nc = "by-nc" in h.lower()
    d = re.search(r'<meta name="description" content="([^"]*)"', h)
    return url, (ok and not nc), html.unescape(d.group(1)) if d else ""

done = set()
if os.path.exists(MAN):
    for l in open(MAN):
        done.add(json.loads(l)["id"])
only = sys.argv[1:]  # optional category filter
for cat, q, lo, hi, n in CATS:
    if only and cat not in only: continue
    pool = {}
    for s in ("Rating descending", "Downloads descending"):
        for r in search(q, s):
            pool[r["id"]] = r
        time.sleep(1)
    cand = [r for r in pool.values() if lo <= r["dur"] <= hi]
    cand.sort(key=lambda r: (r["rating"] >= 4.0, r["downloads"]), reverse=True)
    kept = 0
    for r in cand:
        if kept >= n: break
        if r["id"] in done: kept += 1; continue
        url, ok, desc = verify_cc0(r["user"], r["id"])
        if not ok:
            print("skip (licence not CC0 on page)", r["id"]); continue
        hq = r["prev"].replace("-lq.mp3", "-hq.ogg")
        fn = f"fs_{cat}_{r['id']}.ogg"
        subprocess.run(["curl", "-sL", "-m", "180", "-A", UA, "-o", os.path.join(RAW, fn), hq])
        rec = dict(file=fn, cat=cat, query=q, id=r["id"], title=r["title"], user=r["user"], dur=r["dur"],
                   downloads=r["downloads"], rating=r["rating"], page=url, licence="CC0 1.0", media=hq,
                   desc=desc[:300], fetched="2026-12-11")
        with open(MAN, "a") as f: f.write(json.dumps(rec) + "\n")
        done.add(r["id"]); kept += 1
        print(cat, r["id"], r["title"], r["dur"], r["downloads"], r["rating"])
        time.sleep(0.5)
