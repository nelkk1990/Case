# 20d — Cinematic production: how to make it look like a film on a 2‑CPU box

*Researched and tested 11 Dec 2026 (AEDT) in the production sandbox (2 CPU arm64, 7 GB RAM, no GPU). Builds on `10-production-style.md` (Case File style), `09-legal-policy-sourcing.md`, `19a–19d` (Remotion stack, 7–12 fps). The owner rejected the flat Remotion test as "PowerPoint template‑like"; this file answers "how do we get cinematic without a GPU, a crew, or a YouTube problem". Measured numbers come from my own runs (`work/cinematic-test/bench.jsonl`). **[judgment]** marks opinion. Prices are USD unless marked; A$ ≈ US$ × 1.5.*

---

## 0. Verdict

| Question | Answer |
|---|---|
| Can we make genuinely cinematic shots on this box? | **Yes, for stills‑based shots.** AI still (generate_image) → AI depth map (Depth Anything V2 Small, CPU, **2.8 s/image**) → 2‑layer 2.5D parallax with dolly, truck, handheld shake, rack focus, halation, chromatic aberration, vignette, film grain, 2.39:1 letterbox → **3.6 fps at 1080p** (10 s clip = 83 s). I looked at the frames: it reads as a moody thriller recreation, not a slideshow. |
| What does it not do? | Real motion inside the frame (people moving, rain falling, screens changing). For that we either fake it (overlays: rain/dust plates, screen UI composited in Remotion, light flicker) or pay for **AI image‑to‑video** on hero shots only. |
| 3D (Blender) locally? | **No.** No official Linux‑arm64 Blender build (only unofficial ones), EEVEE is GPU‑only per Blender's manual, and Cycles on 2 CPUs would take an estimated 15–60 h per minute of 1080p animation. Use cloud GPU later only if a story needs real 3D. |
| Recommended stack | **Hybrid "Case File + Cinema plates"**: ~60% Case File evidence/reconstruction graphics (Remotion), **~25% cinematic 2.5D plates** built from case‑specific AI stills, ~10–15% real public‑domain footage and graded stock establishing shots, and 0–1 min of paid AI video on hero beats (optional). |
| Cost per episode | **Free path A$0.** **Paid path ≈ US$14–36 (A$20–55)** for ~10 hero shots of AI image‑to‑video (Kling 3.0 Standard to Veo 3.1 rates), + < US$1 for custom AI SFX. |
| Render time per 16‑min episode (free path) | **≈ 70–90 min unattended** (Remotion part 25–38 min + parallax plates ~33 min + footage grading ~10 min + concat/mux), plus ~1–1.5 h agent time generating and reviewing ~60 stills. Budget **1.5–2 h** render, up from 19d's 1–1.5 h. |
| Biggest risk | YouTube's **"AI voice + AI images + AI‑assisted script" triad** is the exact spam‑policy example. AI imagery must stay case‑specific, a minority of runtime, and disclosed. Every realistic AI plate needs the **"AI use: Yes"** disclosure (YouTube says this alone does not limit reach or monetisation). |

**The look change in one line [judgment]:** keep Case File as the *evidence* layer (that's what makes the channel useful and policy‑safe), but stop showing it on a flat graphic void. Cut between **dark, graded, moving "cinema plates"** of the place and moment, and **the evidence composited into that world**. That is how fern/Magnates/LEMMiNO‑style channels feel expensive.

---

## 1. What I built and tested

Folder: `/workspace/projects/0d24d0f1-af4d-4253-bb2c-bb4c3a66b522/work/cinematic-test/` (README inside).

### 1.1 Three AI stills for the Arup deepfake‑call beat (generate_image)
| File | Shot | Honest review |
|---|---|---|
| `stills/arup_01_wide.png` | Lone figure from behind in a dark glass office at night, laptop with a 6‑tile call of silhouettes, city skyline in rain | **Strong.** Real cinematic composition and separation. No face. ⚠ The skyline is recognisably Hong Kong (Bank of China Tower shape) → a realistic depiction of a real place → disclosure required (fine, we'd disclose anyway). |
| `stills/arup_02_screen.png` | Over‑the‑shoulder onto a 4‑tile video call; faces dissolving into glitch | **Good mood, policy‑sensitive.** The "fake people" are photoreal, generic, glitched — no real person, but they are realistic synthetic humans. Don't imply they resemble the real executives; label it. |
| `stills/arup_03_click.png` | Macro of a hand over a trackpad, transfer dialog out of focus | **Good.** ⚠ The dialog has AI pseudo‑text ("Bank transfer confir…") and the keyboard shows Mac key labels — classic AI tells. The rack focus keeps the screen blurred so it never reads; in production, composite our own house UI onto the screen instead. |

Native size is **1376×768**, below 1080p. I upscaled with Lanczos + light sharpen; behind grain and shallow depth of field it holds up, but sharp detail is soft. **Every generate_image PNG carries a Google C2PA manifest, IPTC "trainedAlgorithmicMedia", "Made with Google AI" and a note "Applied imperceptible SynthID watermark"** (read from the files' metadata). Our rendered MP4 drops the C2PA metadata, but the SynthID pixel watermark may survive, and YouTube says it may auto‑label content "our internal systems detect is AI generated" (help answer 14328491). Plan to disclose; never try to hide it.

### 1.2 Depth maps (`depth.py`)
Depth Anything V2 **Small** (Apache‑2.0; the Base/Large checkpoints are non‑commercial) as ONNX from `onnx-community/depth-anything-v2-small`, run with onnxruntime on 2 threads: **2.7–2.9 s per image at 924×518**, model load 0.3 s, 99 MB model. Quality (`depth/depth_contact.jpg`): clean figure/chair/desk vs. skyline separation, clean shoulder vs. laptop, keyboard plane gradient. Good enough for parallax.

### 1.3 Parallax + cinematic finishing (`parallax.py`, `finish.sh`)
- **Camera per shot:** ease‑in‑out dolly (zoom 1.00→1.12), truck/pedestal, low‑frequency handheld shake (sum of sines + a tiny roll).
- **2‑layer mode:** soft foreground matte from depth, the hole behind it filled with OpenCV Telea inpainting, foreground moves rigidly, background moves per‑pixel by depth. **Why:** my first version (single‑layer depth warp) produced a visible **ghost double of the figure** on shot 1 (seen in the first contact sheet). The layered version removed it. Single‑layer mode is kept for shots with continuous depth (the keyboard macro) and small moves.
- **Depth of field / rack focus:** blur stack built in output space at ½ and ¼ resolution, blended per pixel by distance from a moving focal plane. Shot 3 pulls focus from the screen to the hand (my first focus target was wrong and blurred the hand; fixed after looking at the frames).
- **Finishing:** halation/bloom (warm), chromatic aberration (R/B scaled ±0.15%), soft S‑curve grade lifted to Ink with teal shadows, vignette, temporal film grain weighted to mid‑tones, cool light‑flash on cuts, 2.39:1 letterbox.
- **Sound (`finish.sh`):** procedural ffmpeg sound design: rain bed (filtered pink noise), 55/82 Hz drone with tremolo, two whooshes on the cuts, a sub hit on the transfer, loudnorm to –16 LUFS, 48 kHz AAC. **Titles:** Case File type (IBM Plex Mono, Anton) — place/date slug, "EVERYONE ON THE CALL WAS FAKE", the Loss figure `-HK$200,000,000` in Loss Red, and a permanent corner label `RECONSTRUCTION · AI-GENERATED ILLUSTRATION · NOT REAL FOOTAGE`.

### 1.4 Measured results
| Step | Frames | Wall | Speed | Notes |
|---|---|---|---|---|
| Depth, 3 stills | — | 8.4 s | 2.8 s/still | CPU, 2 threads |
| Parallax render + finishing, 1080p30 (final) | 300 | **83.3 s** | **3.6 fps** | 2‑layer shots 3.6–3.9 fps; single‑layer 4.2 fps; includes x264 `-tune grain` CRF 19 |
| Same, single‑layer only (first version) | 300 | 78.4 s | 3.8 fps | had the ghosting artifact |
| Titles + sound + re‑encode (`finish.sh`) | 300 | 44 s | 6.8 fps | the cost is the grain re‑encode, not the overlays |
| Output size | — | — | **41 Mb/s** | Grain is expensive to compress. 16 min at this rate ≈ 4.9 GB |

Contact sheets: `sheets/parallax_contact.jpg` (before titles), `sheets/final_contact.jpg` (final), full frame `sheets/f000_full.png`.

### 1.5 Honest look at the frames
- **Shot 1 (wide):** the best of the three. The push‑in with the figure sliding against the skyline gives real depth; grain and letterbox sell "film". Background is soft (upscale + DOF), which actually helps.
- **Shot 2 (screen):** the glitching faces land the "deepfake" idea instantly; the push‑in toward the screen works. Risk noted above.
- **Shot 3 (click):** the rack focus to the hand is the most "cinema" moment in the clip; with the red loss figure it's a strong beat.
- **Weak points:** no motion inside the frame (rain doesn't fall, tiles don't flicker) — fixable with cheap overlays (§3.4); 1376‑px source limits sharpness; grain makes files big; a viewer who watches closely can tell it's a moving still. **[judgment]** 3–5 s per plate, cut on narration beats, and it reads as cinematography; hold one for 10 s and it reads as a Ken Burns.

---

## 2. Sources of real footage (free for commercial use)

| Source | Status for a monetised channel | Rules that matter |
|---|---|---|
| **DOJ / USAO / FBI / FTC / SEC works** (press releases, complaints, PSAs, agency‑made videos and charts) | **Public domain** (17 U.S.C. §105) | Not the seals/logos; third‑party photos and mugshots on their sites can be copyrighted (DOJ legal policy, see `09`). Check each file. |
| **C‑SPAN** | **Floor proceedings of the House and Senate: public domain**, any use (Commons PD‑CSPAN template; C‑SPAN Classroom page). **Committee hearings, White House and agency events recorded by C‑SPAN: free only for non‑commercial use with attribution**; a monetised channel needs a licence (C‑SPAN Copyright & Licensing; Commons notes "free only for non‑commercial use"). | Prefer the committee's or Congress.gov's own government‑produced webcast of the same hearing (congress.gov has a "Streaming Video Use Restrictions" page I didn't open — check before first use). |
| **NASA** | Generally not copyrighted in the US; acknowledge NASA; no implied endorsement (NASA media guidelines) | Some items carry third‑party copyright or licensed music. Useful for Earth‑from‑orbit/world establishing shots. |
| **Wikimedia Commons** | Per file: PD/CC0/CC BY/CC BY‑SA | Credit CC BY; BY‑SA's share‑alike on a whole video is debatable — prefer PD/CC0/BY. `19b` §4.8 has the licence‑gate script idea. |
| **Internet Archive** (incl. Prelinger) | **Per item; the Archive grants no rights** ("does not make guarantees as to the copyright status") | Use only items whose own record proves PD/CC. |
| **Pexels / Pixabay** stock video | Free, commercial, no attribution | **Pexels: "Identifiable people may not appear in a bad light"**, including "engaging in criminal activities". Pixabay: no misleading/deceptive use, brand restrictions. → Use for places, objects, hands, backs, crowds out of focus; **never an identifiable stranger as a scammer or victim.** |
| **Mixkit** | Licence varies per clip (Free vs Restricted) | Check the badge on each clip; Restricted excludes some uses. |
| **News footage** | No licence. US fair use / AU fair dealing (news reporting, criticism/review) only, case by case | Australia has no general fair use. Content ID claims likely. **Avoid; ≤5 s with commentary and credit only if essential** (as `10` §3.7). |
| **Poly Haven** (HDRIs, textures, models) | **CC0**, any use | Great for three.js hero shots (19d) or as lighting/texture plates. |
| **Sketchfab** | Per model: CC0 / CC BY / NC / ND / Standard / **Editorial** | Skip NC, ND and Editorial ("cannot be used for any commercial or promotional use"). |

---

## 3. AI generation: images and video (Dec 2026)

### 3.1 Image generation
- **What we have:** `generate_image` (Google model per its metadata). No separate per‑image charge seen by me; it draws on Hark usage (**not verified**). Output 1376×768 with C2PA + SynthID.
- **Paid alternatives if we need higher resolution** (Runway Dev API, $0.01/credit): Nano Banana 3 at 2K **6 credits = $0.06/image**, 4K $0.12; Gemini Image 3.1 Flash 2K $0.11; GPT Image 2 high $0.20. 60 plates/episode at 2K ≈ **$3.60**. Not needed for the free path.

### 3.2 Video generation prices (per second of output, from Runway Dev's API pricing page, opened today)
| Model | $/s | 5‑s clip | Notes |
|---|---|---|---|
| Kling 3.0 Standard (no audio) | **0.09** | $0.45 | cheapest serious option for image‑to‑video |
| Kling 4.0 1080p | 0.235 (list from 1 Dec 2026) | $1.18 | newest Kling |
| Hailuo 3 (768p) | 0.10 (+$0.02 per start frame) | $0.52 | |
| Wan 3 (1080p) | 0.20 | $1.00 | 480p is $0.05/s |
| Runway Gen‑4.5 | 0.12 | $0.60 | Gen‑4 Turbo $0.05/s |
| **Veo 3.1 (no audio)** | **0.20** | $1.00 | Veo 3.1 Fast no audio $0.10/s; with audio 0.40 / 0.15 |
| Seedance 2.0 (1080p) | 0.40 | $2.00 | Seedance 2.5 1080p $0.68/s |
| Gemini Omni Flash 1.2 (1080p) | 0.10 | $0.50 | |
| **Sora 2** | — | — | **Shut down.** OpenAI closed the Sora app on 26 Apr 2026 and the Sora 2 API on 24 Sep 2026 with "no one‑to‑one replacement" (OpenAI deprecations page via search; its API pricing page opened today lists no video model). |

Paid AI SFX on the same API: ElevenLabs text‑to‑sound **1 credit/s = $0.01/s**.

**Open models (free weights, need a GPU):** Wan 2.2 (Apache‑2.0, commercial OK) — A14B needs an 80 GB GPU; the Wan README figure is ~1,041 s on one H100 for a 5‑s 720p clip (via search excerpt), so ≈ $1.24/clip on Modal's H100 ($4.29/h). Wan 2.2 TI2V‑5B runs on 24 GB (README: "under 9 minutes" for 5 s 720p on a consumer GPU) → on a Modal L4 ($0.74/h) roughly **$0.10–0.25/clip [estimate]**. **Modal Starter includes $30 of free compute every month** (modal.com/pricing via search), so ~100+ TI2V‑5B clips/month could be free — at lower quality than Kling/Veo and with real setup work (and a Modal account, which needs owner approval). LTX‑2.x and HunyuanVideo 1.5 have community licences with revenue or region limits — skip.

### 3.3 Monetisation and disclosure risk (YouTube's own pages, opened today)
- **Disclosure (answer/14328491):** must disclose realistic AI that "Generates a realistic scene that didn't actually occur" or "Alters footage of a real event or place". Our photoreal recreations qualify → tick **AI use: Yes** on every episode that uses them. "Disclosing AI content alone won't limit a video's audience or impact its eligibility to earn money." Persistent non‑disclosure risks labels, removal or YPP suspension. Not required for non‑realistic AI, colour/blur/vintage effects, upscaling.
- **Monetisation policy (answer/1311392, renamed "inauthentic content" 15 Jul 2025):** not allowed: "AI‑generated content made with generic or unoriginal templates giving the impression of mass production"; **allowed:** "using creative tools to assist in delivering a unique, well‑researched… narrative, like using AI… to generate a unique background visual". Also banned: "deceptive or misleading imagery… realistic visuals tricking viewers".
- **Spam policy example (from `09`):** "exact same background music and repetitive AI generated imagery across many videos, with each video reading out an AI‑generated script." With AI narration (the owner won't narrate) we already have one leg of that triad; **AI imagery must therefore be clearly case‑specific and a minority of runtime.**
- **What working channels do [judgment, from `10` §1 and search reports]:** MagnatesMedia uses parallax photos + money graphics, fern uses directed stylised 3D, LEMMiNO/Barely Sociable lean on documents and screens. Reporting in 2026 (Hollywood Reporter, 13 Jun 2026 headline "Faceless Creators Take a Hit As YouTube Cracks Down on AI Slop"; I read only the excerpt) says faceless AI channels were hit. The common thread in survivors is research density and visuals that *carry information*, not decoration.

### 3.4 Rules for AI visuals that don't look like slop [judgment]
1. **One look, art‑directed:** fixed prompt grammar (dark, anamorphic, Ink/teal/one red accent, haze, low‑key), so plates match the Case File palette. Same grade and grain on every plate.
2. **No faces of anyone real, ever.** Backs, silhouettes, hands, empty rooms, screens, places. Generic glitched faces only when the point is "these people were fake", and labelled.
3. **Every plate is specific to this case** (city, season, office type, time of day from the dossier). No reusable "hooded hacker" library.
4. **Kill AI tells:** blur or cover any pseudo‑text; composite our own UI onto screens; check hands; reject anything with logos.
5. **Short holds (3–5 s), cut on narration**, and always pay the plate off with evidence (the document, the message, the transfer).
6. **Motion inside the frame:** add cheap overlays — rain on glass, dust, light flicker on the screen, a looping screen‑UI composite — before paying for AI video.
7. **AI video only for 6–12 "hero" beats per episode**, image‑to‑video from our own still, environmental motion only (rain, traffic, screen glow, camera move). No talking or walking people (morphing hands/faces are the #1 slop tell).
8. **Corner label on every AI plate** (`RECONSTRUCTION · AI‑GENERATED ILLUSTRATION`) plus the Studio disclosure. Keep an asset log (tool, prompt, date) per `09`.

---

## 4. 3D on CPU

| Option | Finding | Verdict |
|---|---|---|
| Blender in our sandbox | No official Linux‑arm64 build (download.blender.org lists only `linux-x64` for 5.0–5.3; an official arm64 *preview* exists, tested only on DGX Spark; unofficial builds: Snowblaze CPU build, OutHypeR NVIDIA build). No root/apt here. | Not installed or timed. |
| EEVEE | Blender 5.3 manual: EEVEE "only uses the power of the GPU… no plan to support CPU (software) rendering". Software GL (llvmpipe) works but is reported ~10× slower. | ✗ |
| Cycles on CPU | A published test: ~10 s/frame at 648×1152 for a simple scene on **4** cores (dev.to, Nov 2026). Scaling to 1080p on 2 cores and real scenes: **~30–120 s/frame [estimate]** → 1 min of animation (1,800 frames) ≈ 15–60 h. | ✗ locally |
| Cloud GPU for Blender/open video | Modal: L4 $0.74/h, A10 $0.99/h, H100 $4.29/h, **$30/month free credit** on Starter. RunPod: RTX 4090 $0.34/h (Community) / $0.89 (Secure), H100 PCIe $1.99/$2.89. Colab free tier exists but is interactive and unsuited to an autonomous pipeline [judgment]. | Possible later for occasional hero 3D; needs an account (owner approval) |
| three.js in Remotion (19d) | 3.2 fps under SwiftShader; works with Poly Haven CC0 HDRIs/models | ✓ for short map/globe/money‑route hero shots |

---

## 5. Cheap cinematic treatments — what worked and what to add

| Treatment | Status | Cost on CPU |
|---|---|---|
| 2.5D parallax from depth (2‑layer + inpaint) | **Tested, works** | 3.6–4.2 fps |
| Rack focus / depth of field from depth | **Tested** | included |
| Handheld camera shake | **Tested** (low‑freq sines; keep subtle) | free |
| Film grain (temporal, mid‑tone weighted) | **Tested** | cheap to render, **expensive to encode** (41 Mb/s) |
| Halation/bloom, chromatic aberration, vignette, grade, letterbox | **Tested** | included |
| Light leak / flash on cuts | **Tested** (kept cool/subtle; the first orange version was off‑palette) | free |
| Procedural sound design with ffmpeg | **Tested** | < 1 s |
| Rain/dust/flicker overlays, screen‑UI composites | Not tested; standard ffmpeg/Remotion compositing | ≈ free |
| Screen‑recording recreations of scam sites/texts | Already the Case File core (`10` §3.6), built in Remotion/HTML. Composite them into the cinematic plates (onto a laptop/phone screen) for the hybrid look | 7–12 fps |
| "Live‑action" recreations | Only via stock of hands/backs/places (Pexels rules) or AI plates. No actors, no identifiable strangers | — |

---

## 6. Sound design sources
Locked in `10` §5: **YouTube Audio Library** (standard licence, "Attribution not required"), **Sonniss GDC bundles** (royalty‑free, no credit), **Freesound CC0 only**; avoid BBC SFX (non‑commercial), Pixabay music (Content ID claims), Freesound NC. Add: **procedural ffmpeg layers** (tested: rain, drones, whooshes, sub hits — zero licence risk) and, on the paid path, **ElevenLabs SFX at $0.01/s** via Runway's API for specific foley (keyboard clicks, call‑connect tones). Never use a real phone/app notification sound (`10` §3.6).

---

## 7. Recommended production stack

### 7.1 Shot mix per 16‑min episode [judgment]
| Layer | Share | Built with |
|---|---|---|
| Case File evidence and reconstructions (phone, email, bank, docs, money map, blueprint) | ~60% | Remotion (19d), **now framed inside the cinematic world**: device screens composited onto plates, same grade and grain on the plate, UI kept crisp |
| Cinematic plates (place, moment, tension beats) | ~25% (~60 plates × ~4 s) | generate_image → depth → `parallax.py` (+ overlays) |
| Real public‑domain material (DOJ/FBI/FTC video, C‑SPAN floor, NASA, court documents) and graded stock establishing shots | ~10–15% | ffmpeg grade/grain pass |
| AI video hero beats | 0% free / ≤1 min paid | Kling 3.0 Std or Veo 3.1 image‑to‑video from our own stills |

### 7.2 Free path (A$0 per episode)
generate_image (case‑specific stills, ~60 kept) → Depth Anything V2 Small → `parallax.py` plates → Remotion Case File chapters with screen composites → PD footage + Pexels/Pixabay places → procedural + YouTube Audio Library/Sonniss/Freesound CC0 sound → ffmpeg concat/mux.
**Render estimate:** Remotion 17,280 frames @ 7.5–11.7 fps ≈ 25–38 min; plates 7,200 frames @ 3.6 fps ≈ 33 min; footage ~3,600 frames @ ~6 fps ≈ 10 min; depth ~3 min; concat/mux ~2 min → **≈ 75–90 min**, plus ~1–1.5 h agent time to generate/review stills (my estimate; generation time per still was not timed).

### 7.3 Paid path (flag every cost; needs owner approval)
Free path **plus** ~10 hero shots of image‑to‑video, 5 s each, ~3 attempts per kept shot (150 s generated):
- Kling 3.0 Standard: 150 × $0.09 = **US$13.50 ≈ A$20/episode**
- Veo 3.1 (no audio): 150 × $0.20 = **US$30 ≈ A$45/episode**
- Optional 2K stills (Nano Banana 3): 60 × $0.06 = US$3.60 ≈ A$5.40
- Optional AI SFX: ~60 s × $0.01 = US$0.60
→ **≈ US$14–36 (A$20–55) per episode**; at 6 episodes/month ≈ **A$120–330/month**. Needs a Runway Dev (or Google/Kling) account with a card; minimum top‑up not checked.
- **Semi‑free variant:** Wan 2.2 TI2V‑5B on Modal's $30/month free credit (≈ $0.10–0.25/clip estimate). Lower quality; one‑off engineering; needs a Modal account.

### 7.4 Pipeline changes this implies
1. Add a **"plates" stage** after the beat table: for each beat marked `plate`, write a case‑specific prompt from the dossier, generate 2–3 variants, reject anything with faces of real people, logos, readable pseudo‑text or bad hands, keep one.
2. `depth.py` + `parallax.py` render each plate as its own resumable chunk (fits 19d's chunking).
3. Grain only on plates and footage; keep Remotion UI clean (sharper and smaller files). Final upload encode CRF 20–21 instead of 18–19 to keep files manageable.
4. Asset log row per plate (tool, prompt, date, "AI, disclosed"), and a QA check that the corner label is present on every AI plate.

---

## 8. Risks

| Risk | Severity | Mitigation |
|---|---|---|
| Inauthentic/mass‑produced judgement (AI voice + AI images) | **High** | AI plates ≤ ~25–30% of runtime, case‑specific, never reused across episodes; most of the runtime is evidence; deep original research; 1–2 uploads/week |
| Missing disclosure / auto‑label from SynthID | Medium | Always tick "AI use: Yes" when plates or AI video are used; on‑screen label |
| Depicting real people deceptively (`09`) | **High** | No real likeness ever; silhouettes/backs/hands; label recreations; don't invent what executives looked like; use "police said" framing |
| Recognisable real places/companies | Medium | Skylines OK with disclosure; no logos, no real office interiors presented as the actual office |
| AI artefacts (pseudo‑text, hands) read as slop | Medium | Rack focus/blur, composite our UI, reject list in QA |
| Stock licence breach (Pexels "bad light") | Medium | No identifiable people as victims/scammers |
| C‑SPAN commercial use | Medium | Floor proceedings only, or the government's own webcast; otherwise licence |
| Render time growth | Low–medium | ~1.5–2 h/episode is within the 2‑episode buffer; parallel plate renders on 2 cores untested (could gain ~1.5×) |
| File size from grain | Low | Grain on plates only; CRF 20–21 |
| Paid tool drift (Sora‑style shutdowns, price changes) | Low | Keep the free path as the default; paid only for hero shots |
| Model licence (Depth Anything) | Low | Use **Small** (Apache‑2.0); Base/Large are non‑commercial |

---

## 9. Files
- This report: `/workspace/projects/0d24d0f1-af4d-4253-bb2c-bb4c3a66b522/research/20d-cinematic-production.md`
- Test folder: `/workspace/projects/0d24d0f1-af4d-4253-bb2c-bb4c3a66b522/work/cinematic-test/`
  - **Final clip:** `out/arup_parallax_10s_final.mp4` (10 s, 1080p30, titles + sound, 51 MB)
  - Clean plate render (no titles/sound): `out/arup_parallax_10s.mp4`
  - Stills: `stills/arup_01_wide.png`, `arup_02_screen.png`, `arup_03_click.png`
  - Depth maps: `depth/*.png` (16‑bit), `depth/*_viz.jpg`, `depth/depth_contact.jpg`
  - Contact sheets: `sheets/final_contact.jpg`, `sheets/parallax_contact.jpg`, `sheets/f000_full.png`
  - Code: `depth.py`, `parallax.py`, `finish.sh`; timings `bench.jsonl`; venv `.venv/` (numpy 2.5.5, opencv‑headless 5.1.0, onnxruntime 1.32.0); model `models/da2s.onnx`

## 10. Sources (opened 11 Dec 2026 unless marked "search excerpt")
- YouTube, Disclosing use of GenAI content: https://support.google.com/youtube/answer/14328491
- YouTube channel monetisation policies (inauthentic content, 15 Jul 2025 note): https://support.google.com/youtube/answer/1311392
- Runway Dev API pricing (Kling, Veo 3.1, Wan 3, Seedance, Hailuo, Gen‑4.5, image models, ElevenLabs SFX; $0.01/credit): https://docs.dev.runwayml.com/guides/pricing/
- OpenAI API pricing (no video/Sora listed): https://developers.openai.com/api/docs/pricing ; Sora shutdown dates (search excerpts citing OpenAI's help/deprecations pages): https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation , https://developers.openai.com/api/docs/deprecations
- C‑SPAN Copyright & Licensing (search excerpt): https://www.c-span.org/about/copyrightsAndLicensing ; Commons PD‑CSPAN: https://commons.wikimedia.org/wiki/Template:PD-CSPAN ; C‑SPAN Classroom: https://www.c-span.org/classroom/copyright
- Pexels licence: https://www.pexels.com/license/ and help: https://help.pexels.com/hc/en-us/articles/360042332714 ; Pixabay licence: https://pixabay.com/service/license ; Mixkit licence: https://mixkit.co/license/ (search excerpts)
- NASA media guidelines: https://www.nasa.gov/nasa-brand-center/images-and-media/ ; Internet Archive rights: https://help.archive.org/help/rights ; Poly Haven licence: https://polyhaven.com/license ; Sketchfab licences: https://sketchfab.com/licenses (search excerpts)
- Modal pricing: https://modal.com/pricing ; RunPod pricing: https://www.runpod.io/pricing (search excerpts; two snapshots of each page differed slightly, I used the higher figures)
- Blender 5.3 manual, EEVEE limitations: https://docs.blender.org/manual/en/latest/render/eevee/limitations/limitations.html ; Blender release directory (linux‑x64 only): https://download.blender.org/release/Blender5.3/ (opened via curl); Cycles CPU timing: http://dev.to/fast_data_asap/how-to-render-blender-scenes-from-plain-python-on-a-server-with-no-gpu-pip-install-bpy-real-3bk (search excerpt)
- Wan 2.2 licence/VRAM/timings (search excerpts): https://github.com/Wan-Video/Wan2.2 , https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Depth Anything V2 Small ONNX (Apache‑2.0 model card, fetched via curl): https://huggingface.co/onnx-community/depth-anything-v2-small
- Hollywood Reporter, "Faceless Creators Take a Hit As YouTube Cracks Down on AI Slop" (13 Jun 2026, search excerpt only): https://www.hollywoodreporter.com/business/digital/faceless-creators-youtube-ai-damage-1236617586

## Gaps
- generate_image time per still and its cost to the owner were not measured.
- Parallel (2‑process) plate rendering, overlays (rain/flicker) and composite of Remotion UI onto a plate screen were not built.
- No AI video model was tried (no account/spend approved); quality judgements in §3 are from pricing pages and reputation, not our own test.
- C‑SPAN, Pexels, Mixkit, NASA, Modal, RunPod details come from search excerpts of the official pages, not full reads; re‑check before first use.
- Blender was not installed or timed; the Cycles figure is an extrapolation.
