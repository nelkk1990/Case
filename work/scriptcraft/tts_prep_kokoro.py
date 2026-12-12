#!/usr/bin/env python3
"""The Soft Heist - turn a linted script (22d §6 markup) into per-chapter KOKORO TTS parts.

Adapted from tts_prep.py (Gemini) on 12 Dec 2026, after the owner chose the local Kokoro-82M voice
`am_michael`. Kokoro differs from Gemini in three ways this tool handles:
  1. No style prompt  -> each scene mode maps to a speed (MODE_SPEED) instead of a style string.
  2. No inline tags   -> <short pause>/<long pause>/<breath>/<sigh> become real silence between segments.
  3. espeak G2P       -> proper nouns are respelled, or given exact IPA, from kokoro_lexicon.json
                         (on-screen text keeps the real spelling; only the audio changes).

Usage: python3 tts_prep_kokoro.py script.md --out parts.json [--voice am_michael] [--base-speed 1.04]
Render: python3 render_kokoro.py parts.json --outdir DIR [--chapter N]

Same refusals as tts_prep.py: no export if a digit, symbol or unknown <tag> would reach the voice.
"""
import re, sys, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
OK_TAGS = {"<short pause>": 0.30, "<long pause>": 0.80, "<breath>": 0.25, "<sigh>": 0.50}
SENTENCE_GAP = 0.28   # same gap as the Nov 2026 Kokoro bake-off (work/voice/t_kokoro.py)
LINE_GAP = 0.34       # end of a script line (a beat) gets a little more air
CHAPTER_TAIL = 0.80
MARK = r"⟲|◆|▲|[?!]P\d|\{[RACI]\}"
# Scene modes (22d §8.3 / 13 §5) mapped to Kokoro speed multipliers on top of the base speed.
MODE_SPEED = {"Hook": 1.02, "Exposition": 1.00, "Reconstruction": 0.98, "Reveal": 0.95,
              "Under the hood": 1.00, "Court outcome": 0.98, "The 3 Checks": 0.97}
AUTO = [("COLD OPEN", "Hook"), ("MIDPOINT", "Reveal"), ("TWIST", "Reveal"), ("LEDGER", "Court outcome"),
        ("CHECKS", "The 3 Checks"), ("ECHO", "Reveal")]

def load_lexicon(path):
    lex = json.load(open(path, encoding="utf-8"))
    # longest keys first so a two-word entry wins over a one-word one
    return {"respell": sorted(lex.get("respell", {}).items(), key=lambda kv: -len(kv[0])),
            "ipa": lex.get("ipa", {})}

def respell(text, lex):
    for k, v in lex["respell"]:
        text = re.sub(r"(?<![A-Za-z])" + re.escape(k) + r"(?![A-Za-z])", v, text)
    return text

def segments(line, lex, errors):
    """Split one VO line into [(text, pause_after_s)] at tags and sentence ends."""
    out = []
    script_line = line
    line = respell(line, lex)
    # an initial mid-sentence ("Dong C. landed") must not end the sentence for the splitter
    line = re.sub(r"(?<![A-Za-z])([A-Z])\.(?=\s+[a-z])", r"\1", line)
    pieces = re.split(r"(<[^>]+>)", line)
    buf = ""
    for p in pieces:
        if p.startswith("<") and p.endswith(">"):
            if p not in OK_TAGS:
                errors.append(f"unknown tag {p} in: {line[:60]}"); continue
            if buf.strip():
                for s in [x for x in re.split(r"(?<=[.!?])\s+", buf.strip()) if x]:
                    out.append([s, SENTENCE_GAP])
                out[-1][1] = OK_TAGS[p]
            buf = ""
        else:
            buf += p
    if buf.strip():
        for s in [x for x in re.split(r"(?<=[.!?])\s+", buf.strip()) if x]:
            out.append([s, SENTENCE_GAP])
    if out: out[-1][1] = max(out[-1][1], LINE_GAP)
    res = []
    for s, gap in out:
        if re.search(r"\d|[$%£€&/@#\[\]{}]", s): errors.append(f"digit/symbol in: {s[:60]}")
        seg = {"text": s, "pause_after_s": round(gap, 2)}
        ipa = {w: v for w, v in lex["ipa"].items() if re.search(r"(?<![A-Za-z])" + re.escape(w) + r"(?![A-Za-z])", s)}
        if ipa: seg["ipa"] = ipa
        res.append(seg)
    return res

def main(path, out=None, voice="am_michael", base=1.04, lexpath=None):
    lex = load_lexicon(lexpath or os.path.join(HERE, "kokoro_lexicon.json"))
    raw = open(path, encoding="utf-8").read()
    raw = re.sub(r"<!--(?!\s*mode:).*?-->", "", raw, flags=re.S)
    parts, cur, errors = [], None, []
    for ln in raw.splitlines():
        t = ln.strip()
        m = re.match(r"<!--\s*mode:\s*(.+?)\s*-->", t)
        if m:
            if cur: cur["mode"] = m.group(1)
            continue
        if not t: continue
        if t.startswith("## "):
            title = t[3:]; mode = next((v for k, v in AUTO if k in title.upper()), "Exposition")
            cur = {"chapter": title, "mode": mode, "segments": [], "edit_silences": [], "words": 0}; parts.append(cur); continue
        if t.startswith("#") or t.startswith(">"): continue
        s = re.match(r"\[SILENCE (\d+(?:\.\d+)?)s\]", t)
        if s and cur:
            # real silence in the stem (the Silence Rule), also logged as an edit cue
            if cur["segments"]: cur["segments"][-1]["pause_after_s"] = float(s.group(1))
            cur["edit_silences"].append({"after_segment": len(cur["segments"]) - 1, "seconds": float(s.group(1))})
            continue
        if t.startswith("[") and t.endswith("]"): continue
        if cur is None:
            cur = {"chapter": "(start)", "mode": "Exposition", "segments": [], "edit_silences": []}; parts.append(cur)
        sp = re.sub(MARK, " ", t); sp = re.sub(r"\s+", " ", sp).strip()
        cur["segments"] += segments(sp, lex, errors)
        cur["words"] = cur.get("words", 0) + len(re.sub(r"<[^>]+>", " ", sp).split())
    if errors:
        print("NOT EXPORTED:"); [print(" -", e) for e in errors]; sys.exit(1)
    payload = []
    for p in parts:
        if not p["segments"]: continue
        p["segments"][-1]["pause_after_s"] = max(p["segments"][-1]["pause_after_s"], CHAPTER_TAIL)
        words = p["words"]
        payload.append({"chapter": p["chapter"], "mode": p["mode"], "engine": "kokoro-82m-onnx",
                        "voice": voice, "lang": "en-us",
                        "speed": round(base * MODE_SPEED.get(p["mode"], 1.0), 3),
                        "words": words, "segments": p["segments"], "edit_silences": p["edit_silences"]})
    js = json.dumps(payload, indent=1, ensure_ascii=False)
    if out:
        open(out, "w", encoding="utf-8").write(js)
        print(f"wrote {len(payload)} parts, {sum(p['words'] for p in payload)} words, "
              f"{sum(len(p['segments']) for p in payload)} segments to {out}")
    else: print(js)

if __name__ == "__main__":
    a = sys.argv[1:]
    g = lambda k, d: a[a.index(k) + 1] if k in a else d
    main(a[0], g("--out", None), g("--voice", "am_michael"), float(g("--base-speed", 1.04)), g("--lexicon", None))
