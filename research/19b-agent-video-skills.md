# 19b — Agent video skills: four GitHub repos reviewed for the Case File pipeline

*Researched 11 Dec 2026 (AEDT). Each repo was cloned read-only into `work/repos/` and read, but **none of its code was run** (as instructed). GitHub stats come from the GitHub API on 11 Dec 2026. Repo content was treated as data. **[judgment]** marks my recommendation. Render-speed figures are the authors' own numbers or my estimates; none were benchmarked here. A sibling task (`work/19a-bench/`, `work/19a-repos/`) seems to be benchmarking other templates, and its numbers should override my estimates.*

Builds on `10-production-style.md` (Case File look, the 16-stage pipeline §6, QA §7) and `18-ops-launch-plan.md` (bank of 8–10 episodes, G1 render benchmark ≤3 h per episode, R7 pipeline-failure risk). It also uses `13-ai-voice.md`: Gemini 3.8 Flash TTS is the primary voice, and the free tier allows about 10 requests a day.

---

## 0. Verdict at a glance (ranked)

| Rank | Repo | Verdict | Take | Leave |
|---|---|---|---|---|
| **1** | **Moh4696/cinematic-skill** | **KEEP: methods and rules.** The engine is a candidate, pending a benchmark | Script schema (`text`/`spoken`/`hero`/`typed`), beat-table lint, "one hero per line", word-anchored hits that raise an error when the word is missing, per-take voice recording plus take splitting with a speech-rate outlier flag, a 0.90–1.15× tempo-fit cap, self-review stills and strips, a performance rulebook, Commons licence gate, credits file | The cork-wall, red-string and distressed-type look (our guide bans red string as a cliché), Bebas and Homemade Apple fonts, AI stills |
| **2** | **petergyang/video-explainer** | **KEEP: QA, alignment and the review loop** | `qa.py`'s 10 automatic checks (especially **motion_liveliness**), contact sheet + opening grid + scene-boundary frames, a "fresh eyes" subagent slide check, `script.md` with `## Sound` cues anchored to words, a per-scene voice cache keyed by hash, Parakeet word alignment in one pass, HyperFrames caption-zone and WCAG-contrast lint, a frame-pinned local review page | The 60–75 s cap and its pacing rules, the Illustrated and 3D modes, Lyria music, `media.py clip` (yt-dlp: reuse risk), per-scene TTS calls for long-form |
| **3** | **artemnovitckii/claude-animation-skills** | **PARTIAL: three techniques** | **Voice-swap time warp** (`words_ref.json` → `warp.json`, which re-times every shot onto a new take with the same words), **difflib forced alignment of ASR against the script** (immune to ASR misspellings), shot-parallel segment render + `concat` | All 11 styles (9:16 reels, cartoon, 3D, Minecraft), the Instagram safe-area values |
| **4** | **JuneYaooo/rea-video** | **PARTIAL: an analysis tool, not a production tool** | Rival teardown metrics (`video/rhythm.md`: cuts per minute, shot lengths, a change curve every 0.5 s, SFX times, music BPM), the **layered VIDEO.md package** as a model for our episode manifest, and its rule "every conclusion needs evidence, otherwise mark it unconfirmed" | Its AI-remake planning, capsule-cinema, ChatCut/Doubao (sponsors), VLM paid calls, and auto-install by an agent |

**Bottom line [judgment]:** none of the four should be installed into our pipeline as-is. Each was built for 1-minute social clips on a fast laptop, assumes an interactive user at gates, and (for two) phones home through HyperFrames telemetry by default. Their **ideas** are excellent and cheap to port into our own scripts. Concretely: copy cinematic-skill's script/beat/voice discipline and video-explainer's QA suite into our `pipeline/`, add claude-animation-skills' time warp, and use rea-video occasionally (offline, tools-only) to measure rival pacing.

---

## 1. Repo facts (verified 11 Dec 2026)

| | video-explainer | cinematic-skill | claude-animation-skills | rea-video |
|---|---|---|---|---|
| Exists | Yes | Yes | Yes | Yes |
| URL | github.com/petergyang/video-explainer | github.com/Moh4696/cinematic-skill | github.com/artemnovitckii/claude-animation-skills | github.com/JuneYaooo/rea-video |
| Author | Peter Yang (creator-economy newsletter, "Behind the Craft") | exploraX (@exploraX_) | Artem Novitckii | JuneYaooo + 20 contributors |
| Licence | MIT; Inter font OFL | MIT; example photos public domain (Commons) | MIT; fonts OFL (Inter, Inter Tight, Poppins, JetBrains Mono, Pixelify, Lora) | Apache-2.0 (NOTICE file); downloaded ONNX models have their own licences (**not verified**) |
| Stars / forks | 837 / 98 | 1,738 / 282 | 2,423 / 367 | **17,716 / 2,536** |
| Created | 16 Nov 2026 | 9 Nov 2026 | 1 Nov 2026 | 30 Oct 2026 |
| Last commit | 25 Nov 2026 (7 commits) | **9 Nov 2026 (3 commits; a single drop, not maintained since)** | 6 Dec 2026 (16 commits, community PRs merged) | 10 Dec 2026 (281 commits; very active) |
| Open issues | 1 | 6 | 4 | 7 |
| Language / engine | Python scripts + **HyperFrames** (HeyGen, HTML → headless Chrome → MP4) + GSAP + Three.js | Python + **skia-python** (CPU raster), ffmpeg. No browser | HyperFrames (quick skills); Playwright + Canvas/three.js (engines); Python voice tools | Python CLI (OpenCV, onnxruntime, ffmpeg) |
| Target output | 60–75 s explainer, 16:9 or 9:16, 2-min cap | 60–90 s film ("5 min is the same method"); built from a 5:22 Al Capone film | 9:16 reels, 4–45 s | Analysis of any video → report + VIDEO.md package |
| GPU needed? | No (Chrome software rendering; 3D mode uses WebGL) | **No: pure CPU** | 2D no; 3D needs WebGL ("set `GL=swiftshader`, much slower" without a GPU) | No (CPU ONNX) |
| Paid APIs? | Optional: Gemini API key for Gemini TTS and Lyria music | None. The final voice can be any provider | Optional: ElevenLabs key | Optional: a vision model (Gemini/Doubao), capsule-cinema video generation (paid) |
| Telemetry | **Indirect: HyperFrames CLI telemetry is on by default**, and the skill doesn't switch it off | None found | **Indirect: HyperFrames (quick skills)** | None found in the code (grep for posthog/sentry/analytics) |
| Agent manifests | `agents/openai.yaml`, `npx skills` | Claude/Codex/Cursor/Gemini plugin manifests, `npx skills`, **`curl … | bash` installer** | Claude plugin, `install.sh` | Claude/Codex/Antigravity plugin |

Star counts measure attention, not quality. rea-video hit 17.7K stars in 6 weeks, with Trendshift badges and sponsors. Its README also warns that scam crypto tokens use the project's name.

---

## 2. Repo-by-repo

### 2.1 Moh4696/cinematic-skill: "narrated cinematic films built entirely from code"

**What it does.** One continuous camera glides over one large designed "world" (a board of photos, clippings, typeset documents, cards, maps, counters and stamps). Every visual hit lands on the word the narrator says. Everything is drawn in Skia (Python), so a render is deterministic and "a new voice re-times the whole film by itself".

**Pipeline (script → voice → visuals → render)**
1. **Story** → `script.json`: takes (sections) of lines. Each line has `text`, `spoken` (numbers written as words, names spelled phonetically), `hero` (what the camera is on) and `typed` (any text drawn in code), plus `gap_after`; `fact_notes` holds one line per claim with its source.
2. **Beat table** (`make_beats.py` → `beats.md`) with a lint: lines over 22 words, a line with no hero, digits left in the spoken text, a phrase both typed and spoken word for word, and a year stepping back in time after the cold open. **Gate: the user approves the beats and facts.**
3. **Images**: `fetch_commons.py` searches Wikimedia Commons, records licence and credit, **refuses non-free files**, marks "no known restrictions" as CHECK, and writes `credits.md`.
4. **Scratch voice** (espeak-ng or macOS `say`) → `split_takes.py` → `build_narration.py` → `audio/timing.json`. The film is built against real timings from day 1.
5. **Assets**: map projection (Albers/equirectangular/Mercator from TopoJSON) and a one-look grade (duotone or natural).
6. **Scene** = a short `scene.py`: `film.add(Item(..., t_in=W(line, "word")))`, `film.shot(t, x, y, zoom, rot)` for the camera and spotlight together.
7. **Look test**: `render.py --probe` gives one still per line; `--strip` gives a contact strip of each camera move. **Gate.**
8. **Draft**: the first 30 s at 720p with the scratch voice. **Gate.**
9. **Final voice**: re-split and re-build; "nothing in the scene changes".
10. **Sound**: every item cues its own synthesised SFX (stamp, pop, pencil, ticks, whoosh on fast moves), then `mix_soundtrack.py` (sidechain duck, 2.4 kHz dip in the music for voice presence, two-pass loudness at −15 LUFS / −1.5 dBTP).
11. **Finish**: a memory-aware parallel render, four caption styles, SRT, credits.

**Quality of examples.** I looked at the shipped frames (`examples/film-wall.webp`, `film-cold-open.webp`). The craft is high: a US map with filled states and a travel arc, pinned public-domain prints with red name bars, typeset documents with yellow highlights, ellipse pen marks around `$50,000`, counters `12 SECONDS · 120 FEET`, film grain and vignette. It is the closest of the four to a fern/Barely-Sociable "investigation" register. But it is exactly the **cork evidence-board look with red string** that `10 §3.5` calls the most cliché faceless style, so we take the mechanics, not the skin.

**Dependencies.** `skia-python>=87.6`, numpy, pillow, scipy (optional), ffmpeg, espeak-ng for the scratch voice. No GPU, no keys, no browser. skia-python is **not installed** in our sandbox today.

**Performance on our box [estimate].** The author's figure: "a 92 s film renders at 1080p in about 6 minutes on a 16 GB laptop". `render.py`'s `auto_workers()` caps workers at `cpu_count − 1`, so it would choose **1 worker** on our 2-CPU box, and each worker plus its encoder takes about 0.9 GB at 1080p. If the laptop ran 6–7 workers, a single worker here is roughly 6–7× slower: about 40 min per 90 s, or **~6 h for a 14-min episode**. That is over the G1 target (≤3 h), so it would need a real benchmark and probably a fork with lighter finishing (grain, glow, motion blur sub-frames). Its performance notes are gold either way (see §4.6).

**Security.** README offers `curl -fsSL …/install.sh | bash`, which clones to `~/.cinematic-skill` and **symlinks itself into every agent skills folder it finds** (`~/.claude`, `~/.codex`, `~/.cursor`, `~/.gemini`). Do not use it; read the files instead. Network calls: the Wikimedia Commons API, Google Fonts raw files from GitHub (Bebas Neue OFL, Homemade Apple Apache-2.0), TopoJSON from jsdelivr. There's no telemetry and no API keys. CI builds a real film on Ubuntu, which is a good sign the code works on Linux.

### 2.2 petergyang/video-explainer: "any topic → crisp 1-minute explainer"

**What it does.** The agent writes `script.md` (narration lines per scene + a scene table + sound cues + caption fixes). Scripts synthesise voice, align words, compile a HyperFrames composition, render, run 10 QA checks and serve a browser review page. There are three visual modes: Motion (2D kinetic, the default), Illustrated (canvas "gouache" sprites, about 6× the tokens), and 3D (Three.js with bloom, about 7× the tokens).

**Pipeline**
1. **Research + `script.md`**: "verify every claim… against primary sources", 135–185 words, a hook within 3 s, "follow one example end-to-end", and no "throat-clearing openers, binary contrasts, colon reveals, hype adjectives".
2. **`narrate.py`**: per-scene TTS (Kokoro local or Gemini TTS `gemini-3.8-flash-tts`) **cached by `sha256(mode, voice, speed, style prompt, model, is_last, text)`**, so it only re-synthesises scenes whose text changed. Dead air is trimmed and each scene padded. Then **one Parakeet alignment pass over the whole WAV** ("~8× faster than per-scene"), sliced back into scenes by half-open windows so a boundary word isn't given to two scenes. Times are written back into `script.md` and `work/transcript.md`.
3. **Graphics**: the agent writes `graphics/world.html` on `ExplainerStage` (GSAP camera: `camTo`, `whipTo`, `zoomThrough`, `shake`; choreography: `drawStroke`, `highlightSweep`, `stampSlam`, `counter`, `kenBurns`). Every hit is timed with `stage.cue("s03", "keyword", fallback)`. There are deterministic-on-seek rules: no `Math.random()`, everything bound to `onTick`.
4. **Preview** (`render.py --preview`, ~3 s, 8 keyframes tiled) → **draft** → **`qa.py`** (must be 10/10) → **fresh-eyes subagent** → browser review loop → final.

**The QA suite (`qa.py`).** Dimensions; 30 fps; audio present; **A/V lengths match within 1 frame**; duration cap; **loudness −15 to −13 LUFS**; **peak ≤ −1.0 dBFS**; black frames (`blackdetect d=0.03 pix_th=0.08`); **motion_liveliness**; and `hyperframes check` (lint, runtime, layout, **caption-zone**, **WCAG contrast**). Motion liveliness samples the video at 2 fps, scales it to 80×45 greyscale, **ignores the caption band** (bottom 20%), and takes the mean absolute difference per 0.5 s. A stretch counts as frozen if the difference stays under 0.25 for **≥ 4.0 s**, and it fails if fewer than **65%** of intervals are active. It also exports `contact.jpg` (adaptive 0.5–2 fps), `opening.jpg` (first 3 s at 6 fps) and `cuts/*.jpg` (frames around every scene boundary) for visual review.

**Quality of examples.** The Motion example frame (`assets/motion.jpg`) is a polished neon spacetime grid with a pill label "11-MILE CITY SPAN · 9 KM RADIUS" and a word-highlighted caption. That is good "explainer" polish, though more Kurzgesagt-tech than forensic. The `blueprint` style JSON (`#0B1220`, cyan `#38BDF8`) is close to our Blueprint segment.

**Fit problems for us.** It is built around a 2-minute cap: durations, the motion thresholds and contact-sheet fps all assume ~75 s. Per-scene TTS calls clash with Gemini's free-tier limit (~10 requests/day; `13`) and with cinematic-skill's warning that per-line calls "sound stitched together". `stage.cue()` **silently falls back** to 30% into the scene if a word isn't found, which is a hidden desync risk on a 14-min film. `media.py clip` pulls web video with yt-dlp, which goes against our reuse rules.

**Security.** No `curl | bash`. `setup.sh` checks the tools and asks before installing. HyperFrames is pinned (`0.9.79`) and runs through `npx -y`. Chrome (~390 MB), Parakeet and Kokoro are downloaded at setup. GSAP and three.js load **from jsdelivr at build/render time**, so a render needs the network unless they're vendored. The Gemini key is read from `~/.config/video-explainer/.env`. The review server binds `127.0.0.1` (good). **HyperFrames CLI telemetry is on by default** (PostHog: command names, render performance, CPU/RAM, `sandbox_runtime` and `agent_runtime` fingerprints; pseudonymous until sign-in). Turn it off with `HYPERFRAMES_NO_TELEMETRY=1` or `DO_NOT_TRACK=1` (hyperframes.heygen.com/faq, /packages/cli). The skill's `hf_env()` only disables npm update notices. The README carries affiliate UTM links and a paid-membership upsell; that isn't a security issue, just context.

### 2.3 artemnovitckii/claude-animation-skills: "eleven Claude Code skills for reels"

**What it does.** Eight "quick" skills (graph, map-route, exploded-view breakdown, minimal line art, Kurzgesagt-style space, Dan-Koe tree, low-poly, Minecraft) fill an HTML template from a JSON spec and render a 9:16 MP4 via HyperFrames in ~10 s (2D) or ~1.5 min (3D). Two "engines" (stick-figure, zach-d-films 3D cartoon) are full 30–45 s explainer reels with voice, word timings and parallel shot rendering.

**Pipeline (engines).** `script.json` (sentences) → voice (Kokoro, the user's recording or ElevenLabs) → `ffmpeg silenceremove` trims both ends so "the hook lands on frame 1" → `align.py` (Parakeet via sherpa-onnx) → `audio.py` music and SFX synthesised in code → **shots rendered in parallel, one worker per shot list slice, as separate `seg/shot_NN.mp4`, then `ffmpeg concat -c copy`** → mux with `alimiter` + `loudnorm I=-14 TP=-1.5`.

**The two techniques worth having**
- **Forced alignment with difflib.** The ASR word list is matched to the *script's* word list with `difflib.SequenceMatcher`. Script words the ASR missed or misspelled get interpolated times from their matched neighbours. So captions always show the script's exact words (with `captions.json` swaps like `"twenty five" → "25"`), while timing comes from the audio.
- **Voice-swap time warp.** The first take's words are saved as `words_ref.json` (the timing the shots were authored against). Any later take with the **same words** produces `warp.json` (monotone old-time → new-time anchors), and the renderer maps every shot time through it. **"A new recording needs no edits."** If the word count differs, it stops with an assertion ("script changed since the animation was timed"). This directly solves our scratch-voice → final-voice handover and Terra Told's ep21 stale-sync bug (`10 §6` robustness rules).

**Quality.** The cartoon and 3D styles look good for Reels, but none fits Case File. `map-route` (a route drawing itself, a pin drop, an ETA counter) and `graph` (a line drawing on while a number counts up) are close in spirit to our Money-Flow map and Loss Counter, but they're 9:16, 3D white-city and spec-locked. Rebuilding them in our palette is cheaper than adapting them.

**Security.** `install.sh` links every skill into `~/.claude/skills/` and runs `kit/setup.sh`, which does `npm install`, downloads Playwright Chromium, fetches GSAP from cdnjs, warms **hyperframes@0.8.34** (older than video-explainer's pin) via `npx --yes`, and with `--voice` downloads ~1 GB of models from GitHub releases **without checksums**. It has an IPv4 workaround that writes a `sitecustomize.py` into a temp `PYTHONPATH` (scoped to the script, but an unusual pattern). The ElevenLabs key comes from the environment. A community PR (Nov 22) fixed the zach-d-films render server to **bind loopback and confine file serving**. Before that it served files more widely, which shows these repos get security fixes only after users report them. HyperFrames telemetry applies to the quick skills.

### 2.4 JuneYaooo/rea-video: "reverse-engineer any video, shot by shot"

**What it does.** It's a forensic analyser, not a generator. It splits a video into shots and audio stems (voice, music, effects), gathers evidence (frame cadence, sensor noise, planar motion, AIGC metadata tags, OCR of captions, BPM and key, onset-detected SFX), and classifies each shot into 11 production methods (live, film clip, AI video, avatar, 3D, 2D animation, stop-motion, **code/template render**, screen recording, still push-in, still). It then writes a human report (`report.html`/PDF) and a **layered agent package (`VIDEO.md` + `video/*.md`)**, and optionally plans a remake with a paid video model.

**Pipeline.** `rea-video survey` (agent looks at overview grids, confirms cuts) → `decompose` (writes `VIDEO.md`, `video/timeline.md`, `rhythm.md`, `sound.md`, `packaging.md`, `remake.md`, stems, storyboard) → `review` / `apply-review` (the agent fills `label_probs` and `evidence` per shot, fused with the deterministic results, "not overwritten") → `summary` → optional `plan`/`remake` (paid, confirmation required).

**Accuracy (author's eval, `eval/RESULTS.md`).** Production-method accuracy 98.3% (tuning set, 15 videos), 99.6% / 98.9% on holdouts; it drops to 88.6% on platform-recompressed clips without vision review. The author is candid that holdout 1 is "no longer fully independent" and that holdout 2's real-asset detection was **75.6% on first run** before the rules were tuned. SFX detection is weak without a vision model ("only about 40% are real effects"). Shot-boundary recall is 95% and precision 94% on nine clips.

**Usefulness to us [judgment]**
- **Rival pacing teardowns.** `video/rhythm.md` gives cuts per minute, shot-length distribution, a picture-change curve (one digit per 0.5 s), cut and transition timestamps, and per-shot keyframes. `sound.md` gives BPM and SFX times. That puts numbers on the "visual events per minute" targets in `10 §3.8`, which today rest on one sampled video each for fern and ColdFusion. Run it tools-only (offline, free) on a handful of rival videos **that we can lawfully obtain**. Downloading YouTube videos to analyse may breach YouTube's Terms; the sibling teardown work in `16-viral-teardowns.md` should decide this. Otherwise run it only on our own renders.
- **Self-audit (speculative).** Run it on our own pilot to confirm every shot reads as "code/template render" and none as "AI video". YouTube doesn't use this tool, so treat a pass as a sanity check only.
- **VIDEO.md idea.** A small "card" plus a map of files with token sizes, so an agent reads only what a question needs. That is exactly how our per-episode build folder should be summarised for future runs (a 3-minute video's full breakdown is ~190K tokens, but the card + overview is ~2K).

**Weight and risk.** The repo is 153 MB (76 MB docs, 75 MB `.git`). Dependencies are OpenCV-headless, onnxruntime, PyYAML and `videomd`; the optional extras are RapidOCR and sherpa-onnx ASR. At first run it downloads models: UVR MDX-Net (~67 MB) from `github.com/TRvlvr/model_repo`, **BandIt v2 (~149 MB) from a third-party mirror `github.com/xuankhanh/MediaDownloader`**, YuNet faces, OCR, SenseVoice ASR (~160 MB), speaker models (~35 MB) and Depth-Anything via `huggingface_hub`. Stems and BandIt **are SHA-256 checked** (good). Model licences were **not verified**. It stores memory and preferences in `~/.rea-video`. The SKILL.md is in Chinese and pushes sponsor tools (ChatCut, Doubao) at the end of every remake answer. The README tells an agent to "Install … then break down", the same auto-install pattern to avoid. Stem separation of a 20–30-min rival video on 2 CPUs will be slow (**not measured**).

---

## 3. What each pipeline looks like next to ours

| Our stage (`10 §6`) | cinematic-skill | video-explainer | animation-skills | rea-video |
|---|---|---|---|---|
| 1 Research dossier, claim log | `fact_notes` per claim; "Wikipedia for leads only"; calendar checks (weekdays, intervals) | "verify every claim against primary sources" | "check facts, hedge theories" | — |
| 3 Script | `script.json`: `text`/`spoken`/`hero`/`typed`/`gap_after`; story shapes (cold open → one bridge → forward-only sections → turn → close) | `script.md` narration per scene; anti-slop phrase rules | sentence list | narrative-role tags per shot (hook / context / evidence / turn / conclusion / CTA) |
| 4 Hook check | Lint: chronology, ≤22 words, no digits in spoken | QA check 1: "hook reads with the sound off" | "start the hook in action on frame 1" | `story.hook` field |
| 5 Shot list | `hero` + `typed` per line → `beats.md` | `## Scenes` table + `## Sound` anchors | `SHOTS.push({start,end,tr,draw})` | `timeline.md` one line per shot |
| 6 VO | **one take per section**, split by silence-DP, speech-rate flags, tempo fit 0.90–1.15× | per-scene TTS cached by hash; Parakeet alignment | difflib forced alignment; **time warp on voice swap** | — |
| 7 Animatic | scratch-voice 30-s draft at 720p | `--preview` contact (~3 s), `--draft` | `stills` command | — |
| 9 Render | Skia, parallel workers sized by RAM | HyperFrames Chrome | per-shot segments in parallel → concat | — |
| 10 Sound | items cue their own SFX; sidechain duck; 2.4 kHz dip; −15 LUFS | synth SFX by word anchor; music −19 LUFS under VO | synth SFX, `alimiter` + `loudnorm −14` | BPM/key/SFX measurement |
| 11 QA | probes + strips + a 6-item self-review list | **10 automatic checks** + contact/opening/cuts + fresh-eyes subagent + review page | contact sheet with safe area | production-method audit |
| 12 Captions | four styles + SRT; bottom 26% reserved | burned captions, max 6 words / 38 chars | 1–3 word captions | caption timeline measured |

---

## 4. Ideas worth stealing (concrete, mapped to our files)

### 4.1 One script schema for every line (from cinematic-skill, extended for Case File)
Replace the free-form `shots.json` in `10 §6 stage 5` with one record per narration line. Each line is one idea of 4–18 words, so a 14-min episode is ~150–190 lines in ~10–14 takes (one per Exhibit).

```json
{"id": 57, "take": "T05_exhibit_c_the_transfer",
 "text": "At 9:14 that night, she wired $48,500 to a bank in Hong Kong.",
 "spoken": "At nine fourteen that night, she wired forty-eight thousand five hundred dollars to a bank in Hong Kong.",
 "src": ["DOJ-2025-0412 p.7"], "claim_status": "Confirmed",
 "hero": "bank transfer screen, amount field",
 "device": "bank_ui", "motif": ["loss_counter", "money_flow_map"],
 "typed": ["$48,500", "9:14 PM EST"],
 "hits": [{"word": "wired", "do": "confirm_tick"}, {"word": "dollars", "do": "loss_counter+=48500"},
          {"word": "Hong", "do": "route_draw:US->HK"}],
 "sfx": [{"word": "dollars", "kind": "register_tick"}],
 "red_flag": null, "reconstruction_tag": "RECONSTRUCTION · based on DOJ indictment",
 "gap_after": 0.45}
```
New fields: `src`/`claim_status` tie every line to the claim log (`10 §6 stage 3`), and `device`/`motif` force each line onto the brand kit (`10 §3.5`). `hits` anchors every on-screen event to a **spoken** word.

### 4.2 Beat-table lint as an automatic gate (cinematic-skill `make_beats.py`, extended)
Warnings to emit before any rendering:
- more than 22 words in a line; a line with no `hero`
- **digits in `spoken`** (TTS mispronounces amounts and years)
- a phrase both typed on screen and spoken word for word (show it one way)
- story time steps backward after the cold open plus one bridge line

Our additions:
- **every line has ≥1 `src`**; `Alleged` lines contain "allegedly", "prosecutors say" or similar wording (`09` legal)
- every Red Flag introduced (1/5…5/5) is paid off in The 3 Checks
- the Loss Counter total at the end equals the dossier's total
- there is a hook beat at 0:00–0:05 and a re-hook every 60–90 s (`10 §3.8`)
- word count is 1,900–2,500

### 4.3 Hits land on the spoken word, and a missing word is a hard error
Use cinematic's `doc.W(line, "word", nth)`, which raises an error if the word isn't in the spoken text. Take timing from **aligned word timestamps** (video-explainer's Parakeet pass) rather than cinematic's letter-share estimate, which drifts on long lines. **Don't copy video-explainer's silent fallback** in `stage.cue()`. On a 14-min film a silently mis-timed stamp is the kind of defect nobody spots until a comment does.

### 4.4 Voice: record by take, split by line, then warp (cinematic + animation-skills)
- **One TTS call per take (per Exhibit/chapter), not per line.** It sounds continuous, and ~10–14 calls per episode fits Gemini's free tier (~10 requests/day; `13`) only if takes are merged to ≤10 or spread over 2 days. Per-line calls (~170) wouldn't fit at all.
- **Split takes into lines** by silence detection plus a dynamic program (`split_takes.py`), and **flag any line whose speech rate is >35% off the median letters per second**. That nearly always means a misplaced cut or a dropped word. Store manual fixes in `audio/overrides.json`.
- **Tempo fit only within 0.90–1.15×**; beyond that, cut or add lines.
- **Re-record a whole take, never patch a line.**
- **Scratch → final without re-authoring:** keep `words_ref.json` from the scratch voice (Pocket TTS per `13`). When the final Gemini take arrives, generate `warp.json` and map every scene time through it. If the word count changed, stop and force a re-time. This is the mechanical fix for the "any TTS/VO change forces a full re-sync check" rule (`10 §6`).
- **Cache by content hash** (video-explainer): `sha256(provider, voice, style prompt, model, take text)`. A cache hit can never serve a stale take, and that's the ep21 bug class.
- Trim leading silence so the cold open starts on frame 1 (animation-skills `silenceremove`).

### 4.5 Automatic QA additions to `10 §7` (port `qa.py` into our pipeline)
| Check | Threshold (theirs → ours) | Why |
|---|---|---|
| **Motion liveliness** on the upper 80% of frame (caption band excluded), 2 fps, 80×45 greyscale | frozen stretch < 4.0 s, ≥65% active intervals → **keep 4.0 s for the body, 2.5 s for 0:00–0:30**, and report active % per chapter | Proves the "never fully static camera" and 3–5 s cadence rules (`10 §3.8`) with a number |
| A/V length match | within 1 frame | catches mux and pad bugs |
| Duration | ≤ cap + 2 s → **our target band 12–16 min (`10`) or 14–20 min (brief)**; flag outside it | |
| Loudness / peak | −15…−13 LUFS, ≤ −1.0 dBFS → **keep −14 ±1 LUFS, ≤ −1 dBTP true peak** (theirs is sample peak; use `ebur128=peak=true`) | already in `10 §7` |
| Black frames | `blackdetect d=0.03 pix_th=0.08` | stricter than ours (`d=0.3`); adopt theirs |
| **Caption-zone layout** | nothing key in the bottom ~17% (16:9) | our rule: bottom 160 px free (`10 §3.4`) |
| **WCAG contrast lint** on rendered text | AA | our palette was checked by hand; this checks it per frame |
| Evidence images for review | `contact.jpg` (adaptive fps), `opening.jpg` (first 3 s at 6 fps), `cuts/*.jpg` (±5 frames at every scene boundary) | contact sheets work at our length too; at 14 min use 0.25 fps, plus a per-chapter sheet at 1 fps |

### 4.6 Visual self-review list (cinematic "every one found in a real render", plus video-explainer's fresh eyes)
- After every draft, a **fresh subagent that sees only the contact sheet, the opening grid and the hook line** answers: does any frame read as a slide (text or cards on flat background with no moving hero)? Does the first 15 s open on a striking visual that changes every 2–3 s? Does anything look like generic clip art? Fix every yes. Its independence is the point; the builder can't judge its own frames.
- Known render mistakes to check: dark type on dark (Ink on Slate); the camera moved but the spotlight or emphasis stayed behind; a map scaled so small a whole region is smaller than a card; colliding labels; a cluster straddling a map edge; highlights a few px off their words. Use measured phrase spans, never eyeballed coordinates. To place marks on real documents, overlay a 10% grid on the image and read off the fractions.
- **One hero per line; old items dim.** The final pull-back should look composed, not cluttered.

### 4.7 Render-engineering rules (cinematic `performance.md`)
- Never fill with a repeating image shader under rotation (it was ~70× slower than tiling with `drawImageRect`).
- Give every item a bounding box so off-screen items are culled. Cache big static vector art (map base layers) as images and switch to live vectors only when zoomed in.
- Profile one slow frame, not the whole run.
- Half-resolution grain that changes every second frame. Full-res grain every frame made a 38-s clip 625 MB.
- Size render workers by RAM (~0.9 GB per 1080p worker with its encoder), and cap the x264 lookahead (`-rc-lookahead 10 -threads 2`) above 2,000 px wide.
- **Render per shot or chapter segment, then `concat -c copy`** (animation-skills). Combined with our resumable `PROGRESS.md` (`10 §6`), a crash loses one segment, not an episode.
- Vendor GSAP and three.js locally; never fetch from a CDN at render time.
- Their resolution tip for YouTube is **2560×1440** ("YouTube's better encode, at about a third of the cost of 4K"). That matches our optional 1440p upscale test (`10 §3.4`).

### 4.8 Rights and credits (cinematic `archive.md` + `fetch_commons.py`)
- Gate archive images automatically: free = US-published ≤1930, US federal works, CC0/BY/BY-SA, "no known restrictions" (marked CHECK). Not free = press agencies after 1930, film stills, NC/ND, uploader-not-author.
- Auto-write `credits.md` for the description, with unclear items listed last, and **clear them before monetising**.
- "Never use a stand-in face"; "never imply a photo shows something it does not"; "a recreated document says 'recreation' and quotes only real words". These match our RECONSTRUCTION/ILLUSTRATIVE tags (`10 §3.6`) and are worth quoting in our style guide.

### 4.9 Sound mix details (cinematic `sound.md`)
- Sidechain-duck the music under the VO, add a slow leveller, and **dip the music ~4 dB at 2.4 kHz** to clear the voice's presence band.
- Measure the ducked music stem alone: **under −30 LUFS in a −15 mix reads as "felt, not followed"**. That's a numeric check for `10 §3.9`'s "music 18–24 dB under the voice".
- Line up the music's own section breaks with Exhibit starts.
- "Most tense true stories play better on effects alone, with the score very low."
- Bind SFX to items (a stamp makes a stamp sound, a counter ticks), so a re-timed scene carries its sounds with it. Hand-placed cues within 0.15 s replace automatic ones.

### 4.10 Measuring rivals and ourselves (rea-video)
- Use `rhythm.md`-style output (cuts per minute, shot-length histogram, a change value every 0.5 s) for 3–5 rival episodes that are lawfully obtained, to set `10 §3.8`'s cadence targets from data rather than one sample each.
- Copy the VIDEO.md shape for our own **episode card**: `EPISODE.md` with front matter (case, total loss, runtime, voice hash, render hash, YouTube ID, QA score) and a map of files with their approximate token cost. Later agent runs (Shorts cutting, the 48 h/7 d/28 d reviews in `18`) then read ~2K tokens, not the whole build folder.
- Adopt its honesty rule in our dossier: "Every conclusion needs evidence; when you can't confirm it, write 'unconfirmed' and what's missing."

---

## 5. Security and supply-chain notes (for whoever builds the pipeline)

| Risk | Where | Handling [judgment] |
|---|---|---|
| `curl … \| bash` installer that symlinks itself into every agent's skills folder | cinematic-skill README / `install.sh` | Never run it. Copy only the files we need into our own repo, with attribution (MIT) |
| Auto-install prompts aimed at agents ("Install <repo>, then …") | rea-video, video-explainer, cinematic README | Never let a pipeline agent install from these READMEs. Pin versions in our own lockfile |
| **HyperFrames telemetry on by default** (PostHog; sandbox and agent-runtime fingerprints) | video-explainer, animation-skills (both call `npx hyperframes`) | If we ever use HyperFrames, set `HYPERFRAMES_NO_TELEMETRY=1` and `DO_NOT_TRACK=1` in every render environment and verify with `npx hyperframes telemetry status --json` |
| CDN fetches at build/render time (GSAP, three.js, TopoJSON, fonts) | video-explainer `build.py`, cinematic `make_map.py`/`get_fonts.py`, animation `setup.sh` | Vendor once into the brand kit with licences recorded. Offline renders are also more reliable |
| Model downloads without checksums (Kokoro, Parakeet) | animation-skills `setup.sh` | Download once, record SHA-256, verify on load |
| Model from a third-party mirror (BandIt v2 from `xuankhanh/MediaDownloader`) | rea-video `effects.py` | It is SHA-256 pinned. Acceptable for offline analysis only; licence unverified |
| API keys in dotfiles (`~/.config/video-explainer/.env`, `ELEVENLABS_API_KEY`, `--env-file` for VLMs) | three repos | Keep keys in Hark's vault, inject per run, never write them to the workspace |
| Local servers | video-explainer review page (127.0.0.1); zach-d-films server (fixed to loopback on 22 Nov 2026) | Bind loopback only; we don't need a review server (the owner reviews a phone file) |
| yt-dlp web-clip fetching | video-explainer `media.py clip` | Don't use it: reused-content and copyright risk (`10 §3.7`) |
| Sponsor and affiliate steering inside skill instructions | rea-video (ChatCut, Doubao), video-explainer (affiliate UTM) | Strip it from anything we adapt |

No obfuscated code, credential harvesting or unexpected outbound endpoints turned up in a grep of all four repos (`http`, `urlopen`, `requests`, `subprocess`, `posthog`/`sentry`/`analytics`). This was a read-through, not a full audit.

---

## 6. Ranked keep/skip list

**KEEP (port into our own pipeline scripts, with MIT/Apache attribution in a `THIRD_PARTY.md`):**
1. **cinematic-skill: script schema + beat lint + take-based voice workflow** (`script.json`, `make_beats.py` lint rules, `split_takes.py` speech-rate flag, tempo cap 0.90–1.15×, "re-record whole takes") → `10 §6` stages 3–6.
2. **video-explainer: `qa.py` checks** (motion_liveliness, A/V within 1 frame, blackdetect, loudness/peak, caption-zone, contrast) **+ contact/opening/cuts images + fresh-eyes subagent** → `10 §7`.
3. **animation-skills: time warp on voice swap + difflib forced alignment** → stage 6/7 handover from scratch voice to Gemini, and captions (stage 12).
4. **video-explainer: content-hash voice cache + single-pass Parakeet alignment** (sliced by half-open windows) → stage 6.
5. **cinematic-skill: performance rules + RAM-sized workers**, and **animation-skills: per-segment render + concat** → stage 9 and the G1 benchmark.
6. **cinematic-skill: rights gate + auto `credits.md` + honesty rules** → stage 1 and the description.
7. **cinematic-skill: sound mix specifics** (2.4 kHz dip, stem under −30 LUFS, item-bound SFX) → stage 10.
8. **rea-video: offline teardown of a few lawfully obtained rival videos for cadence numbers; VIDEO.md-style `EPISODE.md` card** → `10 §3.8`, `18` review loop.

**CANDIDATE (benchmark before deciding):**
- **cinematic-skill's Skia engine as our renderer.** CPU-native and deterministic, no browser, and its camera/spotlight/item model fits "one desk world". Estimated ~6 h per 14-min episode on 1 worker, so it must beat our HTML/Chromium path in the G1 benchmark. It needs its look re-skinned to Case File (Ink/Slate, Inter/Plex Mono/Anton, cyan thread, no cork). If adopted, fork and pin it; upstream hasn't been touched since 9 Nov.

**SKIP:**
- video-explainer's Illustrated/3D modes, the 2-min pacing rules, Lyria music, yt-dlp clips, per-scene Gemini calls.
- All 11 animation-skills styles (9:16, cartoon, 3D, WebGL-on-CPU).
- rea-video's remake planning, capsule-cinema, ChatCut/Doubao, VLM paid calls, its auto-install.
- Any `curl | bash` or auto-symlink installer; HyperFrames without telemetry off.
- cinematic-skill's cork-wall/red-string look, distressed type, Homemade Apple, AI stills.

---

## 7. Gaps and judgement calls

- **Nothing was executed.** Render speeds are the authors' claims or my extrapolations. The cinematic-skill estimate (~6 h per 14 min on our box) could be off by 2× either way.
- Model licences inside rea-video (UVR MDX-Net, BandIt v2, SenseVoice) and Parakeet's licence were **not checked** here. They only matter if we run those tools.
- Whether downloading rival YouTube videos for analysis is acceptable under YouTube's Terms is **not settled here**. Default to analysing only our own renders unless `16`/`09` clears it.
- The Gemini free-tier request limit (~10/day) comes from `13` and is "reported", not verified by me. It drives the "one call per take" recommendation.
- HyperFrames telemetry details come from HeyGen's docs and FAQ (hyperframes.heygen.com/faq; /packages/cli) and a third-party tutorial (hyscaler.com, 21 Nov 2026), not from reading the HyperFrames source.

## 8. Sources
- Repos (cloned 11 Dec 2026 into `work/repos/`): github.com/petergyang/video-explainer @be2f729; github.com/Moh4696/cinematic-skill @bf43556; github.com/artemnovitckii/claude-animation-skills @53f914f; github.com/JuneYaooo/rea-video @83bb000.
- GitHub REST API `api.github.com/repos/<owner>/<repo>` (stars, forks, licence, dates), 11 Dec 2026.
- HyperFrames: github.com/heygen-com/hyperframes (Apache-2.0, 98.4K stars); hyperframes.heygen.com/faq and /packages/cli (telemetry, opt-out variables).
- Files read: each repo's README, SKILL.md and references; video-explainer `qa.py`, `narrate.py`, `render.py`, `reference.md`, `eval.md`, `setup.sh`; cinematic `engine.py` (`Doc.W`), `render.py`, `split_takes.py`, `make_beats.py`, `references/*.md`, `PROMPT.md`, CI workflow; animation-skills `make.sh`, `align.py`, `kit/setup.sh`, `kit/anim.py`, SKILL.md files; rea-video `pyproject.toml`, `SKILL.md`, `docs/videomd.md`, `eval/RESULTS.md`, `docs/cases/v10/report_en.md`, `effects.py`/`stems.py` model URLs and checksums.
