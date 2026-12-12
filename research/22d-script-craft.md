# 22d — Script craft for The Soft Heist: 25 rules, annotated examples, QA rubric, 16-minute template, Gemini TTS

*Written Sat 12 Dec 2026 (AEDT). It finishes the script-craft research an earlier run gathered but did not write up. It sits on top of `16` (structure), `20a` (retention timing), `21b` §2 (narrator persona and banned phrases), `13` §5–6 (voice), `09`/`22e` (legal and policy). Where this file and those disagree on **sentence-level writing**, this file wins. On structure timings, `20a` §6 still wins.*

**Tools (all free, all in the workspace):**
- `work/scriptcraft/script_lint.py`: the line-level linter, **v2 today**. It adds REVIEW flags for legal-hazard words, `--partial` for excerpts, the first-number position, but/so counts, and data-based rhythm targets. v1 is kept as `script_lint_v1_backup.py`.
- `work/scriptcraft/tts_prep.py`: **new today**. It turns a linted script into per-chapter Gemini TTS parts with style strings, and refuses to export if a digit, symbol or unknown tag would be read aloud.
- `work/scriptcraft/stats.py` → `stats.json` and `first150_stats.json`: sentence metrics for 12 reference documentaries (transcripts in `web/downloads/`).
- Reference openings: `work/scriptcraft/first150_*.txt`. Loewenstein (1994) full text: `work/scriptcraft/loew2.txt`.

**Tags:** [Data] = measured by `stats.py` on the 12 transcripts. [Src] = a source I opened (URL in §10). [Proj] = an earlier project file. [J] = my judgement.

---

## 0. The answer in ten lines

1. **Open on a dated moment and get a number or date into the first 10 words.** The fastest openings in the sample do it by word 0–2 (Hadalogy, Labubu, LEMMiNO's Cicada, Blackfiles). The slow ones make you wait 101–145 words (fern's Minecraft, MagnatesMedia). [Data]
2. **Keep sentences short and uneven, not just short.** The retention-strong narrated docs average **9.8–13.9 words** per sentence, with a standard deviation of **5.2–7.4**, **16–31%** of sentences at 6 words or fewer, and **≤8%** at 25 or more. Presenter-led LEMMiNO and MagnatesMedia run 17–21 words. That works for an established human voice and is risky for a synthetic one. [Data]
3. **Every number gets a benchmark.** NPR's audio training: numbers "require your listener to do math", "are more easily missed, misheard or forgotten". Labubu's $150,000 auction becomes "roughly $150,000 for a toy". [Src][Data]
4. **Open a gap, then keep restating it.** Loewenstein: curiosity "arises when attention becomes focused on a gap in one's knowledge", and grows as the viewer learns more. LEMMiNO asks "Who was behind it?" at 2:05 and again at 5:10 of *Cicada 3301*. [Src][Data]
5. **Link beats with *but* and *so*, never *and then*.** fern and LEMMiNO use 7–12 "but/however/yet" per 1,000 words. [Data]
6. **Grade certainty in words that match the evidence tier.** LEMMiNO: "likely, highly likely, or almost certain… whereas only three could be confirmed". We use admitted / prosecutors say / she says / we think. "Reportedly" is banned. [Data][Proj 21b §2.4]
7. **End on an echo of the first scene, then a spoken bridge.** Cold Brew: the clerk "asked the bank for one thing more, all of it". Hadalogy: "a switch on the back of a pilot's seat". [Data]
8. **Write for a voice that reads verbatim.** Gemini TTS speaks everything except its tags. No digits, symbols, brackets or abbreviations in VO lines. Use only `<short pause>`, `<long pause>`, `<breath>`, `<sigh>`. Put the style in each part's style string. [Proj 13 §6.3]
9. **The linter catches what can be counted; a human catches the rest.** A script ships at **0 linter flags, every REVIEW item cleared, and ≥85/100 on the rubric (§5) with no ⛔ fail**.
10. **The template (§6) is a scaffold, not a formula.** Rotate the skeleton, the cold-open type and the title shape every episode (`22e` §0: titles built from one formula were the most common pattern among channels cut in Nov–Dec 2026).

---

## 1. What the reference set measures (the data behind the rules)

`stats.py` split 12 transcripts into sentences on terminal punctuation. Caveat: auto-captions punctuate imperfectly, so treat ±1 word as noise.

| Video (channel) | Words | Mean words/sent. | SD | ≤6 words | ≥25 words | Qs /1k | But /1k | Hedges /1k | First number at word |
|---|---|---|---|---|---|---|---|---|---|
| Blackfiles, *Banco Rio* | 3,267 | 9.8 | 5.2 | 27% | 1% | 6.1 | 4.9 | 0.9 | **1** |
| fern, *Minecraft scammer* | 3,286 | 10.4 | 6.1 | 31% | 2% | 0.9 | 7.0 | 6.1 | 101 |
| Coffeezilla, *Deepfakes* | 6,151 | 11.4 | 10.1 | 40% | 9% | 8.6 | 9.9 | 2.6 | 25 |
| fern, *China's biggest scammer* | 4,879 | 11.6 | 5.5 | 18% | 2% | 1.8 | 8.2 | **7.4** | 9 |
| Fortune & Fall, *Labubu* (AI voice) | 2,401 | 11.8 | 7.4 | 29% | 5% | 3.7 | 3.3 | 0.8 | **2** |
| Hadalogy, *Challenger* | 2,343 | 12.3 | 6.1 | 22% | 4% | 0.9 | 3.0 | 1.3 | **0** |
| Cold Brew Files, *Crundwell* | 2,926 | 13.9 | 7.4 | 16% | 8% | 1.0 | 0.7 | 1.0 | 48 |
| LEMMiNO, *Cicada 3301* | 2,424 | 17.3 | 8.1 | 8% | 19% | 4.5 | **12.0** | 1.2 | **2** |
| Caser, *$230M* | 2,613 | 18.5 | 16.5 | 17% | 27% | 4.2 | 6.1 | 1.1 | 11 |
| BarelySociable, *MPD* | 2,936 | 19.2 | 10.3 | 11% | 27% | 2.7 | 5.1 | 5.1 | 47 (sponsor first) |
| LEMMiNO, *MH370* | 3,444 | 20.1 | 9.3 | 4% | 32% | 0.3 | 7.8 | **6.4** | 7 |
| MagnatesMedia, *Ponzi* | 4,137 | 20.7 | 9.8 | 4% | 30% | 0.5 | 11.4 | 1.5 | **145** |

**Reading it [J]:**
- **The documentary group closest to our format** (narrated, faceless or near-faceless, 2025–26 hits: Blackfiles, fern, Labubu, Hadalogy, Cold Brew) sits at mean **9.8–13.9**, SD **5.2–7.4**, short sentences **16–31%**, long ones **1–8%**. That band is our target.
- **LEMMiNO and MagnatesMedia write long** (17–21 words, ~30% at ≥25). LEMMiNO earns it with a distinctive human voice and slow, scored delivery. A synthetic voice reading 30-word sentences drifts toward the "sterile News Reader" NPR warns about.
- **Hedging tracks contested facts, not style.** The two highest are fern's China case (7.4/1k, a case still partly unproven) and *MH370* (6.4/1k, no answer exists). A settled case like Crundwell needs ~1/1k. So our hedge rate should follow the evidence tier, not a quota.
- **Questions are a tool, not a habit.** Coffeezilla (8.6/1k) is a presenter talking to camera. The narrated docs sit at 0.9–6.1. Hence our cap of 2 questions per chapter.
- **The first number arrives fast in the openings that hold.** Hadalogy (word 0: "75 seconds after launch…"), Blackfiles (word 1: "January 13th, 2006. 300 Argentine police officers…"), Labubu (word 2: "On June 10th, 2025…"), LEMMiNO's *Cicada* (word 2). MagnatesMedia's first number comes at word 145, after "Little did everyone know…" (banned), and fern's *Minecraft* at word 101, though that one opens on a live scene instead.

---

## 2. The 25 rules

Each rule gives what to do, why (with its source), and how it's checked. **L** = the linter checks it. **H** = a human checks it with the §5 rubric.

### A. The opening (0:00–0:50)

**R1. Line one is a dated, specific moment, with a number or date in the first 10 words.** A day, a place and one concrete object or action. Never background, never a greeting.
*Why:* 20a §6.1 (Prepublish: hits opened on a claim or shown result, p = 0.024). It is also the pattern in all four fastest openings in §1. *Check:* **L** (no date/time anchor in 20 words → COLD OPEN flag; first-number position reported). **H** for "specific".

**R2. Put a stakes number on screen and in the voice by ~0:25 (ideally 0:12), and benchmark it.** A number with nothing to compare it to is noise.
*Why:* 20a §6.1 line 2. NPR: listeners "can't see the numbers, so they are more easily missed, misheard or forgotten". Labubu: "1.08 million yuan. That's roughly $150,000 for a toy." *Check:* **L** (a spoken "hundred/thousand/million/billion/percent/dozen" must fall within the first 60 words). **H** for the benchmark.

**R3. The reversal comes by ~0:20, shown and not announced.** One hard turn ("The camera found a woman in Arizona."). Never "you won't believe what happened next".
*Why:* 20a §6.1 line 3; VidCC: announced twists spend the reaction early. Blackfiles: "The hostage crisis above? Pure theater. The guns? Toys." *Check:* **L** bans the announcing phrases. **H** for timing.

**R4. Open the information gap on purpose: a named question or a withheld specific by 0:35–0:45.** Name what is missing ("one login, from a city on the North Korean border"), not just that something is missing.
*Why:* Loewenstein (1994): curiosity "arises when attention becomes focused on a gap in one's knowledge". The triggers he lists include "the posing of a question", "a sequence of events with an anticipated but unknown resolution", the "violation of expectations", and "possession of information by someone else". A sworn affidavit that *knows* something is that fourth trigger. *Check:* **H**; **L** reports `?P1` timing.

**R5. Hand over the *what* early and withhold the *how*.** By 1:30 the viewer knows the scale, the people and the outcome; they stay for mechanism and motive.
*Why:* 16 §0.2 (Cold Brew states the whole case by 1:36; Labubu by 0:58). Loewenstein: curiosity *increases* with knowledge ("questions about more familiar animals evoked greater curiosity"), and is greater for "insight" problems, where one piece of information "can throw light on the entire problem". So give partial knowledge, then promise the one piece that explains it. *Check:* **H**.

**R6. The cold open is ≤45 s, 100–120 words, with no greeting, logo, sponsor or "in this video".**
*Why:* 20a §6.1 (Paddy Galloway's best intros run "under 45 seconds"); 20a hard bans. *Check:* **L** (word count and est. time; banned filler). Hook tempo may run 160–170 wpm (13 §5).

### B. Structure and momentum

**R7. Restate the core question in new words at every chapter turn.** It is the same question each time, asked differently, never the same sentence twice.
*Why:* LEMMiNO *Cicada 3301* repeats "Who was behind it?" at 2:05 and 5:10. NPR (Joyce): "Raise a question in the listener's mind… Then answer that question." 20a §6.2: the narrative question is "restated in a new form at every chapter turn". *Check:* **H** (premise-return ◆ markers); **L** caps questions at 2 per chapter, since statements re-hook better (16 §5).

**R8. Re-hook every 45–75 s and mark it.** ⟲ = micro re-hook (a new fact that changes the stakes, a "but", a dated number). ◆ = premise return to the cold-open moment. ▲ = chapter cliffhanger (a statement with a new fact, reworded every episode).
*Why:* 16 §5 (Hadalogy ~45 s, Labubu ~50 s, fern ~60 s, Cold Brew ~75 s); 20a §6.2. *Check:* **L** (RE-HOOK GAP >75 s; count printed, target 13–20 ⟲ per 16 min).

**R9. Pay Promise 1 at 40–55% and open Promise 2 in the same breath. Put the late twist at 85–92%.** Never resolve one question unless another is visibly open.
*Why:* 16 §0.3–0.4 (7 of 10 viral docs twist at 85–93%); 20a §6.2 overlap rule. *Check:* **L** (`?P1`/`!P1` timing printed as % of runtime).

**R10. Link beats with *but* and *so/therefore*, never *and then*.**
*Why:* Trey Parker and Matt Stone's "but/therefore" rule, already adopted in 04 §5.1 and 20a §6.5 #4. The data: fern 7–8 and LEMMiNO 7.8–12 "but"s per 1k words. Cold Brew's 0.7 shows chronology can work, but only with a very strong spine. *Check:* **L** (AND-THEN flag; but/so count printed). **H**: every beat answers "it moves forward because…".

**R11. Show mechanisms one hop per sentence, at the level of psychology and red flags. Never a how-to.**
*Why:* 20a §6.5 #5 (one hop, one visual); 09 A1 rule 7 and 22e §7 ("Content meant to educate viewers on how to gain unauthorized access" is red). fern's *Minecraft* opening: "He enters his credentials, username, password. Then he just needs to confirm the login on his phone. Done." That is one hop per sentence, with no tool names and no order you could copy. *Check:* **H** (⛔ in the rubric); **L** flags long sentences.

**R12. End with the echo line, then a spoken bridge, then a hard cut.** The echo restates the cold-open action as the theme. No recap, no "thanks for watching".
*Why:* 16 §0.5 and §0.11; 20a §6.5 #8 (last tenth loses 8.2 points). Cold Brew: "It ended because a clerk, filling in for her boss, asked the bank for one thing more, all of it." *Check:* **H**; **L** bans "thanks for watching".

### C. Sentences and words

**R13. Keep the rhythm short and uneven.** Body chapters: mean **10–13** words, SD **≥5**, **18–32%** at ≤6 words, **≤5%** at ≥25, and never three sentences in a row within ±2 words of each other. Cold opens run shorter (mean 6–10).
*Why:* §1 data. NPR: "Vary lengths… Your story will sound like it was generated by a radio robot" if every element is the same length. 13 §6.1: "never more than two sentences in a row of the same length". *Check:* **L** (stats against target; FLAT RHYTHM; LONG >25).

**R14. One idea per sentence, with the subject next to its verb.** No stacked dependent clauses.
*Why:* NPR (MacAdam): "our ears can only handle one fact or idea per sentence", and "keep subjects cozy with their verbs". Her example: 37 words between "Jimmy Piersall" and "died". *Check:* **L** (LONG); **H**.

**R15. Numbers are spoken words in VO, digits on screen only. No more than two big numbers per sentence. Round on air, exact on screen.**
*Why:* 13 §6.1 #4; NPR: numbers "can require your listener to do math". Gemini reads digits its own way, so we control it. *Check:* **L** (DIGIT/SYMBOL; NUMBER-DENSE ≥3 number words).

**R16. Benchmark every number that matters**: a ratio ("one in every hundred"), a per-person figure, or a familiar object.
*Why:* NPR numbers rule; Labubu ("worth more on the stock market than Mattel, Hasbro, and Sanrio combined"); 21b §2.4 #4 (say what a number *is*: "revenue generated", not "stolen"). *Check:* **H**.

**R17. Attribution comes first.** "Prosecutors say the workers were North Korean", not "The workers were North Korean, prosecutors say."
*Why:* NPR: "we never put attribution after a quote"; broadcast convention puts attribution first so the listener judges credibility while hearing the claim. *Check:* **H** (and claim log).

**R18. Certainty words must match the evidence tier, every time.**

| Tier (bug on screen) | Words we use | Words we never use for it |
|---|---|---|
| RECORD (plea, judgment, finding) | "admitted", "she pleaded guilty to", "the judge found" | "allegedly" |
| ALLEGED (indictment, affidavit, prosecutors' memo) | "prosecutors say", "the indictment alleges", "an FBI agent swore" | "she did" as fact |
| CLAIMED (her account, defence, a company) | "she says", "her lawyers wrote", "she told the judge" | "in fact" |
| INFERENCE (ours) | "we think", "it looks like", used rarely and flagged in the claim log | anything presented as fact |

*Why:* 21b §2.4; 09 A1 rules 1–2. LEMMiNO grades openly ("likely, highly likely, or almost certain… only three could be confirmed"). *Check:* **H** (⛔); **L** REVIEW flags "she knew", "allegedly" etc. for a human to clear.

**R19. Name the source; never "reportedly".** Banned: "reportedly", "experts say", "some say", "many believe", "it is said".
*Why:* NPR attribution guidance: quotes, new facts, "accusations/allegations" and "disputed or controversial information" need a named source. *Check:* **L** (BANNED).

**R20. No AI tells, filler, victim-blame or genre clichés.** The full list is in `script_lint.py` (from 13 §6.1 and 21b §2.3): "delve", "buckle up", "little did they know", "isn't just… it's", "plot twist", "in this video", "you won't believe", "shocking", "fell for", "gullible", "dark web", "mastermind", and the rest.
*Why:* 20c turn-off #7 (viewers name AI-script phrasing as the tell); 22e §0.2 (the "repetitive/generic" review wave). *Check:* **L**.

### D. People and the law

**R21. Every person gets a spoken status tag at first mention.** "Christina Chapman. Convicted. Says she never knew…" / "Charged under an alias. Presumed innocent. Still at large."
*Why:* 21b §2.2 #2; 09 A1 rule 1. *Check:* **H** (⛔).

**R22. Victims come before perpetrators' details, by initials only, and are never blamed. Perpetrators' own words appear on screen in silence (the Silence Rule) and are never voiced. Profanity is bleeped.**
*Why:* 21b §0.1 and §2.5; 22e §0.7 and §9 B (no first-person voice for any real person); 09 A1 rule 5; 22e §7 (profanity bleeped keeps ads green). *Check:* **H** (⛔); **L** bans victim-blame words.

**R23. Never name uncharged helpers. Keep anonymised companies anonymous. Add no colour the record doesn't hold.**
*Why:* 21a §7 (her two assistants: "Not charged, not named. Do not identify"); 09 A1 rule 2 (anything we add is outside the fair-report defence). *Check:* **H** (⛔).

### E. Voice

**R24. Write the VO line exactly as Gemini should say it.**
- No digits, symbols, brackets, slashes, "e.g.", "i.e." or "etc." in VO lines.
- Tags only `<short pause>`, `<long pause>`, `<breath>`, and `<sigh>` (at most once an episode).
- CAPS on at most one word per paragraph.
- Spell out anything the voice might misread ("Exhibit Ay" in the lexicon if "Exhibit A" reads as "a").

*Why:* 13 §6.3: Gemini "text is spoken verbatim except `<tags>`". *Check:* **L** (DIGIT/SYMBOL, ABBREV); `tts_prep.py` refuses to export otherwise.

**R25. Read it aloud, render it, and round-trip it.** Every chapter gets a Whisper transcription diffed against the script, with 0 unresolved proper-noun errors and WER <3%. Any line you stumble on gets rewritten.
*Why:* NPR: "If you wouldn't *say* it that way, don't *write* it that way!" and "Read the story aloud". 13 §6.4 (the round trip caught "Arup" → "Arab's" in 23 of 31 samples). *Check:* **H** + the 13 §6.8 voice QA.

---

## 3. Annotated examples

Short excerpts (≤ ~40 words each) from the reference transcripts in `web/downloads/`, quoted for analysis.

**E1. Blackfiles, *The Most Genius Bank Heist EVER*: R1, R2, R3**
> "January 13th, 2006. 300 Argentine police officers surround Banco Rio. Inside, 23 hostages lie face down… The hostage crisis above? Pure theater. The guns? Toys."
- Date at word 1, a number at word 4 (R1).
- Three concrete numbers in 15 words. Each is a picture, not a statistic (R2).
- The reversal arrives within ~20 s as two fragment questions answered in one word each (R3).
- Caveat: Blackfiles' mean is 9.8 with 6.1 questions/1k. Its rhythm is fast and choppy; we borrow the reversal, not the question rate.

**E2. Hadalogy, *Challenger*: R1, R4, R14**
> "75 seconds after launch, somebody inside Challenger reached behind the pilot's seat and flipped a switch… Who was it and how long did they have?"
- The number is word 0. The action is physical and specific: a switch, a seat.
- The named question comes at ~0:25 and is answered at 42% (16 §2.2) (R4/R9).
- Sentences average 12.3 words; subject and verb sit side by side (R14).

**E3. Fortune & Fall, *Labubu* (AI voice, 2.4M views): R2, R16**
> "…sold for 1.08 million yuan. That's roughly $150,000 for a toy. That spring, the company… was worth more on the stock market than Mattel, Hasbro, and Sanrio combined."
- Every number is immediately converted ("for a toy") or compared (three famous toy companies).
- This is the benchmark rule in its purest form, from the AI-voiced channel closest to our format.

**E4. LEMMiNO, *Cicada 3301*: R7**
> 2:05 "Who was behind it?" … 5:10 "Who was behind it?"
- The core question returns as a chapter hinge.
- We take the move, not the wording: our rule is the same question in new words each time, because 16 §0.12 and 22e warn against verbatim repetition.

**E5. LEMMiNO, *MH370*: R18**
> "Eighteen of these items were identified as either likely, highly likely, or almost certain to have originated from Flight 370, whereas only three could be confirmed."
- A four-step certainty ladder in one sentence, ending on the hard number.
- This is how we narrate the gap between "prosecutors say" and "she admitted".

**E6. Cold Brew Files, *Crundwell*: R12, R17**
> Open: "Send me over every bank statement… That's Kathy Swanson remembering a morning in the fall of 2011." Close: "It ended because a clerk, filling in for her boss, asked the bank for one thing more, all of it."
- The voice is identified straight after the tape (attribution, R17).
- The final line restates the first scene as the theme (echo, R12).

**E7. fern, *Minecraft scammer*: R11, R13**
> "He enters his credentials, username, password. Then he just needs to confirm the login on his phone. Done."
- One hop per sentence. The one-word sentence "Done." sets the rhythm.
- It shows the social-engineering *moment* without a replicable method (R11).

**E8. Counter-example, MagnatesMedia, *Ponzi*: R1, R20**
> "Little did everyone know that Ponzi's business was built on nothing but lies… This video is the untold truth of the man behind the scam."
- "Little did… know" is on our banned list.
- "This video is…" is preamble.
- The first number comes at word 145.
- Mean sentence length is 20.7. It works for a presenter brand with a big audience; for a new synthetic-voice channel it is the template of what not to do.

**E9. Counter-example, Coffeezilla, *Deepfakes*: R6**
> "Today we're investigating AI deep fakes for the scams, propaganda, and harassment that they enable. Pretty spooky, right?"
- A presenter can open on intent because the audience comes for him. We can't.
- 20a bans "in this video"-style openings for us.

**E10. Our own before/after (Chapman cold open)**
- *Before (21b draft):* "Twelve weeks later, the FBI carried more than ninety laptops out of her home."
  - It leads with the laptop shelf, which The Empty Chair's 627K-view video already owns (`work/packaging/thumb_notes.md` #13).
- *After (23):* "Security switches on the camera. [2 s silence] … The camera found a woman in Arizona."
  - The dated moment and reversal come from an exhibit no rival has shown (21a §8 #1).
  - The stakes number lands at word 60, inside R2's limit.

---

## 4. Words: the banned list, and what to say instead

| Instead of | Say | Rule |
|---|---|---|
| "reportedly", "sources say" | "Bloomberg reported", "an FBI agent swore" | R19 |
| "she knew it was North Korea" | "the judge found she knew she was helping *an* enemy of the United States" | R18, 21a §10 |
| "stole $17 million" | "the jobs brought in seventeen point one million dollars, by the IRS's estimate" | R16, 21b §2.4 #4 |
| "hackers" (for a non-hack) | "workers using borrowed or stolen identities" | 21b §2.3 |
| "funded nukes" | "prosecutors say the money benefited North Korea's government" | 21a §10 |
| "and then…" | "but…", "so…", or a new sentence that starts with the consequence | R10 |
| "In this video, we'll…" | the dated scene itself | R6 |
| "the victim fell for it" | "the company hired someone it never met", or the victim's own words | R22 |

The linter also raises **REVIEW** (not fail) on: she/he/they knew, scammer, fraudster, hacker/hacked, spy, espionage, funded, nuclear, weapons, stole, allegedly, "North Koreans". Each hit stays in the script only if the claim log shows the tier and source.

---

## 5. QA rubric (it wraps the linter)

Run in this order. **Ship only when Gate 1 is clean, Gate 2 has no ⛔ fail, and the score is ≥85/100.** File the result as `episodes/<slug>/script_qa.md`.

### Gate 1: Automated (must be clean)
```
python3 work/scriptcraft/script_lint.py episodes/<slug>/script.md           # full script
python3 work/scriptcraft/script_lint.py <excerpt>.md --partial               # excerpts only
python3 work/scriptcraft/tts_prep.py episodes/<slug>/script.md --out parts.json
```
- **0 flags**: no BANNED, DIGIT/SYMBOL, ABBREV, AND-THEN, PASSIVE, LONG, NUMBER-DENSE, QUESTIONS, FLAT RHYTHM, RE-HOOK GAP, PROMISE or COLD OPEN.
- **Every REVIEW item cleared** in the claim log with its tier and source.
- `tts_prep.py` exports without errors.
- Stats inside target (R13). Outside target is not a flag, but costs points below.

### Gate 2: Human score (100 points; ⛔ = automatic fail regardless of score)

| # | Check | Pts | Rules |
|---|---|---|---|
| 1 | Line 1 dated and specific; number/date ≤ word 10 | 5 | R1 |
| 2 | Stakes number benchmarked by 0:25 (full points by 0:12) | 5 | R2, R16 |
| 3 | Reversal by 0:20, shown not announced | 5 | R3 |
| 4 | Named gap or withheld specific by 0:45; the cold open ≤45 s and ≤120 words | 5 | R4, R6 |
| 5 | What handed over by 1:30; how withheld | 4 | R5 |
| 6 | Core question restated in new words at each chapter turn | 4 | R7 |
| 7 | 13–20 ⟲, gaps ≤75 s, ◆ every 2–3 min, 4–5 ▲ worded fresh | 6 | R8 |
| 8 | Promise 1 paid at 40–55% with Promise 2 opened; late twist at 85–92% | 6 | R9 |
| 9 | Every beat passes "moves forward because…" (but/so) | 5 | R10 |
| 10 | ⛔ Mechanisms explained, never instructed (no tool steps, no order you could follow) | 6 | R11 |
| 11 | Echo line → bridge → hard cut | 4 | R12 |
| 12 | Rhythm inside R13 targets | 4 | R13 |
| 13 | One idea per sentence; read-aloud pass with no stumbles | 4 | R14, R25 |
| 14 | Every important number benchmarked; ≤2 per sentence | 4 | R15, R16 |
| 15 | Attribution first | 3 | R17 |
| 16 | ⛔ Certainty words match tier on every claim; claim log complete | 8 | R18, R19 |
| 17 | ⛔ Status tag for every named person at first mention | 4 | R21 |
| 18 | ⛔ Victims: initials, first, unblamed; Silence Rule; profanity bleeped | 6 | R22 |
| 19 | ⛔ No uncharged helper named; anonymised companies stay anonymous; no invented colour | 6 | R23 |
| 20 | TTS-ready (tags, CAPS, lexicon entries for new names) | 3 | R24 |
| 21 | Whisper round trip: 0 proper-noun errors, WER <3% | 3 | R25 |
| | **Total** | **100** | |

### Gate 3: Packaging match
- The thumbnail's focal object is frame 1 of the cold open, in motion (20a §6.1).
- The title's promise is visible within 30 s (22e §9 E).
- The title pattern differs from the last 2 episodes.

---

## 6. Fill-in template: a 16-minute episode (~2,450 words at 155 wpm)

Copy this into `episodes/<slug>/script.md`. It is in linter markup: `##` chapters, `[SCREEN: …]`/`[SILENCE Ns]` not spoken, `<!-- -->` ignored, markers ⟲ ◆ ▲ ?P1 !P1 {R}{A}{C}{I}. Replace every `«…»`. Word budgets are ±10%. **Rotate the skeleton (16 §3 S1–S5): the chapter names below are the S5 braided default.**

```
<!-- PROMISES (write before anything else, 20a §6.5)
emotional: «tense / eye-opening, never melodramatic»
interest:  «exact case + exact mechanism»
structural:«a journey: how X happened»
P1 (opened by 0:45, paid 40–55%): «the named gap»
P2 (opened at P1 payoff, paid by the late twist/end): «the bigger question» -->

## 00:00 COLD OPEN «TYPE: dated scene / document / own words / slip»
<!-- mode: Hook · 100–120 words · 160–170 wpm · voice at 0.3 s · frame 1 = thumbnail object -->
«Month day, year (spoken).» «One concrete action, ≤10 words.» {R/A}
«Hop 2.» «Hop 3.»
[SILENCE 2s]
[SCREEN: «exhibit line, highlighted» · bug «RECORD/ALLEGED» · «SOURCE»]
«Reversal, ≤8 words, by 0:20.» ⟲
«Stakes number + benchmark (by word 60).» ⟲
«Name. Status. Their stated position.» {R} {C}
«The named gap / withheld specific.» ?P1

## 00:45 TITLE CARD
[SCREEN: FILE «nnn» · «U.S. v. NAME» · «docket no.»]

## 00:50 EXHIBIT A - «THE OFFER / THE START»   <!-- ~330 words -->
«Exhibit A. Scene, dated.» «Victim or human detail, sourced.»
«…» ⟲ (~1:20)
«Channel promise, one line: we built this from the court record.» «Soft subscribe ask, once.» (~1:30)
«…» ◆ «return to the cold-open moment, now with one new fact» (~2:15)
«…» ⟲ (~2:40)
«Cliffhanger: a statement with a new fact.» ▲ (~3:00)

## 03:00 EXHIBIT B - «THE NAMES / THE VICTIMS»   <!-- ~370 words; victims first, initials -->
«…» ⟲ (~3:45)  «…» ⟲ (~4:20)  «…» ◆ (~5:00)  «…» ▲ (~5:30)  <!-- natural mid-roll after 5:30 -->

## 05:30 EXHIBIT C - «THE MACHINE / IN THEIR OWN WORDS»   <!-- ~350 words; Silence Rule here -->
[SILENCE 3s]
[SCREEN: «their admitted words» · RECORD · ADMITTED]
«…» ⟲ (~6:00)  «…» ⟲ (~6:35)  «…» ⟲ (~7:05)  «…» ◆ (~7:25)

## 07:40 MIDPOINT - «PROMISE 1 PAID»   <!-- ~170 words; 48–55% -->
<!-- mode: Reveal -->
«The answer to P1, shown on a map/document.» !P1
«In the same breath: the bigger question.» ?P2 ⟲

## 08:50 EXHIBIT D - «WHAT THEY KNEW / THE DEFENCE»   <!-- ~300 words; steelman + defence card -->
«…» ⟲ (~9:25)  «…» ⟲ (~9:55)  «…» ⟲ (~10:20)  «…» ▲ (~10:45)  <!-- natural mid-roll -->

## 10:45 EXHIBIT E - «HOW IT ENDED / THE SLIP»   <!-- ~270 words -->
«…» ⟲ (~11:15)  «…» ⟲ (~11:40)  «…» ⟲ (~12:05)
«Late subscribe ask tied to a cliffhanger, once.» ▲ (~12:25)

## 12:30 EXHIBIT F - THE LEDGER   <!-- ~180 words; mode: Court outcome -->
«Charges, plea, sentence vs guidelines, recovered vs lost, status as of «month year».» ⟲ (~12:55) ⟲ (~13:20)

## 13:40 LATE TWIST - «THE THING THEY DIDN'T SEE COMING»   <!-- ~160 words; 85–92% -->
<!-- mode: Reveal -->
«…» ⟲ (~13:45) «…» !P2 ⟲ (~14:20)

## 14:40 THE 3 CHECKS   <!-- ~140 words; mode: The 3 Checks; general safety, country-tagged reporting -->
«For institutions…» «For you…» «For someone you love…» «Report: IC3 / ReportCyber / Action Fraud / CAFC.» ⟲ (~15:05)

## 15:35 ECHO   <!-- ~40 words -->
«Restate the cold-open action as the theme.» ◆
«Case closed. / Case still open.»

## 15:50 BRIDGE   <!-- ~25 words -->
«The shared question → the next episode by name.»
```

---

## 7. Episode claim log (how REVIEW items get cleared)

One row per factual sentence (or per number), in `episodes/<slug>/claims.csv`:
`clock, sentence, tier (R/A/C/I), source doc, page/¶, on-screen source strip, REVIEW word cleared? (y/n + why)`.
The ⛔ rubric line 16 fails if any VO sentence lacks a row.

---

## 8. Gemini TTS: writing and exporting for it

Builds on 13 §4.1 and §5–6. Gemini 3.8 Flash TTS (Preview) is pinned.

1. **Verbatim.** The model speaks everything except recognised tags (13 §6.3). So the VO line *is* the audio: no markup, digits or symbols. `tts_prep.py` enforces this.
2. **Tags we use:**
   - `<short pause>` (sentence-internal beat, before a benchmark, ~1 per 15–20 s at most)
   - `<long pause>` (chapter turns, before a reveal; prefer real edit silence for anything ≥0.8 s)
   - `<breath>` (start of a long sentence after a pause, ≤1 per 20–30 s)
   - `<sigh>` (once per episode at most; never over a victim beat)
   - Nothing else. Real silences such as the Silence Rule are `[SILENCE Ns]` cues cut in the edit, not tags (13 §6.2).
3. **Style lives in the style string, not the text.** Every part = base string (13 §5) + one scene mode (Hook / Exposition / Reconstruction / Reveal / Under the hood / Court outcome / The 3 Checks). `tts_prep.py` picks the mode from the chapter heading, or from `<!-- mode: Reveal -->` placed under it. Google's own advice: test with an empty style first; add direction only where the flat read fails (13 §6.3).
4. **One request per chapter**, never the whole episode: this avoids drift and makes retakes cheap (13 §6.2). Check each render against the 60-s reference (pitch ±1 semitone, rate ±5%, loudness ±1 LU).
5. **Stress:** CAPS on one word per paragraph at most. Note that on-screen quotes use the record's own caps ("FEDERAL PRISON"), but those are never voiced (Silence Rule).
6. **Pronunciation:** add each new proper noun to `brand/lexicon.csv` with an IPA or respelling, written `/…/` after the word for Gemini. **Episode-1 additions:**
   - Busan /buːˈsɑːn/
   - Dandong /dɑːnˈdʊŋ/
   - Seychelles /seɪˈʃɛlz/
   - Litchfield /ˈlɪtʃfiːld/
   - Haoran Xu /haʊˈrɑːn ʃuː/
   - Didenko /dɪˈdɛŋkoʊ/
   - Shenyang /ʃʌnˈjɑːŋ/
   - Yanji /jɛnˈdʒiː/
   - Abuja /əˈbuːdʒə/
   - "Exhibit A" (check that it doesn't read as the article)

   ⚠ These IPA strings are my first pass. Verify each by ear in the Whisper round trip.
7. **Tempo:** 150–160 wpm body, hooks up to 170, reveals down to 130 (13 §5). The linter estimates at 155 by default; pass `--wpm 165` for cold opens.
8. **API shape:** 13 records a per-part `style` field (`speech_metadata.style`). `tts_prep.py` writes it that way, plus `edit_silences` for the editor. ⚠ **I did not re-open Google's TTS developer guide today.** Confirm the exact request field names against https://aistudio.google.com/learn/gemini-3-8-flash-tts-developer-guide before the first paid or free render.
9. **Disclosure** is unchanged (13 §6.9, 22e §3): description line "Narration uses a synthetic voice…"; no "AI" in title or thumbnail.

---

## 9. Changes this file makes elsewhere
- `script_lint.py` v2 (today):
  - Rhythm target corrected to the measured band (mean 10–13 body, 6–10 cold open), replacing "11–14".
  - REVIEW list added.
  - `--partial` added.
  - First-number position and but/so counts added.
- 21b §3.3's cold open A leaned on the shelf photo. The Empty Chair's 627K video (f5D_FWgyF3Y) now owns that image, so 23 replaces it (see `research/23-chapman-script.md`).
- `brand/lexicon.csv` should gain the §8.6 entries (file not edited here).

## 10. Sources
- Loewenstein, G. (1994). The Psychology of Curiosity: A Review and Reinterpretation. *Psychological Bulletin* 116(1), 75–98. Local text: `work/scriptcraft/loew2.txt`. Quotes used: lines ~1147, 1163, 1522–1546, 1427–1432.
- NPR Training, MacAdam, "The journey from print to radio storytelling" (2017): https://www.npr.org/sections/npr-training/2025/05/30/g-s1-65814/the-journey-from-print-to-radio-storytelling-a-guide-for-navigating-a-new-landscape (opened 12 Dec 2026).
- NPR Training, Joyce, "Campfire tales: The essentials of writing for radio" (2016): https://www.npr.org/sections/npr-training/2025/05/31/g-s1-65875/campfire-tales-the-essentials-of-writing-for-radio (opened 12 Dec 2026).
- NPR Training, "If you want people to trust your reporting, attribute your sources" (2024): https://www.npr.org/sections/npr-training/2025/05/28/g-s1-64301/if-you-want-people-to-trust-your-reporting-attribute-your-sources. Search excerpt only, not opened; used only for the list of what needs attribution.
- Reference transcripts (12): `web/downloads/*transcript.md`. Metrics: `work/scriptcraft/stats.json`, `first150_stats.json`.
- Project files: `04` §5.1 (but/therefore), `09` A1, `13` §5–6, `16` §0, §5, §6, `20a` §6–7, `21b` §2, `22e` §7, §9.

**Gaps:**
- Sentence splits come from auto-captions, so the stats are approximate.
- I didn't verify Gemini's current request schema (§8.8).
- The Parker/Stone "but/therefore" rule is cited through 04 rather than a primary source opened today.
