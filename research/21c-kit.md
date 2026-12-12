# 21c: Production kit (sound, music, brand sting, overlays, composite test, upscaler)

*Finished 12 Dec 2026 (AEDT) in the production sandbox (2-CPU arm64, 7 GB RAM, no GPU). Continues the half-built kit from 11 Dec. Builds on `20d-cinematic-production.md` (cinema plates), `21b-brainstorm.md` (DTMF motif, Justice Ledger counter) and `09-legal-policy-sourcing.md`.*

Everything lives in `/workspace/projects/0d24d0f1-af4d-4253-bb2c-bb4c3a66b522/work/kit/`. Every script can be rerun and picks up where it stopped.

---

## 0. Verdict

| Part | State | Headline |
|---|---|---|
| Sound library | **Done** | 117 normalised SFX/beds/music (48 kHz / 24-bit WAV) plus 5 procedural brand sounds. A verification pass measured every file again: **121 of 122 are on target**, and the one exception is a sparse typing bed held at −25 LUFS on purpose (see §1). `catalog.csv` has 124 rows (122 usable plus 2 excluded on purpose), and every usable row has description, length, source URL, licence, status and measured loudness. |
| Music | **Done** | All 15 CC0 tracks analysed. **None has vocals** (Silero VAD plus spectrograms). **9 shortlisted** as dark investigative beds. The default bed is *Menacing Otherworld*. |
| Brand sound | **Done** | 1.72 s **S-O-F-T DTMF sting** (keys 7-6-3-8, phone-line filtered) landing on a low pitch-drop hit. Also a short tones-only version, the hit alone, `counter_tick` and `counter_land`. All synthesised in numpy, so there are no third-party rights. A DTMF decoder reads the sting back as **7638**. |
| Overlays | **Done** | 9 seamless 1080p30 H.264 loops plus a 16-bit lens-dirt PNG, **56 MB total**. Seam error on every periodic loop is **0.000** (frame N equals frame 0). |
| Composite test | **Done, 4 fixes after frame review** | 8 s slow push on `arup_01_wide`. Rain refracts through the window glass only (hand-measured pane mask with the foreground removed by depth), drop size follows perspective, plus lit dust, laptop flicker, grain and vignette. Renders at **1.65 fps** at 1080p30 (8 s takes about 2.5 min). |
| Upscaler | **Benchmarked clean** | See §6. **Default: x4v3** (Real-ESRGAN general v3). |

---

## 1. Sound library (`sound/`)

**Files**
- `raw/`, `music_raw/` hold the original downloads (provenance; 288 MB). `norm/<category>/` holds the normalised WAVs (1.4 GB, mostly music at 48k/24-bit).
- `licences/` has per-sound page snapshots: 47/47 Freesound pages, 5 FMA pages, 10 OpenGameArt pages, and Mixkit's licence summary (`mixkit_llm-info.html`).
- Manifests: `fs_manifest.jsonl`, `mx_manifest.jsonl`, `music_manifest.jsonl`.
- Pipeline: `normalize.py` (first pass, writes the catalog), then `verify_norm.py --fix` (measures again and fixes), `fix_beds.py` (iterative gain plus a 4×-oversampled limiter for peaky beds), and `finalize_catalog.py` (adds measured columns, brand rows and shortlist ranks). Rerun in that order after adding sounds.

**What I found and fixed**
- The 11 Dec run had stopped with one error. Freesound 376205 (camera shutter) had saved a **404 HTML page as `.ogg`** because its `hq.ogg` preview is gone. I fetched the `hq.mp3` preview again, which is still CC0 per the live page, updated the manifest and normalised it.
- The first pass measured only the **sample peak**. When I measured true peak (ebur128, 4× oversampled), **25 one-shots were over −1 dBTP, up to +1.5 dBTP**, and a few beds were over −2 dBTP. `verify_norm.py --fix` brought every one-shot to sample peak ≤ −1 dBFS **and** true peak ≤ −1 dBTP (gain only, never a boost). Out-of-range beds were rendered again from source with limiting.
- Three beds failed two-pass loudnorm because they are sparse or peaky: Mixkit long rain, Mixkit keyboard typing, and Freesound 346589 slow laptop typing. Two now measure −23.0 and −23.3 LUFS at −2.4/−3.6 dBTP. **346589 is held at −25.0 LUFS on purpose**: it is slow, sparse keystrokes, and forcing −23 would flatten every key click. Raise it 2 dB in the mix if needed. The catalog status says this.
- Final verification (`verify_norm.json`): 116/117 normalised files in tolerance (one-shots −1 dBFS SP / ≤ −1 dBTP; beds −23 ±1 LUFS / ≤ −2 dBTP; music −16 ±1 LUFS / ≤ −1 dBTP), plus the one held bed above.
- Excluded, and kept as catalog rows with the reason: Freesound 182424 (derived from a third-party video, unclear provenance) and Freesound 795292 (titled after a named commercial song, a Content ID risk).

**Contents by licence:** CC0 1.0 Freesound ×47 used, Mixkit Sound Effects Free License ×55, CC0 music ×15 (HoliznaCC0 on FMA ×5, Ruskerdax on OpenGameArt ×10), own procedural work ×5.
**By kind:** 78 one-shots, 29 beds/ambiences, 15 music tracks. The categories are glitch, paper, impact, whoosh, typing, riser, counter, heartbeat, shutter, city night, mouse, notify, rain on glass, boom, room tone, cardboard, laptop fan, phone buzz, server hum, stamp, tape and drone.
**Licence notes:** Mixkit allows commercial use including YouTube with no credit, but **no standalone redistribution**. Never ship the raw files in a public pack or repo. 8 of the Mixkit rows are 128k MP3 previews (flagged in the catalog). They are fine under the VO, but avoid them for exposed hero moments.

## 2. Music analysis and shortlist (`sound/analysis/`)

Scripts: `analyse_music.py` (raw loudness and LRA, tempo from spectral-flux autocorrelation, spectral centroid, energy below 250 Hz, voice-band share 300–3400 Hz, fades) and `analyse_music2.py` (Silero VAD v5 vocal check, 32-band sequence-matched loop points, short-term loudness spread, section-change novelty). Data: `music_analysis.json/.csv`. Spectrograms: `sheet_spec_a.png`, `sheet_spec_b.png`. Full notes: **`music_shortlist.md`**.

- **Vocals: none.** The highest speech probability (p99) on any track is 0.07, against a 0.5 detection threshold, and the spectrograms show no formant or vibrato structure.
- **All 15 are mastered dark.** There is almost no energy above 4 kHz, so the narrator's 3–8 kHz presence never fights the bed.

| Rank | Track | Why / use |
|---|---|---|
| 1 | Menacing Otherworld (Ruskerdax) | Centroid 90 Hz, only 5% energy in the voice band, 1.0 dB loudness spread, loop corr 0.995. **Default under dense VO.** |
| 2 | The Creep (Ruskerdax) | ~81 BPM creeping pulse. Following the money. |
| 3 | The Stalker (Ruskerdax) | Dark electronic pursuit. OSINT / the net tightens. |
| 4 | Omen (Ruskerdax) | Most driving track. Act-2 escalation, the run to the arrest. Duck it hard. |
| 5 | Pondering the Cosmos (Ruskerdax) | Cold sci-fi. Cold open, "how the tech works". Use 0:19–2:45. |
| 6 | Bleak Terminal (Ruskerdax) | Terminal or screen scenes, aftermath. |
| 7 | Ghosts in the Machine (Ruskerdax) | Haunted-network ambience. Intros and chapter cards. Start at 0:29. |
| 8 | SomeWhere In The Dark (HoliznaCC0) | Steady dark arp for process explainers. Crossfade the loop join. |
| 9 | Creepy Piano 1 (HoliznaCC0) | Human cost / victims. The piano sits in the voice band, so use it in gaps or duck 4–6 dB more. |

Not shortlisted: Creepy Piano 3 (alternate), Dangerous Voyage (adventure feel), Somethings Out There (melodic lead, 16 dB dynamics), Ancient Grudge (fantasy), Approach (11 section changes; inspired by the Brigador soundtrack), We're Lost (29 dB dynamic range).
**Caveat:** I can't listen. Mood calls come from the measurements, the spectrograms and the artists' own descriptions. Give the 9 tracks one listening pass before episode 1.

## 3. Brand sounds (`sound/brand/`, `gen_brand_sfx.py`)

| File | Length | What |
|---|---|---|
| `brand_sting_softdtmf.wav` | 1.72 s | Keys **7-6-3-8** (S-O-F-T on a phone keypad: 852+1209, 770+1477, 697+1477, 852+1336 Hz). Each tone is 115 ms with a 45 ms gap, band-limited to 320–3300 Hz with soft saturation, a faint 2nd harmonic and line hiss so it sounds like a real handset. A **low hit** lands on the tail of the 4th tone: sub drop 60→38 Hz, plus 90→150 Hz body, a click and a stamp-like thud, then a short dark room. |
| `brand_sting_softdtmf_short.wav` | 0.75 s | Tones only, for chapter cards. Pure mid tones are loud by nature (−6 LUFS at −1 dBFS peak), so set it about −20 LUFS short-term in the mix. |
| `brand_hit_low.wav` | 1.30 s | The hit alone, for the case stamp and hard cuts. |
| `counter_tick.wav` | 0.05 s | One mechanical tick, repeated while a number rolls. |
| `counter_land.wav` | 0.90 s | The number lands: tick, latch clack, sub thump and a brief metallic ring (1.8/2.7/4.1 kHz partials). |

All are peak −1 dBFS with true peak ≤ −1 dBTP, stereo, 48k/24-bit, and in the catalog under category `brand`. **Checks:** a Goertzel DTMF decoder reads the sting as `7777…6666…3333…8888`. Spectrogram and waveform are in `brand_check.png`. **Rights:** own work. DTMF frequencies are a telecom standard (ITU-T Q.23), not a creative work. **Phone-speaker note:** the 38–60 Hz sub vanishes on phones, but the 90–150 Hz body and the click carry the hit there.

## 4. Overlay pack (`overlays/`, `gen_overlays.py` built on `fx.py`)

All files are 1920×1080, 30 fps, H.264 High yuv420p, BT.709 tagged, +faststart. CRF 20 except grain (see below). Outputs are in `overlays/out/`, with check strips `sheet_<name>.jpg` showing frame 0 | mid | last.

| File | Loop | Blend | MB |
|---|---|---|---|
| `rain_highlights.mp4` | 10 s | Screen/Add | 0.8 |
| `dust_motes.mp4` | 12 s | Screen/Add | 0.7 |
| `flicker_monitor_glow.mp4` | 6 s | Screen | 0.5 |
| `flicker_film.mp4` | 4 s | Overlay/Soft light (mid-grey = no change) | 0.4 |
| `grain_35mm.mp4` | 3 s (90 unique frames) | Overlay/Soft light | 31.4 |
| `grain_16mm.mp4` | 3 s (90 unique frames, coarser, faint chroma) | Overlay/Soft light | 16.9 |
| `light_leak_cool.mp4` | 10 s | Screen | 1.7 |
| `light_leak_red.mp4` | 10 s | Screen | 1.1 |
| `scanlines.mp4` | 4 s | Multiply (white = no change) | 0.7 |
| `lens_dirt.png` | static, 16-bit grey | Add a bloom of the highlights × dirt (`fx.apply_lens_dirt`) | 2.6 |

- **Seamless loops, measured:** every generator is periodic in its loop length, so the frame after the last equals frame 0. The mean absolute error between frame N and frame 0 is 0.000 for all 7 periodic loops. Grain is independent random frames, so any cut point is seamless.
- **Grain file size:** CRF 20 grain is about 115 Mbit/s. I tested a crop at CRF 25/26/30 with contrast boosted ×3. CRF 30 smears into flat blotches, while 25 keeps the grain structure, so grain ships at CRF 25 as a 3 s loop.
- **Shell limit:** shell calls are capped at ~2 min, so rendering is chunked into 30-frame segments, concatenated with stream copy and muxed on local disk. `+faststart` fails in place on the JuiceFS mount. Rerun the script to resume.
- **Known weak spot:** `rain_highlights.mp4` is a no-plate fallback. Highlights screen-blended on black read as small beads. For real shots, use the refraction path in the composite (§5), which bends the actual background through each drop.

## 5. Composite test (`composite/`)

`composite_test.py` uses `plate/arup_01_wide_x4v3_2560.png` (upscaled by x4v3 to 2560×1440 in 28 s, so the push never magnifies past the source). It outputs `out/arup_01_push8s.mp4` (8.0 s, 240 frames, 1080p30, CRF 18, 26 MB), `out/contact_arup_01.jpg`, check frames `out/frames/f000…f239.png`, and the mask `out/mask_glass.png`.

**Build**
- **Glass mask.** Measured by hand on the still. Back-wall mullions were found by column-minimum search at x = 643/799/958/1097/1283, with the glass band y 178–500. The left-wall panes are vertical strips between the mullions, bounded by the two perspective lines y_top = (x−275)·0.68 and y_bot = 745−0.47x. The right-most pane stops above the balustrade. The **foreground (man, chair, laptop, desk) is cut out with the Depth Anything map**, dilated 5 px, so no drop ever sits on him.
- **Rain in scene space.** It is applied to the plate *before* the camera move, so drops stay stuck to the glass. Each drop is a lens: the background shows through it minified and inverted with a little light gathering, the rim darkens (total internal reflection), and glints appear only near light. Between drops, a wet film softens the view. Sliding drips leave bead trails.
- **Camera.** Smoothstep push 1.000→1.085, centre drifting slightly toward the laptop.
- **Dust.** Mid-air, scaled 30% faster than the plate for a hint of parallax, and visible only where light passes (window backlight and laptop spill).
- **Laptop.** The screen flickers (±3.5%) and the spill moves with it.
- **Lens.** Vignette, mid-tone-weighted 35 mm grain, soft highlight roll-off.

**What looked fake on review, and the fixes**
1. **"Pearls."** In the first pass the drops had a bright top-left specular on every bead. On a dark night window it read as bubbles or beads. Fix: switched to the lens model above (dark rims, refracted lights, light-gated glints) and softened drop edges 0.9 px because they sit in front of the focal plane.
2. **No perspective.** The second pass had equal-size drops on the near pane and on panes 5 m further down the wall. Fix: six rain sheets, one per distance zone, with scale 1.5 → 1.25 → 0.95 → 0.72 → 0.55 on the left wall and 0.45 on the back wall, density rising as scale falls. Back-wall rain is deliberately near-invisible: drops 8–10 m away are sub-pixel, so mostly the wet-film softening shows.
3. **Grain too heavy** in the flat ceiling. Cut from 0.38 to 0.26.
4. **Rain looked frozen.** At the original drip count only 1–3 drips per pane were sliding at any moment, so the check crops read as static condensation. Fix: raised the drip candidates per zone (70/60/50/40/30), which gives 21/19/12/6/6 live drip paths on the left-wall panes.

**Final review (frames 0 / 120 / 239 at 1:1)**
- Silhouette edges are clean, with no drops or halo on the man.
- Drops shrink correctly into depth.
- The laptop isn't clipped.
- Grain reads as film, not noise.

**Remaining limits**
- It is a 2D push, so there is no parallax between the man and the windows. Use `cinematic-test/parallax.py` when that matters.
- Rain on the far back wall is barely visible by design.
- Dust is subtle at 1080p and shows best on a TV.

**Timing:** build 2 s, then **1.6–1.7 fps** sustained (30-frame chunks of 17.3–18.9 s; it was 1.9 fps before the extra drips). The first version, with two full-frame rain sheets, ran at 1.1 fps. Cropping each sheet to its pane bounding box made it faster despite having six sheets. **Per-episode estimate:** about 10 such plates × 8 s ≈ 25 min unattended.

## 6. Upscaler benchmark (`upscale/`)

**Setup:** I reran the benchmark on 12 Dec with `bench.sh`, detached, one process at a time and nothing else of mine running. The 1-minute load average was 0.9 before the start (the background JuiceFS mount) and about 2.0 during the runs, which is the benchmark's own 2 threads. Each still is 1376×768 and goes to 1920×1080 cover-crop, with onnxruntime CPU, 2 threads and 256 px tiles. The 11 Dec numbers were taken under contention and x4plus never finished. They are kept as `bench_2026-12-11_partial.jsonl` and should not be used.

| Model | arup_01_wide | arup_02_screen | arup_03_click | Mean | vs Lanczos (detail, Laplacian variance of the output) |
|---|---|---|---|---|---|
| Lanczos | 0.0 s | 0.0 s | 0.0 s | 0 s | baseline (25 / 70 / 19) |
| **x4v3** (realesr-general-x4v3, 4.9 MB) | 29.3 s | 27.9 s | 28.1 s | **28.4 s** | 47 / 316 / 32 |
| x2plus (RealESRGAN_x2plus, 67 MB) | 109.5 s | 105.8 s | 105.3 s | 106.9 s | 32 / 70 / 21 |
| x4plus (RealESRGAN_x4plus, 67 MB) | 420.4 s | 424.9 s | 420.4 s | 421.9 s | 64 / 282 / 27 |

**Visual comparison** (1:1 crops: `upscale/crops/compare_*.png` and `compare_all.jpg`; made by `compare_crops.py`):
- **Lanczos:** soft with visible noise. Fine behind heavy grain, weak on screens and text.
- **x4v3:** clean edges on the silhouette and keycaps, and it keeps the monitor's line texture and the city bokeh structure. Very close to x4plus.
- **x2plus:** smooths fine texture away. The video-call screen loses its scanline structure and goes slightly plastic, and the face detail flattens. It is not better than x4v3 anywhere and is 3.8× slower.
- **x4plus:** the crispest, but slightly over-sharpened on the keyboard, and 15× slower than x4v3 (7 min per still).
- **Colour/levels:** no shift. Mean level differs from Lanczos by less than 0.6/255 on every model.

**Decision: default = x4v3.** `upscale.py` now defaults to it. Use x4plus only for one or two hero stills when there is time. Drop x2plus from the pipeline, but keep the weights in `models/` because they cost nothing. **Episode budget:** about 30 stills × 28 s ≈ 14 min unattended. Make plates at 2560×1440 when a push-in follows; it costs the same time, since the model runs at ×4 anyway.

## 7. Residual risks

1. **CC0 / free music misclaimed by Content ID.** CC0 lets anyone fold the track into their own release, and a distributor can then register that release in Content ID. YouTube then claims our video automatically, even though we have every right to the music. This is documented for FMA music ([FMA FAQ, "flagged by YouTube's Content ID"](https://freemusicarchive.org/FAQ_For_Videos)) and for CC0 Freesound audio (a 2025 forum report of a FUGA claim on a CC0 piece: [freesound.org forum](https://freesound.org/forum/legal-help-and-attribution-questions/45184/)). A claim is not a strike, and the claimant must answer a dispute within 30 days ([YouTube Help](https://support.google.com/youtube/answer/2797454)).
   **Mitigation:**
   - Keep the licence snapshots in `sound/licences/`. They are dated copies of the source pages.
   - Download only from the official FMA, OpenGameArt or Freesound pages, never from re-uploads.
   - Upload each episode **unlisted first** and wait for Content ID to finish before going public.
   - Dispute with the source URL plus the snapshot.
   - Rotate beds so one bad registration can't hit every episode.
   - The procedural brand sounds and overlays carry zero risk.
2. **Mixkit terms** forbid standalone redistribution. The terms page loads its licence text by script, so I could only snapshot Mixkit's own licence summary (`licences/mixkit_llm-info.html`). Take a manual screenshot of the Sound Effects Free License page at some point.
3. **Preview-quality files.** 8 Mixkit sounds are 128k MP3 previews, and Freesound items are the HQ previews, not the originals (originals need a login). They are fine under the VO. Replace them if one becomes a hero sound.
4. **Music judged without listening** (see §2). The loop points come from spectral matching, not the beat grid, so confirm each join by ear.
5. **DTMF in the sting** is the real telephone signalling tone. It is harmless on YouTube, but it is a recognisable "dialling" sound. Keep it short and under the hit, as designed.
6. **AI plate.** `arup_01_wide` is an AI still (C2PA + SynthID, per 20d). Keep AI imagery case-specific, a minority of runtime, and disclosed.
7. **Compute.** The 2-CPU box makes 1.65 fps composites and minutes-per-still x2plus/x4plus upscales. Budget detached (nohup) renders for full episodes, because foreground shell calls stop at about 2 min.

## 8. Files changed or created today
- `sound/`: `verify_norm.py`, `fix_beds.py`, `finalize_catalog.py`, `catalog.csv` (rebuilt), `verify_norm.json`, `fs_manifest.jsonl` (shutter fix), `raw/fs_shutter_376205.mp3`, the `norm/` fixes, `brand/*`, `analysis/*`.
- `overlays/`: `gen_overlays.py`, `out/*`.
- `composite/`: `composite_test.py`, `plate/`, `out/*`.
- `upscale/`: `bench.sh` (rewritten), `bench.jsonl` (clean rerun), `bench_2026-12-11_partial.jsonl` (the old contaminated run), `crops/`, `upscale.py` (default changed).
