# 24 — Chapman cold open pilot build ("The Camera"), Evidence Room style

*Built Sat 12 Dec 2026 (AEDT). **Private test only.** Nothing was uploaded, published or bought, and no accounts were created. Cost: A$0.*

**Deliverables** (paths under `/workspace/projects/0d24d0f1-af4d-4253-bb2c-bb4c3a66b522/work/pilot/`)
- `chapman_coldopen_v1.mp4`: 1920×1080, 30 fps, H.264 (CRF 19, tune grain) + AAC 320k, **51.0 s**, 159 MB (about 25 Mb/s; the grain is expensive)
- `chapman_coldopen_v1_contact.jpg`: 26-frame contact sheet
- QA files are in `qa/`: `static_check.json`, `v1/` frames, `v1_quad*.jpg`, `st*/` Remotion stills
- Earlier version, kept for comparison: `rm/out_v0/chapman_coldopen_v1a_beforepolish.mp4` (before the polish and fact pass). The v0 render (it had a magenta cast) was deleted.

---

## 1. Summary

**What works**
- It plays as one filmed world, not slides: a dark desk under a lamp, documents and cards lying on it, a monitor shot at an angle, dark relief maps, and a void with a floor for the big numbers.
- Every shot has a moving camera, plus motion inside the frame: a highlighter sweeps, text types out, the LED switches on, the screen flickers, the map pin pulses, and the camera falls in from the satellite view.
- Look: one accent colour (amber); grain, lens-dirt bloom, film flicker, dust and vignette are applied over the whole film.

**Hard specs: all pass**
- 0:00: "309 COMPANIES · $17.1M" is on screen from 0:00.5.
- Silence: exactly 2.0 s over the affidavit p14 quote.
- Trust labels appear on every shot.
- The film ends on the Dandong map tease, with the brand sting.
- Loudness: **−14.0 LUFS integrated, −1.5 dBTP**.
- The static-frame check passes.

**Biggest weaknesses**
1. The placeholder voice.
2. Length: 51 s against a target of about 45 s.
3. There is no real human or archive footage, which Cold Brew Files leans on (see §7).

---

## 2. How it was built

| Layer | Tool | Notes |
|---|---|---|
| Narration (**PLACEHOLDER**) | Kokoro-82M ONNX (Apache-2.0), voice `am_michael`, speed 1.04, run locally | Chosen because it had the lowest WER among the male Kokoro voices in `work/voice/results_coldopen.csv`.<br>Synthesised line by line, so the cut points are exact (`work/pilot/vo/lines.json`, `marks_am_michael_1.04.json`).<br>Mastered with `work/voice/master_vo.sh`.<br>**Replace with the Gemini voice before any publish.** |
| Pronunciation | espeak phonemes checked | Seychelles → /seɪʃˈɛlz/ ✓ and Chapman ✓. The cold open speaks no other lexicon words: Dandong is deliberately unspoken. |
| Pace | | 116 words.<br>Speech-only rate is about 167 wpm, measured from the voiced segments. That is in hook range (13 §5 allows up to 170) but faster than the ~160 asked for.<br>The VO runs 0.5–48.3 s, including the 2.0 s silence (13.81–15.81 s). |
| Visuals | Remotion 4.0.549 (pinned; `work/render-test/node_modules` symlinked), CSS 3D camera | Project: `work/pilot/rm/` (`src/kit.tsx`, `src/Shots.tsx`, `src/Pilot.tsx`).<br>Bundled once, rendered in 300-frame chunks at `--concurrency=2`, CRF 12, then a stream-copy concat (`rm/render.sh`).<br>Total about 4.7 min for 1,530 frames. |
| AI reconstructions | `generate_image` (2 case stills + 1 generic desk texture) → x4v3 upscale to 2560 px → Depth Anything V2 → `work/pilot/recon.py` | Recon shots get depth parallax, depth of field, a screen flicker and refresh band, and a webcam LED that switches on (rendered in the source, so it tracks the camera). |
| Maps | Natural Earth 1:50m/1:10m (public domain) → `work/pilot/geo/mapgen.py` | Stylised dark relief: halftone land, coast glow and a graticule.<br>The Arizona outline and the China–DPRK border (an intersection computed with shapely) are drawn on as animated SVG. |
| Documents | 300-dpi renders of the actual court PDFs | Toned to paper. A pre-blurred copy is masked in for focus falloff on the far page.<br>Highlight boxes sit at word coordinates measured from the ink. |
| Finish | `work/pilot/finish.sh` (ffmpeg) | Highlight bloom through `kit/overlays/out/lens_dirt.png`, dust motes (desk and room shots only), `flicker_film`, `grain_35mm` (soft light), a 1 px edge CA, a slight warm-mid/teal-shadow balance, and a vignette.<br>Then a two-pass loudnorm. |
| Sound | `work/pilot/audio/mix.py` | 72 cues from `kit/sound/catalog.csv` plus the brand files. The cue list is in `audio/cues.json`. |

**Music.** It works as a cutting tool, not a single bed:
- Cue 1, *Menacing Otherworld* (CC0, shortlist #1): until the silence.
- Cue 2, *The Creep* (CC0, #2, an ~81 BPM pulse): from the silence through the money beats.
- Cue 3, *Pondering the Cosmos* from 0:19 (CC0, #5): under the map fall.
- Measured level: the music stem sits at about **−40.3 LUFS against the VO stem at −13.4 LUFS, so ≈27 dB under the voice**. During the 2-s silence the music is fully out, leaving only room tone and a faint laptop fan.

**Brand sting.** `brand_sting_softdtmf.wav` (S-O-F-T DTMF) at 48.6 s, with the "FILE 001 · THE SOFT HEIST" lockup over the map.

---

## 3. Shot list (final timeline; VO starts at 0.5 s)

Shot changes: 19 shots. **17 cuts fall inside the first 45 s**, plus in-shot reveals (the S12 push into the figure and the S18 map crossfade).

| # | In–out (s) | VO | Picture | Trust label | Source |
|---|---|---|---|---|---|
| 1 | 0.00–2.67 | "May the eighth, twenty twenty-three." | Case-file folder on the desk, pushing in: tab FILE 001, "U.S. v. CHAPMAN · 1:24-cr-00220-RDM", amber highlighter strip **"309 COMPANIES · $17.1M"** (on screen 0.5–2.7 s), grey stamp AFFIDAVIT · p.14, judgment page peeking out. Date chip MAY 8, 2023 types on. | COURT RECORD | SoO ¶10; govt memo p4 |
| 2 | 2.67–5.47 | "An insurer watches a new hire's laptop." | **AI** dark home office, laptop glow, breathing webcam LED, parallax dolly | RECONSTRUCTION · AI-GENERATED ILLUSTRATION · NO REAL PEOPLE | — |
| 3 | 5.47–7.20 | "Day one. It tries to install…" | A SOC alert screen filmed at an angle on a monitor; rows type in (NEW HIRE · COMPANY LAPTOP; REQUEST anydesk.com, in amber) | RECONSTRUCTION · NOT THE REAL LOG | AZSW ¶¶22–23 |
| 4 | 7.20–9.10 | "…remote-access software." | Macro on the same screen with a rack focus: `T+00:38 LOGIN src [REDACTED] · LINUX`, ORIGIN VPS HOST · VICTORIA, SEYCHELLES | RECONSTRUCTION | AZSW ¶23 |
| 5 | 9.10–11.90 | "A login attempt arrives from the Seychelles." | Map push over East Africa and the Indian Ocean; pin pulse "VICTORIA, SEYCHELLES · LOGIN ATTEMPT · 38 MIN LATER · FROM A RENTED VIRTUAL SERVER" | PROSECUTORS ALLEGE | AZSW ¶23 |
| 6 | 11.90–13.83 | "Security switches on the camera." | **AI** macro of the webcam bezel; the LED switches on at 12.45 s; shutter click and low hit on the cut | RECONSTRUCTION · AI-GENERATED | — |
| 7 | 13.83–15.93 | **[2.0 s SILENCE]** | Affidavit p14 on the desk. Amber sweeps across *"turned on the laptop's camera. The camera captured a screenshot of CHAPMAN."* A quote strip types the line, transcribed from the page image. | PROSECUTORS ALLEGE · SWORN FBI AFFIDAVIT · D. ARIZ. · OCT 2023 | AZSW p14 ¶24 |
| 8 | 15.93–19.70 | "He'd said he was recovering from surgery, at his parents' place." | Affidavit p13. The camera tracks the line; highlights on "recovering from surgery," then "his parents address," | PROSECUTORS ALLEGE · p.13 ¶21 | AZSW p13 |
| 9 | 19.70–21.03 | "The camera found…" | Viewfinder reconstruction with a white shutter flash: CAPTURE · BUILT-IN CAMERA · 08 MAY 2023, "SCREENSHOT CAPTURED / IMAGE NOT IN THE PUBLIC RECORD" | RECONSTRUCTION | AZSW ¶24 |
| 10 | 21.03–22.40 | "…a woman in Arizona." | US Southwest map; the Arizona outline draws on in amber | PROSECUTORS ALLEGE · ¶21 | AZSW |
| 11 | 22.40–27.50 | "Prosecutors say … three hundred and nine companies." | Void floor: a counter rolls 0→**309** with ticks, and 309 tiles light up in sequence | PROSECUTORS ALLEGE · GOVT. MEMO p.4 | GSM p4 |
| 12 | 27.50–31.10 | "…seventeen point one million dollars." | **The real Statement of Offense p3 ¶10.** "at least" and "**$17.1 million of revenue**" are highlighted, then the camera pushes in until the document line itself fills the frame. | COURT RECORD · STATEMENT OF OFFENSE ¶10 · AGREED IN HER PLEA | ECF 23 p3 |
| 13 | 31.10–33.67 | "She kept about one in every hundred." | HER FEES **$176,850** / ABOUT $1 IN EVERY $100; one amber coin pulses in a 10×10 grid | COURT RECORD · SoO ¶22 · % IS OUR MATH | SoO ¶22 |
| 14 | 33.67–35.87 | "Christina Chapman. Convicted." | Judgment p2 ("102 months" highlighted), lower third CHRISTINA CHAPMAN / PLEADED GUILTY · SENTENCED TO 102 MONTHS; a CONVICTED stamp lands on "Convicted" | COURT RECORD · JUDGMENT · ECF 44 | ECF 44 |
| 15a | 35.87–38.30 | "Says she never knew who the workers were," | Typed index card on the desk: HER POSITION, "She says she didn't know who the workers really were." | HER POSITION · GOVT. MEMO pp.8, 14 | GSM |
| 15b | 38.30–40.90 | "…though prosecutors say they were North Korean." | A second card slides over: PROSECUTORS, "They were North Korean IT workers." | PROSECUTORS ALLEGE · DOJ · JUL 2025 | DOJ 24 Jul 2025 |
| 16 | 40.90–43.93 | "The FBI affidavit describes that photo." | p14 again from a new angle; an amber box draws around "screenshot of CHAPMAN." | PROSECUTORS ALLEGE · p.14 | AZSW p14 |
| 17 | 43.93–46.10 | "It also describes one login," | Affidavit p20: "the only time the device did not utilize an anonymization service … its true location" highlighted. **The lines naming Dandong are kept defocused and darkened**, which protects the tease. | PROSECUTORS ALLEGE · p.20 ¶38(b) | AZSW p20 |
| 18 | 46.10–51.00 | "…from a city on the North Korean border." [sting] | Satellite fall from East Asia to the Yalu. The China–DPRK border draws on in amber; a pin pulses at the city with its name redacted ("██████, CHINA · UNMASKED LOGIN · JULY 3, 2022 · NO ANONYMISER · CHINA UNICOM IP"); NORTH KOREA label. Brand lockup at 48.6 s, then a fade to black. | PROSECUTORS ALLEGE · ¶38(b) | AZSW p20 |

---

## 4. What's AI, and the runtime shares

| Category | Shots | Seconds | Share |
|---|---|---|---|
| **AI case reconstructions** (generate_image; no people, no faces, no real person's likeness) | 2, 6 | 4.73 | **9.3%** (cap 20%) |
| Real court documents, annotated | 7, 8, 12, 14, 16, 17 | 16.87 | 33.1% |
| Own reconstructions, maps and typographic graphics | 1, 3, 4, 5, 9, 10, 11, 13, 15a, 15b, 18 | 29.40 | 57.6% |
| **Own + maps + annotated real documents** | | 46.27 | **90.7%** (floor 60%) |

**Also AI, but not case-specific:**
- One generic desk-surface texture (`plate_desk_topdown.png`, an empty walnut desk under a lamp) sits under the documents and cards in shots 1, 7, 8, 12, 14–17. It is mostly covered and darkened. I'm disclosing it here so nobody is surprised.
- Prompts and the image files are in `work/pilot/ai/`. The images carry Google's C2PA/SynthID.

**Not used:**
- The FBI shelf photos. They stay out of the cold open on purpose (23 §1 #5: The Empty Chair owns that image).
- AI images of any real person.

**Redaction**
- Only court-redacted pages were shown: AZSW pp13, 14, 20.
- Never shown: AZSW pp1, 8, 19 (home address, phone fragment).
- No victims' names, no assistants, and no sticky notes appear in frame.
- The judgment page shows only the court caption.
- The Las Vegas ZIP on p13 is the fake identity's stated address, not a private person's home. It is visible for about 1 s; blur it if you want zero risk.

---

## 5. QA results

| Check | Result |
|---|---|
| Static frames (`qa/static_check.py` on the pre-grain render; luma mean-abs-diff < 0.08/255 for >60 frames) | **0 runs over 2 s.** Every shot moves. Lowest mean motion: shot 13 at 0.51 and shot 15a at 0.64 (both deliberate slow pushes).<br>The silence shot moves too: mean 4.19, with the highlight sweep and the push. Full table in `qa/static_check.json`. |
| Loudness (ffmpeg ebur128, peak=true) | **−14.0 LUFS integrated, −1.5 dBTP, LRA 1.8 LU** |
| Music under the voice | Music stem −40.3 LUFS vs VO stem −13.4 LUFS = **≈27 dB under** |
| "309 COMPANIES · $17.1M" by 0:10 | On screen 0.5–2.7 s. Also 309 at 22.4 s and $17.1 million at 27.5 s |
| 2-s silence on the p14 quote | 13.81–15.81 s, with no VO and no music. **Judgment call:** a shutter click and a low hit land on the cut into it, and the hit's tail plus room tone fill the gap. That gap measures −25.9 dB mean vs −16.6 dB over speech. If you want true near-silence, drop `brand_hit_low` at 13.82 s in `audio/mix.py`. |
| Ends on the Dandong tease | Yes; the city name is redacted on the map and kept out of focus on p20 |
| Visual changes | 17 cuts in the first 45 s (target 15–20) |
| Frames reviewed with read_file | Contact sheet (26 frames) + 12 frames at half-res in 3 quads (`qa/v1_quad0-2.jpg`, a rough phone-size check) + about 40 Remotion stills across the iterations (`qa/st1`–`st4`) |

---

## 6. Iterations: what looked wrong, and what I changed

1. **st1 stills**
   - The monitor was too small.
   - The Seychelles map was nearly black and zoomed into empty ocean.
   - Bug text sat unreadable on bright paper.
   - The p20 page showed "Dandong" twice, spoiling the tease.
   - The Dandong close map didn't fill the frame (black edges).
   - **Fixed:**
     - re-framed the monitor;
     - widened the Seychelles end frame to keep Africa and Madagascar in shot;
     - map brightness ×1.7;
     - dark backplates behind bugs and source strips;
     - p20 re-framed with a hard focus band and a top shade;
     - the map fall moved to log-space zoom, 0.36→5.0, with a later crossfade.
2. **v0 full render**
   - A **magenta cast**: ffmpeg `eq` was being run on planar RGB.
   - Three number cards in a row (≈11 s of motion graphics) read as slide-like.
   - The $176,850 shot had almost no motion.
   - **Fixed:**
     - grade order corrected;
     - lighter grain and flicker, plus a warm/teal balance;
     - **the $17.1M beat rebuilt on the real Statement of Offense page**, with the camera pushing into the stipulated sentence;
     - the coin shot got a push and a pulsing lit coin;
     - trust bugs enlarged to 34 px.
3. **v1a polish**
   - The lower-third sub-line and the source strips were low-contrast on bright paper.
   - The viewfinder line was too dim.
   - **Fixed:** backplates, brighter text and weight 500.
4. **Fact pass on every on-screen string, against the affidavit text**
   - **Removed an invented IP fragment.** v1a showed "src ███.███.███.202"; the record redacts the whole IP, so it now reads `src [REDACTED]`.
   - **Map label changed** from "ONE LOGIN" to "UNMASKED LOGIN · NO ANONYMISER · CHINA UNICOM IP". The affidavit says the Dandong device had logged in before; 3 Jul 2022 was "the only time the device did not utilize an anonymization service". The spoken line "one login" is the approved script wording; the label is now the precise one.
   - **Folder stamp** "EXH. 14" (which implied an exhibit that doesn't exist) became "AFFIDAVIT · p.14".
   - **Viewfinder date** "08 MAY 2023" is inferred: ¶¶22–24 put the AnyDesk attempt, the Seychelles login and the camera on the first day of work, 8 May. It is on a RECONSTRUCTION-labelled shot.
   - This is the final v1.

---

## 7. Fresh-eyes critique vs Cold Brew Files' first minute (20b §2.5)

Cold Brew's first minute has:
- archive footage of a real person at a lectern, with burned-in quotes;
- audience cutaways;
- a credited town photo;
- a **shallow-focus macro of a hand, pen and paperwork**;
- a tilted complaint page with a red-boxed sentence and a mono source bar;
- a black card with a giant red number;
- about 5 s shots, hard cuts and a heavy vignette.

**Where v1 matches or beats it**
- **Document handling** is at least as good. We show real affidavit, plea and judgment pages under a lamp, tilted, with focus falloff, measured highlights and a typed quote. The camera pushes into "$17.1 million" until the document *is* the number card.
- **Trust layer.** We have more of one: four tiers (COURT RECORD / PROSECUTORS ALLEGE / HER POSITION / RECONSTRUCTION), "% IS OUR MATH", "NOT THE REAL LOG", and "IMAGE NOT IN THE PUBLIC RECORD".
- **Maps and the camera-LED beat** are things Cold Brew doesn't have.
- **Cadence** is faster: about 2.7 s average shot vs about 5 s.

**Where v1 is weaker**
1. **No real people or real footage.** Cold Brew's opening has a human face, with her real voice and words. Ours is all documents, screens and graphics. It is cinematic, but colder. Fixes:
   - **(a)** 2–3 s of licensed or public-domain archive: a DOJ press-conference clip, or the FBI field-office exterior from DVIDS / FBI.gov;
   - **(b)** real macro desk B-roll, such as hands turning a page, a pen, or a laptop lid closing (shoot it, or use Pexels/Mixkit, graded).
2. **Voice.** Kokoro `am_michael` is clear but flat. Its pitch movement is narrow next to a human or Gemini read, and "Convicted." lands without weight. This is the single biggest "AI channel" tell left. Placeholder only.
3. **Length: 51 s vs about 45 s.** Ways to get closer:
   - tighten the VO gaps;
   - take speed to 1.08 (about 172 wpm, too fast);
   - or trim words. The cheapest cut is "The FBI affidavit describes that photo." (2.8 s), but it carries the echo set-up, so that is a script decision for the owner.
4. **Two typographic beats (15a/15b index cards).** They are honest and physical, but still the most "graphic" moment. Better: the actual sentencing-transcript line where her lawyer states her position (TR p29–30), highlighted on the page.
5. **The 309 tiles read as abstract.** Tiny company-name-free "badge" or laptop silhouettes would read faster than plain rectangles.
6. **Small text on phones.**
   - Bug sub-lines (24 px) and source strips (27 px) are legible on a laptop but marginal on a phone in portrait.
   - The main labels (34–104 px), the numbers (300 px) and the quote strip (40 px) are fine.
   - The sub-lines are tertiary by design, but the RECON "AI-GENERATED ILLUSTRATION" line arguably deserves 30 px.
7. **Music** was chosen from measurements, not by listening (no ears here). It needs one human listen.

**Verdict [judgment]:** it no longer reads as PowerPoint. It reads as a dark, document-led investigation with real lens texture, close to the Cold Brew / Barely Sociable family. To reach the top tier it needs:
- (1) the real voice;
- (2) 3–5 s of real footage or B-roll;
- (3) a 4–6 s trim.

---

## 8. Known weaknesses and risks (short list)
- **Placeholder voice** (Kokoro, Apache-2.0). Not for publish.
- **51 s runtime** (the brief said about 45).
- AI share is 9.3% case-specific plus the generic desk texture. If shown publicly, the video needs YouTube's altered-content check; the RECON labels are on screen.
- **Music needs a human listen.** CC0 tracks carry a Content ID misclaim risk (21c §7).
- **Rendering cost:** about 4.7 min (Remotion) + 8.5 min (ffmpeg finish) for 51 s on this 2-CPU box. That is too slow for a 16-min episode at this finish quality. For episodes, move grain and dirt into a lighter pass or render at a higher CRF; budget is about 2.5 h per episode at the current settings.
- **Shot 1's label is loose.** It is tagged COURT RECORD, but "309" comes from the government's sentencing memo. The stipulated Statement of Offense says "more than 300". Either retag shot 1 "COURT RECORD / PROSECUTORS" or change the strip to "300+ COMPANIES · $17.1M" for strict tiering.
- **Re-check before any public use:** the CONVICTED stamp partly covers the judgment's "78 months … Counts 2 and 6" text. The stamp is translucent, but a stricter editor may want it moved off the record text.

## 9. Files created today
- `work/pilot/`:
  - `chapman_coldopen_v1.mp4`, `chapman_coldopen_v1_contact.jpg`
  - `recon.py`, `finish.sh`, `geo/mapgen.py` (+ Natural Earth geojson)
  - `vo/` (tts.py, lines.json, marks, wav), `audio/` (mix.py, cues.json, stems)
  - `ai/` (3 generated stills), `plates/`, `depth/`, `clips/`
  - `rm/` (Remotion project, render.sh, stills.mjs), `qa/`, `logs/`, `src/` (300-dpi page renders)
- `research/24-coldopen-build.md` (this file)

---

# v2: fixes after the owner's review (Sat 12 Dec 2026)

The owner watched v1 and said "Videos and sound both are good". So v2 keeps the look, the grade, the music cues and the Kokoro `am_michael` voice (speed 1.04, same master chain). Only the five requested fixes were made. **Private test only:** nothing was uploaded or published, and it cost A$0.

**Deliverables** (under `work/pilot/`)
- `chapman_coldopen_v2.mp4`: 1920×1080, 30 fps, H.264 CRF 19 tune grain, AAC 320k. **44.9 s** (1,347 frames), 146 MB.
- `chapman_coldopen_v2_preview.mp4`: phone preview. CRF 24, AAC 160k, faststart (the moov atom is at byte 36). **21.3 MB.**
- `chapman_coldopen_v2_contact.jpg`: 23-frame contact sheet, taken from the final file.
- Working files are in `v2/`:
  - `vo/` (lines.json, marks, wav, vo_master.wav)
  - `mix_v2.py` and `audio/` (stems, cues.json)
  - `finish_v2.sh`, `static_check_v2.py`, `tone.py`
  - `coldopen_v2_script.md` and `lint_coldopen_v2.txt`
  - `finish_bench.sh` and `logs/` (timings.txt, bench.log)
- Remotion source is edited in place in `rm/src/`. The v1 source is kept in `rm/src_v1/`. The render script is `rm/render_v2.sh` and its output is `rm/out_v2/`.
- New page renders: `rm/public/img/gsm8*.jpg` and `tr17*.jpg`, from `v2/src/gsm-08.png` and `tr-17.png`.
- QA files: `qa/static_check_v2.json`, `qa/v2/` (final frames), `qa/v2_phone_quad.jpg`, `qa/v2_detail_quad.jpg`, `qa/v2st*/` (Remotion stills).

## v2.1 Fix 1: one company figure, correctly tiered
- **The figure everywhere is "more than 300", from the stipulated Statement of Offense ¶10 (ECF 23 p3).** Its trust label is COURT RECORD · STATEMENT OF OFFENSE ¶10 · AGREED IN HER PLEA.
  - **Opener strip:** **"300+ COMPANIES · $17.1M"**. Both numbers are from SoO ¶10, so the opener is now strictly COURT RECORD.
  - **Counter shot:** now rolls 0→300, then a "+" pops: **"300+ / U.S. COMPANIES IMPACTED"**. The tag changed from PROSECUTORS ALLEGE · GOVT. MEMO p4 to COURT RECORD · SoO ¶10.
  - **The $17.1M shot** is still the SoO p3 ¶10 page. That page also prints "more than 300 U.S. companies", so the record on screen matches the strip.
- **Narration:** "Prosecutors say she helped workers into jobs at three hundred and nine companies" is now **"Her plea admits more than three hundred companies were hit."**
  - The money line is now **"The workers made at least seventeen point one million dollars."** SoO ¶10 reads: "resulted in at least $17.1 million of revenue to be generated for the overseas IT workers".
- **"309" no longer appears anywhere,** spoken or on screen.
- **About "296":** v1 had no 296 card. I searched the text of every docket file for "296": GSM ECF 33 (p4 and p13) and transcript ECF 50 p16 both say **309**. The only "296" in the record is an unrelated wage cell ("$176,296.00") in the indictment table. There was nothing to drop. If a 296 figure exists somewhere else (a press piece?), it isn't in our sources.

## v2.2 Fix 2: real pages instead of the index cards (old 15a/15b)

**15a: her position (2.4 s)**
- **Page:** the government sentencing memo, ECF 33 p8, rendered at 300 dpi from the PDF and toned like the other pages.
- **Highlighted:** "alleged she was unknowing of the involvement of North Korean workers."
- **Bug:** HER POSITION · AS STATED IN GOVT. SENTENCING MEMO p.8.
- **Source strip:** U.S. v. CHAPMAN · ECF 33 · p.8 · JUL 2025.

**15b: the prosecution (1.7 s)**
- **Page:** the sentencing transcript, ECF 50 p17. It is the prosecutor in open court on 24 Jul 2025, and it slides in over p8.
- **Highlighted:** line 21, "running every day so that North Korea IT workers can log in". An amber box is drawn around "North Korea IT workers".
- **Bug:** PROSECUTORS ALLEGE · PROSECUTOR AT SENTENCING · TRANSCRIPT p.17.
- **Source strip:** ECF 50 · p.17 · JUL 24, 2025.

**Narration:**
- It is now **"She says she didn't know they were North Korean." / "Prosecutors say they were."**
- It replaces "Says she never knew who the workers were, though prosecutors say they were North Korean."
- The new wording matches the memo's words ("alleged she was unknowing") more closely. It is also 0.6 s shorter.

**Redaction check (21a §8–9):**
- Neither page names a victim, an identity, an address, a phone number or an account. TR p17 is not among the pages flagged for redaction (pp21–22, 27, 30).
- Neither page mentions Dandong, which keeps the ending tease intact. I picked p17 instead of p18 because p18 names Dandong in lines 2–5.
- Unchanged from v1: AZSW pp1/8/19 are never shown, and the p13 Las Vegas ZIP is the fake identity's stated address.

## v2.3 Fix 3: 44.9 s (from 51.0)

**Kept:**
- "The FBI affidavit describes that photo." (35.4 s). It still sets up the echo ending.
- Every visual from "Security switches on the camera" through the map fall.

**Cut:**
- **"She kept about one in every hundred."** and its $176,850 coin shot (old shot 13, 2.6 s). It was the lowest-motion, most "graphic" beat. I cut it rather than the affidavit line, as asked.
  - The fee fact ($176,850, SoO ¶22) is still available for the body of the episode.
- Old L7+L8 rewritten (above): 8.6 s → 6.7 s.
- Old L11 rewritten: 4.7 s → 3.85 s.
- Speech gaps tightened by 0.05 s each: 0.35→0.30 and 0.30→0.25, and "Day one." 0.2→0.15. The 2.0-s silence is untouched.
- Tail after the last word: 2.7 s → 2.2 s. The sting is at 42.91 s, the brand lockup at 42.8 s, and the fade completes at 44.87 s.

**Voice:** same voice, same speed (1.04). There are 105 spoken words. The speech-only rate is about 172 wpm (v1: about 167). That is slightly brisker because the gaps are shorter, not because the voice is faster.

## v2.4 Fix 4: text that reads on a phone in portrait

**Size changes**

| Element | v1 | v2 |
|---|---|---|
| Trust-bug label | 34 px | 48 px |
| Bug sub-line | 24 px | 38 px |
| Source strip | 27 px | 40 px |
| Date chip | 40 px | 54 px |
| Map label lines | 46/30/26 px | 58/42/38 px |
| Quote strip | 40 px | 48 px |
| Lower-third sub | 34 px | 44 px |
| Viewfinder text | 34/36 px | 42/46 px |
| Brand lockup | 26/72 px | 34/88 px |

**Backing:** bugs and source strips now sit on a solid dark chip (rgba 6,7,8,0.74) as well as the old gradient. On bright paper v1 relied on the gradient alone, which wasn't enough.

**Phone check:**
- `qa/v2_phone_quad.jpg` shows 8 frames at 780 px wide, which is a 390-pt portrait phone at 2×.
- Every sub-line and source line reads there.
- At true phone size the 38–40 px lines are about 8 pt. They are small but legible, and they remain tertiary by design.

## v2.5 Fix 5: a truly silent 2 s
- **The window is 13.608–15.608 s.**
- **Removed:**
  - the shutter click and `brand_hit_low` that landed on the cut;
  - the faint laptop fan under the gap.
- **Gate:** music and every SFX are hard-gated to zero across the window, with 30 ms ramps just outside it, so no tails leak in.
- **Room tone:** the room-tone bed dips 20 dB for the gap (150 ms down, 300 ms back up). In v1 the bed's distant-traffic content sat only about 9 dB under the speech.
- **What's left:** faint room tone plus the VO stem's own −67 dB noise floor.
- **Measured on the final file:** the gap is **−46.4 dB mean / −34.0 dB max**, against −17.1 dB mean over speech. That is about 29 dB quieter (v1 gap: −25.9 dB mean).

## v2.6 Shot list (v2 timeline; VO starts at 0.5 s)

| # | In–out (s) | VO | Picture | Trust label |
|---|---|---|---|---|
| 1 | 0.00–2.63 | "May the eighth, twenty twenty-three." | Case folder, strip **300+ COMPANIES · $17.1M** | COURT RECORD · SoO ¶10 · AGREED IN HER PLEA |
| 2 | 2.63–5.37 | "An insurer watches a new hire's laptop." | AI room | RECONSTRUCTION · AI-GENERATED · NO REAL PEOPLE |
| 3 | 5.37–7.07 | "Day one. It tries to install…" | SOC monitor | RECONSTRUCTION · NOT THE REAL LOG |
| 4 | 7.07–8.93 | "…remote-access software." | SOC macro | RECONSTRUCTION |
| 5 | 8.93–11.70 | "A login attempt arrives from the Seychelles." | Seychelles map | PROSECUTORS ALLEGE ¶23 |
| 6 | 11.70–13.63 | "Security switches on the camera." | AI webcam, LED switches on | RECONSTRUCTION · AI-GENERATED |
| 7 | 13.63–15.73 | **[2.0 s silence, 13.61–15.61]** | Affidavit p14 quote | PROSECUTORS ALLEGE · SWORN FBI AFFIDAVIT |
| 8 | 15.73–19.43 | "He'd said he was recovering from surgery, at his parents' place." | Affidavit p13 | PROSECUTORS ALLEGE p13 ¶21 |
| 9 | 19.43–20.77 | "The camera found…" | Viewfinder | RECONSTRUCTION ¶24 |
| 10 | 20.77–22.03 | "…a woman in Arizona." | Arizona map | PROSECUTORS ALLEGE ¶21 |
| 11 | 22.03–25.33 | "Her plea admits more than three hundred companies were hit." | Counter → **300+**, tiles | COURT RECORD · SoO ¶10 |
| 12 | 25.33–29.07 | "The workers made at least seventeen point one million dollars." | SoO p3 ¶10, push into "$17.1 million of revenue" | COURT RECORD · SoO ¶10 |
| 13 | 29.07–31.23 | "Christina Chapman. Convicted." | Judgment p2, lower third, stamp | COURT RECORD · JUDGMENT ECF 44 |
| 14 | 31.23–33.63 | "She says she didn't know they were North Korean." | **GSM p8** highlight | HER POSITION · GOVT. SENTENCING MEMO p.8 |
| 15 | 33.63–35.37 | "Prosecutors say they were." | **TR p17** slides in, highlight + box | PROSECUTORS ALLEGE · TRANSCRIPT p.17 |
| 16 | 35.37–38.37 | "The FBI affidavit describes that photo." | p14, box on "screenshot of CHAPMAN." | PROSECUTORS ALLEGE p14 |
| 17 | 38.37–40.50 | "It also describes one login," | p20, Dandong lines defocused | PROSECUTORS ALLEGE ¶38(b) |
| 18 | 40.50–44.90 | "…from a city on the North Korean border." | Map fall, redacted city pin, sting 42.91 s, lockup, fade | PROSECUTORS ALLEGE ¶38(b) |

**Runtime shares:**
- 17 cuts.
- AI case reconstructions (shots 2 and 6): 4.67 s = **10.4%** (cap 20%).
- Real court documents: 20.97 s = 46.7% (v1: 33.1%).
- Own graphics and maps: 42.9%.
- The generic AI desk texture is still under the document shots, as disclosed in §4.

## v2.7 QA (all re-run as in v1)

| Check | Result |
|---|---|
| Static frames (`v2/static_check_v2.py` on the pre-grain raw, after the shot-11 splice) | **0 runs over 2 s.** Lowest shot means: shot 1 at 0.62, shot 17 at 1.13, shot 3 at 1.13. Every shot moves. |
| Loudness, final (ebur128, peak=true) | **−14.0 LUFS integrated, −1.5 dBTP, LRA 1.7 LU** |
| Loudness, preview | −14.1 LUFS, −1.4 dBTP |
| Music under the voice | Cue gains are unchanged from v1. Music stem −40.5 LUFS vs VO stem −16.4 LUFS (pre-master) ≈ **24 dB under**. (v1 reported 27 dB because it was measured against the post-master VO level; the relative level is the same.) |
| Silence | −46.4 dB mean / −34 dB max; no music, no SFX |
| script_lint.py --partial | `v2/lint_coldopen_v2.txt`: **0 flags, 0 REVIEW items.** 105 words, 16 sentences, mean 6.6 words; first number/date at word 1. P1 is opened at 36 s and not paid in the excerpt (INFO, expected). |
| Frames viewed with read_file | 16-still Remotion sheet + a 3-frame chip check + a 2-frame S11 check before render; 23-frame contact sheet of the first final; 8-frame phone quad; 4-frame full-res detail quad; 3-frame splice check; 23-frame contact sheet of the final final. **About 80 frames in total.** |

**Problems found by looking, and fixed:**
1. **Bug and source text unreadable over bright paper:** added the solid chips (re-bundled before the full render).
2. **The S15b box stopped at "IT":** widened it to include "workers".
3. **On the first full v2 render, the counter's "MORE THAN" collided with the trust chip, and "MORE THAN 300+" was redundant:**
   - dropped the top line and moved the number block down;
   - re-rendered only frames 661–759 (24 s);
   - re-encoded only chunk 2 (CRF 12, same 90k timescale) and stream-copied the rest;
   - re-finished the whole film.

**Not changed (still open from v1):**
- the placeholder voice;
- no real archive or B-roll;
- the CONVICTED stamp sits over the judgment's "78 months" text;
- the music still needs a human listen for Content ID.

## v2.8 Render timings

Measured on this 2-vCPU sandbox. **Another agent's Kokoro job was sharing the CPU for most of this run (load average 6–7), so the full-render numbers are inflated about 2–3×.**

| Step | Time | Per second of video |
|---|---|---|
| Remotion bundle | 14–22 s | — |
| 16 Remotion stills (QA) | 20 s | — |
| **Remotion full render, 1,347 frames, contended** | **784 s (13.1 min)**; chunks of 149, 126, 133, 217 and 156 s | 17.5 s/s |
| Remotion re-render, shot 11 only (99 frames, light load) | **24 s** | 7.3 s/s |
| Chunk splice (re-encode 1 chunk + concat) | 19 s | — |
| VO TTS (17 lines) | ~28 s (master: a few seconds) | — |
| Mix (`mix_v2.py`) | 12–14 s | — |
| **ffmpeg finish, contended** | **1,058 s (17.6 min)** | 23.6 s/s |
| **ffmpeg finish, light load** | **378 s (6.3 min)** | **8.4 s/s** |
| Phone preview encode | 89–131 s | — |
| Static check | 20 s | — |

**v1, for reference** (uncontended): Remotion 4.7 min, finish 8.4 min for 51 s.

**Finish benchmark** (`v2/finish_bench.sh`): a 5-s excerpt of desk documents, 150 frames.

| Variant | Time | vs current | SSIM vs A |
|---|---|---|---|
| A: current finish | 47.3 s | — | — |
| A, filters only (no encode) | 28.4 s | the filters are about 60% of the cost | — |
| Encode only: x264 medium + tune grain | 21.0 s | — | — |
| Encode only: x264 veryfast | 7.5 s | — | — |
| B: bloom + lens-dirt computed at ¼ res | 41.1 s | −13% | 0.973 |
| **C: B + x264 veryfast CRF 17** (no tune grain) | **27.1 s** | **−43%** | 0.971 |

The SSIM figures are dominated by the random film grain being encoded differently. By eye B and C match A.

**What a 16-min episode (960 s) costs on this box, uncontended**

| Stage | Current settings | With C |
|---|---|---|
| Remotion (≈5.5 s/s, from v1) | ≈ 88 min | ≈ 88 min |
| Finish (≈8.4–9.5 s/s) | ≈ 135–150 min | ≈ 85 min |
| **Total** | **≈ 3.7–4 h** | **≈ 2.9 h** |

v1 §8 said "about 2.5 h per episode". That was too optimistic.

## v2.9 Concrete ways to cut finishing time for 16-min episodes (ranked by payoff)

1. **Encode the master as a mezzanine (`-preset veryfast -crf 17`, no `-tune grain`).**
   - YouTube re-encodes everything, so the slow medium/grain encode buys nothing visible after upload.
   - Measured: the encode is 2.8× faster, and the whole finish is **−43% together with #2**.
   - It's a one-line change in `finish_v2.sh`.
2. **Compute the bloom and lens-dirt branch at quarter resolution and upscale it.** Bloom is low-frequency anyway. Measured −13%, with no visible difference.
3. **Cache renders per shot instead of per film.**
   - Render each shot to its own file, keyed by a hash of its props and assets, and only re-render shots whose hash changed.
   - Finish per chapter the same way, with the grain/flicker loops offset by the chapter start so the seams stay invisible.
   - **Measured here:** fixing one shot took 24 s instead of 13 min (Remotion) plus 6–18 min (finish).
   - Over an episode's 3–5 revision rounds, this is the biggest real saving.
4. **Review on 960×540 proxies; render 1080p once at the end.** That is a quarter of the pixels for both Remotion and ffmpeg during iteration. QA stills and contact sheets work fine at that size.
5. **Merge the overlay layers.** Pre-composite grain and flicker (both soft-light) into one overlay clip, which saves one full-res blend per frame. The `format=gbrp` round-trips could also go by grading in planar RGB once (estimated another 10–15%; untested).
6. **Make Remotion cheaper per frame (estimated, untested here):**
   - pre-scale `desk.png` (drawn at 9000×5600 every frame) and the 2550×3300 page JPGs to the largest size they appear on screen;
   - drop the CSS `filter: blur()` focus pulls in favour of the pre-blurred copies already used for the pages;
   - with `--concurrency=2` on 2 vCPU, Chrome compositing of huge layers is the bottleneck.
7. **Pipeline the chapters.** Finish chapter N while chapter N+1 renders. This only pays on a machine with more cores than 2.
8. **More CPU.** Both stages scale close to linearly with cores: an 8-core box would take the ≈2.9 h down to under 1 h. It costs money, so it is the owner's call; I haven't priced or bought anything.

**Suggested default for episodes:** apply #1 and #2 now (both are measured and keep the look), build #3 and #4 into the episode pipeline, and test #5 and #6 on the first chapter.
