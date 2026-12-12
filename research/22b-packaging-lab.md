# 22b — Packaging lab: what wins the click in our niche, and the Chapman packaging re-scored after The Empty Chair

*Written Sat 12 Dec 2026 (AEDT) from data an earlier agent gathered on 11 Dec 2026 and left unwritten. Channel: **The Soft Heist** (faceless tech and cyber deception docs). Inputs:*
- *`work/packaging/outliers.csv`: 55 coded breakouts (W) and 10 weaker videos (L) from the same channels. Built by `work/packaging/dataset.py`. Views and subscriber counts as of 11 Dec 2026.*
- *`work/packaging/thumb_notes.md`: one line per thumbnail, written while viewing the contact sheets `work/packaging/thumbs/sheet_01–11.jpg`. I re-checked sheet_03 (The Empty Chair / Falsum / VANTAGE), sheet_11 (weaker videos) and the full-size `thumbs/f5D_FWgyF3Y.jpg` today.*
- *`work/packaging/yt/_*.json`: channel pages, including `_TheEmptyChair-z4l.json`.*
- *`work/packaging/yt/chap.tsv`: 81 YouTube results for Chapman and laptop-farm searches.*
- *`research/21a-chapman-facts.md` (fact file) and `research/21b-brainstorm.md` §4 (the 15 pairs).*

*Arithmetic below was re-run today from the CSV. **[I]** marks my inference.*

---

## 0. Read this first

1. **The look doesn't make the hit. The premise does.** I checked 10 weaker videos against breakouts on the same channels. All 10 use the **same thumbnail system** as the channel's hit. Examples: Hadalogy's Apollo 1 got 11K against the Challenger video's 2.2M, Gloam's fake-passport video got 5.3K against Binance's 2.5M, and Fortune & Fall's AI boom got 16K against Labubu's 2.4M. What separates them is either a **famous subject** (Challenger, Binance, Labubu, Boston bombers) or **one absurd, concrete fact** (90 laptops that each had a job, a fake wedding to arrest the guests, a treasurer who took $53.7M while her town cut jobs). A losing premise in a winning template still loses. Eden's 507K-video study found the same thing independently: winning and losing thumbnails "look almost identical".
2. **House numbers for the format**, from the 55 breakouts:

   | Measure | Result |
   |---|---|
   | Title length (median) | **7 words / 42 characters** (the 10 weaker videos: 9.5 words / 51.5 characters) |
   | Thumbnail text (median) | **2 words**; 17 of 55 had none |
   | Red accent | **38/55 (69%)** |
   | Small channels (<50K subs) | **14 of 26** breakouts show **real evidence** (a real photo, bodycam frame, mugshot, headline or document) |
   | Big channels | 6 of 29 show real evidence; they lean on 3D mannequins, illustration or an iconic object |
3. **CRITICAL: The Empty Chair has already shipped our planned lead package.** The channel has 2.12K subs, joined 13 Nov 2026 and is based in the UK. On 19 Nov 2026 it posted **"The FBI Found 90 Laptops in Her House. Every One Had a Job."** (`f5D_FWgyF3Y`, 627K views, 8:47). The thumbnail is the real FBI shelf photo, a red mono chip reading **REAL EVIDENCE PHOTO**, and **WHO WAS TYPING?** in white and red. 21b's lead pair was the same photo with **WHO'S TYPING?**. Shipping it now would read as a copy to exactly the audience that has just seen theirs.
   - **The FBI shelf photo and the "90 laptops" number are retired as lead packaging.** The photo stays in the film as evidence.
4. **New Chapman top 3.** All three are built on 21a facts no rival video uses. Run them as the three Test & Compare arms:

   | Arm | Title (characters) | Thumbnail | Thumbnail text |
   |---|---|---|---|
   | **Lead** | **"They Turned On His Webcam. Someone Else Was There"** (49) | Laptop webcam viewfinder | **WRONG FACE** |
   | **B** | **"'I Can Go to Federal Prison': The $17M Laptop Farm"** (50) | Kept from 21b P02 | — |
   | **C** | **"$17.1 Million Generated. $20,057 Ordered Repaid."** (48) | The real handwritten restitution order | **THAT'S IT?** |

   Specs are in §4.
5. **A reusable packaging template** is in §5, and the **plan to look unlike The Empty Chair** is in §6. In short: show exhibits, not scenes. Use amber, not red, for headline text. Put the words on the document as a highlighter swipe, never as bottom-centre caption text. Use a docket stamp for provenance, never a "REAL ___" chip.
6. **The 21b P01 inconsistency is fixed** (§7). 21b now carries a pointer to this file.

---

## 1. Dataset and method

- **Sample:** 55 breakouts (`tag=W`) from 37 channels. Each beat its own channel's median by a wide margin (`x_channel_median` in the CSV), or is a reference video from a large channel in the niche. Separately, 10 weaker videos (`tag=L`) come from 8 of the small channels whose hit is in the sample.
- **Coding:** each thumbnail was coded by eye from the contact sheets for:
  - face type (real / censored / mannequin / illustration / none)
  - number of words of thumbnail text
  - whether it shows a real evidence artefact
  - accent colour
  - the title frame

  Brightness (median luma 0–255), saturation and red/dark pixel shares were computed from the pixels.
- **Limits:**
  - The sample is small and niche-specific, chosen because the videos broke out (survivorship).
  - The weaker set is only n=10, and its face and evidence fields were not coded ("?").
  - Big-channel rows are included as style references, not as outliers in the strict sense.
  - Treat percentages as directional.

## 2. Findings from our own data

### 2.1 Same channel, same template, different premise (the key finding)

| Channel | Hit (views) | Weaker video (views) | Template the same? | What differs |
|---|---|---|---|---|
| Hadalogy | Challenger crew cabin (2.2M) | Apollo 1 fire (11K) | Identical: inset + arrow + archive portrait + caption bar (sheet_11) | Challenger is famous; Apollo 1 is far less known |
| Gloam | Binance $6.3B in one night (2.5M) | Fake passport, 16 crossings (5.3K) | Same red-mannequin 3D | Famous brand + giant number vs an obscure person |
| Fortune & Fall | Labubu (2.4M) | $1T AI boom cracking (16K) | Same object + red crash arrow + 1–2 words | A concrete pop object vs an abstract market |
| Folio | Heist fooled FBI 6 yrs (446K) | Bank heist fooled a city (2.9K); kids' ATM password (859) | Same yellow/blue mannequins | Vaguer stakes ("a city"), small money |
| The Empty Chair | 90 laptops (627K); $5B bitcoin in bed (155K) | $22M from trains (25K); helped feds catch 80 (7.6K) | Same evidence frame + chip + white/red line | The weaker ones stack 3 text elements and 2 chips; the title and thumbnail tell different stories |
| Cold Brew Files | Crundwell $53.7M (1.29M) | Candle factory (2.7K); funeral home (6.3K) | Same real photo + white/red | Theft-with-contrast vs tragedy/morbid (brand mismatch [I]) |
| File X | Karl Koch, Illuminati (1.9M) | Rockstar/GTA 6 leak (2K) | Same dark red grunge | Audience mismatch (gaming) [I] |

**Rule for us:** each idea must pass the **premise gate** before any design work. It has to have a famous subject *or* one absurd concrete fact that fits in a 7-word title. The thumbnail system is the floor, not the lever.

### 2.2 Title numbers

| | Breakouts (n=55) | Weaker (n=10) |
|---|---|---|
| Median words | **7** | 9.5 |
| Median characters | **42** | 51.5 |
| Contains a number | 16 (29%) | 6 (60%) |
| Contains a $ amount | 12 (22%) | 2 |
| Is a question | 3 (5%) | 1 |

- The common frames are:
  - "The [role] who [absurd act]" (Caser, File X, Blackfiles, Lume, Fireball)
  - "How [authority] [did X]" (VANTAGE, fern, Gloam)
  - Two short sentences with a twist (The Empty Chair, Cold Brew Files: "Authority found X. Twist.")
  - Superlative + object ("The most mysterious file on the internet")
- **Questions are rare** in titles (5%). The question lives in the thumbnail (WHO WAS TYPING?, WHAT DID HE KNOW?).

### 2.3 Thumbnail numbers

- **Text:** median **2 words**. 17/55 had none, mostly big channels (LEMMiNO, Caser, Lume, Moon).
- **Text and title never repeat each other** in the hits. The thumbnail line adds a verdict, a question or a new fact. Examples: "17 YEARS OLD" on Pandemonium's "The Teenager the FBI Can't Catch", and "MR. SOCIAL SECURITY" on Cold Brew's Eric Conn.
- **Faces:**
  - Real face 25/55. Small channels use archival or evidence faces, not presenters.
  - No face 13, mannequin 8, illustration 5, censored with an eye bar 4.
- **Real evidence:** 20/55 overall, and **14 of 26 on small channels**. That covers bodycam frames, mugshots, archive photos, newspaper headlines and forum posts. It is the small-channel signature in this niche.
- **Accent:** red in 38/55 (69%). Green is the main alternative (VANTAGE, Lume/Blackfiles cash).
- **Brightness:** median luma **84/255** for breakouts against 60.5 for the weaker 10. Dark share is 34% vs 43%. The weaker set is darker, but n=10 [I: weak signal].

## 3. What the outside studies say, and where they disagree

| Question | Eden (507,478 videos; 2,960 thumbnails coded; breakout = ≥2× own baseline vs ≤ baseline; Aug 2026) | 1of10 (300K videos, absolute views; Feb 2026) | vidIQ (500 breakouts ≥18× baseline, channels ≥10K subs; no control group; Jun–Jul 2026) | Paddy Galloway (practitioner) | Our 55 |
|---|---|---|---|---|---|
| **Text on thumbnail?** | Text helps a little. Text-free is 25% more common among losers. **4–6 words** is the biggest gap (30.6% vs 26.5%); 7+ tips negative. Text-bearing breakouts average 6.8 words | Text = **~19% fewer views**. Best is **none, or <10 characters** covering <7% of the image | **28% no text** (the most common pattern); median **5 words** among those with text | "Really simple, really readable"; the thumbnail should pose a question | Median **2 words**; 31% none |
| **Faces?** | **No edge**: 84.2% of breakouts vs 82.2% of losers. Neutral or serious beats smiling. Shocked faces suit big channels | About the same overall; faces help 200K+ channels | Face share **rises** with breakout size: 69% → 75% (top 100) → 80% (top 50) | Small human for scale and story (17M "stairs" example) | Real face 45%; faceless docs use archival or evidence faces, not presenters |
| **Brightness / colour?** | **No measurable difference** in brightness, saturation, contrast or warmth | **Brighter wins**. Cyan ~+36%, then green and yellow/orange; dark underperforms | High contrast is baseline (56%) and *declines* in the top 50. Advises avoiding YouTube red/white/black | One focal point; open space | Red 69%; median luma 84 (mid-dark) |
| **Title length?** | **Longer breaks out more**: <30 characters 26.1% → >75 characters 35.9% | **Shorter wins**: ≤30 characters ~+60%; 5 words best; ~70 characters worst | — | Under ~60 characters | Median 42 characters / 7 words; weaker 51.5 characters |
| **Bottom line** | "The thumbnail is packaging, not strategy"; title specificity and video length move the odds more than any thumbnail feature (~10 and ~14 points vs ≤4) | Packaging rules with sizeable effects | Faces matter most in the biggest outliers | Package first; scrap ideas that can't be packaged; "you can't get away with just a great title and thumbnail" | Premise beats style (same-channel test) |

- **Why the studies disagree [I]:**
  - **Different baselines.** Eden compares each channel against itself (both winners and losers). 1of10 compares absolute views across channels, so big-channel habits (no text, bright colours) look like "winning" traits. vidIQ codes winners only, so it can't say what *separates* winners from losers.
  - **Different niches.** Faces carry vlogs and finance; they don't carry faceless case docs.
- **What we adopt:** Eden's within-channel design is closest to the decision we face. It agrees with our same-channel finding, so the rules are:
  - Keep the text short but present (**2–4 words, ≤18 characters**). That sits between Eden's 4–6 and 1of10's <10 characters, and matches our niche median of 2.
  - Make the text complementary, never a repeat of the title.
  - Use no presenter face and no shocked face (Eden: shocked suits >100K channels).
  - Don't chase saturation.
  - Keep titles **40–60 characters**: a specific claim over a short one, per Eden; our niche median is 42.
  - Spend the effort on the premise and the first 30 seconds.
- Sources:
  - Eden: https://eden.so/blog/what-makes-a-good-youtube-thumbnail
  - 1of10: https://1of10.com/blog/what-actually-makes-a-youtube-video-go-viral-in-2025 (and `03` §title mechanics)
  - vidIQ: https://vidiq.com/research/youtube-thumbnail-study
  - Paddy Galloway: `04` §1–2 and §thumbnail composition (links there)
  - ThumbnailPeak (16,199 thumbnails) also found breakouts used the same word count as the same channel's ordinary videos (median 3), which again says text count is not the lever: https://thumbnailpeak.com/blog/how-much-text-on-youtube-thumbnail (search excerpt only)

---

## 4. Chapman packaging re-scored with a distinctness criterion

### 4.1 What already exists for this case (from `yt/chap.tsv`, 11 Dec 2026)

| Video | Views | Title hook | Thumbnail focal object |
|---|---|---|---|
| WSJ Documentary (`RUhdmIFpb-w`) | 10.5M (3 mo) | "North Korean operatives hiding inside U.S. companies" | Glitched, hidden face over a red map (no Chapman) |
| Bloomberg Investigates (`-gjnrMg9iSo`) | 1.22M (11 mo) | "How North Korea hid an IT workforce inside US companies" | Her story, told in her voice |
| **The Empty Chair** (`f5D_FWgyF3Y`) | **627K (3 wk)** | **"The FBI found 90 laptops in her house. Every one had a job."** | **FBI shelf photo + WHO WAS TYPING? + REAL EVIDENCE PHOTO chip** |
| The Infographics Show | 409K | "Amazon just discovered a North Korean employee" | — |
| Sketchanatomy (`_D46WYbplJU`) | 1.3K (1 mo) | "The North Korea laptop farm that fooled **309** US companies" | — |
| ALEX CARTER | 1.1K | "The woman who hid **90 laptops** for North Korea" | — |
| Explainify | 958 | "**90 laptops**, millions of dollars…" | — |
| Small channel (17 §3.13) | — | "The Arizona laptop farm that hid North Korean IT workers" | — |

**Taken:** "90 laptops", "309 companies" as the lead number, the FBI shelf photo, "WHO WAS TYPING", "hidden inside US companies", and "the woman who…/for North Korea".

**Unused by any video:** these are the facts 21a §8 checked against four Chapman transcripts.
- The 8 May 2023 **webcam** screenshot
- The 3 Jul 2022 **one login without a VPN** (Dandong)
- **$17.1M generated vs $20,057.15 restitution**
- The court-paid **one-way flight** to her own sentencing
- Her **admitted FEDERAL PRISON** message
- The **$952,109 identity-victim wages**

### 4.2 Rubric (max 13)

| Criterion | Max | Notes |
|---|---|---|
| Curiosity gap | /3 | |
| Specificity | /2 | |
| Provable & legally safe | /2 | No claim she knowingly worked for North Korea; 21a §10 hedges |
| **Distinct** (new) | /3 | 0 = shares the lead hook, number or focal object with The Empty Chair, WSJ or Bloomberg framing; 1 = partial overlap (a shared number or idea with a small channel); 2 = a fresh angle on a known element; 3 = a hook no video uses |
| Thumbnail strength & buildable | /3 | Any thumbnail led by the FBI shelf photo is **capped at 1**: it would sit next to The Empty Chair's near-identical frame in the same Suggested feed |

**Hard gate:** no lead title starting with "90 laptops"/"The FBI found", and no thumbnail led by the shelf photo or by WHO WAS/WHO'S TYPING.

### 4.3 The 15 pairs from 21b, re-scored, plus 4 new ones

| New rank | ID | Title (characters) | Cur /3 | Spec /2 | Legal /2 | **Distinct /3** | Thumb /3 | **/13** | 21b score | Why it moved |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **N1** | They Turned On His Webcam. Someone Else Was There (49) | 3 | 2 | 2 | 3 | 2 | **12** | new | 21a's best unseen beat (AZSW ¶¶21–24); no video has it. Thumb is a reconstruction, so 2 not 3 |
| 1 | **P02** | 'I Can Go to Federal Prison': The $17M Laptop Farm (50) | 3 | 2 | 2 | 3 | 2 | **12** | 11 | Admitted words (SoO ¶14(b)); quote titles unused on this case |
| 1 | **N3** | $17.1 Million Generated. $20,057 Ordered Repaid. (48) | 2 | 2 | 2 | 3 | 3 | **12** | new | A real court document with a handwritten figure. Contrast shape of Cold Brew's 1.29M Crundwell hit |
| 1 | **N2** | Every Login Hid Behind a VPN. Except One. (41) | 3 | 2 | 2 | 3 | 2 | **12** | new | The "small slip" (AZSW ¶38(b)). Thumb is a log table: weaker at 160 px |
| 1 | P08 | $952,109 in Wages. The Real Person Never Worked There (53) | 3 | 2 | 2 | 3 | 2 | **12** | 11 | Victim angle still unowned. ⚠VERIFY the indictment vs SoO tier |
| 6 | **N4** | She Couldn't Afford the Flight to Her Own Sentencing (52) | 3 | 1 | 2 | 3 | 2 | **11** | new | Strong irony (ECF 28), but off the scheme; best as a Short or chapter |
| 7 | P13 | 309 US Companies Hired the Same House in Arizona (48) | 3 | 2 | 2 | 1 | 2 | **10** | 11 | "309" is Sketchanatomy's lead; "hired" echoes "Every One Had a Job" |
| 7 | P10 | 35 Boxes to the North Korean Border (35) | 3 | 1 | 2 | 2 | 2 | **10** | 10 | Dandong boxes unused as a title; below 40 characters |
| 9 | P03 | Hundreds of 'US Workers', One Arizona Address (45) | 3 | 1 | 1 | 2 | 2 | 9 | 9 | Unchanged |
| 9 | P14 | North Korea's Fake Employees Needed One Thing: Her Address (58) | 3 | 1 | 1 | 2 | 2 | 9 | 9 | Unchanged |
| 11 | P07 | How North Korea Got Jobs at 309 US Companies (44) | 2 | 2 | 2 | 0 | 2 | 8 | 9 | WSJ/Bloomberg framing + Sketchanatomy number |
| 12 | **P01** | 90 Laptops, 309 Companies, One House in Arizona (47) | 2 | 2 | 2 | **0** | **1** | **7** | **11** | Leads with The Empty Chair's number and photo; WHO'S TYPING? ≈ WHO WAS TYPING? **Retired as lead** |
| 12 | P05 | She Took a Job Offer on LinkedIn. It Was North Korea (52) | 3 | 1 | 1 | 1 | 1 | 7 | 7 | Bloomberg tells the LinkedIn origin in her voice; implies knowledge |
| 12 | P12 | How One Woman Got North Koreans Hired at 309 US Firms (53) | 2 | 2 | 1 | 1 | 1 | 7 | 7 | — |
| 15 | P09 | The Sticky Notes That Exposed North Korea's Fake Workers (56) | 2 | 1 | 1 | 1 | 1 | 6 | 8 | Sticky notes = the shelf photo's detail; overclaims "exposed" |
| 15 | P15 | She Kept 90 Laptops Running for Strangers. Then the FBI Came (60) | 2 | 1 | 2 | 0 | 1 | 6 | 8 | "90" + shelf + "FBI came" |
| 15 | P06 | The Laptop Farm That Made $17M for North Korea (46) | 2 | 2 | 1 | 0 | 1 | 6 | 7 | Near-duplicate of existing titles; shelf thumb |
| 15 | P11 | The Arizona House That Hid North Korean IT Workers (50) | 2 | 1 | 1 | 0 | 2 | 6 | 6 | Small channel already uses it |
| 19 | P04 | The Woman Who Was North Korea's 'US Face' (41) | 2 | 1 | 0 | 1 | 1 | 5 | 5 | Implies knowledge |

**Tie-break among the five 12s:**
- Cold-traffic image strength.
- Can the first frame of the film match it?
- Does it carry the "absurd concrete fact" the premise gate wants?

N1 wins because "the company's own laptop photographed the wrong person" is the absurd fact. P02 is legally the strongest. N3 has the strongest real artefact. N2 goes to a chapter title and a Short. P08 is held for the T+7d repackage slot.

### 4.4 New top 3, specified to build

**ARM A — LEAD.** *They Turned On His Webcam. Someone Else Was There* (49) + **WRONG FACE**

- **Fact basis:** AZSW ¶¶21–24 pp13–14.
  - A new remote hire at an insurance company said he was "recovering from surgery" at "his parents address", which was her house.
  - He tried to download AnyDesk. 38 minutes later a login came in from a Seychelles VPS.
  - Security "blocked the download, turned on the laptop's camera. The camera captured a screenshot of CHAPMAN."
- **Hedges:**
  - Say "a security team", not "the FBI".
  - Don't claim this was the first lead (21a: the affidavit doesn't say so).
  - In the film: "Prosecutors say the people logging in were North Korean. She says she didn't know."
- **Image:** reconstruction, labelled in the video as `RECONSTRUCTION`.
  - Black void. A laptop lid edge at a slight low angle, lit only by the screen.
  - On screen, a webcam viewfinder: corner brackets, a `● REC` dot and a mono timestamp `08 MAY 2023`.
  - The frame holds a **soft, featureless silhouette** behind frosted blur. **No invented face**, and never her real face. The affidavit image is not public; we only have the text page (`exhibits/azSW_affidavit-14.png`).
  - The webcam LED above the screen glows **amber**: one point of colour.
- **Text:** **WRONG FACE**, 2 words, amber highlighter strip behind black condensed caps, upper-right third. A small docket stamp bottom-left: `1:24-cr-00220`.
- **First frame of the film:** the same viewfinder. VO: "May the eighth, twenty twenty-three. An insurance company's security team switches on a new employee's webcam." Then the affidavit line types on in silence (the Silence Rule applies to documents too) and cuts to the court page.
- **Risk:** a reconstruction thumbnail is less trusted than a real artefact. Mitigation: the court page (a real exhibit) appears within 5 s.

**ARM B — QUOTE.** *'I Can Go to Federal Prison': The $17M Laptop Farm* (50)
- As 21b §4.1 PAIR 2: one white message bubble on black, **FEDERAL PRISON** huge, typing dots below.
- **Change:** drop the shelf-photo strip in the background, which leaked The Empty Chair's frame. Use a faint blurred row of indictment text instead.

**ARM C — CONTRAST.** *$17.1 Million Generated. $20,057 Ordered Repaid.* (48) + **THAT'S IT?**
- **Fact basis:**
  - "At least $17.1 million" generated (SoO ¶10; GSM p4; IRS estimate).
  - Restitution order **$20,057.15** (ECF 49), handwritten. Breakdown: DataStaff $15,600; Jeenie $3,960.16; two identity victims $199.99 and $297.00.
- **Wording:** "Generated", not "she made". Her own fees were $176,850. Nike's $74,956.67 claim was pending documentation (ECF 48), so the narration must say the order covered documented losses.
- **Image:** the real order page (`exhibits/ecf49_restitution_order-1.png`).
  - **Blur the four individual victims' names** (21a §9). DataStaff and Jeenie may stay.
  - Laid on a dark desk at 10°. An amber highlighter circles **$20,057.15**.
  - Above it, a struck-through **$17,100,000** in Loss Red: the only red, and it sits inside the exhibit.
- **Text:** **THAT'S IT?** (2 words).
- **First-frame match:** the order page under a desk lamp. This is also the strongest Short.

**Held:**
- **P08** (victim wages) for the T+7d repackage if CTR is below target (18 D8).
- **N2** (VPN slip) as the Exhibit chapter title and a 40-s Short.
- **N4** (one-way ticket) as a Short and the late-film irony beat.

**Cold open:** 21b chose A ("In Her Own Words"). With Arm A leading, open on the **webcam beat (0–8 s)**, then the FEDERAL PRISON bubble (8–14 s). The cut used for Video A/B, when available, should open on whichever arm wins Test & Compare. **[I]** Test & Compare judges by watch time, so the intro has to pay off all three arms within 30 s. The draft order is webcam → prison message → $17.1M vs $20,057. Each arm's promise is visible by 0:25.

---

## 5. Reusable packaging template (every episode)

**Step 1 — Premise gate (no design until it passes).**
- One sentence, ≤7 words: what is the **famous subject** or the **one absurd concrete fact**?
- If neither exists, the episode needs a different angle or goes back to the bank.

**Step 2 — Distinctness check (10 minutes).**
- Search YouTube for the case and list every video with **>50K views in the last 12 months**, or any upload in the **last 90 days**.
- Our lead title's key noun or number, and our thumbnail's focal object, must differ from all of them.
- Log the check in the episode folder.
- Prefer facts from primary documents that rival transcripts don't contain: the 21a §8 method.

**Step 3 — Title (write ≥10, keep 3).**
- 40–60 characters, hook in the first 40, US English, no question mark. Questions go on the thumbnail.
- Rotate frames so no 3 consecutive episodes share one. This is a variety guard against the Nov 2026 "one formula" trigger (see 22c):
  1. **Two-sentence twist:** "[Actor] [did concrete thing]. [Twist]."
  2. **Contrast ledger:** "$[big] [verb]. $[small] [verb]."
  3. **Quote:** "'[Admitted words]': The [case object]"
  4. **Role + absurd act:** "The [role] Who [absurd act]"
  5. **How + authority:** "How [authority/actor] [did impossible thing]"
- No legal-status overclaim. The defendant's position is acknowledged in the film.

**Step 4 — Thumbnail (3 genuinely different concepts → Test & Compare).**
- **One exhibit object**, with open space around it. It must read at 160 px (the 18 §1.3 stage-2 test against the top 10 rival thumbnails).
- **Real artefact first** (document, log, exhibit photo, order, receipt) when one exists and is public domain or safe to use. Otherwise a labelled reconstruction. Never invent a face. Redact per the case's redaction list.
- **2–4 words, ≤18 characters**, complementary to the title (a verdict, question or new fact), in black condensed caps on an **amber highlighter strip** placed on or beside the exhibit.
- **One accent colour (amber).** Loss Red is allowed only *inside* a document for a money figure.
- **House marks:** docket stamp (case number) in a corner and a thin case-file tab edge with `FILE 0NN`. No logo, no flag, no presenter, no shocked face.
- **First frame of the film = the thumbnail's object.** Every arm's promise is paid off by 0:30.

**Step 5 — After launch.**
- Read Test & Compare at 7 days by watch-time share (`04`).
- Repackage slot at T+7d/T+28d per 18 D8. The repackage must still pass Step 2.

---

## 6. Looking unlike The Empty Chair (a channel in exactly our lane)

**Their system** (sheet_03, thumbnails 13–14; sheet_11 for their weaker videos):
- A full-bleed real evidence scene (shelf photo, bodycam frame), mid-dark.
- A red rectangular chip top-left in white mono: `REAL EVIDENCE PHOTO` / `REAL BODYCAM FOOTAGE`.
- A 2–4 word line in heavy rounded sans, bottom-centre: white first line, red second line.
- Sometimes a yellow label box ("$5B BITCOIN QUEEN").
- Two-sentence twist titles.

Our planned "Evidence Room" look (20b) shared the real-evidence scene and condensed white caps, which is too close.

**Their channel, for context** (`_TheEmptyChair-z4l.json`, 11 Dec 2026):
- 17 videos in 4 weeks, often a day apart.
- Two same-topic re-uploads: Chapman again on 22 Nov (253 views), and the bitcoin story twice on 21 Nov.
- Topics drift into Nvidia/Lucent and US airspace (under 2K views).
- Expect them to keep mining the same cases.

**What we change:**

| Element | The Empty Chair | The Soft Heist (from now) |
|---|---|---|
| Subject | Full-bleed **scene** photo | A single **exhibit**: a document, log, form or object, shown as a physical item on a desk or mounted on a manila exhibit card with open space |
| Provenance | Red "REAL ___" chip, top-left | A small **docket stamp** (`1:24-cr-00220`) and an exhibit tag (`EXH. 14`), bottom corner, grey ink. Never the word "REAL" |
| Headline text | Heavy rounded sans, white + **red**, bottom-centre | Black condensed caps on an **amber highlighter strip**, upper third, part of the document. Never bottom-centre caption text |
| Accent | Red (headline) + yellow labels | **Amber only**; Loss Red appears only as a figure inside a document |
| Grade | Neutral, slightly darkened photo | Charcoal/teal desk world, warm lamp key on the exhibit, grain |
| Series mark | None | A case-file tab edge with `FILE 0NN` on every thumbnail |
| Titles | Two-sentence twist every time | The 5-frame rotation in §5 |
| Cases | Same-week news-ish hits | Documents rivals didn't read: affidavits, transcripts, orders |

**Cost of giving up red headline text:**
- Red is in 69% of our breakouts. But Eden finds no measurable colour effect, and vidIQ advises avoiding YouTube's own red/white/black.
- Amber still contrasts on dark and gives us a recognisable mark.
- **[I] Judged worth it.** Re-test at the video-20 checkpoint if median CTR is below 3% (18 §3.6).

**Topic overlap:**
- Chapman now has a proven 627K demand signal on a 2K-sub channel, and topics travel (Challenger spread across three channels within weeks, `03`). So the case stays in the launch season, but **only with the §4 angles**.
- **Don't publish it before E1.** Let a non-overlapping case define the channel's look first (see 22c).
- If The Empty Chair posts the webcam or restitution angle before our launch, switch the lead to the next unused fact (N2 or N4).

---

## 7. Fix to the 21b P01 inconsistency

21b contradicted itself on P01:
- **§4 table:** thumbnail text "ONE HOUSE", which also repeats the title's "One House", and "Matches cold open B".
- **§0 item 4 and §4.1 PAIR 1:** text **WHO'S TYPING?**, said to match cold opens **A (shot 3) and B (frame 1)**.

**Resolution:**
1. The intended text was **WHO'S TYPING?**, per §4.1, which is the spec section. "ONE HOUSE" also broke the no-repeat rule.
2. The pair matches cold open B frame 1 and cold open A shot 3.
3. **Both are superseded.** P01 now scores 7/13 and is retired as lead because of The Empty Chair overlap.

21b's table row and §0 item 4 now carry a marked note pointing here.

## 8. Open items

- ⚠VERIFY that `ecf49_restitution_order-1.png` blurs all four individual victims' names before any use (21a §9).
- ⚠VERIFY the "his" in Arm A: the affidavit's own pronoun for the fake hire (21a quotes "his parents address"). If the affidavit is gender-neutral, retitle to "They Turned On the Webcam. Someone Else Was There" (48).
- Run the 160-px test of Arms A–C against The Empty Chair, WSJ and Bloomberg thumbnails once the drafts are rendered. Not done: no renders exist yet.
- Our dataset's weaker set (n=10) wasn't coded for face or evidence. Extend it to ≥30 if packaging becomes the bottleneck at checkpoint 1.

## Sources

- **Data:**
  - `work/packaging/outliers.csv`, `thumb_notes.md`, `thumbs/sheet_01–11.jpg`, `thumbs/f5D_FWgyF3Y.jpg`
  - `work/packaging/yt/_TheEmptyChair-z4l.json`, `yt/chap.tsv`
- **The Empty Chair video:** https://www.youtube.com/watch?v=f5D_FWgyF3Y (views as of 11 Dec 2026, from chap.tsv)
- **External studies:**
  - Eden (21 Aug 2026): https://eden.so/blog/what-makes-a-good-youtube-thumbnail
  - vidIQ (30 Jun 2026): https://vidiq.com/research/youtube-thumbnail-study
  - 1of10: https://1of10.com/blog/what-actually-makes-a-youtube-video-go-viral-in-2025
  - Paddy Galloway via `research/04-packaging-retention.md`
  - ThumbnailPeak (excerpt): https://thumbnailpeak.com/blog/how-much-text-on-youtube-thumbnail
- **Chapman facts:** `research/21a-chapman-facts.md` (§1 timeline, §2 numbers, §5 small slip, §8 exclusive exhibits, §9 redactions, §10 hedges)
