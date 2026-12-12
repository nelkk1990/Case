#!/usr/bin/env python3
"""The Soft Heist - script linter (line-level QA, research/22d §5).

Usage:  python3 script_lint.py path/to/script.md [--wpm 155]

Script markup (see research/22d §6 template):
  ## 03:00 EXHIBIT B - THE NAMES      chapter heading (clock optional)
  plain lines                          spoken narration (VO)
  [SCREEN: ...] [SILENCE 3s] [CLIP: ...] [SFX ...] [NOTE ...]   not spoken
  <short pause> <long pause> <breath>  Gemini inline tags (not counted as words)
  markers anywhere in a VO line:  ⟲ re-hook · ◆ premise return · ▲ cliffhanger
                                  ?P1 ?P2 promise opened · !P1 !P2 promise paid
                                  {R} {A} {C} {I} evidence tier (record/alleged/claimed/inference)
Lines starting with '#' that are not '## ' headings, and lines inside <!-- --> are ignored.
"""
import re, sys, statistics as st

BANNED = [
 # AI-script tells (13 §6.1, 21b §2.3, 20c turn-off 7)
 "delve", "tapestry", "in today's digital landscape", "it's important to note", "buckle up",
 "let's dive in", "little did they know", "here's the kicker", "let that sink in", "plot twist",
 "game-changer", "game changer", "unprecedented", "without further ado", "a tale as old as time",
 "isn't just", "is not just", "wasn't just", "more than just", "in a world where", "stands as a testament",
 "navigate the complexities", "the stakes have never been higher", "sent shockwaves",
 # YouTube filler
 "in this video", "hey guys", "welcome back", "smash that like", "thanks for watching",
 "you won't believe", "shocking", "insane", "the truth about", "stay tuned",
 # victim-blame
 "fell for", "gullible", "should have known", "naive", "naïve", "how could anyone", "duped",
 # lazy genre cliches
 "dark web", "shadowy", "faceless hackers", "lurking", "mastermind", "evil genius",
 # weak attribution (NPR: credit the outlet instead)
 "reportedly", "experts say", "some say", "many believe", "it is said",
]
TAGS = r"<[^>]+>"
MARK = r"⟲|◆|▲|[?!]P\d|\{[RACI]\}"

def spoken(line):
    s = re.sub(TAGS, " ", line)
    s = re.sub(MARK, " ", s)
    return re.sub(r"\s+", " ", s).strip()

def main(path, wpm=155):
    raw = open(path, encoding="utf-8").read()
    raw = re.sub(r"<!--.*?-->", "", raw, flags=re.S)
    chapters, cur = [], {"title": "(start)", "lines": []}
    for ln in raw.splitlines():
        t = ln.strip()
        if not t: continue
        if t.startswith("## "):
            chapters.append(cur); cur = {"title": t[3:], "lines": []}; continue
        if t.startswith("#") or (t.startswith("[") and t.endswith("]")) or t.startswith(">"):
            continue
        cur["lines"].append(t)
    chapters.append(cur)
    chapters = [c for c in chapters if c["lines"] or c["title"] != "(start)"]

    words_so_far, issues, sents_all, events = 0, [], [], []
    for ch in chapters:
        qs = 0
        for ln in ch["lines"]:
            sp = spoken(ln)
            t_line = words_so_far / wpm * 60
            for m in re.findall(MARK, ln):
                if m.startswith("{"): continue
                events.append((t_line, m))
            for s in [x for x in re.split(r"(?<=[.!?])\s+", sp) if x.strip()]:
                n = len(s.split())
                sents_all.append(n)
                low = s.lower()
                clock = f"{int(t_line//60)}:{int(t_line%60):02d}"
                if n > 25: issues.append((clock, "LONG", f"{n} words: {s[:90]}"))
                if re.search(r"\d|[$%£€&/@#]", s): issues.append((clock, "DIGIT/SYMBOL in VO", s[:90]))
                if re.search(r"\b(e\.g\.|i\.e\.|etc\.)", low): issues.append((clock, "ABBREV", s[:90]))
                if re.search(r"\band then\b", low): issues.append((clock, "AND-THEN", s[:90]))
                if re.search(r"\b(was|were|been|being|is|are)\s+\w+ed\s+by\b", low): issues.append((clock, "PASSIVE", s[:90]))
                if s.endswith("?"): qs += 1
                for b in BANNED:
                    if re.search(r"(?<![a-z])" + re.escape(b) + r"(?![a-z])", low):
                        issues.append((clock, "BANNED", f"'{b}': {s[:80]}"))
                numwords = len(re.findall(r"\b(hundred|thousand|million|billion|percent)\b", low))
                if numwords >= 3: issues.append((clock, "NUMBER-DENSE", s[:90]))
            words_so_far += len(sp.split())
        if qs > 2: issues.append(("--", "QUESTIONS", f"{qs} questions in chapter '{ch['title']}' (max 2; prefer statements)"))

    total = words_so_far; dur = total / wpm * 60
    # rhythm: 3+ consecutive sentences within +-2 words
    for i in range(len(sents_all) - 2):
        a, b, c = sents_all[i:i+3]
        if max(a, b, c) - min(a, b, c) <= 2 and a > 6:
            issues.append(("--", "FLAT RHYTHM", f"sentences #{i+1}-{i+3} all ~{a} words")); break
    # re-hook gaps
    rh = sorted(t for t, m in events if m in ("⟲", "◆", "▲"))
    gaps = [b - a for a, b in zip([0] + rh, rh + [dur])]
    for a, g in zip([0] + rh, gaps):
        if g > 75: issues.append((f"{int(a//60)}:{int(a%60):02d}", "RE-HOOK GAP", f"{g:.0f}s without ⟲/◆/▲ (max 75s)"))
    # promises
    for p in sorted(set(re.findall(r"P\d", " ".join(m for _, m in events)))):
        o = [t for t, m in events if m == "?" + p]; y = [t for t, m in events if m == "!" + p]
        if not o: issues.append(("--", "PROMISE", f"{p} paid but never opened"))
        elif not y: issues.append(("--", "PROMISE", f"{p} opened at {o[0]:.0f}s but never paid"))
        else:
            pct = 100 * y[0] / dur
            issues.append(("--", "INFO", f"{p}: opened {o[0]:.0f}s, paid {y[0]:.0f}s = {pct:.0f}% of runtime"))
    # cold open checks on first 150 words
    first = " ".join(spoken(l) for c in chapters for l in c["lines"]).split()[:150]
    f = " ".join(first).lower()
    if not re.search(r"\b(january|february|march|april|may|june|july|august|september|october|november|december|monday|tuesday|wednesday|thursday|friday|saturday|sunday|twenty|nineteen)\b", " ".join(first[:20]).lower()):
        issues.append(("0:00", "COLD OPEN", "no date/time anchor in the first 20 words"))
    if not re.search(r"\b(hundred|thousand|million|billion|percent|dozen)\b", " ".join(first[:60]).lower()):
        issues.append(("0:00", "COLD OPEN", "no spoken number in the first 60 words"))

    print(f"# {path}\nwords {total} · est. {int(dur//60)}:{int(dur%60):02d} at {wpm} wpm · sentences {len(sents_all)}")
    if sents_all:
        print(f"sentence words: mean {st.mean(sents_all):.1f} · median {st.median(sents_all)} · sd {st.pstdev(sents_all):.1f} · "
              f"<=6w {100*sum(x<=6 for x in sents_all)/len(sents_all):.0f}% · >=25w {100*sum(x>=25 for x in sents_all)/len(sents_all):.0f}%")
        print("target (22d R10): mean 11-14 · sd >= 5.5 · <=6w 15-30% · >=25w <= 5%")
    print(f"re-hook markers {len(rh)} (target 13-20 per 16 min)")
    for clock, kind, msg in issues: print(f"[{clock:>5}] {kind:<18} {msg}")
    fails = [i for i in issues if i[1] not in ("INFO",)]
    print(f"\n{len(fails)} flags. A clean script has 0 BANNED, 0 DIGIT/SYMBOL, 0 RE-HOOK GAP, 0 PROMISE errors.")

if __name__ == "__main__":
    a = sys.argv[1:]
    w = 155
    if "--wpm" in a: w = int(a[a.index("--wpm") + 1])
    main(a[0], w)
