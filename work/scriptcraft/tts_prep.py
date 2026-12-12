#!/usr/bin/env python3
"""The Soft Heist - turn a linted script (22d §6 markup) into per-chapter TTS parts (22d §8).

Usage: python3 tts_prep.py script.md [--out parts.json]
- Drops [SCREEN]/[SFX]/[NOTE]/[CLIP] lines, markers (⟲ ◆ ▲ ?P1 !P1 {R}{A}{C}{I}) and <!-- comments -->.
- Keeps Gemini inline tags <short pause> <long pause> <breath> <sigh>; [SILENCE Ns] becomes an edit-silence cue, not text.
- One part per chapter (## heading). Style = BASE + scene mode chosen from the heading keyword or a
  '<!-- mode: Reveal -->' comment placed before the heading's first line.
- Refuses to export if any digit, symbol or unknown <tag> survives in spoken text (Gemini reads text verbatim).
The request shape for the Gemini API (where the style string goes) must be checked against Google's
current TTS developer guide before the first render; this tool only prepares the text and style strings.
"""
import re, sys, json
BASE = ("Documentary narrator, late 30s, warm low-mid register, measured and precise, conversational not "
        "announcer-y, controlled intensity, slight smile on irony, never theatrical.")
MODES = {"Hook": "lean-in, slightly quicker, clipped final words",
         "Exposition": "relaxed, explanatory, even pace",
         "Reconstruction": "hushed, present tense, tension rising",
         "Reveal": "slow, deliberate, pause before the number",
         "Under the hood": "clear, teacherly, crisp consonants",
         "Court outcome": "flat, matter-of-fact",
         "The 3 Checks": "warm, direct, reassuring"}
AUTO = [("COLD OPEN", "Hook"), ("MIDPOINT", "Reveal"), ("TWIST", "Reveal"), ("LEDGER", "Court outcome"),
        ("CHECKS", "The 3 Checks"), ("ECHO", "Reveal")]
OK_TAGS = {"<short pause>", "<long pause>", "<breath>", "<sigh>"}
MARK = r"⟲|◆|▲|[?!]P\d|\{[RACI]\}"

def main(path, out=None):
    raw = open(path, encoding="utf-8").read()
    parts, cur, mode_next, errors = [], None, None, []
    for ln in raw.splitlines():
        m = re.match(r"\s*<!--\s*mode:\s*(.+?)\s*-->", ln)
        if m: mode_next = m.group(1); continue
    raw2 = re.sub(r"<!--(?!\s*mode:).*?-->", "", raw, flags=re.S)
    for ln in raw2.splitlines():
        t = ln.strip()
        m = re.match(r"<!--\s*mode:\s*(.+?)\s*-->", t)
        if m:
            if cur: cur["mode"] = m.group(1)
            continue
        if not t: continue
        if t.startswith("## "):
            title = t[3:]; mode = next((v for k, v in AUTO if k in title.upper()), "Exposition")
            cur = {"chapter": title, "mode": mode, "lines": [], "silences": []}; parts.append(cur); continue
        if t.startswith("#") or t.startswith(">"): continue
        s = re.match(r"\[SILENCE (\d+(?:\.\d+)?)s\]", t)
        if s and cur: cur["silences"].append({"after_line": len(cur["lines"]), "seconds": float(s.group(1))}); continue
        if t.startswith("[") and t.endswith("]"): continue
        if cur is None: cur = {"chapter": "(start)", "mode": "Exposition", "lines": [], "silences": []}; parts.append(cur)
        sp = re.sub(MARK, " ", t); sp = re.sub(r"\s+", " ", sp).strip()
        for tag in re.findall(r"<[^>]+>", sp):
            if tag not in OK_TAGS: errors.append(f"unknown tag {tag} in: {sp[:60]}")
        if re.search(r"\d|[$%£€&/@#\[\]{}]", re.sub(r"<[^>]+>", "", sp)): errors.append(f"digit/symbol in: {sp[:60]}")
        cur["lines"].append(sp)
    if errors:
        print("NOT EXPORTED:"); [print(" -", e) for e in errors]; sys.exit(1)
    payload = [{"chapter": p["chapter"], "text": " ".join(p["lines"]),
                "speech_metadata": {"style": BASE + " Scene: " + MODES.get(p["mode"], p["mode"]) + "."},
                "edit_silences": p["silences"]} for p in parts if p["lines"]]
    js = json.dumps(payload, indent=1, ensure_ascii=False)
    if out: open(out, "w", encoding="utf-8").write(js); print(f"wrote {len(payload)} parts to {out}")
    else: print(js)

if __name__ == "__main__":
    a = sys.argv[1:]; main(a[0], a[a.index("--out") + 1] if "--out" in a else None)
