# 23 — Chapman pilot (FILE 001): cold opens, episode outline, first three minutes of narration, packaging

*Written Sat 12 Dec 2026 (AEDT). Built only on:*
- `21a-chapman-facts.md`, re-checked against the primary PDFs/OCR in `work/sources/chapman/`
- `21b-brainstorm.md`, `22e-policy-2026.md`, `09` A1
- the new `22d-script-craft.md`

*Nothing has been published, sent or bought. The narration is linter-clean (§6).*

**Narration source files** (the linter reads these; this document quotes them):
- `work/scriptcraft/chapman/co_A_camera.md`, `co_B_ownwords.md`, `co_C_login.md` (three cold opens)
- `work/scriptcraft/chapman/first3min.md` (0:00–3:05, chosen open + title + Exhibit A)
- `work/scriptcraft/chapman/first3min_tts_parts.json` (Gemini-ready parts from `tts_prep.py`)
- Lint and timing logs: `work/scriptcraft/chapman/lint_*.txt`, `timings.txt`, `timing_A_165.txt`

**Tiers:** {R} record (plea/judgment/court finding), {A} alleged (indictment, affidavit, prosecutors), {C} claimed (her or her lawyers), {I} our inference. Doc short names follow 21a (IND, SoO, GSM, DSM, LTR, TR, JDG, AZSW, DID-AFF, DID-TR, ECF n).

---

## 0. Decisions in brief

1. **Cold open: A, "The Camera"** (14/16). B, "In Her Own Words", scored 12; C, "The One Login", scored 11.
   - A is built on an exhibit no rival has used: FBI affidavit p14.
   - It keeps the shelf photo, which The Empty Chair already owns, out of the open.
   - It saves the two strongest later beats: the One Login (midpoint) and FEDERAL PRISON (Exhibit D).
   - It sets up an echo ending. She was asked to be "the U.S. face", and a company's camera found hers.
2. **Spine:** S5 braided "Inside the Machine", in Exhibits A–F (from 21b §5), re-cut around the camera.
   - **Promise 1:** where the laptops and the money really went, and what that one login showed. Paid at **8:15 (51.6%)**.
   - **Promise 2:** what she understood, in her own words. Opened at 8:15, paid in Exhibit D and the ledger.
   - **Late twist:** "The farm didn't close." Starts at **13:40 (85.4%)**; the BC beat lands at 14:20 (89.6%).
   - **Ending:** echo line → bridge to Arup.
3. **All six brainstorm checks are resolved (§1).** Two corrections to 21b came out of them:
   - The BC raid happened in **April 2026**; it was only *reported* on 2 Dec 2026.
   - The forfeiture is **$284,666.92** (court order). DOJ's $284,555.92 is a typo.
4. **Empty Chair check, done today.** I pulled the transcript of f5D_FWgyF3Y (`web/downloads/The FBI Found 90 Laptops in Her House. Every One Had a Job. transcript.md`).
   - It is a broad explainer. Chapman gets about 1 minute (2:16–3:29).
   - It uses none of our exhibits: no affidavit, camera screenshot, Dandong login, her messages or court documents.
   - **But it does use two "caught on the first day" beats (KnowBe4 in 25 minutes; HYPR on day one), and it ends on "next time a new coworker never turns on their camera…".** So our camera beat must be framed as *the facilitator caught*, not *the worker caught*. The packaging in §5 is built that way.

**The chosen cold open, verbatim (116 words; ~44 s at 165 wpm including a 2-s silence):**

> May the eighth, twenty twenty-three. An insurer watches a new hire's laptop. Day one. It tries to install remote-access software. <short pause> A login attempt arrives from the Seychelles. Security switches on the camera.
> *[2 s silence. On screen: FBI affidavit p14, highlighted: "turned on the laptop's camera. The camera captured a screenshot of CHAPMAN." Bug: ALLEGED · SWORN FBI AFFIDAVIT]*
> He'd said he was recovering from surgery, at his parents' place. The camera found a woman in Arizona. Prosecutors say she helped workers into jobs at three hundred and nine companies. Those jobs brought in seventeen point one million dollars. She kept about one in every hundred. Christina Chapman. Convicted. Says she never knew who the workers were, though prosecutors say they were North Korean. The FBI affidavit describes that photo. It also describes one login, <short pause> from a city on the North Korean border.

---

## 1. The brainstorm's six checks (21b §7), resolved against the documents

| # | Check | Result | Status |
|---|---|---|---|
| 1 | **Statement of Offense wording** | Confirmed in the ECF 23 OCR.<br>• "I can go to FEDERAL PRISON for falsifying federal documents." ¶14(b), p10. The OCR reads "Tijn the future" for "In the future"; check the page image before on-screen use.<br>• "I do it practically EVERYDAY!" ¶13(d), p6 (OCR "T do it").<br>• "We need someone who looks like Andy." ¶18(d), p15.<br>• "I did my best to copy your signature" ¶14(a), p9.<br>• "Who do I say I am?" ¶13(a), p4–5.<br>• "I could go to prison for fraud for that… I am willing to try one more time." ¶18(c), p13–14.<br>• The prosecutor read the lawyer-warning messages (1 & 5 Jul 2022, Jun 2023) in court: TR pp18–19. | ✅ Resolved. On-screen quotes must be typed from the page **images**, not the OCR |
| 2 | **21 Sep 2023 badge exchange** ("So it's a stolen identity... And you're asking me to have my assistant handle something that is illegal.") | Indictment only: IND ¶23(n), OCR line ~745. **Not in the SoO** (no "badge" anywhere in ECF 23). | ✅ Resolved: **ALLEGED** tier. Narrate "the indictment says she wrote". Never name or depict the assistant |
| 3 | **FBI search date** | Warrant signed and filed **25 Oct 2023** (AZSW docket).<br>• SoO ¶6: conspiracy ran "until on or about October 26, 2023".<br>• DID-AFF: "On or about October 27, 2023, the FBI conducted a court-authorized search".<br>• GSM p10: "In and around October 2023".<br>2 Aug → 26/27 Oct = **85–86 days ≈ twelve weeks**. | ✅ Resolved. Say "**late October twenty twenty-three**". "About twelve weeks after" the FEDERAL PRISON message is safe |
| 4 | **$952,109 / "Frank C." tier** | Only the indictment's false-wages table, IND ¶23(hhh) p40. The SoO uses the "Frank C." identity (¶13(f)–(g)) but not the total. | ✅ Resolved: **ALLEGED** ("the indictment lists…"). Initials only |
| 5 | **FBI shelf photos: rights** | The DOJ OPA release (24 Jul 2025) carries `chapman1_0.png` and `chapman2_0.png`. Both have DOJ alt-text and titles ("Chapman Photo_1/2") and **no third-party credit line** in the saved HTML. Higher-res copies sit in the government's own filing (GSM ECF 33 p10). | ✅ Resolved: US federal government work, public domain. Paint out every sticky note. **Use for ≤5 s in Exhibit E only**; not in the cold open or thumbnail (Empty Chair owns that image) |
| 6 | **Late-twist sources** | • **DOJ OPA, 6 May 2026** (opened today): Knoot (M.D. Tenn., 18 months, sentenced 1 May) and Prince (S.D. Fla., 18 months, 6 May), "the 7th and 8th Sentences of U.S.-Based 'Laptop Farmers' Secured in last 5 Months"; together nearly 70 companies and >$1.2M. https://www.justice.gov/opa/pr/two-us-nationals-sentenced-facilitating-fraudulent-remote-information-technology-worker-0<br>• **Radio-Canada/CBC *the fifth estate*, 2 Dec 2026** (opened today): an RCMP cybercrime team got a warrant **27 Apr 2026** and raided a **Surrey, B.C.** townhome the next day. The occupant "has not been charged", is unnamed by his own condition, and there is "no indication he knew". Records are sealed; investigation ongoing. https://ici.radio-canada.ca/rci/en/news/2304441/b-c-home-suspected-of-hosting-north-korean-laptop-farm-raided-by-rcmp<br>• **Didenko:** 60 months on 19 Feb 2026, same judge (DOJ USAO-DC + Didenko ECF 30/34/35, in SOURCE_LOG). | ✅ Resolved, with a **correction to 21b**: the BC raid was April 2026, not December. Script it as "a home police **suspected** of hosting a laptop farm". Never identify the occupant or the street. **Re-check all three within 48 h of publish** |

**Other things found while checking (not on the list):**
- **"One person was denied unemployment benefits"** because a worker was using their Social Security number: **GSM p13** [P, government memo → ALLEGED].
- **"False tax liabilities for more than 70 U.S. persons":** SoO ¶10 [R].
- **"The U.S. face":** IND ¶23(a) p13. The prosecutor also told the court she said this to the FBI, and that she "never met a single person" and never learned the company's name (TR p19).
- **21b items now dropped as unverified in the record:** "about thirty laptops still running" and "$900/month rising to $7k" (both Bloomberg, which wasn't read: paywall), and "first invoice $2,832 on 30 Nov 2021" (from 17; not in 21a's checked set).
- The Didenko affidavit says agents found "more than 90 computers being run through remote connections". Use "more than ninety laptops".

**Still open (cannot close before publish week):** the docket and BOP status 48-h re-check (21a §11), and the John Does' status. No co-defendant appeared in court (TR shows only Chapman), so the echo line is safe as written.

---

## 2. Three cold-open drafts, timed and scored

Timings were computed by `timing.py` at **165 wpm (hook tempo, 13 §5)** for A, and at 160 wpm for B and C. Explicit silences are added; `<short pause>` tags add ~0.3 s each. The scoring rubric is 21b §3.1's seven tests (0–2 each) plus an eighth: **"Distinct from The Empty Chair, and keeps later payoffs unspent"**. Maximum 16.

### A. "The Camera": 116 words, ~44.2 s
Text in §0. Source per line:
- AZSW ¶21: "recovering from surgery", "his parents address, the Subject Premises".
- AZSW ¶22–23: SOC notified on 8 May; remote-access download attempt; ~38 minutes later a login attempt from a VPS in Victoria, Seychelles.
- AZSW ¶24 p14: "SOC blocked the download, turned on the laptop's camera. The camera captured a screenshot of CHAPMAN."
- DOJ 24 Jul 2025: 309 companies.
- SoO ¶10: $17.1M.
- [I] $176,850 ÷ $17.1M = 1.03%.
- GSM p8/p14: her position.
- AZSW ¶38(b) p20: the Dandong login.

| Gate (20a §6.1) | Lands at | Verdict |
|---|---|---|
| Dated line 1 | 0:00 (word 1) | ✅ |
| Stakes number benchmarked (target 0:12) | 309 at 0:20; "one in every hundred" at ~0:28 | ⚠ late |
| Reversal by 0:20 | On screen "…of CHAPMAN" 0:11.6–0:13.6; spoken "found a woman in Arizona" 0:17.6 | ✅ |
| Named gap by 0:35 (stretch 0:45) | "one login, from a city on the North Korean border" 0:39.5–0:44 | ⚠ late (inside 0:45) |
| ≤45 s / ≤120 words | 44.2 s / 116 | ✅ |

### B. "In Her Own Words": 112 words + 3-s silence, ~45.0 s

> August the second, twenty twenty-three. A woman in Arizona messages a group chat.
> *[3 s silence. On screen, typing on: "I can go to FEDERAL PRISON for falsifying federal documents." RECORD · ADMITTED · SoO ¶14(b)]*
> Then she went back to work. Her job, prosecutors say, was to be the American address for workers who weren't in America. Sixty-eight stolen or borrowed identities. Three hundred and nine companies. Seventeen point one million dollars passed through, <short pause> and she kept about one in every hundred. Prosecutors say the workers were North Korean. <short pause> She says she never knew. On that question, her messages settle nothing at all. They do settle another one. Thirteen months earlier, she'd written that a lawyer had warned her. So why didn't she stop? It started with one message, on LinkedIn, in twenty twenty.

Sources:
- SoO ¶14(b) (message).
- GSM p4 / DOJ (68, 309).
- SoO ¶10 ($17.1M).
- TR p18 (1 Jul 2022 lawyer message; 2 Aug 2023 − 1 Jul 2022 = 13 months).
- IND ¶23(a) (LinkedIn, Mar 2020).

| Gate | Lands at | Verdict |
|---|---|---|
| Dated line 1 | 0:00 | ✅ |
| Benchmarked number | 68 / 309 at 0:16–0:20; benchmark ~0:24 | ⚠ late |
| Reversal by 0:20 | "Then she went back to work." 0:08 | ✅ |
| Named question by 0:35 | P2 at 0:33; "So why didn't she stop?" 0:39 | ⚠ borderline |
| ≤45 s | 45.0 s at 160 wpm (44 s at 165) | ✅ just |

### C. "The One Login": 117 words, ~43.9 s

> July the third, twenty twenty-two. A device in Dandong, China, logs into an American woman's payment account. Dandong sits on the border with North Korea. Every other time, that device hid its location. This once, it didn't.
> *[On screen: AZSW p20 highlight "the only time the device did not utilize an anonymization service". ALLEGED · SWORN FBI AFFIDAVIT]*
> The account belonged to Christina Chapman, in Arizona. Prosecutors say she helped workers get jobs at three hundred and nine companies. Those jobs brought in seventeen point one million dollars, <short pause> and she kept about one in every hundred. Prosecutors say the workers were North Korean. <short pause> She says she never knew. An FBI agent swore she'd have had to be in direct contact with whoever logged in that day. So how did a house in Arizona end up answering to Dandong?

Sources:
- AZSW ¶38(b)–(c) pp20–21 (login, "only time", her MFA contact inference).
- SoO ¶13(k) (Dandong "a city on the border with North Korea").
- DOJ; SoO ¶10; GSM.

| Gate | Lands at | Verdict |
|---|---|---|
| Dated line 1 | 0:00 | ✅ |
| Benchmarked number | 309 at 0:17; benchmark ~0:24 | ⚠ late (best of the three) |
| Reversal by 0:20 | "This once, it didn't." 0:12 | ✅ |
| Named question by 0:35 | 0:39 | ⚠ |
| ≤45 s | 43.9 s | ✅ |

### Scores

| Test (0–2) | A Camera | B Own Words | C One Login |
|---|---|---|---|
| 1 First frame = thumbnail object, moving, passes mute test | **2**: laptop camera LED clicks on, affidavit line types in | 1: text-on-black; legibility at 160 px is a risk | 1: login card/map is abstract |
| 2 Dated, specific moment in line 1 | 2 | 2 | 2 |
| 3 Number benchmarked by 0:12 | 1 | 1 | 1 |
| 4 Reversal by ~0:20 | 2 | 2 | 2 |
| 5 Named question + withheld detail by 0:35 | 1 | 1 | 1 |
| 6 Fact/legal safe | 2: every line tiered; affidavit attributed | 2 | 1: the MFA-contact line sits closest to "she knew"; attributed but heavy for a cold open |
| 7 Our edge (exhibits rivals don't have) | 2: AZSW p14 appears in no video (21a §8 #1; Empty Chair checked today) | 2: rare (the audio podcast quoted other SoO lines, not this one) | 2: AZSW p20 appears nowhere |
| 8 Distinct from Empty Chair + keeps later payoffs unspent | 2: no shelf; saves the One Login (midpoint) and FEDERAL PRISON (Exhibit D); sets up the echo | 1: spends Exhibit D's Silence-Rule peak at 0:05 | 1: spends the midpoint reveal at 0:12 |
| **Total /16** | **14** | **12** | **11** |

**Pick: A.**
- **Its one weakness is the late stakes number** (0:20 rather than 0:12). The fix is visual, not verbal: the Loss Counter ghosts in at 0:10 under "Security switches on the camera", reading `309 COMPANIES · $17.1M`, so frame-reading viewers get the stakes 10 s before the voice says them.
- **Keep B** as the cold open of the 60-s "One Exhibit" Short (21b §3.4), and as the intro A/B variant if YouTube's intro test reaches us.
- **Keep C** as the midpoint, where it pays Promise 1.

---

## 3. Full episode outline (16:00, ~2,450 words, 155 wpm body)

Markers:
- **18 ⟲** micro re-hooks, **5 ◆** premise returns, **4 ▲** cliffhangers.
- The longest gap between markers is **65 s**.
- **Midpoint at 51.6%, late twist from 85.4%.**
- Natural mid-rolls at 5:30 and 10:45. Subscribe asks at ~1:35 and ~12:25 only.
- "We" appears ≤4 times.

| Clock | Beat (what is said / shown) | Marker | Source (doc ¶/page) · tier |
|---|---|---|---|
| **0:00–0:45** | **COLD OPEN A: The Camera** (scripted, §0/§4) | ⟲0:18 "found a woman in Arizona" · ⟲0:29 "one in every hundred" · ?P1 0:44 | AZSW ¶21–24 pp13–14 {A}; DOJ 24 Jul 2025; SoO ¶10 {R}; GSM p8/14 {C}; AZSW ¶38(b) {A} |
| 0:45–0:50 | Title card `FILE 001 · U.S. v. CHAPMAN · 1:24-cr-00220-RDM` | — | Docket |
| **0:50–3:05** | **EXHIBIT A: The Offer** (scripted, §4) | | |
| 0:50 | Mar 2020, Minnesota: LinkedIn approach to "be the U.S. face". She never met them and never learned the company name | | IND ¶23(a) p13 {A}; TR p19 {A} |
| 1:05 | Her account: born in Busan to a US Marine father; mother's cancer 2018; bootcamp; wanted a Mon–Fri job for weekends with her mother | ⟲1:22 "It came looking for her" | DSM pp2–3 {C}; LTR p1 {C} |
| 1:30 | Channel promise + soft subscribe | — | — |
| 1:45 | The job per the record: company laptops to her house; her address used for remote workers from at least Jan 2021, with no evidence any lived there; laptops addressed to others; the "Jerry P." paycheck, Nov 2021 | | SoO ¶8 {R}; AZSW ¶16 {A}; SoO ¶13(f), ¶18(a) {R} |
| 2:15 | Back to the camera: "recovering from surgery at his parents' place" was her house | ◆2:15 | AZSW ¶21 {A} |
| 2:25 | Money in: 90 transfers from the "Haoran Xu" account, Mar 2021–Mar 2023, memos "Web Design", "Service Fee"; ≈$143K. Xu = alias, charged, at large | ⟲2:40 | SoO ¶21(b) {R}; IND (John Doe 2), State RFJ {R} |
| 3:00 | "Every laptop carried a name. Not hers. And not the person who'd use it." | ▲3:05 | SoO ¶7, ¶13(f) {R} |
| **3:05–5:30** | **EXHIBIT B: The Names** (victims first, initials only) | | |
| 3:05 | Cody W.: "The news came just as we had a baby…"; "someone broke into my life, impersonated me, and left me to pick up the pieces." On screen, in silence (a private filing; brief fair-dealing quote; no AI voice) | | ECF 47-2 pp1–2 {C} |
| 3:25 | 68 identities; false tax liabilities for 70+ people; one person denied unemployment because a worker was using their SSN | ⟲3:45 | GSM p4, p13 {A}; SoO ¶10 {R} |
| 3:55 | 25 Feb 2022: a background-check account in her name, paid with her debit card, ran 80+ searches on 57 identities through Aug 2023. **Describe only; no site names, no method** | | SoO ¶11 {R} |
| 4:10 | The government's own eligibility system was fed false information **more than a hundred times** | ⟲4:20 | SoO ¶10, ¶14 {R} |
| 4:30 | "F.C.": the indictment lists **$952,109** in false wages under one American's identity. "They never did those jobs." Benchmark: [I] roughly fifteen years of a typical US full-time salary; verify against BLS median earnings before use, or drop the benchmark | | IND ¶23(hhh) p40 {A} |
| 4:55 | "Irving B. isn't real person's name": some names weren't stolen, they were invented (17 Mar 2023). Hold her reply for Exhibit D | | SoO ¶18(c) {R} |
| 5:10 | Back to the camera: "The new hire on the insurer's laptop had a name too. The affidavit blacks it out." | ◆5:10 | AZSW ¶21 (Individual 2, redacted) {A} |
| 5:25 | "All of those paychecks needed somewhere to land." → mid-roll | ▲5:30 | SoO ¶17–19 {R} |
| **5:30–7:40** | **EXHIBIT C: The House** (her mechanics, her words; psychology level) | | |
| 5:30 | Oct–Nov 2022: U-Haul from Minnesota to a rented house in Litchfield Park, Arizona. Two assistants worked there. **Never named, never shown** | | AZSW ¶12, ¶16 {A}; GSM p10 {A} |
| 5:45 | **Silence Rule #1:** "I do it practically EVERYDAY!" (11 Apr 2022, about installing remote-access software; VO says "remote-access software", not the brand) | ⟲6:00 | SoO ¶13(d) p6 {R} |
| 6:05 | **Silence Rule #2:** "Who do I say I am?" / "It's going to have my name on it, right?" On a call with a company's IT staff. **No date on air** (the record's date is impossible) | | SoO ¶13(a) pp4–5 {R} |
| 6:25 | **Silence Rule #3:** "I did my best to copy your signature." (Apr 2022, on a federal employment form) | | SoO ¶14(a) p9 {R} |
| 6:40 | Money mechanics, one hop per sentence, no method: 16+ paychecks in other people's names deposited (~$61,271); direct deposits; money sent on. Her fees: **$176,850** over two years. Benchmark: "about one dollar in a hundred" (premise return to the open). She told the FBI $6–8K a month | | SoO ¶19, ¶21–22 {R}; TR pp19–20 {A} |
| 7:00 | The government jobs: "Dong C." put "Christina" as his **spouse** on contractor paperwork and sat silent in meetings until he was let go; "Royd L." quit a DHS contract citing a family death when fingerprints were required | ⟲7:05 | SoO ¶16(b)–(c) {R} |
| 7:20 | "Some of the laptops that came to that house were never meant to stay." | ◆7:25 | SoO ¶13(k) {R} |
| **7:40–8:50** | **MIDPOINT: Promise 1 paid** (Reveal mode) | | |
| 7:40 | Zoom out: Dec 2022–Aug 2023, **49** devices shipped abroad, most to Dandong, **35** packages in about eight months; others to Karachi, Shenyang, Yanji, Dubai, Abuja | | SoO ¶13(k) {R}; IND ¶23(ggg) {A}; GSM p14 {A} |
| 7:55 | The money: "Haoran Xu"'s account lists a Dandong address "less than one mile from the North Korea border" | | AZSW ¶41 p22 {A} |
| 8:05 | **The One Login** (cold open C's material): 3 Jul 2022, the Dandong device's only login without an anonymiser; two days later it is back "in" Los Angeles. AZSW p20 on screen | **!P1 8:15 (51.6%)** · ⟲8:15 | AZSW ¶38(b)–(c) pp20–21 {A} |
| 8:25 | Prosecutor: "A simple Google search for Dandong would have told Ms. Chapman…" **Promise 2 in the same breath:** "The boxes went to the border. What the court had to weigh was what she understood about where they were going." | ?P2 8:30 | TR p18 {A} |
| **8:50–10:45** | **EXHIBIT D: What She Knew** (her words; defence card; steelman) | | |
| 8:50 | 28 Jun 2022: "what happens when my bank account gets flagged… I get in trouble and go to prison." On screen | ⟲8:50 | SoO ¶18(b) {R} |
| 9:05 | 1 Jul & 5 Jul 2022: a lawyer's warning, read aloud in court by the prosecutor: "most of what I do for you guys could put me in federal prison" | | TR pp18–19 {A} (her words, read by the prosecutor) |
| 9:20 | 17 Mar 2023, "Irving B.": "I could go to prison for fraud for that… I am willing to try one more time." | ⟲9:25 | SoO ¶18(c) {R} |
| 9:35 | April 2023: her mother dies. One line, no music swell | | DSM p4 {C} |
| 9:45 | Jun 2023: "I am working for people in a country considered an enemy of the U.S. I have already been advised by a lawyer about the laws I am breaking." | | TR p19 {A} |
| 10:00 | **Silence Rule #4 (the line B would have spent):** 2 Aug 2023: "I can go to FEDERAL PRISON for falsifying federal documents." | | SoO ¶14(b) p10 {R} |
| 10:10 | 21 Sep 2023, **the indictment says** she wrote: "So it's a stolen identity… you're asking me to have my assistant handle something that is illegal." | ⟲10:20 | IND ¶23(n) {A} |
| 10:20 | **!P2 paid here:** what the record shows she understood. **Defence card + steelman:** she says she didn't know they were North Korean; kept going out of fear of losing the means to care for her terminally ill mother; her lawyer called her "a pawn", and said Pakistan came to her mind when "enemy" was discussed. **Judge:** she "knew she was assisting some enemy of the United States. It is not clear which enemy she thought…" | | GSM p8/14 {C}; DSM p4 {C}; TR p29 {C}; TR p32 {R} |
| 10:40 | "About twelve weeks after that federal-prison message, she was at a concert in California. Her laptops weren't." → mid-roll | ▲10:45 | GSM p15; TR p20 {A} |
| **10:45–12:30** | **EXHIBIT E: The Search** | | |
| 10:45 | How the file came together, per the affidavit: her own TikTok (6 Jun 2023) showed "more than ten laptops" apparently running (**described, never rebroadcast**); company records; the camera. **No claim about which came first** | | AZSW ¶15, ¶18–24 {A} |
| 11:05 | 6 Sep 2023: a cyber-security firm's tip linked three identities to her farm (late, corroborating). 3–6 Oct 2023: another laptop farmer's customer re-routed a laptop to her ("I've received laptop and set it up") | ⟲11:15 | DID-AFF ¶61, ¶63 {A} |
| 11:25 | 4–10 Oct: FBI surveillance. **25 Oct: warrant signed. The same day** she sent a receipt for a laptop shipped to **Pakistan**, for a worker who had taken leave and was downloading company data | | AZSW docket, ¶11–14 {A}; SoO ¶13(h) {R} |
| 11:45 | Late Oct: more than ninety laptops seized. **Shelf photo ≤5 s, notes painted out** | | DOJ; GSM p10 {A} |
| 11:55 | The group chat: "the FBI is at my house" (**profanity bleeped**); "delete everything"; she deleted "maybe 10 conversations", then admitted it to the FBI on 1 Nov 2023 (an obstruction factor) | ⟲12:05 | GSM p15 {A} (her words in the FBI transcript) |
| 12:10 | The revision: $6.8M at indictment → **$17.1M** once records came in (struck through on screen) | | GSM p6 {A}; IND {A} |
| 12:20 | Late subscribe ask, tied to the cliffhanger: "before the last piece of this file…" | ▲12:25 | — |
| **12:30–13:40** | **EXHIBIT F: The Ledger** (Court outcome mode) | | |
| 12:30 | 8 May 2024 indictment (sealed); arrested 15 May; $5M State Dept reward for the network; plea 11 Feb 2025 to wire-fraud conspiracy, aggravated identity theft, money-laundering conspiracy | | IND; ECF 12; State RFJ; PLEA {R} |
| 12:45 | 9 May 2025: the court found she couldn't afford the flight to her own sentencing. The Marshals paid **one way**: "not her return travel" | ⟲12:55 | ECF 28 {R} |
| 13:00 | 24 Jul 2025: guidelines **262–372 months**; deal 94–111; government asked 111; **102 months**, remanded that afternoon. Judge: "exceedingly unlikely" she reoffends; "make good use of the time" | | TR p7, p32, p34, p42; JDG {R} |
| 13:20 | Supervised-release condition: no "remote desktop application" (**generic wording in VO**). Restitution **$20,057.15** (one victim's loss = one $3,960.16 laptop) against $17.1M; forfeiture **$284,666.92**. BOP: projected release 7 Apr 2032, as of the locator check | | TR p38; ECF 49, 48; ECF 43; BOP {R} |
| 13:35 | Ledger card stamps: **CASE CLOSED** (her) · **STILL OPEN** ("Han", "Xu", "Jin": charged under aliases, at large) | | IND; State RFJ {R} |
| **13:40–14:40** | **LATE TWIST: "The farm didn't close."** (Reveal mode) | | |
| 13:40 | One company's payroll still listed a fake engineer at "Location: Arizona" through 22 Nov 2023, about four weeks after the search. "The record doesn't say why." | ⟲13:45 | ECF 47-3 p6 {R}; reason unknown, no inference voiced |
| 13:55 | Same judge, Feb 2026: Didenko, the "one-stop shop", got 60 months; she got 102. The judge's stated reasoning (US citizen; what she knew), facts only, no "unfair" | | DID-TR pp27–29, 35; Didenko ECF 30, 35 {R} |
| 14:10 | May 2026: two more American "laptop farmers", 18 months each, the "7th and 8th" sentenced in five months | | DOJ OPA 6 May 2026 {R} |
| 14:20 | April 2026, Surrey, B.C.: Mounties raid a home they **suspected** of hosting a laptop farm; the occupant hasn't been charged and isn't named; the records are sealed | ⟲14:20 (89.6%). His press quotes are **not** used | Radio-Canada/CBC 2 Dec 2026 [N] |
| **14:40–15:35** | **THE 3 CHECKS** (general safety guidance, not advice) | ◆14:40 back to the camera | — |
| | For companies: **one address, one person.** A device shipped to an address that isn't the hire's home is a stop sign. **Meet the human** on live video at onboarding and at device handover | ⟲15:05 | FBI PSA May 2024 (linked in the DOJ 24 Jul 2025 release) |
| | For you, or someone you love job-hunting online: **a "job" that asks you to receive laptops, keep them running, or deposit someone else's pay is not a job.** Report it: IC3 (US) · ReportCyber (AU) · Action Fraud (UK) · Canadian Anti-Fraud Centre | | — |
| **15:35–15:50** | **ECHO:** "In twenty twenty, strangers asked her to be the U.S. face of their company. Prosecutors say she never saw a single one of theirs. Three years later, a company switched on a camera, and hers was the face it found." "Case closed. For her." | ◆15:35 | IND ¶23(a); TR p19; AZSW ¶24 |
| **15:50–16:00** | **BRIDGE:** "She was the face for people no one could see. Next: a company video call where, police say, the faces on screen weren't real people at all." → Arup (FILE 002); end screen = season playlist | — | 17 §1 (HK police via CNN/Guardian/LCQ9) |

**Gap check:**
- Marker times: 0:18, 0:29, 1:22, 2:15, 2:40, 3:05, 3:45, 4:20, 5:10, 5:30, 6:00, 7:05, 7:25, 8:15, 8:50, 9:25, 10:20, 10:45, 11:15, 12:05, 12:25, 12:55, 13:45, 14:20, 14:40, 15:05, 15:35.
- Longest gap: 65 s (6:00→7:05). Every gap is ≤75 s.
- The full script still has to pass the linter (Gate 1); only 0:00–3:05 is written so far.

---

## 4. Narration, 0:00–3:05 (as in `work/scriptcraft/chapman/first3min.md`)

`[…]` lines are not spoken; `{R}{A}{C}` are tier tags and ⟲ ◆ ▲ ?P1 are markers. The linter and `tts_prep.py` strip all of these. Silences are cut in the edit.

```
## 00:00 COLD OPEN A - THE CAMERA
May the eighth, twenty twenty-three. An insurer watches a new hire's laptop. {A}
Day one. It tries to install remote-access software. <short pause> A login attempt arrives from the Seychelles. {A}
Security switches on the camera. {A}
[SILENCE 2s]
[SCREEN: FBI affidavit p14, highlighted: "turned on the laptop's camera. The camera captured a screenshot of CHAPMAN." · bug ALLEGED · SWORN FBI AFFIDAVIT]
He'd said he was recovering from surgery, at his parents' place. {A}
The camera found a woman in Arizona. ⟲
Prosecutors say she helped workers into jobs at three hundred and nine companies. {A}
Those jobs brought in seventeen point one million dollars. She kept about one in every hundred. {R} ⟲
Christina Chapman. Convicted. Says she never knew who the workers were, though prosecutors say they were North Korean. {R} {C} {A}
The FBI affidavit describes that photo. {R}
It also describes one login, <short pause> from a city on the North Korean border. ?P1

## 00:45 TITLE CARD
[SCREEN: FILE 001 · U.S. v. CHAPMAN · 1:24-cr-00220-RDM]
[SFX: DTMF motif + case stamp · 4s, no voice]

## 00:50 EXHIBIT A - THE OFFER
Exhibit A. <short pause> March twenty twenty, Minnesota. {A}
A message arrives through Christina Chapman's LinkedIn page. {A}
The sender wants her to be, in the indictment's words, "the U.S. face" of their company. {A}
[SCREEN: Indictment ¶23(a) p13, highlight "be the U.S. face" · bug ALLEGED · INDICTMENT]
Prosecutors told the court she never met a single person she worked for, <short pause> and never even learned the company's name. {A}
Here's who she was, by her own account and her lawyers'. {C}
She was born in Busan, South Korea, where her father was serving with the US Marines. {C}
In twenty eighteen, her mother was diagnosed with cancer, and Chapman enrolled in a computer bootcamp to help pay for her care. {C}
She told the judge she'd wanted a Monday-to-Friday job, so she could be with her mother at weekends. {C}
This one was remote. <short pause> It paid. <short pause> And it came looking for her. ⟲
[SCREEN: defence card · HER ACCOUNT · DEFENCE SENTENCING MEMO + HER LETTER TO THE COURT]
We built this file from the court record. <breath> The indictment, her plea, the sentencing transcript, and a sworn FBI affidavit.
If you want the next file the day it opens, subscribing is how you'll get it.
Here's what the record says the job was. {R}
Companies hired remote workers, <short pause> and the workers' company laptops went to her house instead. {R}
An FBI agent swore that from at least January twenty twenty-one, her address was listed as home for remote workers. {A}
The agent found no evidence that any of them lived there. {A}
The laptops arrived addressed to other people. {R}
In November twenty twenty-one, a paycheck arrived as well, made out to someone the record calls Jerry P. <short pause> She offered to deposit it for them. {R}
Remember the insurer's new hire, recovering from surgery at his parents' place? <short pause> The affidavit says that address was her house. ◆ {A}
Money moved toward her, too. <short pause> From March twenty twenty-one, an account in the name Haoran Xu sent her ninety separate payments. {R}
The notes on them said things like web design. <short pause> Service fee. {R}
Over two years, they added up to about one hundred and forty-three thousand dollars. ⟲ {R}
Haoran Xu is an alias. <short pause> That person is charged, presumed innocent, and still at large. {R}
And every laptop that came to her door carried a name. <short pause> Not hers. <short pause> And not the name of the person who would actually use it. ▲ {R}
```

**Line-by-line sourcing for Exhibit A:**
- IND ¶23(a) p13 ("through her LinkedIn page… 'be the U.S. face'").
- TR p19 (never met a single person; never obtained the company's name).
- DSM p2 (Busan; father stationed with the USMC); DSM p3 (mother's renal cancer 2018; bootcamp "to help her mother retire and afford her treatment").
- LTR p1 ("Monday through Friday… present for my mom on the weekends").
- SoO ¶8 (laptops hosted at her residences).
- AZSW ¶16 p12 ("since at least January 2021 as the residential address… no evidence that these employees so reside").
- SoO ¶13(f) (shipment addressed to "Frank C." at her residence).
- SoO ¶18(a) p13 ("Jerry P." check, 30 Nov 2021; she offered to deposit it).
- AZSW ¶21 ("his parents address, the Subject Premises").
- SoO ¶21(b) p15 (Xu's account sent hers 90 transfers, ~$142,919, Mar 2021–Mar 2023, notes "Service Fee… Web Design…").
- IND (Count 6, John Doe 2 "Haoran Xu") and State RFJ (charged, at large).

**Legal pass on this excerpt:**
- No victim is named; only initials are used ("Jerry P.").
- No assistants appear.
- No profanity.
- No tool brand is named ("remote-access software").
- Every perpetrator quote is on screen only.
- Her background comes only from her own filings, labelled HER ACCOUNT.
- "Convicted" is used only for her.
- "Charged, presumed innocent" is used for the alias.

---

## 5. Packaging: three title + thumbnail pairs (distinct from The Empty Chair)

**The Empty Chair's pilot-adjacent video** (f5D_FWgyF3Y, 627K views): title "The FBI Found 90 Laptops in Her House. Every One Had a Job."; thumbnail = the real FBI shelf photo + red chip "REAL EVIDENCE PHOTO" + "WHO WAS TYPING?"; its script closes on "who's really on the other side of that screen?".

All three of our pairs therefore:
- avoid the shelf photo, "90 laptops", "who's typing", and the provenance-chip + white/red-line template;
- keep a 40–60-character title;
- make no claim that she knowingly worked for North Korea.

| # | Title (chars) | Thumbnail | Why it's ours / risk |
|---|---|---|---|
| **1 · LEAD** (pairs with cold open A) | **A Company Switched On Its New Hire's Webcam. It Found Her** (57) | Near-black macro of a laptop's top bezel; the camera's green LED just lit, with a soft bloom. Below it, a viewfinder rectangle (white corner brackets) frames an **empty, out-of-focus room** with one warm lamp: no person, no face. One word, lower right, amber condensed caps: **NOT HIM.** No chip, no red. Built as our own 2.5D render (no AI face, no real photo) | Frame 1 of the open is this LED switching on, so the first-frame match holds. "It Found Her" is literally what the affidavit says. Differs from Empty Chair's worker-caught motif: ours is the *facilitator* found. **Risk:** "webcam" vs "laptop camera". The affidavit says "the laptop's camera", which is the same thing in plain English. Fine |
| **2 · QUOTE** (test-and-compare variant, or repackage at T+7d) | **'I Can Go to Federal Prison': The $17M Arizona Laptop Farm** (58) | Pure black; one large white chat bubble at ~55% width, "I can go to" small grey above, **FEDERAL PRISON** in heavy black condensed caps inside; a small amber typing-dots bubble beneath ("she kept going"). A faint cyan bokeh edge right (no shelf) | Her own *admitted* words (SoO ¶14(b)): the legally strongest strong title we have, and rare in the niche. **Risk:** text-on-black can look sparse at 160 px; test against 10 rival thumbnails (18 §1.3). Its first frame differs from cold open A, so use it only as the variant whose 0:00 frame is the Exhibit-D bubble *or* pair it with cold open B on a re-cut |
| **3 · SLIP** (Short + later repackage) | **Every Login Hid Its Location. Except One.** (41) | Dark map crop: Arizona pin at left, a red dotted line to a pin labelled **DANDONG** at the North Korean border. Over it, a stack of five grey login cards reading `LOCATION: HIDDEN`, and one card pulled forward in white: `LOCATION: DANDONG, CHINA · 3 JUL 2022`. Text: **ONCE.** | Literally true (AZSW ¶38(b): "the only time the device did not utilize an anonymization service"). Nobody has used it. A mechanism-mystery title with no person named. **Risk:** abstract for cold traffic; best as the 60-s "One Exhibit" Short title, or for a repackage |

Title-pattern rotation: the three shapes differ (event + reveal, quote, paradox), which helps with 22e §0.2's formula-title risk across the season.

---

## 6. Lint output (script_lint.py v2, run 12 Dec 2026)

All narration files are clean: **0 flags, 0 REVIEW items** each. Cold opens were linted at 165 wpm with `--partial`; the full first-3-minutes file at 155 wpm with `--partial`, since Promise 1 is paid at 8:15, outside the excerpt.

```
# co_A_camera.md  (--wpm 165 --partial)
words 116 · est. 0:42 at 165 wpm · sentences 16
sentence words: mean 7.2 · median 7.0 · sd 4.0 · <=6w 44% · >=25w 0%
re-hook markers 2
[   --] INFO  P1 opened at 37s, not paid in this file (excerpt)
[ 0:00] INFO  first number/date word at word 1 (target <= 10)
0 flags, 0 REVIEW items.

# co_B_ownwords.md  (--wpm 165 --partial)
words 112 · est. 0:40 at 165 wpm · sentences 14
sentence words: mean 8.0 · median 6.5 · sd 3.6 · <=6w 50% · >=25w 0%
re-hook markers 3
[   --] INFO  P1 opened at 37s / P2 opened at 29s (excerpt)
0 flags, 0 REVIEW items.

# co_C_login.md  (--wpm 165 --partial)
words 117 · est. 0:42 at 165 wpm · sentences 12
sentence words: mean 9.8 · median 8.0 · sd 4.4 · <=6w 25% · >=25w 0%
re-hook markers 2
0 flags, 0 REVIEW items.

# first3min.md  (--wpm 155 --partial)
words 472 · est. 3:02 at 155 wpm · sentences 51
sentence words: mean 9.3 · median 8 · sd 5.3 · <=6w 33% · >=25w 0%
target (22d R10): body chapters mean 10-13 · sd >= 5 · <=6w 18-32% · >=25w <= 5%  (cold open alone: mean 6-10)
re-hook markers 6
[   --] INFO  P1 opened at 40s, not paid in this file (excerpt)
[ 0:00] INFO  first number/date word at word 1 (target <= 10)
[   --] INFO  but/so/then/instead links: 2 (4.2 per 1k words); 'and then': 0
0 flags, 0 REVIEW items.

# Exhibit A body only (0:50–3:05)
words 356 · mean 10.2 · median 10 · sd 5.6 · <=6w 29% · >=25w 0%   → inside the R13 body target
```

**What the fixes were:**
- Cold opens: trimmed to ≤120 words and ≤45 s. A's stakes number was moved inside the first 60 words (COLD OPEN flag). Three FLAT RHYTHM runs were broken by merging sentences.
- Exhibit A: short sentences merged to lift the mean from 8.4 to 10.2 and the SD to 5.6. Attribution moved to the front ("An FBI agent swore that…"). A gendered pronoun for the affiant was removed.

**Known soft spot:**
- The excerpt's but/so rate (4.2/1k) is below the fern/LEMMiNO band (7–12).
- Exhibit A is set-up, so that's expected. Exhibits B–E must carry the turns; check at Gate 2, row 9.

`tts_prep.py` exported `first3min_tts_parts.json`: 2 parts, Hook + Exposition styles, 1 edit-silence cue, no errors.

---

## 7. Compliance against 09 A1 / 22e §9 B for what's written

| Check | Status |
|---|---|
| ⛔ Every factual VO sentence maps to a source (§2, §4 cites) | ✅ for 0:00–3:05; the claim log for the rest gets built as Exhibits B–F are written |
| ⛔ "Prosecutors say" / "she admitted" / "she says" wording matches tier | ✅ |
| ⛔ No victim full names; initials only | ✅ (Jerry P., F.C., Cody W. planned; ECF 39-2 never used) |
| ⛔ Her assistants never named or shown | ✅ (they appear only as "two assistants" in Exhibit C and "her assistant" inside the indictment quote) |
| ⛔ Explains, never instructs | ✅ no tool names, no steps; "remote-access software" only. The "Andy P." SIM exchange is **dropped** from the outline (how-to risk, 21a quote 7) |
| ⛔ No AI voice for any real person; perpetrator quotes on screen only; victims quoted on screen | ✅ |
| Profanity bleeped (FBI interview line) | Planned at 11:55; never in title or thumbnail |
| Protective context spoken in-video (outcome, red flags, where to report) | ✅ Ledger + 3 Checks |
| "Largest case" claims | Not used; if added, attribute to DOJ/the prosecutor ("one of the largest", TR p17) |

---

## 8. Open items before production
1. **Write Exhibits B–F + twist + checks + echo** to this outline, then run the full linter (no `--partial`) and the 22d §5 rubric. Target ≥85, no ⛔.
2. **Type every on-screen quote from the page images** (`work/sources/chapman/docket/img/`, `exhibits/`), not the OCR. Known OCR slips: "Tijn", "T do it", "Icast".
3. **48-h pre-publish re-checks:**
   - docket (any §2255 or amended judgment)
   - BOP locator
   - the John Does
   - the RCMP Surrey file (charges? unsealing?)
   - any newer DOJ laptop-farmer sentences (change "seventh and eighth in five months" if superseded)
4. **The $952,109 benchmark** ("roughly fifteen years of a typical US full-time salary") is unverified. Check the current BLS median weekly earnings, or drop the benchmark.
5. **Lexicon:** add Busan, Dandong, Seychelles, Litchfield, Haoran Xu, Didenko, Shenyang, Yanji, Abuja, and "Exhibit A" (22d §8.6) and verify by Whisper round trip.
6. **Gemini request schema:** confirm the field names in Google's current TTS guide before the first render (22d §8.8).
7. **Thumbnail 1 build:** a 2.5D render of the bezel, LED and viewfinder. Show it at 160 px next to Empty Chair's thumbnail and 9 others before choosing.

## 9. Files written or changed today
- `research/22d-script-craft.md` (new)
- `research/23-chapman-script.md` (this file)
- `work/scriptcraft/script_lint.py` (v2; v1 kept as `script_lint_v1_backup.py`)
- `work/scriptcraft/tts_prep.py` (new)
- `work/scriptcraft/chapman/`: `co_A_camera.md`, `co_B_ownwords.md`, `co_C_login.md`, `first3min.md`, `first3min_tts_parts.json`, `lint_*.txt`, `timings.txt`, `timing_A_165.txt`, `timing.py`, `wi.py`
- `web/downloads/f5D_FWgyF3Y.en.srt` + `The FBI Found 90 Laptops in Her House. Every One Had a Job. transcript.md` (The Empty Chair transcript, pulled for the overlap check)
