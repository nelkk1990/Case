# 25 — Chapman pilot (FILE 001): full narration, 0:00–16:25, with sources, visuals, QA and Kokoro TTS parts

*Written Sat 12 Dec 2026 (AEDT). Builds on `23-chapman-script.md` (outline + 0:00–3:05), `22d` (rules, template, rubric), `21a` (facts), `21b` (Silence Rule, Evidence Status, Docket world, Justice Ledger, The Slip, 3 Checks), `22e` (policy). Nothing was published, uploaded, sent or bought. Cost A$0.*

**The script file the tools read:** `work/scriptcraft/chapman/full_script.md` (linter markup; every VO line carries its tier tag and a `src` comment; every paragraph has a `[SHOT: …]` visual note). This document quotes it in table form (§4) so the edit can follow beat by beat.

---

## 0. Result in brief

| Item | Result |
|---|---|
| Spoken words | **2,552** (whole episode; 2,080 of them new, after the 472-word first three minutes from `23`) |
| Runtime, measured | **16:25.7** in a full local render (Kokoro `am_michael`), including the 4-s title card, 16 s of Silence-Rule/victim silences and all tag pauses. Linter estimate at 165 wpm: 15:28 of speech; at 150 wpm: 17:00 |
| Linter (`script_lint.py` v2, full script, no `--partial`) | **0 flags** at 165, 150 and 145 wpm. 1 REVIEW item ("she knew"), cleared: it is the judge's finding, TR p32, RECORD tier, voiced as "he found she knew…" |
| Rhythm | mean 10.5 words · SD 5.9 · ≤6 words 30% · ≥25 words 1% (inside the R13 band) |
| Re-hooks | 20 ⟲ · 7 ◆ · 4 ▲. Longest real gap in the render: **69 s** (0:27→1:36, inside the existing Exhibit A) |
| Promises | P1 opened 0:42, paid **7:32 = 46%** ("It was in Dandong."); P2 opened 7:54, paid **9:50 = 60%** (the judge's finding) |
| Late twist | Chapter starts **13:48 (84%)**; first twist fact 13:51; Surrey B.C. beat **14:44 (90%)** |
| 22d §5 rubric | **90/100, no ⛔ fail** (scored in §7) |
| TTS | `tts_prep_kokoro.py` (new, adapted from `tts_prep.py`): 12 parts, 243 segments, exported with no errors. Whisper round trip: **WER 2.0%** (<3% target) |
| "Fifteen years of salary" | **Verified and kept**: BLS median full-time weekly earnings, Q3 2026 = $1,232 → $64,064 a year; $952,109 ÷ $64,064 = **14.9 years**. https://www.bls.gov/news.release/wkyeng.nr0.htm (opened 12 Dec 2026) |

---

## 1. Decisions and corrections made while writing

1. **Company count.** "Three hundred and nine" is spoken only once, in the cold open, as "Prosecutors say…" (DOJ/GSM figure). No other line states a company count, so nothing conflicts with the plea's "more than 300". The Didenko judge's "over 300" is not voiced.
2. **"She was at a concert" is dropped.** The FBI-interview page (GSM p15, image read today) says only that she was "on the flight there" when someone claiming to be an FBI agent phoned. The J-pop concert appears in TR p20 only as general lifestyle colour, not as where she was during the search; the concert-during-search detail is Bloomberg's [N]. The script says she was travelling/away (and that line was later trimmed to "She wasn't home"). **21a's timeline row for 26–27 Oct 2023 cites GSM p15 for the concert; that cite is wrong.**
3. **"49 laptops, phones and tablets" corrected** to the SoO's own words, "at least 49 laptops, tablets, or other computers" (SoO ¶13(k), OCR line 294).
4. **Exhibit E is "The Slip", told honestly.** The affidavit stacks threads and ranks none (21a §5), so the script says "The record goes quiet on which thread mattered most… It doesn't rank them" and orders them **by date**: the company camera (May), her own video (June), company records, the cyber-security firm's tip (Sep), the Didenko re-route (Oct). "That was the slip" (21b signature phrase 9) is **not** used, because the record doesn't support naming one slip.
5. **The 3 Checks were rebuilt to stay clear of The Empty Chair.** Its ending advises "meet people on a live video call… know exactly where their laptop is being shipped… ask questions when the address doesn't match", and closes on the new coworker who "never turns on their camera". Ours are all tied to this file's record:
   - for companies: the in-person step (fingerprints) that stopped two workers (SoO ¶16(a)–(b));
   - for you: check the income your tax office holds in your name (the victims' false tax bills, SoO ¶10);
   - for someone you love: a "job" receiving laptops or depositing others' pay is the facilitator role in this file.
6. **UK reporting line updated.** Action Fraud was replaced by **Report Fraud** on 4 Dec 2025 (England, Wales, NI; Scotland: Police Scotland 101). https://www.reportfraud.police.uk/faqs (opened 12 Dec 2026). Australia's line is shown as **cyber.gov.au** (its "Submit a report" page, opened today), not the older "ReportCyber" name. The four lines are on screen only; the VO says "on screen now".
7. **Didenko.** The prosecutor's own words, "essentially a one-stop shop" (DID-TR p26, AUSA Wasserman), and the judge's reasoning (DID-TR p29: Chapman "a US citizen who was aiding North Korea… raises… unique concerns"; "comparatively far less sophisticated") are used. The government's requested sentence for Didenko is **not** used (21a says 102 months; the transcript shows other figures discussed; unresolved).
8. **Jeenie payroll beat** is narrated as "still being paid until November twenty-second, twenty twenty-three": ECF 47-3 p1 (employment 4/1/23–11/22/23) and the p6 register (last check dated 11/22/2023, period ending 11/15). "The record doesn't say why." No inference voiced.
9. **Forfeiture** is spoken as "about two hundred and eighty-five thousand dollars"; the Ledger card shows **$284,666.92** (ECF 43). Restitution is "about twenty thousand" on air and $20,057.15 on screen.
10. **Arup bridge** is reworded to match the source: "a company video call where, Hong Kong police say, the familiar faces on screen were fakes" (17 §1, LCQ9: pre-recorded deepfakes of the people impersonated).
11. **Two small edits inside the 0:00–3:05 text from `23`:** "Monday-to-Friday" became "Monday to Friday" (Kokoro read the hyphenated form as "Monday or a Friday"), and the chapter heading clocks now match the measured render. No wording of facts changed.

### Empty Chair overlap check (f5D_FWgyF3Y transcript)

| Their beat | Ours |
|---|---|
| KnowBe4 / HYPR caught a fake hire on day one | Camera beat framed as **the facilitator found**, not the worker caught; no KnowBe4/HYPR |
| Shelf of laptops with sticky notes; "each laptop, one company" | Shelf photo ≤5 s in Exhibit E only, notes painted out; the affidavit's "each of these laptops represent a different company" line is not used |
| 85–90% of pay to the regime, "funding missiles" | Not used. Only "prosecutors say they were North Korean" and the judge's "some enemy" finding |
| Binance / $6.3B | Not used |
| "Front door"; "who's really on the other side of that screen?" | Not used. Our ending echoes the "U.S. face" → "the face it found" |
| Hiring advice: live video, laptop address, mismatched address | Replaced by record-tied checks (§1 item 5) |

---

## 2. New verifications done today (beyond 21a and 23)

| Claim in script | Checked against | Result |
|---|---|---|
| F.C. wages $952,109 ≈ fifteen years of typical pay | IND OCR line 1675 ("Frank C." … $952,109.00); BLS Q3 2026 median $1,232/wk | ✅ 14.9 years. Tagged {I} with "OUR MATH" bug |
| Cody W.: about $50,000 in wages under his identity | IND ¶23(hhh) table row 7: "Cody W." $9,053 + $41,520 = $50,573 | ✅ {A} |
| Cody W.'s statement (baby; "broke into my life…") | ECF 47-2 pp1–2 (text read) | ✅ Spouse's first name and email header must be blurred |
| One person refused unemployment benefits | GSM text (p13 of the memo) | ✅ {A} |
| "She admitted… at least forty-nine… out of the country" | SoO ¶13(k) | ✅ wording corrected (§1 item 3) |
| "Who do I say I am?" setting | SoO ¶13(a): worker "AT" asks her to join a Teams meeting where IT may ask to restart the laptop | ✅ narrated as "a call to fix a worker's laptop"; no date |
| Darius W. receipt on 25 Oct 2023; father "fallen ill"; downloads | SoO ¶13(h) p8 | ✅ {R} |
| Dong C. / Royd L. / Sion W. | SoO ¶16(a)–(c) pp11–12 | ✅ |
| "Irving B." exchange | SoO ¶18(c) p13 | ✅ |
| $6.8M → $17.1M; IRS special agent's estimate | GSM p4, p6 | ✅ |
| Obstruction (deleted chats) | GSM p6 table (§3C1.1 +2), p14–15 | ✅ |
| Judge: "may have unwittingly gotten involved at first… knew… some enemy… not clear which enemy" | TR p32 | ✅ |
| "Gray area" | TR p30 (her allocution) | ✅ |
| Pawn / Pakistan | TR p29 | ✅ |
| Didenko: one-stop shop; judge's reasoning | DID-TR p26, p29 | ✅ |
| One-way travel order | ECF 28 OCR ("not her return travel") | ✅ |
| Release condition (remote desktop) | TR p38 | ✅ (brand name blurred on screen) |
| Report Fraud / cyber.gov.au | official pages opened today | ✅ |

---

## 3. Legal and policy pass (09 A1, 21b, 22e §9 B)

- **Wording matches tier on every line.** Record = "she admitted", "pleaded guilty", "the judge found". Alleged = "prosecutors say", "the affidavit says", "an FBI agent swore", "the indictment alleges". Claimed = "she says", "her lawyers wrote", "he told the judge", "Radio-Canada and the CBC reported".
- **Victims:** initials only (Cody W., Jerry P., F C). They come first in Exhibit B, before the mechanism in Exhibit C. Cody W.'s words are on screen in silence, never voiced. Identity holders are framed as "a worker using the identity Dong C.", so no victim is blamed for a worker's conduct.
- **Her assistants:** "two assistants… Neither was charged, and neither is named here." They are never shown. The indictment's badge quote is paraphrased as "have someone do something illegal", so even the word "assistant" doesn't recur.
- **Silence Rule (her words on screen, never voiced):** four times.
  - "I do it practically EVERYDAY!"
  - "I did my best to copy your signature."
  - "I am willing to try one more time."
  - "I can go to FEDERAL PRISON…"
  - Her other messages are paraphrased in the third person, with the exact text on screen.
- **Profanity:** the FBI-interview expletive is blacked out on screen with a bleep, and it is never in VO, title or thumbnail.
- **No how-to:**
  - "remote-access software" and "remote-desktop application" only, no brand (blurred in the TR p38 visual);
  - no background-check site name or interface;
  - no SIM-card exchange;
  - the money path is shown one hop per beat with no bank or account details.
- **BC raid:** the occupant is never named. "Hasn't been charged, and the court records are sealed", attributed to Radio-Canada/CBC. City only; no street, no house.
- **Status tags:**
  - Christina Chapman: "Convicted. Says she never knew…"
  - Haoran Xu: "charged, presumed innocent, and still at large"
  - Oleksandr Didenko: "pleaded guilty… five years"
  - the three aliases: "presumed innocent, and still at large".
- **Anonymised companies stay anonymous:** "an insurer", "an aerospace company", "a restaurant chain". Jeenie appears only in a visual of its own public filing. Federal agencies are named as the SoO names them.
- **Forfeiture figure:** $284,666.92 (court), never the DOJ typo.
- **Protective context spoken in the video:** the outcome (Ledger), the red flags and where to report (3 Checks), with "General safety information, not advice."

---

## 4. The full narration, beat by beat

Clock = where the line starts in the measured Kokoro render (title card included). Tier: R record · A alleged · C claimed · I our inference/maths. `·` = a `<short pause>`/`<long pause>`/`<breath>` tag. *Italic rows* are not spoken (silences, exact on-screen text, SFX).


**00:00 COLD OPEN A - THE CAMERA** (starts 0:00 in the Kokoro render)

| Clock | Narration | Tier | Marker | Source (doc ¶ / page) | Visual |
|---|---|---|---|---|---|
| 0:00 | May the eighth, twenty twenty-three. An insurer watches a new hire's laptop. | A |  | AZSW ¶21-22 pp13-14 | own reconstruction · case-file folder on the desk, push-in; amber strip "309 COMPANIES · $17.1M" from 0:00.5; date chip MAY 8, 2023 · bug COURT RECORD |
| 0:04 | Day one. It tries to install remote-access software. · A login attempt arrives from the Seychelles. | A |  | AZSW ¶22-23 p14 | AI reconstruction (no people) · dark home office, laptop glow → SOC alert screen at an angle, then map pin VICTORIA, SEYCHELLES · bug RECONSTRUCTION / ALLEGED |
| 0:11 | Security switches on the camera. | A |  | AZSW ¶24 p14 | AI macro · webcam bezel, LED switches on, shutter click |
| | *[SILENCE 2 s, cut in the edit]* | | | | |
| | *SCREEN: FBI affidavit p14, highlighted: "turned on the laptop's camera. The camera captured a screenshot of CHAPMAN." · bug ALLEGED · SWORN FBI AFFIDAVIT* | | | | |
| 0:15 | He'd said he was recovering from surgery, at his parents' place. | A |  | AZSW ¶21 p13 | real document · affidavit p13, highlights "recovering from surgery", "his parents address" → viewfinder reconstruction "IMAGE NOT IN THE PUBLIC RECORD" → Arizona outline draws on |
| 0:19 | The camera found a woman in Arizona. | — | ⟲ | AZSW ¶24 p14 | ↑ same shot |
| 0:21 | Prosecutors say she helped workers into jobs at three hundred and nine companies. | A |  | DOJ OPA 24 Jul 2025; GSM p4 | typographic void · counter 0→309, tiles light; then real SoO p3 ¶10 "$17.1 million of revenue"; then 10×10 coin grid, one amber · bug PROSECUTORS ALLEGE → COURT RECORD · "% IS OUR MATH" |
| 0:27 | Those jobs brought in seventeen point one million dollars. She kept about one in every hundred. | R | ⟲ | SoO ¶10 p3; SoO ¶22 p16; {I} 176,850/17.1M = 1.03% | ↑ same shot |
| 0:33 | Christina Chapman. Convicted. Says she never knew who the workers were, though prosecutors say they were North Korean. | RCA |  | JDG ECF 44; GSM p8, p14; DOJ 24 Jul 2025 | real document · judgment p2 "102 months" + lower third; then two typed index cards HER POSITION / PROSECUTORS · bug COURT RECORD / HER POSITION |
| 0:40 | The FBI affidavit describes that photo. | R |  | AZSW ¶24 p14 | real document · affidavit p14 boxed again; then p20 with the Dandong lines defocused; satellite fall to the Yalu, city name redacted |
| 0:43 | It also describes one login, · from a city on the North Korean border. | — | ?P1 | AZSW ¶38(b) p20 | ↑ same shot |

**00:48 TITLE CARD** (starts 0:48, 4 s, no voice)

| | *SCREEN: FILE 001 · U.S. v. CHAPMAN · 1:24-cr-00220-RDM* | | | | |
| | *SFX: DTMF motif + case stamp · 4s, no voice* | | | | |

**00:52 EXHIBIT A - THE OFFER** (starts 0:52 in the Kokoro render)

| Clock | Narration | Tier | Marker | Source (doc ¶ / page) | Visual |
|---|---|---|---|---|---|
| 0:52 | Exhibit A. · March twenty twenty, Minnesota. | A |  | IND ¶23(a) p13 | card · EXHIBIT A stamp → real document · indictment p13 ¶23(a), highlight "be the U.S. face" · bug ALLEGED · INDICTMENT |
| 0:56 | A message arrives through Christina Chapman's LinkedIn page. | A |  | IND ¶23(a) p13 | ↑ same shot |
| 0:59 | The sender wants her to be, in the indictment's words, "the U.S. face" of their company. | A |  | IND ¶23(a) p13 | ↑ same shot |
| | *SCREEN: Indictment ¶23(a) p13, highlight "be the U.S. face" · bug ALLEGED · INDICTMENT* | | | | |
| 1:05 | Prosecutors told the court she never met a single person she worked for, · and never even learned the company's name. | A |  | TR p19 | ↑ same shot |
| 1:12 | Here's who she was, by her own account and her lawyers'. | C |  | DSM pp2-3; LTR p1 | real documents · defence memo p2-3 and her letter p1 (signature blurred), slow push; map pin Busan · bug HER ACCOUNT |
| 1:15 | She was born in Busan, South Korea, where her father was serving with the US Marines. | C |  | DSM p2 | ↑ same shot |
| 1:21 | In twenty eighteen, her mother was diagnosed with cancer, and Chapman enrolled in a computer bootcamp to help pay for her care. | C |  | DSM p3 | ↑ same shot |
| 1:29 | She told the judge she'd wanted a Monday to Friday job, so she could be with her mother at weekends. | C |  | LTR p1 | ↑ same shot |
| 1:35 | This one was remote. · It paid. · And it came looking for her. | — | ⟲ | IND ¶23(a) | ↑ same shot |
| | *SCREEN: defence card · HER ACCOUNT · DEFENCE SENTENCING MEMO + HER LETTER TO THE COURT* | | | | |
| 1:40 | We built this file from the court record. · The indictment, her plea, the sentencing transcript, and a sworn FBI affidavit. | — |  | — | own graphic · the six source documents fan out on the desk, each labelled (indictment, plea, statement of offense, transcript, affidavit) · no bug |
| 1:47 | If you want the next file the day it opens, subscribing is how you'll get it. | — |  | — | ↑ same shot |
| 1:52 | Here's what the record says the job was. | R |  | SoO ¶8, ¶13 | own reconstruction · parcel boxes arriving at a generic front step (no real house), shipping labels blurred to "NAME: ████" · bug COURT RECORD; then affidavit p12 ¶16 highlight "no evidence that these employees so reside" |
| 1:54 | Companies hired remote workers, · and the workers' company laptops went to her house instead. | R |  | SoO ¶8, ¶13 | ↑ same shot |
| 2:00 | An FBI agent swore that from at least January twenty twenty-one, her address was listed as home for remote workers. | A |  | AZSW ¶16 p12 | ↑ same shot |
| 2:08 | The agent found no evidence that any of them lived there. | A |  | AZSW ¶16 p12 | ↑ same shot |
| 2:11 | The laptops arrived addressed to other people. | R |  | SoO ¶13(f) | ↑ same shot |
| 2:14 | In November twenty twenty-one, a paycheck arrived as well, made out to someone the record calls Jerry P. · She offered to deposit it for them. | R |  | SoO ¶18(a) p13 | ↑ same shot |
| 2:24 | Remember the insurer's new hire, recovering from surgery at his parents' place? · The affidavit says that address was her house. | A | ◆ | AZSW ¶21 p13 | callback · the p13 "recovering from surgery" highlight, now with a hard cut to the Arizona outline · bug ALLEGED |
| 2:31 | Money moved toward her, too. · From March twenty twenty-one, an account in the name Haoran Xu sent her ninety separate payments. | R |  | SoO ¶21(b) p15 | own graphic · a ledger of 90 small transfer rows ticking down the screen, memo column reading "Service Fee", "Web Design"; running total → ~$142,919 · bug COURT RECORD · SoO ¶21(b) |
| 2:39 | The notes on them said things like web design. · Service fee. | R |  | SoO ¶21(b) p15 | ↑ same shot |
| 2:44 | Over two years, they added up to about one hundred and forty-three thousand dollars. | R | ⟲ | SoO ¶21(b) p15 ($142,919) | ↑ same shot |
| 2:49 | Haoran Xu is an alias. · That person is charged, presumed innocent, and still at large. | R |  | IND Count 6 (John Doe 2); State RFJ | card · "HAORAN XU" alias card stamped CHARGED · PRESUMED INNOCENT · AT LARGE; State Dept Rewards for Justice text (no seal) · bug COURT RECORD |
| 2:55 | And every laptop that came to her door carried a name. · Not hers. · And not the name of the person who would actually use it. | R | ▲ | SoO ¶7, ¶13(f) | own reconstruction · a shipping label slides into frame, the name field blurred to initials; push to black |

**03:03 EXHIBIT B - THE NAMES** (starts 3:03 in the Kokoro render)

| Clock | Narration | Tier | Marker | Source (doc ¶ / page) | Visual |
|---|---|---|---|---|---|
| 3:03 | Exhibit B. · Before the machine, the names. | — |  | structural line | card · EXHIBIT B stamp; then real document · indictment false-wages table p40, every row blurred except the initials column, rack focus to "Cody W." · bug ALLEGED · INDICTMENT |
| 3:06 | One of them belonged to a man the court record calls Cody W. | R |  | ECF 47-2 p1 (initials as filed) | ↑ same shot |
| 3:10 | The indictment lists about fifty thousand dollars in wages paid under his identity, for work he never did. | A |  | IND ¶23(hhh) p40, row 7 "Cody W." $50,573 | ↑ same shot |
| 3:17 | He told the judge the news came just as he and his wife had a baby, and the stress robbed them of enjoying their newborn. | C |  | ECF 47-2 p1 | real document · victim statement ECF 47-2 p1-2, spouse's first name and email header blurred; text types on in silence; no music · bug VICTIM STATEMENT |
| | *[SILENCE 2 s, cut in the edit]* | | | | |
| | *SCREEN: "It feels like someone broke into my life, impersonated me, and left me to pick up the pieces." · VICTIM STATEMENT · ECF 47-2 p2 · initials only* | | | | |
| 3:26 | Prosecutors count sixty-eight people whose identities were stolen or borrowed to fill these jobs. | A |  | GSM p4, p13; DOJ 24 Jul 2025 | own graphic · 68 identity cards in a grid, each face-down, initials only; then SoO p3 ¶10 highlight "more than 70" · bug PROSECUTORS ALLEGE → COURT RECORD |
| 3:33 | She admitted the scheme left false tax bills in the names of more than seventy Americans. | R | ⟲ | SoO ¶10 p3 ("false tax liabilities for more than 70 U.S. persons") | ↑ same shot |
| 3:39 | Prosecutors say one person was refused unemployment benefits, because a worker was using that person's Social Security number. | A |  | GSM p13 | ↑ same shot |
| 3:47 | The government's own work-eligibility system was fed false information more than a hundred times. · She admitted that too. | R |  | SoO ¶10, ¶14 | real document · SoO p3 ¶10 / p9 ¶14, highlight the E-Verify sentence; a tally counter clicks past 100 · bug COURT RECORD · ADMITTED |
| 3:55 | From February twenty twenty-two, an account in her name, paid for with her debit card, ran background checks on fifty-seven of the people being impersonated. | R |  | SoO ¶11 p3 | own graphic · a search box with typing dots and a counter "57 IDENTITIES · 80+ LOOKUPS", the site name and every field blurred; a debit-card silhouette, digits removed · bug COURT RECORD · SoO ¶11. No interface that could be copied |
| 4:05 | Then there's the identity the indictment calls F C. | A |  | IND ¶23(hhh) p40 | real document · indictment p40 table, the "Frank C." row isolated (only initials and the total visible) → BLS chart card "MEDIAN FULL-TIME PAY · $1,232/WEEK · BLS Q3 2026" · bugs ALLEGED · INDICTMENT / OUR MATH |
| 4:09 | Under that one name, it lists nine hundred and fifty-two thousand dollars in wages. | A |  | IND ¶23(hhh) p40 ($952,109) | ↑ same shot |
| 4:14 | That's about fifteen years of pay for a typical full-time American worker. · Keep that number in mind. | I | ⟲ | BLS Usual Weekly Earnings Q3 2026, median $1,232/wk x 52 = $64,064; 952,109/64,064 = 14.9 yr. https://www.bls.gov/news.release/wkyeng.nr0.htm | ↑ same shot |
| 4:20 | But some names on the paychecks weren't stolen at all. | R |  | SoO ¶18(c) p13 | real document · SoO p13 ¶18(c), highlight "isn't real person's name"; her reply line kept defocused · bug COURT RECORD · ADMITTED |
| 4:23 | In March twenty twenty-three, a worker told her that one of them, Irving B., wasn't a real person. · Her reply waits in Exhibit D. | R |  | SoO ¶18(c) p13 | ↑ same shot |
| 4:32 | The new hire on the insurer's laptop had a name too. · In the affidavit, it's a black bar. | A | ◆ | AZSW ¶21 p13 ("Individual 2", redacted) | callback · affidavit p13, the court's black redaction bar over Individual 2's name, slow push into the bar · bug ALLEGED |
| 4:38 | And every one of those paychecks needed somewhere to land. | R | ▲ | SoO ¶17-19 | own reconstruction · a payroll envelope drops onto a dark doormat, label blurred; cut to black for mid-roll |

**04:42 EXHIBIT C - THE HOUSE** (starts 4:42 in the Kokoro render)

| Clock | Narration | Tier | Marker | Source (doc ¶ / page) | Visual |
|---|---|---|---|---|---|
| 4:42 | Exhibit C. · Late October twenty twenty-two. | A |  | AZSW ¶12, ¶16 | card · EXHIBIT C; then map · Minnesota → Arizona line draws west, pin LITCHFIELD PARK, AZ (no street, no house) · bug ALLEGED · AFFIDAVIT ¶12, ¶16 |
| 4:45 | She moved the operation from Minnesota to a rented house in Litchfield Park, Arizona. | A |  | AZSW ¶12, ¶16; TR p20 ("rent a nice house") | ↑ same shot |
| 4:51 | Prosecutors say two assistants worked there with her. · Neither was charged, and neither is named here. | A |  | GSM p10; TR p20. Never name or show them | ↑ same shot |
| 4:57 | Here's the whole method. · Nobody broke in. | R |  | SoO ¶8, ¶13 | own 2.5D reconstruction · empty shelving under a lamp, rows of closed laptop silhouettes, status LEDs blinking on one by one; NO real photo yet · bug RECONSTRUCTION |
| 5:00 | The companies hired the workers. The companies mailed the laptops. | R |  | SoO ¶13 | ↑ same shot |
| 5:04 | She switched them on and kept them connected, so the workers could reach them from far away while the companies saw an American connection. | R |  | SoO ¶13; GSM p15 (facilitator role) | ↑ same shot |
| 5:12 | In April twenty twenty-two, she told one worker how often she installed that remote-access software. | R |  | SoO ¶13(d) p6 | Silence Rule · white chat bubble on black, key clicks only, music out · bug RECORD · ADMITTED · SoO ¶13(d) p6 (typed from the page image, not the OCR) |
| | *[SILENCE 3 s, cut in the edit]* | | | | |
| | *SCREEN: "I do it practically EVERYDAY!" · RECORD · ADMITTED · STATEMENT OF OFFENSE ¶13(d)* | | | | |
| 5:21 | When one company's IT staff set up a call to fix a worker's laptop, she was asked to join it. · Her question to the worker was simple. Who was she supposed to say she was? | R | ⟲ | SoO ¶13(a) pp4-5 ("Who do I say I am?"). Record's printed date is impossible; give none | own reconstruction · a generic video-call grid with every tile blank and labelled "IT STAFF · COMPANY (ANONYMISED)", one tile "USER: ████"; on-screen line types on while the VO continues · bug COURT RECORD · SoO ¶13(a) pp4-5 · no date shown |
| | *SCREEN: "Who do I say I am?" · RECORD · ADMITTED · SoO ¶13(a)* | | | | |
| 5:32 | The same month, a federal employment form needed a handwritten signature, in the name of the identity a worker was using. · She admitted signing it herself. | R |  | SoO ¶14(a) p9 | Silence Rule · bubble on black over a faint, blurred federal form outline (no real form, no signature shown) · bug RECORD · ADMITTED · SoO ¶14(a) p9 |
| | *[SILENCE 3 s, cut in the edit]* | | | | |
| | *SCREEN: "I did my best to copy your signature." · RECORD · ADMITTED · STATEMENT OF OFFENSE ¶14(a)* | | | | |
| 5:44 | So the paychecks had their landing spot. | R |  | SoO ¶17-19 | own graphic · money-flow line, one hop per beat: PAYCHECK → HER HOUSE → DEPOSIT → ONWARD (no bank names, no account numbers); counter $61,271 · bug COURT RECORD · SoO ¶19 |
| 5:47 | She admitted depositing more than sixteen checks made out to other people, worth about sixty-one thousand dollars, and passing the money on. | R |  | SoO ¶19 p15 ($61,270.88) | ↑ same shot |
| 5:56 | Her own cut, billed as rent and services, came to about one hundred and seventy-seven thousand dollars over two years. | R |  | SoO ¶22 p16 ($176,850; Nov 2021-Oct 2023) | ↑ same shot |
| 6:04 | That's the one dollar in every hundred from the start of this file. | I | ◆ | 176,850 / 17,100,000 = 1.03% | callback · the 10×10 coin grid from the cold open, one amber coin pulses · bug COURT RECORD · "% IS OUR MATH" |
| 6:08 | But some of these jobs were inside the federal government. | R |  | SoO ¶16 pp11-12 | real document · SoO p11-12 ¶16(b)-(c), highlights "spouse" and "a death in the family"; agency names in plain text only, no seals · bug COURT RECORD · ADMITTED |
| 6:11 | In September twenty twenty-three, a worker using the identity Dong C. landed a contract with the General Services Administration. | R |  | SoO ¶16(c) p12 | ↑ same shot |
| 6:20 | On the paperwork, he listed her address as his home, and Christina as his spouse. | R |  | SoO ¶16(c) p12 | ↑ same shot |
| 6:25 | He joined a staff meeting, introduced himself, and said nothing else. · Five days later, he was let go. | R | ⟲ | SoO ¶16(c) p12 (27 Sep → 2 Oct 2023) | ↑ same shot |
| 6:32 | Another worker, using the identity Royd L., took a homeland-security contract. When it came time for fingerprints, he quit, citing a death in the family. | R |  | SoO ¶16(b) pp11-12 | ↑ same shot |
| 6:42 | Not every laptop that came to that house was meant to stay there. | R | ◆ | SoO ¶13(k) p9 | own reconstruction · a sealed parcel on the shelf, its label turning to show an international customs form, destination field blurred; hard cut |

**06:47 MIDPOINT - THE BORDER** (starts 6:46 in the Kokoro render)

| Clock | Narration | Tier | Marker | Source (doc ¶ / page) | Visual |
|---|---|---|---|---|---|
| 6:46 | Between December twenty twenty-two and August twenty twenty-three, she admitted sending at least forty-nine laptops, tablets and other company computers out of the country. | R |  | SoO ¶13(k) p9 | map · satellite fall from Arizona across the Pacific; 49 shipment arcs (laptops, tablets, computers) leave the house pin; 35 converge on one city near the Yalu; smaller arcs to Karachi, Shenyang, Yanji, Dubai, Abuja · then real document · indictment shipment table pp38-39 (rows blurred except city and date) · bugs COURT RECORD / ALLEGED |
| 6:57 | Most went to one city. · Thirty-five packages in about eight months, all to Dandong, China. | R |  | SoO ¶13(k) p9; GSM p14 | ↑ same shot |
| 7:03 | Dandong sits on the border with North Korea. | R | ⟲ | SoO ¶13(k) ("a city on the border with North Korea") | ↑ same shot |
| 7:06 | The indictment lists others going to Karachi, Shenyang, Yanji, Dubai and Abuja. | A |  | IND ¶23(ggg) pp38-39 | ↑ same shot |
| 7:13 | So did the money. | A |  | AZSW ¶41 p22 | real document · affidavit p22 ¶41, highlight "less than one mile from the North Korea border"; map pin drops on the river line · bug ALLEGED · SWORN FBI AFFIDAVIT |
| 7:14 | The affidavit says the Haoran Xu account, the one paying her, listed an address in Dandong, less than a mile from the border. | A |  | AZSW ¶41 p22 | ↑ same shot |
| 7:23 | Now, that login. · July the third, twenty twenty-two. | A |  | AZSW ¶38(b) p20 | real document · affidavit p20 ¶38(b), the defocused lines from the cold open now pull sharp: "the only time the device did not utilize an anonymization service"; a stack of grey login cards reads LOCATION: HIDDEN, one card slides forward LOCATION: DANDONG, CHINA · 3 JUL 2022 · bug ALLEGED · SWORN FBI AFFIDAVIT. Device ID and IP stay court-redacted |
| 7:26 | A device signs in to her online payment account. · Every other time, that device had hidden where it was. | A |  | AZSW ¶38(b) p20 | ↑ same shot |
| 7:33 | This once, it didn't. · It was in Dandong. | A | !P1 ⟲ | AZSW ¶38(b) p20 | ↑ same shot |
| 7:37 | Two days later, it was hiding again, behind an address in Los Angeles. | A |  | AZSW ¶38(c) p21 | ↑ same shot |
| 7:42 | The agent swore that she would have had to be in direct contact with whoever signed in that day. | A |  | AZSW ¶38(b) p20 | ↑ same shot |
| 7:48 | In court, the prosecutor put it plainly. One search for Dandong, she said, would have told Chapman what the city was. | A |  | TR p18 | real document · transcript p18, highlight "A simple Google search for Dandong would have told Ms. Chapman…" · bug PROSECUTORS ALLEGE · SENTENCING TRANSCRIPT |
| 7:55 | So the boxes went to the border. · The harder question is what she understood about who was waiting on the other side. | — | ?P2 | structural; P2 | own graphic · the map holds; the line from Arizona to Dandong dims to a dotted question mark over the border · no bug |

**08:02 EXHIBIT D - WHAT SHE KNEW** (starts 8:03 in the Kokoro render)

| Clock | Narration | Tier | Marker | Source (doc ¶ / page) | Visual |
|---|---|---|---|---|---|
| 8:03 | Exhibit D. · In her own words. | R |  | — | card · EXHIBIT D; then Silence-Rule bubbles stacked on black in date order (each typed from the page image) · bug COURT RECORD / PROSECUTORS ALLEGE per bubble |
| 8:05 | June twenty-eighth, twenty twenty-two. She asks a worker what happens if her bank flags her for sending large payments overseas. · She answers herself. Trouble, and prison. | R | ⟲ | SoO ¶18(b) p13 | ↑ same shot |
| | *SCREEN: "what happens when my bank account gets flagged ... I get in trouble and go to prison...." · RECORD · ADMITTED · SoO ¶18(b)* | | | | |
| 8:16 | Three days later, the prosecutor told the court, she wrote that a lawyer had warned her about serious legal trouble. | A |  | TR p18 (1 Jul 2022) | real document · transcript pp18-19, the prosecutor's reading of the 1 Jul and 5 Jul 2022 messages highlighted · bug PROSECUTORS ALLEGE · READ IN COURT |
| 8:23 | Four days after that, she wrote that most of what she did for them could put her in federal prison. | A |  | TR pp18-19 (5 Jul 2022) | ↑ same shot |
| 8:29 | In March twenty twenty-three came the name that wasn't real. She wrote that she could go to prison for fraud for that. · Then she wrote this. | R |  | SoO ¶18(c) p13 | Silence Rule · bubble on black · bug RECORD · ADMITTED · SoO ¶18(c) pp13-14 |
| | *[SILENCE 3 s, cut in the edit]* | | | | |
| | *SCREEN: "I am willing to try one more time." · RECORD · ADMITTED · STATEMENT OF OFFENSE ¶18(c)* | | | | |
| 8:40 | In April twenty twenty-three, her mother died. | C |  | DSM p4 | own graphic · a single calendar page, APRIL 2023, no image, no music swell; held 2 s · bug HER ACCOUNT · DEFENCE MEMO |
| 8:43 | Two months later, the prosecutor said, she wrote that she was working for people in a country considered an enemy of the United States. | A |  | TR p19 (Jun 2023) | real document · transcript p19, highlight "a country considered an enemy of the U.S." · bug PROSECUTORS ALLEGE · READ IN COURT |
| 8:51 | She added that a lawyer had already advised her about the laws she was breaking. | A |  | TR p19 | ↑ same shot |
| 8:55 | August the second, twenty twenty-three. | R |  | SoO ¶14(b) p10 | Silence Rule · bubble on black, the record's own capitals; the full name printed on SoO p10 is redacted to initials · bug RECORD · ADMITTED · SoO ¶14(b) p10 |
| | *[SILENCE 3 s, cut in the edit]* | | | | |
| | *SCREEN: "I can go to FEDERAL PRISON for falsifying federal documents." · RECORD · ADMITTED · STATEMENT OF OFFENSE ¶14(b)* | | | | |
| 9:00 | But she kept going. | R | ⟲ | SoO ¶6 (conspiracy ran to on or about 26 Oct 2023) | ↑ same shot |
| 9:02 | In September, the indictment alleges, she was asked to arrange for someone to collect an ID badge at an aerospace company. | A |  | IND ¶23(n) | real document · indictment ¶23(n), highlight the quoted reply; company described only as "aerospace and defence company (anonymised)" · bug ALLEGED · INDICTMENT ONLY |
| 9:10 | It says she wrote back that this was a stolen identity, and that they were asking her to have someone do something illegal. | A |  | IND ¶23(n) (not in the SoO) | ↑ same shot |
| 9:17 | Now her side, at full weight. | C |  | — | defence card, full width, same size as the prosecution cards · HER POSITION; lines type on: "Didn't know they were North Korean" · "Kept going out of fear for her mother's care" · "A lawyer called it a gray area" · "A pawn" · bug HER POSITION · DEFENCE MEMO / TRANSCRIPT |
| 9:19 | She says she never knew the workers were North Korean. | C |  | GSM p8, p14 (government acknowledging her position) | ↑ same shot |
| 9:22 | Her lawyers wrote that she did come to realise the job wasn't legitimate. · But she kept going, they said, out of fear of losing the means to care for her dying mother. | C |  | DSM p4 ("terminally ill mother") | ↑ same shot |
| 9:32 | At sentencing, she said a lawyer had told her it was a gray area. | C |  | TR p30 | ↑ same shot |
| 9:37 | Her public defender called her a pawn, and said that when the word enemy came up, the country on her mind was Pakistan. | C |  | TR p29 | ↑ same shot |
| 9:45 | The judge drew the line between the two. He said she may have got involved unwittingly at first. | R |  | TR p32 | real document · transcript p32, highlight "She knew that she was assisting some enemy of the United States. It is not clear which enemy she thought" · bug THE JUDGE FOUND · COURT RECORD |
| 9:50 | But he found she knew she was helping some enemy of the United States. · Which enemy she had in mind, he said, wasn't clear. | R | !P2 | TR p32 | ↑ same shot |
| 9:58 | About twelve weeks after that federal-prison message, the FBI came to the house. · She wasn't home. | A | ▲ | SoO ¶6; DID-AFF ¶62; GSM p15. 2 Aug → 26/27 Oct = 85-86 days | own reconstruction · a dark hallway seen from the front door, no house exterior, no address; a phone screen lights the dark · bug PROSECUTORS ALLEGE |

**10:04 EXHIBIT E - THE SLIP** (starts 10:05 in the Kokoro render)

| Clock | Narration | Tier | Marker | Source (doc ¶ / page) | Visual |
|---|---|---|---|---|---|
| 10:05 | Exhibit E. · So what gave her away? | A |  | — | card · EXHIBIT E · THE SLIP; then the affidavit's table of contents pages fanned on the desk · bug ALLEGED |
| 10:08 | The record goes quiet on which thread mattered most. · The affidavit doesn't rank them. It stacks them. | A |  | AZSW ¶¶15-24 (no ranking stated) | ↑ same shot |
| 10:14 | By date, the first picture of her in this file came from a company's camera, in May twenty twenty-three. | A | ◆ | AZSW ¶24 p14 | callback · the webcam LED from the cold open, then the AI viewfinder reconstruction frame "CAPTURE · 08 MAY 2023" · bug ALLEGED |
| 10:20 | The second came a month later, and she posted it herself. | A |  | AZSW ¶15 pp11-12 (6 Jun 2023) | real document · affidavit p11-12 ¶15, highlight "more than ten laptops that appeared to be running"; a phone-shaped frame with a motion-blur smear only (the video itself is never shown) · bug ALLEGED · SWORN FBI AFFIDAVIT |
| 10:24 | An FBI agent swore that a video on her own social media account showed more than ten laptops that appeared to be running. | A | ⟲ | AZSW ¶15 p12 | ↑ same shot |
| 10:32 | But other threads were already running. Companies the FBI contacted went back through their records. One found a photo its new hire had sent of a voided paycheck, addressed to her house. | A |  | AZSW ¶18-19 pp12-13 | real documents in sequence · affidavit p12 ¶18 ("VOID" check, address court-redacted); Didenko affidavit p30-31 ¶61, ¶63 (court-redacted) · bug ALLEGED |
| 10:44 | In September, a cyber-security firm got a tip that led it to three identities also used at her farm. | A |  | DID-AFF ¶63 pp30-31; IND ¶23(c) pp14-15 | ↑ same shot |
| 10:50 | In early October, another laptop host's customer rerouted a laptop to her, by name. | A | ⟲ | DID-AFF ¶61 p30 (3-6 Oct 2023) | ↑ same shot |
| 10:56 | On October twenty-fifth, a judge signed the search warrant. | A |  | AZSW docket (2:23-mb-06160, filed 10/25/23) | real document · search-warrant docket line "25 Oct 2023" beside SoO p8 ¶13(h), highlight "shipped to Pakistan"; company stays "a restaurant chain (anonymised)" · bug COURT RECORD · ADMITTED |
| 11:00 | That same day, she admitted, she sent a worker a receipt for a laptop she'd shipped to Pakistan. | R |  | SoO ¶13(h) p8 | ↑ same shot |
| 11:06 | That worker had taken leave, saying his father was ill, and was downloading large amounts of company data. | R |  | SoO ¶13(h) p8 | ↑ same shot |
| 11:13 | Late October, agents searched the house and seized more than ninety laptops. | A |  | DOJ 24 Jul 2025; GSM p10; DID-AFF ¶62 | real FBI photo (DOJ/ECF 33 p10), ≤5 s, every sticky note and label painted out; slow push only · bug COURT RECORD · FBI PHOTO |
| 11:18 | She warned her group chat. Then a member messaged her privately: delete everything. | A |  | GSM p15 | real document · GSM p15 FBI-interview excerpt (her words in an FBI draft transcript): "on the flight there I was contacted by someone who said they were an FBI agent" / "...the FBI is at my house" / "delete everything" / "maybe 10 conversations"; the expletive blacked out with a bleep tone on the key click; the court's redaction bar stays; agent's first name cropped · bug PROSECUTORS ALLEGE · FBI INTERVIEW |
| 11:23 | She deleted, by her own estimate, maybe ten conversations, and admitted it to the FBI. | A |  | GSM p15 | ↑ same shot |
| 11:29 | It counted against her at sentencing, as obstruction. | A | ⟲ | GSM p6/p14 (§3C1.1 +2) | ↑ same shot |
| 11:33 | When she was charged, the government put the scheme's revenue at six point eight million dollars. | A |  | GSM p6; IND | own graphic · "$6.8M" types on, is struck through in amber, "$17.1M" types beside it · bug PROSECUTORS ALLEGE · GOV'T MEMO p6 |
| 11:38 | Once more records came in, it became seventeen point one million. | A |  | GSM p6; SoO ¶10 | ↑ same shot |
| 11:43 | The last part of this file is still happening. · Subscribe, and you'll hear when it moves. | — | ▲ | — | card · LEDGER card half-built, numbers hidden; subscribe ask as a lower-third only |

**11:46 EXHIBIT F - THE LEDGER** (starts 11:48 in the Kokoro render)

| Clock | Narration | Tier | Marker | Source (doc ¶ / page) | Visual |
|---|---|---|---|---|---|
| 11:48 | Exhibit F. · The ledger. | R |  | — | card · EXHIBIT F; real documents in quick sequence: indictment caption, arrest return (ECF 12), plea agreement p1 · bug COURT RECORD |
| 11:50 | May twenty twenty-four, a grand jury indicted her under seal. A week later, she was arrested at home in Arizona. | R |  | IND (8 May 2024); ECF 12 (15 May 2024) | ↑ same shot |
| 11:58 | The State Department offered up to five million dollars for information on the network behind her. | R |  | State RFJ | ↑ same shot |
| 12:04 | In February twenty twenty-five, she pleaded guilty to three crimes. Conspiracy to commit wire fraud, aggravated identity theft, and conspiracy to launder money. | R |  | PLEA ECF 22 (11 Feb 2025) | ↑ same shot |
| 12:15 | Then, in May, the court found she couldn't afford the flight to her own sentencing. | R |  | ECF 28 (9 May 2025) | real document · ECF 28 one-way travel order, highlight "not her return travel" · bug COURT RECORD · COURT ORDER |
| 12:20 | It ordered the Marshals to pay. · One way. The order says it doesn't cover her return travel. | R | ⟲ | ECF 28 | ↑ same shot |
| 12:26 | July twenty-fourth, twenty twenty-five. The judge calculated her guidelines at about twenty-two to thirty-one years. | R |  | TR p7, p34 (262-372 months) | own graphic · a horizontal bar from 262 to 372 months, the 94-111 deal window, a marker dropping at 102 · then judgment p2 · bug COURT RECORD |
| 12:34 | Under her plea deal, prosecutors asked for the top of the agreed range, a hundred and eleven months. | R |  | GSM p1-2 (111); PLEA p6 (deal range 94-111) | ↑ same shot |
| 12:40 | She got a hundred and two. · Eight and a half years, starting that afternoon. | R |  | TR p42; JDG ECF 44 | ↑ same shot |
| 12:45 | The judge said he thought it exceedingly unlikely she'd ever break the law again. He told her he hoped she'd make good use of the time. | R |  | TR p32, p42 | real document · transcript p32 and p42 highlights · bug THE JUDGE SAID · COURT RECORD |
| 12:53 | Now the ledger. · On one side sits seventeen point one million dollars, the revenue the IRS estimated these jobs brought in. | R |  | SoO ¶10 | Justice Ledger · red counter REVENUE GENERATED $17.1M (IRS estimate, SoO ¶10); beside it HER FEES $176,850; green counter ticks up FORFEITED $284,666.92 + RESTITUTION ORDERED $20,057.15 and stalls far short; F.C. row callback $952,109 · labels say exactly what each number is · bug COURT RECORD |
| 13:02 | Against that, the court ordered a forfeiture of about two hundred and eighty-five thousand dollars. | R |  | FORF ECF 43 ($284,666.92; DOJ's $284,555.92 is a typo) | ↑ same shot |
| 13:08 | Restitution to victims, about twenty thousand. · One company's entire documented loss was a single laptop that never came back. | R |  | ECF 49 ($20,057.15); ECF 48 p1-2 (Jeenie, $3,960.16 MacBook Pro) | ↑ same shot |
| 13:17 | Remember F C's nine hundred and fifty-two thousand in wages? · That's nearly fifty times the restitution for everyone. | I | ⟲ | 952,109 / 20,057.15 = 47.5 | ↑ same shot |
| 13:25 | One condition of her release bans her from using any remote-desktop application at all. · The same kind of software she once said she installed every day. | R | ◆ | TR p38; SoO ¶13(d) | real document · transcript p38, highlight the release condition with the brand name blurred to "████ or any remote desktop application" · bug COURT RECORD |
| 13:35 | The Bureau of Prisons' locator, as of December twenty twenty-six, projects her release in April twenty thirty-two. | R |  | bop.gov inmate locator (checked 11 Dec 2026; re-check 48 h before publish) | own graphic · BOP locator styled as plain text (no seal): "PROJECTED RELEASE 07 APR 2032 · AS OF DEC 2026"; then two stamps: CASE CLOSED over her name, STILL OPEN over three alias cards · bug COURT RECORD / BOP |
| 13:43 | The three people charged under aliases alongside her are presumed innocent, and still at large. | R |  | IND (John Doe 1-3); State RFJ | ↑ same shot |

**13:48 LATE TWIST - THE FARM DIDN'T CLOSE** (starts 13:50 in the Kokoro render)

| Clock | Narration | Tier | Marker | Source (doc ¶ / page) | Visual |
|---|---|---|---|---|---|
| 13:50 | But the search didn't end everything at once. | C |  | framing | real document · Jeenie payroll register ECF 47-3 p6, every name and file number blurred, the LOCATION column "Arizona" and the last check date 11/22/2023 highlighted · bug COMPANY RECORDS · VICTIM FILING |
| 13:53 | One company's own payroll records show a remote engineer, listed in Arizona, still being paid until November twenty-second, twenty twenty-three. | C |  | ECF 47-3 p1 (employment 4/1/23-11/22/23) and p6 (payroll register, last check 11/22/2023) | ↑ same shot |
| 14:03 | That's about four weeks after the search. · The record doesn't say why. | C | ⟲ | no inference voiced | ↑ same shot |
| 14:07 | February twenty twenty-six. Same courtroom, same judge. | R |  | DID-TR p1 (Judge Moss, 19 Feb 2026) | real documents · Didenko transcript p26 ("essentially a one-stop shop") and p29 (the judge), split-screen with Chapman's judgment · bug COURT RECORD · U.S. v. DIDENKO |
| 14:11 | Oleksandr Didenko, a Ukrainian man the prosecutor called essentially a one-stop shop for workers like hers, pleaded guilty. He got five years. | R |  | DID-TR p26; DOJ USAO-DC 19 Feb 2026 (60 months) | ↑ same shot |
| 14:22 | She got eight and a half. | R |  | JDG | ↑ same shot |
| 14:24 | The judge explained the difference. She was an American citizen aiding North Korea, which he said raised unique concerns. He also called her far less sophisticated. | R |  | DID-TR p29 | ↑ same shot |
| 14:35 | In May twenty twenty-six, two more Americans who hosted laptops got eighteen months each. The Justice Department called them the seventh and eighth such sentences in five months. | R |  | DOJ OPA 6 May 2026 https://www.justice.gov/opa/pr/two-us-nationals-sentenced-facilitating-fraudulent-remote-information-technology-worker-0 | real document · DOJ OPA release 6 May 2026 headline text, no seal · then map pins for the two districts · bug COURT RECORD · DOJ |
| 14:46 | And it isn't only America. Radio-Canada and the CBC reported that in April twenty twenty-six, police in Surrey, British Columbia, raided a home they suspected of hosting a laptop farm. | C | ⟲ | Radio-Canada/CBC the fifth estate, 2 Dec 2026 https://ici.radio-canada.ca/rci/en/news/2304441/b-c-home-suspected-of-hosting-north-korean-laptop-farm-raided-by-rcmp | map · Pacific Northwest, pin SURREY, B.C. (city only; no street, no house, no face) · bug NEWS REPORT · RADIO-CANADA / CBC |
| 15:00 | The man living there hasn't been charged, and the court records are sealed. | C |  | same; occupant never named | ↑ same shot |

**15:03 THE 3 CHECKS** (starts 15:05 in the Kokoro render)

| Clock | Narration | Tier | Marker | Source (doc ¶ / page) | Visual |
|---|---|---|---|---|---|
| 15:05 | Three checks from this file. General safety information, not advice. | — |  | — | callback · the webcam LED once more, then three numbered amber cards on the desk: 1 IN PERSON · 2 YOUR WAGE RECORD · 3 NOT A JOB · banner "GENERAL SAFETY INFORMATION, NOT ADVICE" |
| 15:09 | One, for anyone who hires remotely. In this file, the step that stopped workers cold was the one they couldn't do from far away. | R |  | SoO ¶16(a)-(b) | ↑ same shot |
| 15:18 | When federal jobs asked for fingerprints, one worker quit and another was never hired. · Ask for one step that has to happen in person. | R | ⟲ | SoO ¶16(a) p11, ¶16(b) pp11-12 | ↑ same shot |
| 15:26 | Two, for you. The people in this file ended up with tax bills for jobs they never had. | R |  | SoO ¶10 | own graphic · a generic earnings-record table with an extra employer row highlighted "EMPLOYER YOU NEVER WORKED FOR" (fictional, no real form design) · bug GENERAL SAFETY |
| 15:32 | Once a year, look at the income your tax office has on record in your name. An employer you've never heard of is the warning sign. | — |  | general guidance | ↑ same shot |
| 15:40 | Three, for someone you love who's job-hunting online. A job that asks them to receive laptops, keep them switched on, or deposit someone else's pay isn't a job. · It's this file. | R |  | SoO ¶8, ¶13, ¶19 | own graphic · a job-ad card with three struck-through lines "RECEIVE LAPTOPS" · "KEEP THEM SWITCHED ON" · "DEPOSIT SOMEONE ELSE'S PAY"; then reporting card: US ic3.gov · AU cyber.gov.au · UK reportfraud.police.uk (Scotland: Police Scotland 101) · CA Canadian Anti-Fraud Centre · bug GENERAL SAFETY |
| 15:53 | Where to report it, in four countries, is on screen now. | — |  | ic3.gov; cyber.gov.au/report-and-recover/report (opened 12 Dec 2026); reportfraud.police.uk/faqs (opened 12 Dec 2026: Action Fraud renamed Report Fraud); antifraudcentre-centreantifraude.ca | ↑ same shot |

**15:55 ECHO** (starts 15:57 in the Kokoro render)

| Clock | Narration | Tier | Marker | Source (doc ¶ / page) | Visual |
|---|---|---|---|---|---|
| 15:57 | In twenty twenty, strangers asked her to be the U.S. face of their company. | A |  | IND ¶23(a) p13 | callback · indictment p13 "be the U.S. face" highlight, cross-dissolve to the affidavit p14 line, then the webcam LED goes out · bugs ALLEGED |
| 16:02 | Prosecutors say she never met a single one of them. | A |  | TR p19 | ↑ same shot |
| 16:05 | Three years later, a company switched on a camera, and hers was the face it found. | A | ◆ | AZSW ¶24 p14 | ↑ same shot |
| 16:11 | For her, case closed. · For the network, case still open. | R |  | — | Docket world stamps · CASE CLOSED (her) · STILL OPEN (the network) |

**16:13 BRIDGE** (starts 16:15 in the Kokoro render)

| Clock | Narration | Tier | Marker | Source (doc ¶ / page) | Visual |
|---|---|---|---|---|---|
| 16:15 | She was the face for people no one could see. · Next file: a company video call where, Hong Kong police say, the familiar faces on screen were fakes. | — |  | 17 §1 (HK Government LCQ9, 26 Jun 2024: pre-recorded deepfakes of the people impersonated; Guardian 17 May 2024), Arup episode | card · FILE 002 tab slides in, title hidden; end screen = season playlist |

---

## 5. Linter output (Gate 1)

```
# chapman/full_script.md
words 2552 · est. 15:28 at 165 wpm · sentences 243
sentence words: mean 10.5 · median 10 · sd 5.9 · <=6w 30% · >=25w 1%
target (22d R10): body chapters mean 10-13 · sd >= 5 · <=6w 18-32% · >=25w <= 5%  (cold open alone: mean 6-10)
re-hook markers 31 (target 13-20 per 16 min)
[ 9:20] REVIEW             'she knew': But he found she knew she was helping some enemy of the United States.
[   --] INFO               P1: opened 37s, paid 421s = 45% of runtime
[   --] INFO               P2: opened 443s, paid 560s = 60% of runtime
[ 0:00] INFO               first number/date word at word 1 (target <= 10)
[   --] INFO               but/so/then/instead links: 18 (7.1 per 1k words); 'and then': 0

0 flags, 1 REVIEW items. A clean script has 0 flags (0 BANNED, 0 DIGIT/SYMBOL, 0 RE-HOOK GAP, 0 PROMISE, 0 LONG, 0 COLD OPEN...); every REVIEW item must be cleared in the claim log.
```

Re-run at 150 wpm (closer to Kokoro's measured overall pace) to check re-hook gaps under a slower read:
```
# chapman/full_script.md
words 2552 · est. 17:00 at 150 wpm · sentences 243
sentence words: mean 10.5 · median 10 · sd 5.9 · <=6w 30% · >=25w 1%
target (22d R10): body chapters mean 10-13 · sd >= 5 · <=6w 18-32% · >=25w <= 5%  (cold open alone: mean 6-10)
re-hook markers 31 (target 13-20 per 16 min)
[10:16] REVIEW             'she knew': But he found she knew she was helping some enemy of the United States.
[   --] INFO               P1: opened 41s, paid 463s = 45% of runtime
[   --] INFO               P2: opened 488s, paid 616s = 60% of runtime
[ 0:00] INFO               first number/date word at word 1 (target <= 10)
[   --] INFO               but/so/then/instead links: 18 (7.1 per 1k words); 'and then': 0

0 flags, 1 REVIEW items. A clean script has 0 flags (0 BANNED, 0 DIGIT/SYMBOL, 0 RE-HOOK GAP, 0 PROMISE, 0 LONG, 0 COLD OPEN...); every REVIEW item must be cleared in the claim log.
```

`tts_prep.py` (Gemini) also exports cleanly: `work/scriptcraft/chapman/full_gemini_parts.json` (12 parts). It is kept in case the voice decision changes.

---

## 6. Kokoro TTS parts (owner's chosen voice: `am_michael`)

**New tool:** `work/scriptcraft/tts_prep_kokoro.py`. It is adapted from `tts_prep.py`, with the same markup and the same refusals (no digit, symbol or unknown tag reaches the voice). It handles the three ways Kokoro differs from Gemini:

1. **No style prompt.** Each scene mode maps to a speed multiplier on a base of **1.04**, the pilot's setting:
   - Hook ×1.02
   - Exposition ×1.00
   - Reveal ×0.95
   - Court outcome ×0.98
   - The 3 Checks ×0.97
2. **No inline tags.** Tags become real silence between segments:
   - `<short pause>` 0.30 s
   - `<long pause>` 0.80 s
   - `<breath>` 0.25 s
   - sentence gap 0.28 s
   - line gap 0.34 s
   - chapter tail 0.8 s
   - `[SILENCE Ns]` is rendered as N s of silence and also logged as an edit cue.
3. **espeak pronunciation.** The lexicon is `work/scriptcraft/kokoro_lexicon.json`:
   - **Respellings:** U.S., IRS, Haoran Xu, Shenyang, Yanji, Abuja.
   - **Exact IPA swaps:** Dandong /dˈɑːndˈʊŋ/, Busan /buːsˈɑːn/, Didenko /dɪdˈɛŋkoʊ/, Oleksandr /ˌoʊlɛksˈɑːndɚ/. `render_kokoro.py` applies these at phoneme level.
   - Mid-sentence initials ("Dong C. landed") no longer split sentences.
   - Raw "Exhibit A." reads correctly. The respelling "Exhibit Ay" made it "Exhibit I", so it was removed.

**Outputs**
- `work/scriptcraft/chapman/full_kokoro_parts.json`: 12 parts, 243 segments, voice `am_michael`, lang en-us.
- `work/scriptcraft/render_kokoro.py`: renders the parts. It is resumable, with a content-hashed segment cache, so it fits the 120-s tool limit.
- `work/scriptcraft/chapman/kokoro_render/part00–11.wav` + `_marks.json` (segment timings).
- `work/scriptcraft/chapman/kokoro_render/chapman_full_vo_preview_am_michael.wav`: the stitched 16:25.6 preview, unmastered. Run `work/voice/master_vo.sh` before use.

**Render log**
```
part00 00:00 COLD OPEN A - THE CAMERA           dur   48.7s speech-wpm 169.2
part01 00:52 EXHIBIT A - THE OFFER              dur  130.6s speech-wpm 181.3
part02 03:03 EXHIBIT B - THE NAMES              dur   99.1s speech-wpm 170.7
part03 04:42 EXHIBIT C - THE HOUSE              dur  124.6s speech-wpm 172.3
part04 06:47 MIDPOINT - THE BORDER              dur   76.1s speech-wpm 170.6
part05 08:02 EXHIBIT D - WHAT SHE KNEW          dur  122.6s speech-wpm 190.6
part06 10:04 EXHIBIT E - THE SLIP               dur  102.9s speech-wpm 176.9
part07 11:46 EXHIBIT F - THE LEDGER             dur  121.9s speech-wpm 160.0
part08 13:48 LATE TWIST - THE FARM DIDN'T CLOSE dur   74.8s speech-wpm 149.7
part09 15:03 THE 3 CHECKS                       dur   52.2s speech-wpm 182.4
part10 15:55 ECHO                               dur   17.9s speech-wpm 189.7
part11 16:13 BRIDGE                             dur    9.2s speech-wpm 199.6
ALL DONE
```

**Whisper round trip** (faster-whisper base.en; digits in the transcript normalised to words)
```
| 00:00 COLD OPEN A - THE CAMERA | 117 | 0.9% |
| 00:52 EXHIBIT A - THE OFFER | 353 | 2.8% |
| 03:03 EXHIBIT B - THE NAMES | 259 | 2.3% |
| 04:42 EXHIBIT C - THE HOUSE | 315 | 1.6% |
| 06:47 MIDPOINT - THE BORDER | 198 | 6.1% |
| 08:02 EXHIBIT D - WHAT SHE KNEW | 343 | 1.2% |
| 10:04 EXHIBIT E - THE SLIP | 276 | 1.4% |
| 11:46 EXHIBIT F - THE LEDGER | 303 | 2.6% |
| 13:48 LATE TWIST - THE FARM DIDN'T CLOSE | 174 | 0.6% |
| 15:03 THE 3 CHECKS | 144 | 0.7% |
| 15:55 ECHO | 50 | 0.0% |
| 16:13 BRIDGE | 28 | 0.0% |
overall WER 2.0% (52/2560)
Dandong 0
Busan 1
Seychelles 1
Chapman 4
Litchfield 1
Didenko 0
Oleksandr 1
Shenyang 1
Yanji 1
Abuja 1
Karachi 1
Surrey 1
LinkedIn 1
Exhibit A 1
```

The proper-noun "misses" are transcription spellings of correctly voiced non-English names. In context the transcriber writes Dandong as "Don Dung", Didenko as "Dydenko", Haoran Xu as "Howran Shou" and Abuja as "Abu Jia", while each word alone transcribes as the real spelling. **A human ear check is still needed on Dandong and Didenko.**

**Known voice issue:** Kokoro runs fast on short reported-speech sentences. Exhibit D's speech-only rate is **190.6 wpm**, against 160–180 elsewhere. Two fixes:
- If Exhibit D sounds rushed on a listen, add `<!-- mode: Reconstruction -->` under its heading (×0.98), or give it its own speed.
- Or split its longest reported-speech lines.

Either change adds about 3–6 s.

---

## 7. 22d §5 rubric (Gate 2)

| # | Check | Pts | Score | Note |
|---|---|---|---|---|
| 1 | Line 1 dated; number ≤ word 10 | 5 | 5 | Date is word 1 |
| 2 | Stakes number benchmarked by 0:25 (full by 0:12) | 5 | 4 | "One in every hundred" lands ~0:27 in the render. The on-screen 309/$17.1M strip is visible from 0:00.5 (visual fix, 23 §2) |
| 3 | Reversal by 0:20, shown | 5 | 5 | "found a woman in Arizona" 0:19 |
| 4 | Named gap by 0:45; cold open ≤45 s & ≤120 words | 5 | 4 | 116 words; gap at 0:42; but the render runs **48.7 s** (with the 2-s silence) |
| 5 | What by 1:30, how withheld | 4 | 4 | |
| 6 | Core question restated at each turn | 4 | 3 | Restated at A▲, B◆, C◆, Midpoint ?P2, E opening. The Ledger and the twist don't re-ask it in words |
| 7 | 13–20 ⟲, gaps ≤75 s, ◆ every 2–3 min, 4–5 ▲ fresh | 6 | 5 | 20 ⟲, max gap 69 s, 4 ▲ all worded differently. ◆ at 2:24, 4:32, 6:04, 6:42, 10:14, 13:25, 16:05: two gaps exceed 3 min (6:42→10:14, 10:14→13:25) |
| 8 | P1 at 40–55% with P2 opened; twist 85–92% | 6 | 5 | P1 46% ✓; twist chapter starts at 84.3% (first twist fact 84.6%, BC beat 90%) |
| 9 | Every beat moves forward (but/so) | 5 | 4 | 7.1 per 1k: bottom of the fern/LEMMiNO band |
| 10 | ⛔ Explains, never instructs | 6 | 6 | |
| 11 | Echo → bridge → hard cut | 4 | 4 | |
| 12 | Rhythm in R13 band | 4 | 4 | |
| 13 | One idea per sentence; read-aloud clean | 4 | 3 | Exhibit D read fast by Kokoro (§6) |
| 14 | Numbers benchmarked; ≤2 per sentence | 4 | 4 | Benchmarks:<br>• fifteen years of pay<br>• one in a hundred<br>• nearly fifty times the restitution<br>• twenty-two to thirty-one years |
| 15 | Attribution first | 3 | 2 | Two lines carry a mid-sentence "she said / the prosecutor said". In both, the speaker is already set by the line before |
| 16 | ⛔ Tier words match; claim log complete | 8 | 7 | `claims.csv` has 158 rows, auto-built from the script's src comments. A human pass over each row is still owed |
| 17 | ⛔ Status tag at first mention | 4 | 4 | |
| 18 | ⛔ Victims first, initials, unblamed; Silence Rule; bleep | 6 | 6 | |
| 19 | ⛔ No uncharged helper named; anonymised companies anonymous; no invented colour | 6 | 6 | Concert detail removed (§1 item 2) |
| 20 | TTS-ready | 3 | 3 | Kokoro lexicon + IPA |
| 21 | Whisper round trip: 0 proper-noun errors, WER <3% | 3 | 2 | WER 2.0%; Dandong/Didenko need an ear check |
| | **Total** | **100** | **90** | **No ⛔ fail. Ship gate (≥85) met** |

---

## 8. Facts and items still open

1. **48-h pre-publish re-checks** (unchanged from 23):
   - docket and BOP locator (release April 2032, "as of December 2026" is spoken);
   - the John Does' status;
   - the RCMP Surrey file;
   - any newer DOJ laptop-farmer sentences. If superseded, change "seventh and eighth such sentences in five months".
2. **Type every on-screen quote from the page images, not the OCR.** Known OCR slips: "Tijn", "T do it", "Icast", "J don't".
3. **Didenko:**
   - the government's requested sentence is unresolved (21a and SOURCE_LOG say the government memo sought 102 months; the sentencing transcript also shows lower figures, 63–90 months, being discussed), so it is not used;
   - the 60-month judgment (ECF 35) is image-only here. The 60 months rests on the DOJ USAO-DC release of 19 Feb 2026 (in SOURCE_LOG, not re-opened today).
4. **21a needs one correction:** the 26–27 Oct 2023 row cites GSM p15 for the J-pop concert, which that page doesn't support (§1 item 2). I did not edit 21a.
5. **The late-twist sources were not re-opened in this run:**
   - DOJ OPA 6 May 2026;
   - Radio-Canada/CBC, 2 Dec 2026, including its wording that the occupant "has not been charged" and "no indication he knew".

   23 opened both today. The script uses only "hasn't been charged" and "records are sealed".
6. **Claim log:** `claims.csv` was generated automatically. A human must still read each row against its page (rubric line 16).
7. **Voice:**
   - ear check of Exhibit D's pace and of Dandong/Didenko;
   - master the preview with `master_vo.sh`.
8. **Cold-open length in this voice is 48.7 s.** To get under 45 s, trim the 2-s silence to 1.5 s and tighten the line gaps in the edit, or cut "The FBI affidavit describes that photo." (6 words).
9. **The visual notes reference assets that still need building:**
   - the 49-arc map;
   - the Ledger counters;
   - the generic earnings-record card;
   - the 3 Checks cards.

   Every real document named in them is in `work/sources/chapman/exhibits/` or the docket PDFs.

## 9. Files written or changed
- `research/25-chapman-full-script.md` (this file)
- `work/scriptcraft/chapman/full_script.md`: the linted source script (VO + tiers + src + SHOT notes)
- `work/scriptcraft/chapman/lint_full_script.txt`, `lint_full_script_150wpm.txt`
- `work/scriptcraft/chapman/claims.csv`, `table_kokoro.md`, `kokoro_timeline.json`, `build_table.py`, `flat.py`
- `work/scriptcraft/tts_prep_kokoro.py`, `render_kokoro.py`, `kokoro_lexicon.json` (new)
- `work/scriptcraft/chapman/full_kokoro_parts.json`, `full_gemini_parts.json`
- `work/scriptcraft/chapman/kokoro_render/` (12 part WAVs + marks, full preview WAV, `roundtrip.json`, `wer.txt`, `render_log.txt`, `cache/`)
- `work/scriptcraft/chapman/roundtrip.py`, `wer.py`, `lextest.py`, `ipatest.py`
- Whisper model cache: `work/.hf/`
- `work/scriptcraft/tts_prep.py` and `script_lint.py` were **not** modified
