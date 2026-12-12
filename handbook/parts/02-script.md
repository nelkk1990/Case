
# 5 · Script craft {#script-craft}

## 5.1 Targets at a glance

| Measure | Target | Pilot (Chapman, measured) |
|---|---|---|
| Runtime | 14–20 min; default 16:00 | 16:25.7 rendered |
| Spoken words | ~2,450 at 155 wpm (16 min) | 2,552 |
| Cold open | ≤45 s, 100–120 words, 160–170 wpm | v2: 44.9 s, 105 words |
| Sentence length (body) | mean **10–13** words, SD **≥5**, **18–32%** ≤6 words, **≤5%** ≥25 words | mean 10.5 · SD 5.9 · 30% · 1% |
| Sentence length (cold open) | mean **6–10** | 6.6 |
| First number or date | by word **10** (ideally word 0–2) | word 1 |
| Micro re-hooks ⟲ | **13–20**, no gap >75 s | 20 ⟲; longest gap 69 s |
| Premise returns ◆ | every 2–3 min | 7 (two gaps over 3 min: lost a point) |
| Chapter cliffhangers ▲ | 4–5, each worded fresh | 4 |
| Promise 1 paid | 40–55% of runtime, with Promise 2 opened in the same breath | 46% |
| Late twist | 85–92% | chapter at 84%, key beat at 90% |
| but/so links | ~7–12 per 1,000 words; "and then" = 0 | 7.1 per 1k; 0 |
| Questions | ≤2 per chapter | — |
| Rubric | ≥85/100, no ⛔ | 90/100 |

These numbers come from measuring 12 reference documentaries (`work/scriptcraft/stats.json`). The narrated, faceless 2025–26 hits closest to our format (Blackfiles, fern, Fortune & Fall, Hadalogy, Cold Brew Files) sit at a mean of 9.8–13.9 words per sentence. Presenter-led channels that write 17–21-word sentences (LEMMiNO, MagnatesMedia) get away with it because of a distinctive human voice; a synthetic voice reading 30-word sentences sounds like a news reader.

## 5.2 The 25 rules

**L** = the linter checks it · **H** = a human checks it with the rubric.

**A · The opening (0:00–0:50)**

| # | Rule | Check |
|---|---|---|
| R1 | Line one is a dated, specific moment: a day, a place and one concrete action, with a number or date in the first 10 words. Never background, never a greeting. | L (no date in 20 words → COLD OPEN flag) + H |
| R2 | A stakes number in the voice (and on screen) by ~0:25, ideally 0:12, and **benchmarked** ("roughly $150,000 for a toy"). | L (a spoken hundred/thousand/million/billion/percent/dozen within 60 words) + H |
| R3 | The reversal by ~0:20, shown not announced ("The camera found a woman in Arizona."). Never "you won't believe what happened next". | L bans announcing phrases + H |
| R4 | Open the information gap on purpose by 0:35–0:45: name what is missing ("one login, from a city on the North Korean border"), not just that something is missing. | H; L reports ?P1 timing |
| R5 | Hand over the **what** early and withhold the **how**. By 1:30 the viewer knows the scale, the people and the outcome; they stay for mechanism and motive. | H |
| R6 | Cold open ≤45 s and 100–120 words. No greeting, logo, sponsor or "in this video". | L |

**B · Structure and momentum**

| # | Rule | Check |
|---|---|---|
| R7 | Restate the core question in **new words** at every chapter turn. Same question, never the same sentence. | H (◆ markers); L caps questions at 2 per chapter |
| R8 | Re-hook every 45–75 s and mark it: ⟲ micro re-hook (a new fact that changes the stakes, a "but", a dated number), ◆ premise return to the cold-open moment, ▲ chapter cliffhanger (a statement with a new fact). | L (RE-HOOK GAP >75 s) |
| R9 | Pay Promise 1 at 40–55% and open Promise 2 in the same breath. Late twist at 85–92%. Never resolve one question unless another is visibly open. | L prints ?P/!P timing as % |
| R10 | Link beats with **but** and **so/therefore**, never **and then**. Every beat answers "it moves forward because…". | L (AND-THEN; counts) + H |
| R11 | Mechanisms one hop per sentence, at the level of psychology and red flags. Never a how-to. ⛔ | H |
| R12 | End with the echo line, then a spoken bridge, then a hard cut. No recap, no "thanks for watching". | H; L bans the phrase |

**C · Sentences and words**

| # | Rule | Check |
|---|---|---|
| R13 | Short and uneven rhythm (targets in 5.1); never three sentences in a row within ±2 words of each other. | L (FLAT RHYTHM, LONG >25) |
| R14 | One idea per sentence; subject next to its verb; no stacked clauses. | L (LONG) + H |
| R15 | Numbers are spoken words in the VO, digits on screen only. No more than two big numbers per sentence. Round on air, exact on screen. | L (DIGIT/SYMBOL, NUMBER-DENSE ≥3) |
| R16 | Benchmark every number that matters: a ratio, a per-person figure, a familiar object, "fifteen years of typical pay". | H |
| R17 | Attribution first. | H + claim log |
| R18 | Certainty words match the evidence tier, every time (4.2). ⛔ | H; L raises REVIEW |
| R19 | Name the source; never "reportedly", "experts say", "some say", "many believe", "it is said". | L (BANNED) |
| R20 | No AI tells, filler, victim-blame or genre clichés (5.9). | L |

**D · People and the law**

| # | Rule | Check |
|---|---|---|
| R21 | Every person gets a spoken status tag at first mention. ⛔ | H |
| R22 | Victims before perpetrators' details, initials only, never blamed. Perpetrators' own words on screen in silence (Silence Rule), never voiced. Profanity bleeped. ⛔ | H; L bans victim-blame words |
| R23 | Never name uncharged helpers; anonymised companies stay anonymous; add no colour the record doesn't hold. ⛔ | H |

**E · Voice**

| # | Rule | Check |
|---|---|---|
| R24 | Write each VO line exactly as the voice should say it: no digits, symbols, brackets, slashes, "e.g.", "i.e.", "etc."; only the four pause tags; CAPS on at most one word per paragraph; spell out anything the voice might misread. | L + `tts_prep_kokoro.py` refuses export |
| R25 | Read it aloud, render it, round-trip it: Whisper transcript diffed against the script, WER <3%, 0 unresolved proper-noun errors. Rewrite any line you stumble on. | H + voice QA |

## 5.3 Structure: five rotating skeletons

Never the same skeleton twice in a row; at least 4 different skeletons in any 5 episodes. Suggested rotation for the first 8: S1 → S4 (victim clock) → S3 → S2 → S4 (heist) → S5 → S1 → S3.

| Skeleton | Best for | Shape (% of runtime) |
|---|---|---|
| **S1 · The One Question** (from Cold Brew Files) | Embezzlement, BEC/invoice fraud, insider fraud, elder fraud caught by a teller | 0–8 discovery moment → scale → "three failures" → thesis · 8–25 who they were, how trust was built · 25–45 the mechanism, one transaction end to end · 45–55 contrast re-hook, return to discovery · 55–75 investigation → arrest · 75–88 plea, sentence, what came back · 88–96 late twist (institutions, where they are now) · 96–100 checks → echo → bridge |
| **S2 · The Detail** (from Hadalogy) | Famous breaches retold; "what investigators found in the logs" | 0–5 one tiny artefact reverses the public story → two questions · 5–15 people, then setting · 15–30 the event as the public saw it → myth correction · 30–45 method → answer Q1 · 45–70 Q2 → forensics → institutional failure · 70–85 official finding · 85–95 late new fact · 95–100 callback |
| **S3 · The Textbook Mistake** (from Fortune & Fall) | Company or platform failures, crypto collapses, a security product that made things worse | 0–6 peak → crash → eliminate the obvious → paradox · 8–20 origin · 20–40 the machine in 3 labelled layers · 40–48 steelman the decision → why it was fatal · 48–65 collapse in dated numbers → second paradox · 65–85 now · 85–97 "our view" (fenced as opinion) → 3 checks · 97–100 bridge |
| **S4 · Two Stages** (from Blackfiles + Caser) | Crypto heists, SIM-swap crews, fake-support takeovers, voice-clone calls | 0–5 present tense at the moment money moves → pre-announce the downfall · 5–10 the whole mechanism in 60 s · 10–45 three planning chapters, each ending on a double question · 45–60 minute-stamped execution · 60–75 where the money went · 75–90 the human slip · 90–100 what came back → checks → echo. **Victim-clock variant** (our core): the same skeleton from the victim's phone, "11:02 a.m., the first text". |
| **S5 · Inside the Machine** (from WSJ + fern) | Laptop farms, scam compounds, deepfake factories, any case with rich exhibits | 0–4 a real artefact that shows the deception · 4–8 voice montage of the cast (quotes on screen) → thesis and what our evidence is · 8–30 thread A, operators · 30–50 thread B, the facilitator · 50–70 thread C, the victim · 70–82 follow the money → how they got caught · 82–92 evolution and stakes · 92–100 victim now → checks → bridge |

Also rotate the **ending type** (echo line / quiet callback / open sequel / ironic line / victim's present day), the **chapter count (5–9)** and the **midpoint position (40–55%)**.

## 5.4 The 16-minute template (default S5 braided)

Copy into `episodes/<slug>/script.md`. Word budgets are ±10%. Clock times are at 155 wpm.

| Clock | Chapter | Words | Must contain |
|---|---|---|---|
| **00:00** | COLD OPEN (mode: Hook) | 100–120 | Dated moment by word 10; reversal by 0:20; stakes number by word 60; status tag; named gap `?P1` by 0:45 |
| **00:45** | TITLE CARD | — | `FILE nnn · U.S. v. NAME · docket no.`, ≤2 s, brand sting |
| **00:50** | EXHIBIT A — the offer / the start | ~330 | A scene, dated (no context dump); victim or human detail; channel promise in one line at ~1:30 plus one soft subscribe ask; ◆ ~2:15; ▲ ~3:00 |
| **03:00** | EXHIBIT B — the names / the victims | ~370 | Victims first, initials; ⟲ ~3:45, ~4:20; ◆ ~5:00; ▲ ~5:30. Natural mid-roll after 5:30 |
| **05:30** | EXHIBIT C — the machine / in their own words | ~350 | Silence Rule here (3 s); ⟲ every 30–35 s; ◆ ~7:25 |
| **07:40** | MIDPOINT (mode: Reveal) | ~170 | `!P1` answer shown on a map or document (48–55%); `?P2` in the same breath |
| **08:50** | EXHIBIT D — what they knew / the defence | ~300 | Steelman plus defence card; ▲ ~10:45 (natural mid-roll) |
| **10:45** | EXHIBIT E — how it ended / the slip | ~270 | Told honestly (if the record doesn't rank the threads, say so and order them by date); late subscribe ask tied to a cliffhanger, once |
| **12:30** | EXHIBIT F — the Ledger (mode: Court outcome) | ~180 | Charges, plea, sentence vs guidelines, recovered vs lost, "status as of month year" |
| **13:40** | LATE TWIST (mode: Reveal) | ~160 | A fact the viewer didn't see coming; `!P2` (85–92%) |
| **14:40** | THE 3 CHECKS (mode: The 3 Checks) | ~140 | For institutions / for you / for someone you love, each tied to a fact in this file; reporting lines on screen; "General safety information, not advice." |
| **15:35** | ECHO | ~40 | Restate the cold-open action as the theme; "Case closed." / "Case still open." |
| **15:50** | BRIDGE | ~25 | The shared question → the next episode by name → hard cut |

**Before writing a word**, fill the promises block at the top of the script:

```
<!-- PROMISES
emotional:  tense / eye-opening, never melodramatic
interest:   exact case + exact mechanism
structural: a journey: how X happened
P1 (opened by 0:45, paid 40–55%): the named gap
P2 (opened at P1 payoff, paid by the twist/end): the bigger question -->
```

**Reporting lines for the 3 Checks** (on screen only; the VO says "on screen now"): US **IC3** (ic3.gov) · UK **Report Fraud** (replaced Action Fraud on 4 Dec 2025 for England, Wales and NI; Scotland: Police Scotland 101) · Australia **cyber.gov.au** ("Submit a report") · Canada **CAFC**. Re-check each link per episode.

## 5.5 Cold-open rules, second by second

| Clock | Voice | Picture | Sound |
|---|---|---|---|
| 0:00.0–0:00.3 | First word lands by 0.3 s. No breath, no music lead-in | **Frame 1 = the thumbnail's focal object, already moving.** No black frame, logo or title | A diegetic sound under the first word (paper slide, notification) |
| 0:00–0:05 | Line 1: the dated, specific moment | One continuous action; camera pushes in on the key detail | Room tone and diegetic sound; music absent or near-inaudible |
| 0:05–0:12 | Line 2: stakes, with a benchmark | A cut to the human (victim or worker, labelled reconstruction) | A low pulse fades in ≥28 dB under the voice |
| 0:12–0:20 | Line 3: the reversal | Hard cut on the reversal word to the overlooked object, highlight drawn | A hit (~10 dB under the voice), then 0.5 s of music drop |
| 0:20–0:35 | Line 4: Promise 1 as a named question, and what's withheld | Tease 2–3 **real** later scenes (≤2 s each): the filing, the map, the order | The episode's mood cue establishes |
| 0:35–0:45 | Line 5: why it matters + the gap | Pull out from the detail; source line visible | Music rises 2–3 dB for 2 s, settles |
| 0:45–0:50 | Silence or one-word sting | Title card ≤2 s (optional; drop it if the edit flows better without) | Brand sting |
| 0:50 | Chapter 1 starts with a **scene**, not background | New location or screen | New cue or same bed |

**Hard bans in 0:00–0:50:** "In this video", any greeting, channel logo or intro sting, a sponsor, a subscribe ask, a static frame longer than 2 s, any number we can't source, music louder than −20 dB relative to the voice, announcing the twist.

**Mute test:** with sound off, the first 10 seconds alone must tell a viewer what the video is about (autoplay previews often play muted).

**Hook library** (rotate; never the same pattern in consecutive episodes): H1 witness at the moment of discovery · H2 one detail reverses the known story · H3 peak → crash → paradox · H4 escalating list · H5 primary audio of the crime (released court audio only) · H6 the detection test · H7 in media res, present tense, "and it's theatre" · H8 demonstrate the deception on the viewer (disclose) · H9 start at the arrest, then rewind · H10 marvel → lies (weakest; second line only) · H11 three institutional failures · H12 benchmark the number · H13 eliminate the obvious · H14 pre-announced downfall (as a second line) · H15 two questions answered at different times.

**The Chapman example.** "May the eighth, twenty twenty-three. An insurer watches a new hire's laptop." Date at word 1. The reversal ("The camera found a woman in Arizona.") lands at 0:19 after a true 2-second silence over the affidavit line. The stakes numbers come from the stipulated plea ("more than three hundred companies… at least seventeen point one million dollars"). The status tag is "Christina Chapman. Convicted." Her position and the prosecution's follow, each tiered. The gap closes the open: "It also describes one login, from a city on the North Korean border." The city is redacted on the map and defocused on the page, and is paid off at 46% ("It was in Dandong."). The full script and shot list are in Appendix A.

Earlier drafts led with the FBI photo of laptop shelves. A rival channel's 627K-view video already owns that image, so the opener moved to an exhibit no rival had shown. **Always open on material only you have.**

## 5.6 Re-hook cadence across 16 minutes

| Layer | Cadence | What counts |
|---|---|---|
| Narrative question | Opened by 0:35, answered at the twist or end | Restated in a new form at every chapter turn |
| Segment conflict | One per 40–90 s segment | A specific obstacle with an uncertain outcome, in the segment's first sentence |
| ⟲ micro re-hook | every 45–75 s (13–20 per episode) | A new fact that changes the stakes, a "but", a dated number |
| ◆ premise return | every 2–3 min (about 2:30, 5:00, 7:30, 10:30, 13:00) | One line linking back to the cold-open moment with one new fact |
| ▲ chapter cliffhanger | every 3–4 min | A **statement** with a new fact, worded differently every time |
| Promise 1 payoff + Promise 2 | 40–55% (6:30–8:30) | In the same breath |
| Late twist | 85–92% (13:40–14:45) | A fact the viewer didn't see coming |
| Overlap rule | always | Never close one question unless another is visibly open |

**Ordering rule:** never open on the weakest material even if it came first chronologically. The strongest single moment goes late (the twist); the first chapter after the cold open carries the second-strongest.

## 5.7 Midpoint, late twist, ending and bridge

- **Midpoint (40–55%).** Pay Promise 1 visibly (a map, a document), drop the music 1–2 s before, land the line dry, and open Promise 2 in the next sentence. Chapman: "It was in Dandong." (46%), then the judge's finding about what she knew becomes Promise 2 (paid at 60%).
- **Late twist (85–92%).** Something new and verified: a 2026 case using the same trick, money that never came back, a scheme that didn't close. Chapman's twist chapter, "The farm didn't close", starts at 84% and lands its key beat (a new raid in Surrey, B.C.) at 90%, attributed to Radio-Canada/CBC, occupant unnamed and uncharged.
- **Ending.** Twist → 3 Checks → **echo line** (restates the cold-open action as the theme) → "Case closed." or "Case still open." → **spoken bridge** naming the next episode → hard cut to the end screen. No recap, no outro music build, no thanks. The last tenth of a video loses about 8 points of audience when it signals "over".
- **Subscribe asks:** two at most, soft, once at ~1:30 tied to the channel promise and once at ~12:25 tied to a cliffhanger. Never in the cold open.

## 5.8 Signature phrases and narrator stance

Identity comes from structure words, not repeated scripts. Each phrase at most once per episode, except the status tag (once per person) and the Exhibit cue (once per chapter).

1. "Here's what the record says." 2. "[Name]. Convicted. Says [stated defence]." / "Charged. Presumed innocent." 3. "Exhibit [B]." 4. "In [her] own words." (then the Silence Rule) 5. "Admitted, in [her] plea." / "Alleged, and never proven." 6. "Keep that number in mind." 7. "The record goes quiet here." 8. "Nobody broke in." (brand line, once, at the mechanism reveal) 9. "That was the slip." (only when the record supports naming one slip; Chapman's doesn't, so it wasn't used) 10. "Case closed." / "Case still open."

**Gaps are content.** "The record goes quiet here. We don't know who was typing on any one laptop on any one day. Here's what we do know…" Never fill a gap with invented specifics. When sources disagree, show both on a split card.

## 5.9 Banned words and what to say instead

The linter list (`BANNED` in `script_lint.py`):

- **AI-script tells:** delve · tapestry · in today's digital landscape · it's important to note · buckle up · let's dive in · little did they know · here's the kicker · let that sink in · plot twist · game-changer · unprecedented · without further ado · a tale as old as time · isn't just / is not just / wasn't just / more than just · in a world where · stands as a testament · navigate the complexities · the stakes have never been higher · sent shockwaves
- **YouTube filler:** in this video · hey guys · welcome back · smash that like · thanks for watching · you won't believe · shocking · insane · the truth about · stay tuned
- **Victim-blame:** fell for · gullible · should have known · naive / naïve · how could anyone · duped
- **Lazy clichés:** dark web (unless literal) · shadowy · faceless hackers · lurking · mastermind · evil genius
- **Weak attribution:** reportedly · experts say · some say · many believe · it is said

**REVIEW words** (allowed only if the claim log shows the tier and source): she knew · he knew · they knew · scammer · fraudster · hacker · hacked · spy · espionage · funded · nuclear · weapons · stole · allegedly · North Koreans (as a group verb).

| Instead of | Say |
|---|---|
| "reportedly", "sources say" | "Bloomberg reported", "an FBI agent swore" |
| "she knew it was North Korea" | "the judge found she knew she was helping *an* enemy of the United States" |
| "stole $17 million" | "the jobs brought in seventeen point one million dollars, by the IRS's estimate" |
| "hackers" (for a non-hack) | "workers using borrowed or stolen identities" |
| "funded nukes" | "prosecutors say the money benefited North Korea's government" |
| "and then…" | "but…", "so…", or a new sentence starting with the consequence |
| "In this video, we'll…" | the dated scene itself |
| "the victim fell for it" | "the company hired someone it never met", or the victim's own words on screen |

Also avoid: triple adjectives, "isn't just X, it's Y" in any form, recycled transition phrases (any one phrase at most once every 4 episodes), and any wording a rival used for the same case.

## 5.10 Script markup (what the tools read)

```
## 03:00 EXHIBIT B - THE NAMES          chapter heading (clock optional)
<!-- mode: Reveal -->                    scene mode for the voice (optional; auto from heading)
Plain lines                              spoken narration
[SCREEN: ...] [SILENCE 3s] [CLIP: ...] [SFX ...] [NOTE ...] [SHOT: ...]   not spoken
<short pause> <long pause> <breath> <sigh>                                pause tags only
⟲ re-hook · ◆ premise return · ▲ cliffhanger
?P1 ?P2 promise opened · !P1 !P2 promise paid
{R} {A} {C} {I} evidence tier on every factual line
<!-- src: ECF 23 p3 ¶10 -->              source comment per line (feeds claims.csv)
```

Lines starting with `#` (other than `## ` headings), `>` and anything inside `<!-- -->` are ignored by the linter.

## 5.11 Running the linter

```
# full script at the default 155 wpm, then again at 150 wpm (slower read)
python3 work/scriptcraft/script_lint.py episodes/<slug>/script.md
python3 work/scriptcraft/script_lint.py episodes/<slug>/script.md --wpm 150
# cold open or any excerpt
python3 work/scriptcraft/script_lint.py <excerpt>.md --partial --wpm 165
```

What it reports: words, estimated runtime, sentence count; sentence mean / median / SD / % ≤6 / % ≥25 against the targets; re-hook marker count; each issue with a clock; P1/P2 timing as % of runtime; the first number's word position; but/so link density.

**Flags that must be zero:** BANNED, DIGIT/SYMBOL in VO, ABBREV, AND-THEN, PASSIVE ("was/were… -ed by"), LONG (>25 words), NUMBER-DENSE (≥3 big-number words), QUESTIONS (>2 per chapter), FLAT RHYTHM, RE-HOOK GAP (>75 s), PROMISE (opened but never paid, or paid but never opened), COLD OPEN (no date in the first 20 words, or no spoken number in the first 60).

**REVIEW items** are not failures, but each must be cleared in `claims.csv` with its tier and page. Example from the pilot: "But he found she knew she was helping some enemy of the United States." → cleared: the judge's finding, sentencing transcript p32, RECORD tier.

Run it at 165 wpm and again at 150 wpm: Kokoro's real pace varies by chapter, and gaps that pass at one speed can fail at the other.

## 5.12 The QA rubric (Gate 2, 100 points)

Ship only when **Gate 1 is clean** (0 linter flags, every REVIEW cleared, TTS export without errors), **Gate 2 has no ⛔ fail and scores ≥85**, and **Gate 3 passes**. File it as `episodes/<slug>/script_qa.md`.

| # | Check | Pts |
|---|---|---|
| 1 | Line 1 dated and specific; number or date ≤ word 10 | 5 |
| 2 | Stakes number benchmarked by 0:25 (full points by 0:12) | 5 |
| 3 | Reversal by 0:20, shown not announced | 5 |
| 4 | Named gap by 0:45; cold open ≤45 s and ≤120 words | 5 |
| 5 | What handed over by 1:30; how withheld | 4 |
| 6 | Core question restated in new words at each chapter turn | 4 |
| 7 | 13–20 ⟲, gaps ≤75 s, ◆ every 2–3 min, 4–5 ▲ worded fresh | 6 |
| 8 | Promise 1 paid at 40–55% with Promise 2 opened; twist at 85–92% | 6 |
| 9 | Every beat passes "moves forward because…" | 5 |
| 10 ⛔ | Mechanisms explained, never instructed | 6 |
| 11 | Echo line → bridge → hard cut | 4 |
| 12 | Rhythm inside the R13 band | 4 |
| 13 | One idea per sentence; read-aloud with no stumbles | 4 |
| 14 | Every important number benchmarked; ≤2 per sentence | 4 |
| 15 | Attribution first | 3 |
| 16 ⛔ | Certainty words match tier on every claim; claim log complete | 8 |
| 17 ⛔ | Status tag for every named person at first mention | 4 |
| 18 ⛔ | Victims: initials, first, unblamed; Silence Rule; profanity bleeped | 6 |
| 19 ⛔ | No uncharged helper named; anonymised companies anonymous; no invented colour | 6 |
| 20 | TTS-ready (tags, CAPS, lexicon entries for new names) | 3 |
| 21 | Whisper round trip: 0 proper-noun errors, WER <3% | 3 |
| | **Total** | **100** |

**Gate 3 — packaging match:** the thumbnail's focal object is frame 1 of the cold open, in motion; the title's promise is visible within 30 s; the title frame differs from the last two episodes.

**Also before render:** the hook (first sentence) differs from the last 3 episodes' first sentences; no phrase from the transition blacklist; read the whole script aloud once with a timer.
