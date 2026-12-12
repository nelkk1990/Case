#!/usr/bin/env python3
"""Normalise every downloaded sound to 48 kHz / 24-bit WAV and write catalog.csv.
 - one-shots (<= 12 s): leading silence trimmed, peak-normalised to -1 dBFS
 - beds/ambiences/loops (> 12 s): EBU R128 two-pass loudnorm to -23 LUFS, true peak -2 dBTP
 - music: two-pass loudnorm to -16 LUFS, true peak -1 dBTP (duck under VO in the mix)
usage: python3 normalize.py      (idempotent; skips files already in norm/)
"""
import json, os, re, subprocess, csv, sys
from concurrent.futures import ThreadPoolExecutor
H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H)
EXCLUDE = {"182424": "derived from a third-party video; provenance chain unclear",
           "795292": "titled as a riser from a named commercial song; Content ID risk"}
AMB_CATS = {"roomtone_office", "server_hum", "rain_glass", "city_night", "laptop_fan", "drone"}
LABEL = {"typing": "keyboard typing", "mouse": "mouse click", "phone_buzz": "phone vibration buzz", "notify": "generic UI notification (synth, not a real phone/app sound)",
         "roomtone_office": "office room tone", "server_hum": "server room / machine hum", "rain_glass": "rain on glass / window", "city_night": "city night ambience",
         "paper": "paper / document handling", "stamp": "rubber stamp", "shutter": "camera shutter", "whoosh": "whoosh / transition", "riser": "riser / swell",
         "boom": "low boom", "impact": "impact / hit", "glitch": "digital glitch", "heartbeat": "heartbeat pulse", "tape": "packing tape", "cardboard": "cardboard box",
         "laptop_fan": "laptop / computer fan", "counter": "counter / register mechanics", "drone": "dark drone bed", "music": "music bed / cue"}

def sh(cmd): return subprocess.run(cmd, capture_output=True, text=True)
def dur(p): return float(sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).stdout.strip() or 0)

def loudnorm(src, dst, I, TP):
    r = sh(["ffmpeg", "-hide_banner", "-i", src, "-af", f"loudnorm=I={I}:TP={TP}:LRA=11:print_format=json", "-f", "null", "-"])
    j = json.loads(r.stderr[r.stderr.rfind("{"):r.stderr.rfind("}") + 1])
    af = (f"loudnorm=I={I}:TP={TP}:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}"
          f":measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=48000")
    sh(["ffmpeg", "-y", "-hide_banner", "-i", src, "-af", af, "-ar", "48000", "-c:a", "pcm_s24le", dst])
    return float(j["input_i"])

def oneshot(src, dst):
    tmp = dst + ".tmp.wav"
    sh(["ffmpeg", "-y", "-hide_banner", "-i", src, "-af", "silenceremove=start_periods=1:start_threshold=-60dB:start_silence=0.01,aresample=48000",
        "-ar", "48000", "-c:a", "pcm_s24le", tmp])
    r = sh(["ffmpeg", "-hide_banner", "-i", tmp, "-af", "volumedetect", "-f", "null", "-"])
    m = re.search(r"max_volume: ([-\d.]+) dB", r.stderr)
    if not m:   # trim removed everything (very quiet file): redo without the trim
        sh(["ffmpeg", "-y", "-hide_banner", "-i", src, "-af", "aresample=48000", "-ar", "48000", "-c:a", "pcm_s24le", tmp])
        m = re.search(r"max_volume: ([-\d.]+) dB", sh(["ffmpeg", "-hide_banner", "-i", tmp, "-af", "volumedetect", "-f", "null", "-"]).stderr)
    mx = float(m.group(1))
    sh(["ffmpeg", "-y", "-hide_banner", "-i", tmp, "-af", f"volume={-1.0 - mx}dB", "-c:a", "pcm_s24le", dst]); os.remove(tmp)
    return mx

def slug(s): return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")[:40]

rows = []
for l in open("fs_manifest.jsonl"):
    r = json.loads(l); rows.append(dict(src="raw/" + r["file"], cat=r["cat"], site="freesound", id=r["id"], title=r["title"], author=r["user"],
        page=r["page"], media=r["media"], licence="CC0 1.0 (Freesound; licence link verified on page 2026-12-11)", note=r.get("desc", ""), kind=None))
for l in open("mx_manifest.jsonl"):
    r = json.loads(l); rows.append(dict(src="raw/" + r["file"], cat=r["cat"], site="mixkit", id=r["id"], title=r["title"], author="Mixkit",
        page=r["page"], media=r["media"], licence="Mixkit Sound Effects Free License (commercial OK incl. YouTube, no credit; no standalone redistribution)", note="" if r["file"].endswith(".wav") else "only the 128k MP3 preview was downloadable", kind=None))
for l in open("music_manifest.jsonl"):
    r = json.loads(l); rows.append(dict(src="music_raw/" + r["file"], cat="music", site=r["page"].split("/")[2], id=r["file"].split(".")[0], title=r["title"], author=r["artist"],
        page=r["page"], media=r["media"], licence="CC0 1.0 (page snapshot in licences/)", note=r.get("desc", ""), kind="music"))

def work(r):
    try: return _work(r)
    except Exception as e:
        r["status"] = f"error: {e}"; return r

def _work(r):
    if r["id"] in EXCLUDE: r["status"] = "excluded: " + EXCLUDE[r["id"]]; return r
    d = dur(r["src"]); r["src_dur"] = d
    kind = r["kind"] or ("bed" if (r["cat"] in AMB_CATS or d > 12) else "oneshot"); r["kind"] = kind
    folder = "music" if kind == "music" else r["cat"]
    os.makedirs(f"norm/{folder}", exist_ok=True)
    dst = f"norm/{folder}/{r['cat']}_{r['site'][:2]}{r['id'] if kind!='music' else ''}_{slug(r['title'])}.wav".replace("__", "_")
    r["file"] = dst
    r["target"] = {"music": "-16 LUFS / -1 dBTP", "bed": "-23 LUFS / -2 dBTP", "oneshot": "peak -1 dBFS"}[kind]
    if not os.path.exists(dst):
        if kind == "music": r["measured"] = f"{loudnorm(r['src'], dst, -16, -1):.1f} LUFS in"; r["target"] = "-16 LUFS / -1 dBTP"
        elif kind == "bed": r["measured"] = f"{loudnorm(r['src'], dst, -23, -2):.1f} LUFS in"; r["target"] = "-23 LUFS / -2 dBTP"
        else: r["measured"] = f"{oneshot(r['src'], dst):.1f} dBFS peak in"; r["target"] = "peak -1 dBFS"
    r["length_s"] = round(dur(dst), 2); r["status"] = "ok"
    return r

with ThreadPoolExecutor(2) as ex: out = list(ex.map(work, rows))
with open("catalog.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["file", "category", "kind", "description", "length_s", "source_title", "author", "source_url", "media_url", "licence", "normalised_to", "status"])
    for r in sorted(out, key=lambda r: (r["cat"], r.get("file", ""))):
        desc = LABEL.get(r["cat"], r["cat"]) + " — " + r["title"] + (f". {r['note']}" if r["note"] else "")
        w.writerow([r.get("file", ""), r["cat"], r.get("kind") or "", desc[:300], r.get("length_s", ""), r["title"], r["author"], r["page"], r["media"],
                    r["licence"], r.get("target", "(already normalised)"), r["status"]])
print("catalog rows", len(out))
