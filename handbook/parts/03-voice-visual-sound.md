
# 6 · Voice {#voice}

## 6.1 The locked voice

| Setting | Value |
|---|---|
| Engine | **Kokoro-82M**, ONNX build, Apache-2.0 licence, runs locally on CPU (no cost, no account) |
| Voice ID | **`am_michael`**, language `en-us` (chosen because it had the lowest word error rate of the male Kokoro voices in the bake-off, `work/voice/results_coldopen.csv`) |
| Base speed | **1.04** |
| Scene-mode multipliers | Hook ×1.02 · Exposition ×1.00 · Reconstruction ×0.98 · Reveal ×0.95 · Under the hood ×1.00 · Court outcome ×0.98 · The 3 Checks ×0.97 |
| Mode selection | Automatic from the chapter heading (COLD OPEN → Hook; MIDPOINT, TWIST, ECHO → Reveal; LEDGER → Court outcome; CHECKS → The 3 Checks), or set explicitly with `<!-- mode: Reveal -->` under a heading |
| Model files | `/workspace/work/ep15/kokoro.onnx` + `voices.bin` (outside the project folder; copy them in or note the path on a new machine). Install: `pip install kokoro-onnx soundfile numpy` |
| Status | The owner reviewed the v2 cold open and said the video and sound are good, so `am_michael` is treated as the channel voice. ⚠ Earlier plans (13, 18) recommended Gemini TTS or a paid voice after a blind test; that test was never run. See section 14. |

**One voice, forever.** Same model, voice ID and base speed for every long-form, every Short and every community voice post. Never mix voices inside a video. Never use a voice that resembles a famous narrator.

## 6.2 How Kokoro differs, and what the tools do about it

Kokoro has no style prompt and no inline tags, and it uses espeak for pronunciation. `tts_prep_kokoro.py` handles all three:

**1 · Style → speed.** Each scene mode becomes a speed multiplier (6.1).

**2 · Tags → real silence** between rendered segments:

| Script tag | Silence inserted |
|---|---|
| `<short pause>` | 0.30 s |
| `<long pause>` | 0.80 s |
| `<breath>` | 0.25 s |
| `<sigh>` | 0.50 s (at most once per episode; never over a victim beat) |
| sentence end | 0.28 s |
| end of a script line (a beat) | 0.34 s |
| chapter tail | 0.80 s |
| `[SILENCE Ns]` | N s of silence, also logged as an edit cue |

**3 · Pronunciation** through `work/scriptcraft/kokoro_lexicon.json`: `respell` changes the audio text only (on-screen text keeps the real spelling); `ipa` swaps espeak's phonemes for a word at render time.

**Refusals.** The tool will not export if any digit, symbol (`$ % £ € & / @ # [ ] { }`) or unknown `<tag>` would reach the voice.

## 6.3 Commands

```
# 1. Script → per-chapter parts (one part per "## " chapter)
python3 work/scriptcraft/tts_prep_kokoro.py episodes/<slug>/script.md \
        --out episodes/<slug>/kokoro_parts.json --voice am_michael --base-speed 1.04

# 2. Render (resumable; segment cache keyed by text+voice+speed+IPA; stops itself after --budget s)
python3 work/scriptcraft/render_kokoro.py episodes/<slug>/kokoro_parts.json \
        --outdir episodes/<slug>/vo --budget 100
#    re-run the same command until it prints ALL DONE; or render one chapter: --chapter 3

# 3. Master each chapter (or the stitched file) to the VO stem standard
sh work/voice/master_vo.sh episodes/<slug>/vo/part03.wav episodes/<slug>/vo/part03_m.wav
```

Outputs: `partNN.wav` plus `partNN_marks.json` (segment timings, used to cut picture to the voice) and a render log with each chapter's duration and speech-only words per minute.

The 120-second shell limit is why rendering is chunked and cached. Run long renders detached when a machine allows it.

## 6.4 Pace

- **Targets:** 150–160 wpm overall; hooks up to 170; reveals down to 130 with a 0.6–1.0 s pause after.
- **What Kokoro actually did on the pilot** (speech-only rate): cold open 169, Exhibit A 181, B 171, C 172, Midpoint 171, **Exhibit D 191 (too fast)**, E 177, Ledger 160, Twist 150, Checks 182, Echo 190, Bridge 200.
- **Known issue:** Kokoro runs fast on short reported-speech sentences. If a chapter sounds rushed, add `<!-- mode: Reconstruction -->` (×0.98) or give it its own speed, or split its longest reported-speech lines. Either adds about 3–6 s.
- Never time-stretch the master more than ±8%. Fix pace in the script and the mode, not in the edit.
- The linter estimates time at 155 wpm by default; check re-hook gaps at both 165 and 150.

## 6.5 Writing for this voice (TTS prep rules)

- **No digits or symbols in VO lines.** "Seventeen point one million dollars", "twenty twenty-three", "May the eighth". Digits live on screen only.
- **Dates:** "May the eighth, twenty twenty-three". Years as spoken ("twenty twenty-five").
- **Money:** round on air ("about two hundred and eighty-five thousand dollars"), exact on screen (`$284,666.92`).
- **Acronyms:** add to the lexicon as spaced letters (`U.S.` → "U S", `IRS` → "I R S"). Expand anything unfamiliar once.
- **No hyphenated ranges.** "Monday-to-Friday" was read as "Monday or a Friday"; write "Monday to Friday".
- **Mid-sentence initials** ("Dong C. landed") are handled by the tool so they don't end the sentence.
- **Don't over-fix.** The respelling "Exhibit Ay" made Kokoro say "Exhibit I"; raw "Exhibit A." reads correctly. Test every lexicon entry.
- **CAPS:** at most one stressed word per paragraph. On-screen quotes keep the record's own caps ("FEDERAL PRISON") but are never voiced.
- **Contractions everywhere** ("didn't", "there's") except for emphasis ("They did not check.").
- **Quotes:** introduce, then quote briefly, in the narrator's voice, attributed first. Never a new voice.

## 6.6 Pronunciation list (current lexicon)

| Word | Entry | Type | Status |
|---|---|---|---|
| U.S. | "U S" | respell | ✓ |
| IRS | "I R S" | respell | ✓ |
| Haoran Xu | "How-rahn Shoo" | respell | ✓ |
| Shenyang | "Shun-yahng" | respell | ✓ |
| Yanji | "Yen-jee" | respell | ✓ |
| Abuja | "Ah-boo-jah" | respell | ✓ |
| Dandong | `dˈɑːndˈʊŋ` | IPA | ⚠ needs a human ear check |
| Busan | `buːsˈɑːn` | IPA | ✓ |
| Didenko | `dɪdˈɛŋkoʊ` | IPA | ⚠ needs a human ear check |
| Oleksandr | `ˌoʊlɛksˈɑːndɚ` | IPA | ✓ |
| Seychelles, Chapman | espeak default (`/seɪʃˈɛlz/`) | — | ✓ checked |

Every new proper noun in an episode gets an entry, a test render and a round-trip check before the full render. Transcribers write some correctly voiced non-English names oddly in context ("Don Dung", "Dydenko", "Howran Shou", "Abu Jia"), so a human ear decides those.

## 6.7 The speech-to-text check (≤3% WER)

1. Transcribe every rendered chapter with **faster-whisper `base.en`** (CPU, int8). Model cache: `work/.hf/`.
2. Normalise: lowercase, strip punctuation, turn digits in the transcript into words, map lexicon respellings back to their real spelling.
3. Compute word error rate per chapter and overall with `jiwer` (Chapman scripts: `work/scriptcraft/chapman/roundtrip.py`, `wer.py`).
4. **Pass:** overall WER **<3%**, no chapter wildly out of line, and **0 unresolved proper-noun errors** (each miss either fixed or confirmed correct by ear).
5. The pilot: overall **2.0%** (52 errors in 2,560 words). The Midpoint chapter ran 6.1% because of names; everything else 0–2.8%.

## 6.8 Voice QA checklist

- [ ] Banned-phrase grep clean; numbers written as spoken.
- [ ] Every chapter rendered with `am_michael`, base speed 1.04, the right mode.
- [ ] Whisper round trip: WER <3%, 0 unresolved proper nouns.
- [ ] First chapter against the 60-s reference render: median pitch within ±1 semitone, speaking rate within ±5%, loudness within ±1 LU, plus an ear check.
- [ ] No double breaths, clicks or chopped word endings at chunk joins (listen at every join).
- [ ] Each chapter's speech-only wpm logged; anything above ~185 reviewed by ear.
- [ ] VO stem mastered with `master_vo.sh` (6.9).
- [ ] Description carries the voice line (section 11).

## 6.9 VO mastering chain (`work/voice/master_vo.sh`)

resample to 48 kHz → optional tempo (0.92–1.05) → high-pass 70 Hz → −2 dB at 250 Hz (mud) → +2 dB at 3.5 kHz (presence) → de-ess (`deesser=i=0.4`) → compressor 2:1, threshold −20 dB, attack 8 ms, release 120 ms, +2 dB make-up → faint band-limited pink-noise room tone (200 Hz–6 kHz, amplitude 0.0012, so silences are never digital zero) → loudnorm **−16 LUFS, −1.5 dBTP, LRA 7** → 48 kHz / 24-bit WAV.

Usage: `sh work/voice/master_vo.sh in.wav out.wav [tempo]`. The final mix is mastered separately to −14 LUFS (section 8).

# 7 · Visual style: the Evidence Room {#visual-style-the-evidence-room}

```{=html}
<figure class="wide"><img src="img/detail_quad.jpg" alt="Four frames from the v2 pilot"><figcaption>Four frames from the v2 Chapman cold open: a sentencing-transcript page with an amber highlight and boxed phrase (top left), the affidavit line typed into a quote strip (top right), the stipulated $17.1 million line pushed in until the document is the number card (bottom left), and the redacted-city map tease with the FILE 001 lockup (bottom right). Every frame carries a trust label top left and a source strip bottom left.</figcaption></figure>
```

## 7.1 The idea

Nobody at the top of this genre makes slides. Every successful channel builds a **world the camera moves through** and puts the evidence **inside** it, under its light. Our flat motion-graphics test was rejected as "PowerPoint template-like" for exactly this reason. The Evidence Room is the achievable cinematic recipe on a CPU-only, free-tool pipeline: real public-record pages, photographed-screen reconstructions, 2.5D depth, macro inserts, one accent colour, heavy film texture and big-number moments, in the family of Cold Brew Files, Hadalogy, Barely Sociable and LEMMiNO's map falls.

## 7.2 The world

- **Two spaces only:** (1) a dark walnut desk under a single warm lamp, where documents, folders and cards lie; (2) a black "evidence void" with a floor and haze, for big numbers and counters. Screens are monitors **in a room**, shot at an angle. Maps are dark relief maps the camera falls into from orbit.
- **Light is motivated:** the lamp pool, screen glow, a map pin's pulse. Everything outside the light falls away to black.
- **Dark-dominant:** target a median frame luma of about **40–70 / 255**. Paper is the brightest thing in frame.
- **Depth on every shot:** at least two layers (foreground evidence + background desk or blur). Far page edges fall out of focus.

## 7.3 Palette and type (as built in `rm/src/kit.tsx`)

| Token | Hex | Use |
|---|---|---|
| Ink | `#0A0C0E` | Void, backgrounds, text backplates |
| Bone | `#E9E2D3` | Primary on-screen text, RECORD bug square |
| Grey | `#8D969E` | Secondary text, RECONSTRUCTION bug |
| **Amber** | `#F2A93B` | **The single accent**: highlighter sweeps, drawn boxes, ALLEGE labels, map lines and pins, the counter |
| Amber deep | `#C98318` | Amber on light paper where contrast needs it |
| Text backplate | `rgba(6,7,8,0.74)` | Solid chip behind every bug and source strip (gradients alone failed on bright paper) |

- **One accent, used only on what matters.** No red headline text (that is the closest rival's look). A red figure may appear only where the document itself prints it.
- **Desk plate grade:** brightness 0.55, saturation 0.7. Any non-original image is graded into the palette (desaturated, blacks lifted to Ink).
- **Fonts** (all SIL Open Font Licence): **Anton** for display words and big numbers only; **IBM Plex Mono** (Medium 500) for labels, dates, case numbers, source strips, quote strips; **Inter** for UI text inside reconstructions. Never Anton for sentences.
- **Five text styles, never more:** date/place chip (mono, typed on, bottom-left), source strip (mono, bottom-left, amber rule), trust bug (top-left), quote strip (mono on dark plate, typed from the page image), lower-third / number card. Text types on, wipes on a rule, scale-pops or highlight-sweeps. It never bounces, spins or flies in.

## 7.4 Real documents

- **Render real court PDFs at 300 dpi** (`pdftoppm -r 300`), tone them to warm paper, lay them on the desk tilted 2–6°, with a soft drop shadow.
- **Focus falloff:** a pre-blurred copy of the page is masked in above and below the focus band (`Paper` component, `focus=[y0,y1]`, soft edge 14%). Don't use CSS `filter: blur()` for focus pulls; it is slow.
- **Highlighter:** amber, multiply blend, 0.85 opacity, swept left to right over ~14 frames, positioned at **word coordinates measured from the ink**, never guessed.
- **Drawn box:** amber stroke 9 px, rounded, drawn on over 16 frames, with a soft glow.
- **Push in until the document is the number.** The pilot's $17.1M beat pushes into the stipulated line on the real Statement of Offense until the line fills the frame; this replaced a separate number card and read far better.
- **Quote strips are typed from the page image**, not OCR, and are checked against the page before render.
- **Show what the page says, exactly.** The pilot removed an invented IP fragment (the record redacts the whole address, so the screen says `src [REDACTED]`) and renamed a stamp "EXH. 14" to "AFFIDAVIT · p.14" because no exhibit 14 exists.
- **Protect the tease:** lines that would spoil a later reveal are kept defocused and darkened (the city name on affidavit p20).
- Don't let a graphic (e.g. a CONVICTED stamp) cover record text you aren't quoting. ⚠ The v2 stamp sits over the judgment's "78 months" text; move it before any public use.

## 7.5 Trust labels (on every shot)

| Label (bug, top-left) | Square | Use | Example sub-line |
|---|---|---|---|
| `COURT RECORD` | solid Bone | Plea, judgment, stipulated facts, court findings | `STATEMENT OF OFFENSE ¶10 · AGREED IN HER PLEA` |
| `PROSECUTORS ALLEGE` (amber text) | amber outline | Indictment, affidavit, prosecution memo, prosecutor in court | `SWORN FBI AFFIDAVIT · D. ARIZ. · OCT 2023` |
| `HER POSITION` / `HIS POSITION` | hatched grey | The defendant's stated account | `AS STATED IN GOVT. SENTENCING MEMO p.8` |
| `RECONSTRUCTION` | dashed grey | Anything we built that depicts an event | `AI-GENERATED ILLUSTRATION · NO REAL PEOPLE` / `NOT THE REAL LOG` / `IMAGE NOT IN THE PUBLIC RECORD` |
| `OUR MATH` (sub-line) | — | A figure we computed | `% IS OUR MATH` |

Plus a **source strip** bottom-left on every evidence shot: `U.S. v. CHAPMAN · ECF 23 · p.3 · FEB 2025`. Tier the shot by its **weakest** element: a strip mixing a plea figure and a memo figure is not COURT RECORD.

## 7.6 Label sizes that read on a phone (1080p canvas)

| Element | Size |
|---|---|
| Trust-bug label | **48 px** (Plex Mono 500, letter-spacing 4) |
| Bug sub-line | 38 px |
| Source strip | 40 px |
| Date chip | 54 px |
| Map labels | 58 / 42 / 38 px |
| Quote strip | 48 px |
| Lower-third sub-line | 44 px |
| Viewfinder text | 42 / 46 px |
| Brand lockup | 34 / 88 px |
| Big numbers | ~300 px (Anton) |

Everything sits on a solid dark chip. **Phone check:** export frames at **780 px wide** (a 390-pt portrait phone at 2×) and confirm every sub-line reads. At true phone size the 38–40 px lines are about 8 pt: small but legible, and tertiary by design. Keep key information out of the bottom 160 px where player controls and captions sit (the source strip is tertiary and may sit there). Maximum about 6 words of free-floating text per frame (quoted records exempt).

## 7.7 The camera

- **Every shot moves.** A CSS-3D stage (`perspective 2200`, origin 50% 45%) with keyframed camera position, zoom and rotation, eased with `bezier(0.45, 0, 0.25, 1)`.
- **Hand-held drift** on top: about ±6 px x, ±5 px y and fractions of a degree of rotation, from layered sines. It must never be readable as shake.
- **Grammar:** push-in = look closer; hold = tension; pull-out = scale reveal; satellite fall (log-space zoom, e.g. 0.36 → 5.0) into maps; rack focus as a reveal. Cap uniform slow drifts at **40% of shots** so it doesn't feel templated.
- **Motion inside the frame too:** a highlighter sweeps, text types out, an LED switches on, a screen flickers, a pin pulses, a counter rolls.
- **Transitions carry meaning:** hard cut = reveal or contradiction; dissolve = time passing; dip to black = chapter turn; white flash ≤1 per episode; no decorative whoosh-zooms.

## 7.8 Texture: the lens pass (applied over the whole film in the finish)

| Layer | Setting (from `v2/finish_v2.sh`) |
|---|---|
| Highlight bloom through lens dirt | highlights isolated with `curves 0/0 0.62/0 0.85/0.55 1/1`, `gblur sigma=28`, multiplied by `lens_dirt.png` (contrast 1.6, brightness +0.06), screen-blended at **0.65** |
| Dust motes | `dust_motes.mp4`, screen at **0.55**, **desk and room shots only** (time-gated) |
| Film flicker | `flicker_film.mp4`, soft light at **0.22** |
| 35 mm grain | `grain_35mm.mp4`, soft light at **0.45** |
| Edge chromatic aberration | `rgbashift rh=-1 bh=1` (1 px) |
| Colour balance | warm mids / teal shadows: `colorbalance rm=0.025 bm=-0.02 rs=-0.01 bs=0.02` |
| Vignette | `vignette angle=PI/5` |

Scanlines only on screen content. Grade order matters: the pilot's first render had a magenta cast because `eq` ran on planar RGB.

## 7.9 Cadence: how often the picture changes

A **visual change** is a hard cut, a new element entering with action (typed, drawn, stamped, slid), a change of camera move, or a highlight landing on a word. A slow drift on the same still stops counting after 4 s.

| Window | Changes per minute | Max time without a change | Median shot |
|---|---|---|---|
| Cold open 0:00–0:50 | **16–20** (15–20 cuts in the first minute) | 4 s | 3–4 s |
| 0:50–3:00 | 12–15 | 6 s | 4–5 s |
| 3:00–10:30 | 8–12, with bursts of 5–8 quick changes at each re-hook | 10 s (up to 20 s on a held evidence shot with an active camera move and a timed highlight) | 5–7 s |
| 10:30–14:45 | 8–12, burst into the twist | 10 s | 5–7 s |
| 14:45–end | 6–10 | 12 s | 6–8 s |

**No static frame longer than 2 s, ever** (the deliberate Silence Rule shot still moves: a highlight sweep and a push). The pilot: 17 cuts in the first 45 s, average shot about 2.5 s; every shot passed the static check.

## 7.10 Shot types

**Codes for the shot list** (no more than 2 consecutive shots of one code; every 60-s window has ≥3 codes):

| Code | Type | Max share of runtime |
|---|---|---|
| R | Screen reconstruction: the scam happening on a monitor, phone, email, bank UI, video call | 35% |
| E | Evidence document with a highlight drawn as narrated | 25% |
| M | Map, money-flow or timeline trace | 15% |
| A | Real archival photo or ≤10 s clip, attributed | 15% |
| N | Number moment: counter, benchmark comparison | 5% |
| P | People: public-record photo or labelled silhouette/reconstruction | 10% |
| T | Text card (quote, date stamp, chapter card) | **≤8%** |

**The built shot library (from the pilot, `rm/src/Shots.tsx`):**

| Shot | What it is |
|---|---|
| Case folder | `FILE 0NN` tab, docket caption, amber highlighter strip with the stakes figure, grey page stamp, a judgment page peeking out; date chip types on |
| Room reconstruction | AI-generated empty room, laptop glow, webcam LED breathing, depth parallax dolly (labelled) |
| Monitor at an angle | A SOC-style alert screen on a monitor in the room; rows type in; the key line in amber (labelled NOT THE REAL LOG) |
| Monitor macro | Same screen, macro, rack focus to one log line |
| Map push and pin | Stylised dark relief map; pin pulse with a 3-line mono label |
| Webcam macro | AI macro of a webcam bezel; the LED switches on (rendered in source so it tracks the camera) |
| Affidavit page + quote strip | Real page, amber sweep across the line, quote strip types the line from the page image |
| Page tracking | Camera tracks along a line; sequential highlights |
| Viewfinder | Camera-viewfinder reconstruction with a shutter flash; `IMAGE NOT IN THE PUBLIC RECORD` |
| State outline | Map; a state outline draws on in amber |
| Counter on the void | Number rolls with ticks to its value; tiles light in sequence; "+" pops for "more than" |
| Document push to number | Real page, highlight, push in until the line is the number card |
| Judgment + lower third | Judgment caption page, highlighted sentence, lower third `NAME / PLEADED GUILTY · SENTENCED TO N MONTHS`, stamp |
| Two pages, two positions | Her position on one page; the prosecution's page slides over it; each highlighted and labelled |
| Satellite fall | Fall from orbit to a border; border line draws on; redacted city pin; brand lockup |

Also in the toolkit for episodes: money-flow maps with dotted routes, a timeline rail with timestamps, a Ledger card (charges, plea, sentence vs guidelines, forfeiture vs restitution), The 3 Checks cards, macro B-roll (hands turning a page, pen, laptop lid) and, in small doses, public-domain archive (DOJ press conferences, FBI field-office exteriors from DVIDS/FBI.gov). The pilot's honest weakness: no real human footage at all. Aim for 3–5 s of real archive or macro B-roll per cold open.

## 7.11 AI reconstruction policy

| Rule | Limit |
|---|---|
| Case-specific AI reconstructions | **≤20% of runtime** (pilot v2: 10.4%) |
| Own reconstructions + maps + annotated real documents | **≥60% of runtime** (pilot v2: ~90%) |
| Generic or stock AI stills | ≤10% |
| Real faces or voices of any real person ⛔ | **Never** — defendant, victim, executive, official, journalist |
| People in AI plates | No faces at all: empty rooms, screens, hands, backs, silhouettes |
| Every AI plate | On-screen `RECONSTRUCTION · AI-GENERATED ILLUSTRATION · NO REAL PEOPLE`; logged with tool, prompt, date |
| AI video | Not used on the free path. If ever approved: ≤6–12 environmental "hero" beats (rain, screen glow, camera move), no walking or talking people |

**Making AI plates that don't look like slop:** one fixed prompt grammar (dark, low-key, teal-charcoal, one warm source, haze); every plate specific to the case (city, season, office type, time of day); hide any pseudo-text by compositing our own UI onto screens; check hands; reject logos; hold 3–5 s and always pay the plate off with real evidence; add motion with overlays (rain on glass, dust, screen flicker) and depth parallax (Depth Anything V2 → `recon.py`/`parallax.py`).

**Upscaling:** default **x4v3** (Real-ESRGAN general v3), about 28 s per still on this box; make plates at **2560×1440** whenever a push-in follows. Use x4plus only for one or two hero stills (7 min each).

**Disclosure:** any photoreal AI plate means **AI use: Yes** in Studio for that episode (section 11). The generic AI desk texture under the documents is disclosed in the build notes too.

## 7.12 The five checks to run on every picture

1. **"What's happening?"** Every shot has a verb (arrives, types, traces, stamps, reveals). Shots that only illustrate a sentence get replaced or cut.
2. **PowerPoint test:** grab 12 random frames; if 3 or more look like a centred title-plus-icon slide, redesign those scenes.
3. **Template test:** watch this episode's first 2 minutes back to back with the previous episode's. If they feel interchangeable, change the opening scene type and chapter 1's visual world.
4. **Text share:** on-screen text ≤25% of runtime and never a transcript of the narration (the one exception: the key word or number highlighted as it is spoken).
5. **Human per chapter:** a human appears (photo, voice clip of public record, or labelled reconstruction) at least once per chapter.

# 8 · Sound {#sound}

## 8.1 The kit (`work/kit/sound/`)

- **117 normalised files** (48 kHz / 24-bit WAV) plus 5 procedural brand sounds; `catalog.csv` has a row for each with description, length, source URL, licence, status and measured loudness.
- **Licences:** CC0 Freesound ×47, Mixkit Sound Effects Free License ×55 (commercial use and YouTube allowed, no credit needed, **no standalone redistribution**), CC0 music ×15, own work ×5. Dated licence snapshots in `sound/licences/`.
- **Categories:** glitch, paper, impact, whoosh, typing, riser, counter, heartbeat, shutter, city night, mouse, notify, rain on glass, boom, room tone, cardboard, laptop fan, phone buzz, server hum, stamp, tape, drone.
- **Loudness standards in the kit:** one-shots −1 dBFS sample peak and ≤ −1 dBTP true peak; beds −23 ±1 LUFS, ≤ −2 dBTP; music −16 ±1 LUFS, ≤ −1 dBTP (normalised music in `norm/music/`). One sparse typing bed is held at −25 LUFS on purpose.
- **Excluded on purpose:** a Freesound item of unclear provenance and one titled after a commercial song (Content ID risk). 8 Mixkit items are 128k MP3 previews: fine under the VO, never for exposed hero moments.
- **Adding sounds:** run `normalize.py` → `verify_norm.py --fix` → `fix_beds.py` → `finalize_catalog.py`, in that order. Download only from the official Freesound, FMA or OpenGameArt pages, never re-uploads.

## 8.2 Music beds (all CC0, no vocals)

Measured from spectrum, loudness and tempo; **nobody has listened to them yet** ⚠. Give the shortlist one human listening pass before episode 1, and confirm every loop join by ear.

| # | Track (artist) | Character | Use | Notes |
|---|---|---|---|---|
| 1 | **Menacing Otherworld** (Ruskerdax) | ~66 BPM slow throb, sub-heavy; only 5% energy in the voice band | **Default bed under dense VO**; explainer and timeline sections | Loop 36.8 → 86.9 s |
| 2 | **The Creep** (Ruskerdax) | ~81 BPM creeping pulse | Following the money; the scheme being built | Loop 59.7 → 154.9 s |
| 3 | **The Stalker** (Ruskerdax) | ~89 BPM dark electronic pursuit | The net tightens; tracking sequences | Fades in; loop 34.1 → 55.5 s |
| 4 | **Omen** (Ruskerdax) | ~99 BPM, most driving | Act-2 escalation; the run to the arrest | Loud master (−8.4 LUFS raw): duck hard |
| 5 | **Pondering the Cosmos** (Ruskerdax) | Cold, reflective synth | Cold open; "how the tech works"; outro reflection | Use 0:19–2:45 only |
| 6 | **Bleak Terminal** (Ruskerdax) | Bleak, digital | Terminal or screen scenes; aftermath | Short; loop 33 → 90 s |
| 7 | **Ghosts in the Machine** (Ruskerdax) | Haunted-network ambience | Intros, chapter cards | Start at ~0:29 (quiet fade-in) |
| 8 | **SomeWhere In The Dark** (HoliznaCC0) | Steady dark arpeggio | Process explainers, data walk-throughs | Weakest loop: crossfade 1–2 s |
| 9 | **Creepy Piano 1** (HoliznaCC0) | Piano in the voice band | Human cost, victim beats, **in VO gaps only** | Under speech: duck 4–6 dB extra and cut 1–3 kHz by ~3 dB |

Not shortlisted: Creepy Piano 3 (alternate sting), Dangerous Voyage (adventure feel), Somethings Out There (melodic lead; teaser use only), Ancient Grudge (fantasy), Approach (stop-start; inspired by a game soundtrack, small Content ID risk), We're Lost (ducks badly).

**Rotation:** don't use the same bed in back-to-back episodes, so the channel never sounds like one loop. ⚠ Two research files disagree on how many tracks per episode (≤2 beds vs a new cue at every chapter turn, 6–8 cues). House rule [J]: **6–8 cue changes per episode** (a cue change is a new track, a new section of a track, or a drop-out and re-entry), using **no more than 3–4 distinct tracks**, at least one of them different from the previous episode. Crossfade loop joins 0.5–1.5 s, equal power.

## 8.3 Levels

| Element | Level |
|---|---|
| VO stem | −16 LUFS (pre-master), steady, small loudness range |
| **Music bed under narration** | **24–30 dB under the voice** (short-term LUFS). Pilot: music stem −40.5 LUFS vs VO stem −16.4 LUFS ≈ 24 dB |
| Music swells | +4–6 dB, only in VO gaps ≥1 s |
| SFX | about 10 dB under the VO; peaks ≥6 dB under VO peaks |
| Hit on a reversal | about 10 dB under the voice, then 0.5 s of music drop |
| Short brand sting on chapter cards | about −20 LUFS short-term (pure tones are loud by nature) |

**Ducking:** prefer a fixed low bed. Use gentle sidechain ducking only on music-forward passages (cold-open tease, montage). Never let pumping be audible under continuous speech. **Dense explanation passages** (the money trail, an attack chain step by step) get near-silence or a texture-only pad with no melody between 300 Hz and 3 kHz.

## 8.4 The Silence Rule, as engineered

When a real person's own words appear on screen (2–3 s), the audio is genuinely silent:

- Music and **every** SFX hard-gated to zero across the window, with **30 ms ramps just outside it** so no tails leak in.
- No shutter clicks, hits, fans or typing landing on the cut into it.
- The room-tone bed dips **20 dB** for the gap (150 ms down, 300 ms back up).
- What remains: faint room tone and the VO stem's own −67 dB noise floor.
- **Target:** the gap at least ~25 dB quieter than speech. Pilot v2 measured **−46.4 dB mean / −34 dB max** against −17.1 dB over speech (≈29 dB quieter).
- Also use deliberate silence **1–2 s before** each major reveal (Promise 1 payoff, late twist). Maximum 3 full drops per episode so they keep their force. Risers build 3–6 s **before** a reveal, never on it; at most one per chapter.

## 8.5 SFX rules

- **Every on-screen event makes its sound:** paper slide, highlighter, stamp, notification, keyboard, mouse click, LED, shutter, counter tick. Short, synced to the frame, ~10 dB under the VO.
- **No fake drama:** no suspense music over a scene with nothing at stake, and nothing over a victim beat (no stings, sighs or crying music).
- The pilot cue list (72 cues in 44.9 s) is in `work/pilot/v2/audio/cues.json`; the mixer is `work/pilot/v2/mix_v2.py`.

## 8.6 The brand sound

| File | Length | What it is | Where |
|---|---|---|---|
| `brand_sting_softdtmf.wav` | 1.72 s | Phone keys **7-6-3-8** (S-O-F-T on a keypad), 115 ms tones with 45 ms gaps, phone-line filtered (320–3300 Hz), landing on a low pitch-drop hit | Title card / end lockup (pilot: 42.91 s, under the FILE 001 lockup) |
| `brand_sting_softdtmf_short.wav` | 0.75 s | Tones only | Chapter cards, at about −20 LUFS |
| `brand_hit_low.wav` | 1.30 s | The hit alone | Case stamp, hard cuts (never into a Silence Rule window) |
| `counter_tick.wav` | 0.05 s | One mechanical tick | Repeated while a number rolls |
| `counter_land.wav` | 0.90 s | Tick, latch clack, sub thump, brief metallic ring | The number lands |

All synthesised in numpy (no third-party rights); a DTMF decoder reads the sting back as 7638. The 38–60 Hz sub vanishes on phones, but the 90–150 Hz body and the click carry the hit.

## 8.7 Mastering

| Target | Value |
|---|---|
| Integrated loudness | **−14 LUFS** (±1; pilot −14.0) |
| True peak | **−1.5 dBTP** (pilot −1.5) |
| Loudness range | <10 LU (pilot 1.7–1.8 LU) |
| Format | 48 kHz, AAC 320k in the master file |
| Listening | Phone speaker and earbuds; voice intelligible at 50% volume over the music; one human listen of every bed for mood and Content ID risk |

Two-pass loudnorm on the mixed WAV (as in `finish_v2.sh`):

```
# pass 1: measure
ffmpeg -i mix_pre.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null -
# pass 2: apply the measured values (linear mode), then verify with ebur128=peak=true
ffmpeg -i mix_pre.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=<i>:\
measured_TP=<tp>:measured_LRA=<lra>:measured_thresh=<thresh>:offset=<offset>:\
linear=true,aresample=48000" -ar 48000 a.wav
```

