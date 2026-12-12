# 19c — Curated lists and prompt archives for code-driven motion graphics

*Researched 11 Dec 2026 (AEDT) for the "Case File" channel (style locked in `10-production-style.md`). Six curated lists were opened through the GitHub API (metadata, file trees, READMEs, licence files) and mined. About 60 linked repos were checked the same way (stars, last push, licence, README, and the licence file where GitHub reported none). All repo content was treated as data. **No code from any of these repos was installed or run.** Star counts and push dates come from the GitHub API on 11 Dec 2026. "CPU fit" is my judgement from each README's stated requirements plus published benchmarks, **not** a render test on our 2‑CPU / 7 GB / no‑GPU box. (Another workstream, `work/19a-*`, is benchmarking renders. Treat its numbers as the real ones.)*

---

## 0. Bottom line

1. **None of these lists contains a ready-made "investigative documentary" engine we can adopt as it is.** About 90% of what they list is product promos, Shorts and talking‑head editing. What they do give us: (a) a few **small, MIT‑licensed, single‑job skill packs** whose data models and recipes fit Case File devices almost exactly (vector maps, chat threads, count‑up numbers, architecture diagrams), (b) **QA and sync tooling patterns** that are better than what we specified in `10` §7, and (c) **one style document (Lemo‑Opuscar "Visual Investigation") that is very close to Case File's grammar**, with a licence that lets us follow and adapt it for our own commercial films.
2. **Architecture rule worth adopting from every good entry:** each scene is a pure function of time (`renderAt(t)` / `seek(t)` / Remotion `frame`). No timers, no `Math.random()`, no CSS transitions. Every scene is driven by a data file (beats, messages, transfers, coordinates) and timed from the narration's word timestamps. This keeps us **engine‑agnostic** (HyperFrames, Remotion, motlab and plain Playwright all render the same kind of page), deterministic and resumable in chapter chunks.
3. **Licence traps found:** several attractive doc‑style tools are **non‑commercial** (news‑documentary‑video‑skill is CC BY‑NC‑SA, video‑talkcraft is PolyForm NC). OpenMontage is AGPL‑3.0. The iart chat skill tells the agent to copy real iMessage/WhatsApp chrome, which our style guide forbids. Details in §4.
4. **CPU reality:** every browser renderer here takes a headless‑Chrome screenshot (or encodes in WebCodecs) per frame. Published numbers on an 8‑core laptop **with a GPU** put Remotion and HyperFrames at about 5–11 fps at 1080p, and motlab at 15–31 fps (§5). On 2 CPUs with no GPU, expect a fraction of that. Flat SVG/DOM scenes with no blur, no WebGL and no particles stay the right call.

---

## 1. The six lists

| List | Exists? | Stars / forks | Last push (AEDT) | Licence | What it is | Quality / bias notes |
|---|---|---|---|---|---|---|
| **zhuyansen/awesome-claude-video-skills** | ✓ | 3,702 / 358 | 10 Dec 2026 | CC0 1.0 (list text) | The biggest list: **~656 table rows** in 10 categories (frameworks, promo, explainers, editing, Shorts, avatars, stories, motion graphics, scripts, music). Each row has stars, a one‑line summary and a **SAFE/CAUTION grade from agentskillshub.top**. It also has a **16‑skill end‑to‑end test** (11 Oct 2026, same 15 s brief, 1080p30): all 16 passed. Times ran 2.0–23.5 min; Claude Code with no skill took 4.4 min. Refreshed every 8 h from its site. | The GitHub description says "180 repos" but the README says 652; it has grown. **The security grade reads the README and install steps only, not the code** (clonn's safety doc confirms this). A decision model filters entries, not a human. Star counts match the API closely. |
| **clonn/awesome-agent-video-skills** | ✓ | 50 / 10 | 10 Oct 2026 (stale 2 months) | MIT | An English‑first **fork of zhuyansen (184 repos)** with a **licence column** (flags `NC` and "no licence"), "Built with" (Remotion/HyperFrames/…), cards for 25 featured tools, plus guides: choosing a stack, safety, methodology, worked examples. | The most useful for **licence triage**: 7 NC rows, 27 with no licence file. Its safety page warns about `curl … | bash` installs, hosted MCPs and "tell your agent" installs. Data frozen at 10 Oct. |
| **sasateguh/awesome-claude-motion-prompts** | ✓ | 4 / 0 | 7 Dec 2026 | CC0 1.0 | **15 tested prompts** (kinetic captions, headline slam, typewriter + marker sweep, logo reveals, counting stat, bar chart, donut, wipes, dot‑grid chapter title, app tap‑through, stacked notifications, search typing), each shown with the HyperFrames render it produced (source in `contoh/`). Plus a **weekly auto‑ranked tool list**: score = log10(stars) + recency; repos under 50★, archived or >365 days old are dropped. | Small, honest and reproducible. The prompts are short‑form and vertical, but the **prompt shape** (exact size, px, timing, easing, "HTML/CSS/system fonts only") is a good model. Also an ad for the maintainer's studio. |
| **imjszhang/awesome-code-video** | ✓ | 18 / 5 | 10 Dec 2026 | CC0 1.0 | **267 reusable examples, recipes and styles** with a website (awesomecodevideo.com). Sections: film templates, **map presets**, **shot recipes** (video‑shotcraft, Webreel, HyperFrames blocks, MIT RenderComp Remotion components), **visual style templates** (Lemo‑Opuscar STYLE.md files), frameworks, motion‑design tools, production workflows, generative‑video prompts. | The best **reuse notes**: it states what to replace and **excludes NC, account‑bound and unclear‑licence sources**. Entries are source‑reviewed, not render‑tested. Some entries are previews from repos with no licence (flagged "hotlink only"). |
| **onlydmo/prompt-motion-archive** | ✓ | 3 / 0 | 12 Oct 2026 (one‑off) | **None** | A scraped mirror of **prompt-motion.com**: 235 prompts (`data/prompts.json`), 4 skills, 5 blog essays, **2.54 GB of MP4s**. Tags: Product UI 100, Kinetic type 97, Music 50, Particles 43, Charts 33, Diagrams 31, Phone 22. | **No licence, and the prompts belong to their X authors**, so use it for patterns, not verbatim copying. Most entries are the one‑line "showreel" prompt. The **valuable part is ~16 long structured prompts and the blog "Why AI motion graphics look AI‑made"** (banned‑list analysis). |
| **thegreatola/motion-graphics-prompts** | ✓ | 5 / 1 | 14 Oct 2026 (single commit) | MIT | **23 copy‑paste prompts** for product demo videos by format (16:9/9:16/1:1/4:5), length (15–90 s), goal and product type, plus a master prompt, **style blocks** (incl. "Editorial" and "Terminal") and **follow‑up/revision prompts**. | Product‑demo only and Remotion‑centric. Worth taking: the **"plan the seconds first, show me"** gate, **"render review frames of every scene and check them yourself"**, **"one change per message / say what must not change / ask for proof"**, and "time the sounds from the same file as the visuals". |

---

## 2. Ranked shortlist for Case File (22 items)

Legend. **Fit** = which Case File need it serves. **CPU** = ● fine on 2 CPU/no GPU (SVG/DOM, Python, no WebGL) · ◐ works but slow or untested here · ○ needs GPU or heavy compute. "Adopt" = use the code. "Pattern" = read it and reimplement in our own code (safer, and we keep the house look).

| # | Item | What it gives us | Fit | Licence | Upkeep (★, last push) | CPU | Verdict |
|---|---|---|---|---|---|---|---|
| 1 | **Render engine: HyperFrames** (heygen-com/hyperframes) **or Remotion** (remotion-dev/remotion + remotion-dev/skills) | Both render deterministic HTML/React scenes in headless Chrome and encode with ffmpeg. HyperFrames is **Apache‑2.0 with no commercial threshold**. Remotion is source‑available (free for individuals and companies of up to 3, per `10` §8). Remotion's official skills cover captions (SRT import, transcription), **maps (MapLibre needs no key; static‑map)**, text measuring, silence detection and timeline structure. | All scenes | Apache‑2.0 / Remotion licence (skills repo: no licence file; read it as guidance) | 98.4k★, 10 Dec / 78.8k★, 10 Dec; skills 9.1k★, 7 Dec | ◐ | **Pick one after the 19a benchmark.** Write scenes as pure `f(t)` pages so either engine works. Remotion on 2 cores needs `--concurrency=1` and a **chrome‑headless‑shell** binary (documented by video‑shotcraft, tested on 2 cores / Node 22). |
| 2 | **Lemo‑Opuscar style docs: "Visual Investigation"** (+ "Halftone Dossier", "Satellite Briefing", "Blueprint", "Archive Light Table") — lemomo-ai/lemo-opuscar | A full style prompt for **"a cold investigation desk: footage, documents, sound and maps from one event on one shared clock"**: one red accent that only *points*, source tags, **freeze‑circle‑magnify**, **hard sync points**, **three‑column sync grid**, readouts that change scale (clock → T+ stopwatch → dates), "uncertainty is drawn" (≈, *inferred*, dashed), reading‑time formula, white‑flash cut‑ins, no dissolves, sound palette (pendulum ticks, paper/shutter foley, −14 LUFS). | Grammar for every device; the Timeline Rail; evidence cards | Docs **CC BY‑NC 4.0, plus an explicit extra permission to read, follow, copy and adapt the docs to make your own films, commercial included**. "Films you make are yours… need no credit." Code is MIT. **You may not put the docs into a product or service.** | 27.9k★, 26 Nov | ● (the docs are renderer‑agnostic) | **Pattern, top priority.** Fold its moves into our style guide v1.1 *as grammar*, keeping **our** palette (Loss Red/Amber/Cyan/Green), fonts and devices. Don't copy the text into anything we publish or sell. |
| 3 | **iart-ai/map-animation-skills** | A **vector map path in d3‑geo** (GeoJSON → SVG, one projection for pins, routes and labels); a camera zoom as a transform toward a lat/long; **route draw‑on via `pathLength=1` + dashoffset**; region highlight as focus + context; a **data‑driven `beats` array** (duration computed, not typed by hand); the optional "12 fps stutter" on the overlay layer; a verify loop (stills at start, each beat and end; check pins land on known cities). | **Money‑Flow Map** | MIT | 40★, 8 Dec (small, active; part of a 19‑pack set that funnels to iart.ai) | ● (SVG only; avoid its Earth Studio/After Effects path) | **Adopt the recipe.** Our routes become dotted cyan transfer lines with the amount riding the line. Use Natural Earth‑style public‑domain outlines (licence to be checked when we build). |
| 4 | **iart-ai/data-animation-skills** | Count‑up tickers with **exact numbers on every frame** (thousands separators), line/area reveals, an infographic cascade, slides rebuilt into narrated video with builds timed to the voice, and batch renders from JSON. | **Loss Counter**, stat cards, the fake trading dashboard | MIT | 30★, 8 Dec | ● | **Adopt the recipe** for the counter. Our rule stays: the counter *ticks* on each transfer, with a register sound. |
| 5 | **iart-ai/text-message-video-skills** | The **messages‑array data model** (`from`, `text`, `typingMs`, `delayMs`, `status`), a typing indicator before received bubbles, one bubble at a time, auto‑scroll, sounds on send, batch from CSV. | **Phone chat reconstructions** | MIT | 10★, 8 Dec | ● | **Pattern only for the data and timing.** ⚠ Its rule 2 ("chrome must read as the real app": iMessage blue, WhatsApp green) **conflicts with our style guide §3.6** (no real app trade dress). Use our house phone and our bubble colours. |
| 6 | **syydaniel/kazi** ("卡字") | **Narration first, picture second**: an aligner timestamps every word, each **action lands ~3 frames before the keyword's first syllable**, and a checker measures the "keyword hit rate". Its bench: hits went from **0–1/9 without the skill to 9/9 with it** (Opus and Sonnet; a small sample, published in `bench/`). It also checks black and flash frames and loudness. | **Narration‑synced timeline** (fixes Terra Told's drift) | MIT | 71★, 7 Nov | ◐ (TTS and aligner tested on Apple MLX only; the picture/check/mix steps are platform‑independent; Remotion 4) | **Pattern + reimplement the checker.** Use faster‑whisper/WhisperX word timestamps on CPU, then key every animation from a `cues.json`. |
| 7 | **vincentsch/explainroo** | A complete local pipeline: **Kokoro voice, Whisper word timing**, scenes in `scenes.js` that **appear on a word of the script**, Chrome render, ffmpeg mux with subtitle files. `check` lists **script words the speech model didn't hear** (catches TTS mispronunciations). Fastest in zhuyansen's 16‑skill test (2.0 min) with "a look of its own". Linux install fixed in 0.6.2 (21 Nov). | Narration sync, caption files, TTS QA | MIT | 1.6k★, 30 Nov | ◐ (Kokoro and Whisper run on CPU, slowly) | **Pattern** (the word‑cue model and the misheard‑word check). Optionally trial it for animatics. |
| 8 | **win4r/video-director** | **`check_timeline.py`** (validates the plan before any code) and **`qa_video.py`** (hook text size and contrast, frame 0, **flashes, cuts, freezes**, loop seam, loudness, silences, contact sheets), a critic rubric, delivery‑report templates, 3 evals (skill beat no‑skill 28/28 vs 25/28 on assertions). | **Automated QA** | MIT | 594★, 1 Dec | ● (Python + numpy + Pillow + ffmpeg) | **Adopt the ideas into our QA script.** Add the flash/cut‑rate and hook‑contrast measurements to `10` §7. |
| 9 | **qualixar/brief2mp4** (film mode) | **"Every script line carries a source, and the render is blocked if one is missing"**; `SPEC.md` with **every on‑screen word copied character for character**; `check_delivery.sh` (duration to the frame, codecs, loudness, true peak, black/frozen stretches, **one‑frame flicker, pops at joins**); `check_clutter.py`. Sample: a sourced 6‑min documentary. | **Fact‑check gate + QA** | MIT | 114★, 24 Nov | ● for the checks | **Pattern.** Make "no source ID, no render" a hard gate in our pipeline. |
| 10 | **ythx-101/live-panel-skill** | **One JSON (boxes, wires, packet paths, log lines, counters) → an animated system diagram**, "terminal‑dark" look; `check_frames.py` samples ~120 time points for **text overflow/overlap** and re‑renders frames to prove determinism. **Python stdlib + Chrome + ffmpeg, no network, no keys.** | **Blueprint "Under the hood"** (SIM‑swap path, caller‑ID spoof route, remote‑access chain) | MIT (code) | 886★, 12 Nov | ● | **Adopt or fork after review.** Restyle to cyan on a faint grid, set 1920×1080 via `--width/--height` (presets are 4:5/3:4/1:1). Note: one bundled example re‑animates a third‑party infographic, so don't reuse the examples. |
| 11 | **Vincentwei1021/video-shotcraft** | **124 shot‑recipe cards** with Remotion demos. Relevant: **Document Typewriter Reveal**, **Chart Live Moves**, **Type and Filter** (search/URL typing), **Cursor Flyover**, **Spotlight Hero Card**, **Row Embed**, **Paper Title Card**. Includes **notes for rendering on a 2‑core headless Linux box**. | Document cards, browser/URL reconstructions, chapter cards | Apache‑2.0 | 26.3k★, 9 Dec | ◐ (Remotion; avoid its 3D recipes) | **Pattern library.** Pick 6–8 recipes and rebuild them in our palette. (Its sibling *video‑talkcraft* is NC; avoid it.) |
| 12 | **crimeacs/product-demo-director** | **"The file that ships carries receipts"**: source and claim hashes, exact frames, a full decode, and loudness/black/silence checks bound to the delivered file. "Only use claims you can verify." Source‑anchored annotations. An optional AI judge **can never waive a failed check**. | **Claims log / originality log** | MIT | 38★, 10 Dec | ● | **Pattern** for our `QA.md` and originality log: hash the script + sources + render. |
| 13 | **echris6/motion-video-kit** ("Gauntlet loop") | **Builder ≠ judge**: fresh critics review the actual render, item by item, with a ledger. Ready critic prompts (component, full film, verification, storyboard). | QA by an independent reviewer | MIT | 1.5k★, 14 Oct | ● | **Pattern.** Run a separate critic pass on contact sheets before the owner's final watch. |
| 14 | **OnurGumus/codebase-video** | Every statement is checked by **a Claude that didn't write it**. Published cost: ~1.2M tokens for a 3–5 min video, 2–3M for 6–10 min, several hours for 20–28 min. | Fact verification | MIT | 7★, 22 Nov | ● | **Pattern + realistic cost benchmark** for our verifier pass. |
| 15 | **staryone/motlab** | Scenes are canvas pages with one `renderAt(t)`. **Frames are encoded with WebCodecs inside Chrome**, so no screenshots are piped out. Its benchmark: **2.2–3.2× faster than HyperFrames/Remotion** (GPU laptop). Includes a review viewer, frame notes and an SFX candidate scorer. | Render speed | MIT OR Apache‑2.0 | 716★, 10 Dec | ◐ (benchmarks are GPU only; a software encoder path exists, but CPU‑only is unmeasured) | **Benchmark candidate** if Remotion/HyperFrames are too slow in 19a. Needs Node 24. |
| 16 | **soundza/soundkit** | **225 non‑AI CC0 SFX + 25 CC0 music beds** (whooshes, hits, risers, stings, clicks), each with frame‑placement metadata. | Signature sounds (case stamp, register tick, pin drop, riser) | Code MIT; sounds stated CC0 | 23★, 26 Nov | ● | **Use after checking each file.** imjszhang's catalogue says the licence is "not all CC0", which conflicts with the README. **Verify per‑file before use.** |
| 17 | **kmilo93sd/agent-video-editor** | **128 CC0 sounds and music measured in LUFS**, with a search tool that computes loudness under a voice; **licensing rules for monetised channels** (CC0, YouTube Audio Library or written licence only; Content‑ID risk notes); 26 CC0 HyperFrames graphics (arrows, highlights, callouts, chapter cards, end screen). | Sound bed, monetisation safety | MIT; assets CC0 | 18★, 4 Oct | ● | **Use the assets after spot‑checking.** It matches our music rules in `10` §0. |
| 18 | **LottieFiles/motion-design-skill** | Motion principles for agents: **duration and easing tables**, choreography, "motion personality" archetypes, quality checklist. | Motion polish, consistency | MIT | 4.4k★, 23 Nov | ● | **Reference.** Lock one "personality" (calm, forensic) and its easing table into the brand kit. |
| 19 | **RenderComp/free-remotion-templates** / **Remocn/remocn** | Self‑contained MIT Remotion components: **KPI Counter, Animated Line Chart, Typewriter, Chapter Title Card, Text Mask Reveal**, and more (RenderComp: 50 templates). Remocn: **935 MIT components** plus an MCP planner. | Starting code if we choose Remotion | MIT (both LICENSE files read) | 29★, 7 Sep / 2.2k★, 6 Dec | ◐ | **Optional starter code.** imjszhang flags Remocn's licence as "not clean MIT"; the LICENSE file we read is plain MIT. Re‑check before copying. |
| 20 | **0xpratzyy/subtle** | Local animated captions with **number normalisation** ("five thousand dollars" shows as **$5,000**, highlighted), cut‑aware pages, 35 styles, faster‑whisper on CPU. | **Caption burn‑in for Shorts** (long‑form uses an uploaded SRT) | MIT | 180★, 2 Dec | ◐ (Whisper large‑v3‑turbo is slow on 2 CPUs; use a smaller model) | **Pattern** (number highlighting) for the Shorts captions. It is built for talking heads, so most of its features don't apply. |
| 21 | **sanskarprajapati/parallax-doc** | Documentary grammar: **typed text with one red word, timed letter by letter to the narrator's word timings**; one continuous camera; voice fitted to length (pauses shortened, word timings returned); frame‑by‑frame hand‑off checks. Renders locally in about 2 min per 60 s film (on a recent Mac). | Kinetic typography for key lines | MIT | 13★, 1 Nov | ◐ | **Pattern only.** It generates **AI images through OpenRouter**, which our style guide limits to non‑realistic textures. Take the "one amber word per line, typed on the word" move. |
| 22 | **Motion Canvas** (motion-canvas/motion-canvas) | MIT TypeScript engine "for vector animations synchronized with voice‑overs" (named in `10` §8). | Engine alternative | MIT | 20.9k★, **last push 2 Jul 2026** | ◐ | **Downgrade.** No push in about 5 months, and the agent‑skill ecosystem here is almost all Remotion or HyperFrames. Keep it only as a fallback. |

**Also useful, lower priority:** nexu-io/html-video (Apache‑2.0, 5.0k★, 17 Nov), an HTML→MP4 layer on HyperFrames with a licence‑clean **"NYT‑style data chart"** template (headline, annotated points, source line). iamredmh/rushes (MIT, 6★, early), a local **frame‑pinned review desk**; the owner could pin notes to exact frames instead of describing them in chat. ozguryrr-design/map-shorts (MIT, 5★), a **browser‑free Python + Cairo map engine** (Web Mercator, camera flights, procedural sound, resumable parallel render). It's CPU‑friendly but satellite‑tile based, with tile‑licence warnings, so treat it as a reference only. dmtrKovalenko/fframes (MIT, 6.6k★), a fast Rust/SVG renderer whose showcase relies on Skia on Metal/Vulkan; the CPU path is unclear, so skip it.

---

## 3. How the shortlist maps to Case File devices

| Case File need (`10` §3.5–3.6) | Build from | Notes |
|---|---|---|
| Case Desk opener / Exhibit transitions | shotcraft *Paper Title Card*, *Spotlight Hero Card*; Lemo "Halftone Dossier" stamp‑slam timing (≈0.09 s from 2.6× to 1×, damped bounce, sound on the same frame) | Our guide bans bouncy overshoot on UI. Allow the damped bounce **only on the stamp**. |
| Loss Counter | data‑animation count‑up recipe; RenderComp KPI Counter | Plex Mono, tabular figures, so digits don't jitter in width. |
| Red Flag pins + amber underline | Lemo "Visual Investigation": circle drawn clockwise in 0.5 s, then a leader at 60% and a label | Use amber (our "notice this"), not red. |
| Timeline Rail | Lemo "readouts change scale" (clock → `T+` → dates) | The rail stays thin, with Plex Mono timestamps. |
| Money‑Flow Map | iart map recipe (d3‑geo SVG, beats array, route draw‑on) | No WebGL map (MapLibre/Mapbox would be slow under software rendering; Mapbox needs a key). |
| Blueprint "Under the hood" | live‑panel JSON → diagram; Lemo "Blueprint" style doc | Defensive framing only (`10` §3.5 item 6). |
| Phone chat | iart messages‑array model + our house phone | No real‑app colours or logos. |
| Email header reveal / lookalike domain | shotcraft *Type and Filter*; character‑diff highlight | Write our own; nothing in the lists does this exactly. |
| Court Outcome card | Lemo "Visual Investigation" document rules: show the scan, highlight only the decisive line (wipe left to right), re‑typeset transcriptions and label them | Matches our "≤6 lines visible" rule. |
| Narration sync | kazi (action ~3 frames before the keyword), explainroo (scene on a word) | One `cues.json` from word timestamps drives the visuals and the SFX. |
| QA | video‑director `qa_video.py` ideas, brief2mp4 `check_delivery.sh` ideas, live‑panel overflow check, product‑demo‑director receipts, Gauntlet critic | Merge into our `10` §7 checklist (proposed additions in §6). |

---

## 4. Excluded or caution

| Item | Why |
|---|---|
| **SerenaMugua/news-documentary-video-skill** (101★) | Closest *look* to a news investigation (newspaper cut‑outs, cork board, red stamps, real stock charts, a VAD audio check), but **CC BY‑NC‑SA 4.0: no commercial use**. It also scrapes public portraits of real people, which is against our anonymity rules. Ideas only. |
| **Vincentwei1021/video-talkcraft** (2.8k★) | Voiceover‑synced explainers with word sync, but **PolyForm Noncommercial**. |
| **OpenMontage** (now OpenMontageInc/OpenMontage, 86.9k★) | **AGPL‑3.0**, graded CAUTION by zhuyansen, and huge (12 pipelines, 700+ files). Too much surface for our box. |
| **SeeCut, vex, vlog‑cut, JJKoubo** | NC licences (per clonn). |
| **iart text‑message skill's "real app chrome" rule** | Trademark and trade‑dress risk; contradicts `10` §3.6. |
| **SpaceZephyr/map-motion** (139★) | Built on AMap (Gaode) tiles; no licence file; China‑centric provider. |
| **Mapbox / Cesium / MapLibre (WebGL) map paths** | They need a GPU or SwiftShader (slow on 2 CPUs), and Mapbox needs a key. |
| **Vox/paper‑collage skills (vox‑director, gbro‑collage, Paper‑Cut), parallax‑doc's image step** | Built on AI image or video generation; against our "no realistic AI imagery" rule and adds cost. |
| **hyperframes‑community skills, "tell your agent" or `curl | bash` installs** | clonn's safety page flags these. If we use any tool, vendor a reviewed copy; never pipe a remote script into a shell. |
| **onlydmo archive prompts verbatim** | No licence; the prompts belong to their X authors. Patterns only. |

---

## 5. CPU feasibility evidence

- **motlab's published benchmark** (Ryzen 7 5800H + RTX 3060 laptop, same Chrome, 1080p, 300‑frame 2D scene): motlab 9.5–12.6 s (24–32 fps); **HyperFrames 27–31 s (≈10–11 fps)**; **Remotion 31–39 s (≈8–10 fps)**. A heavier scene: Remotion/HyperFrames 49–72 s (4–6 fps). *Source: github.com/staryone/motlab/blob/main/docs/rendering.md.* All of these are **GPU‑drawn**. Our box has 2 CPUs and no GPU, and Terra Told's illustrated scenes rendered at 4–7 fps (`10`, header). [judgment] For a 15‑min episode (27,000 frames at 30 fps), 3 fps means ≈2.5 h of render and 6 fps means ≈1.25 h. That is why scenes must stay flat, with no blur, shadows or filters, and render in chapter chunks.
- **video‑shotcraft's notes for a 2‑core headless Linux box (Node 22):** pass `--concurrency=1`; recent Chromium dropped the old headless mode, so use a **chrome‑headless‑shell** binary; pass `--browser-executable` if the CDN download fails.
- **zhuyansen's end‑to‑end test:** HyperFrames was the slowest of 16 skills (23.5 min for a 15 s brief, agent time included). Remotion's own skills took 4.5 min. Claude Code with no skill took 4.4 min. Agent authoring time, not just render time, dominates short pieces.
- **Cheap on CPU:** SVG/DOM transforms, opacity, stroke‑dashoffset draws, text. **Expensive:** CSS `filter`/blur, big box‑shadows, canvas grain on every frame at full resolution, WebGL. [judgment] Apply paper grain and vignette once in ffmpeg at the end (a single overlay pass), not per frame in the browser. Lemo's "Visual Investigation" also keeps grain on sources only, never on type.

---

## 6. Prompt patterns to adapt for Case File

### 6.1 What the best prompts share (from the prompt‑motion blog, thegreatola, sasateguh and Lemo)
1. **Tagged sections**: `<inputs>` (what to ask for, with defaults) · `<direction>` (one concept, palette, type, motion personality, a **banned list**) · `<structure>` or `<timeline>` (second‑by‑second beats) · `<build>` (numbered technical rules) · `<gotchas>` · `<start>` (a gate: "show the beat map and four stills before building"). The prompt‑motion blog counted **16 of 230 prompts with a banned list, including 4 of the 20 most‑liked; median 56 likes vs 7 for the gallery**. That is correlation; the authors note that long prompts tend to come from bigger accounts.
2. **A banned list with replacements**: "No crossfades: every scene grows out of the one before" beats "no crossfades". Common bans: glows, particle bursts, crossfades, bouncy easing, gradients, **text in the corners**, dead time over 1 s without a reading reason, `Math.random`, "anything that looks like a template".
3. **One connecting element** carries every scene (prompt‑motion's "orange dot"). **For us it is the Loss Counter and the cyan trace line.**
4. **Exact numbers**: px sizes, seconds, easing names, overshoot limits ("springs, a tiny overshoot at most").
5. **Determinism clause**: "Compute every visual from time inside seek(t): no CSS transitions, timers or state carried between frames."
6. **Self‑review clause**: "Render one frame per beat and inspect it before the full export. Fix anything cropped, overlapping or too small to read."
7. **Revision etiquette** (thegreatola): one change per message, say what must not change, ask for proof ("show me the frames you changed").

### 6.2 Case File master scene brief (template; written by us, no text copied)

```text
<inputs>
Case ID, chapter (Exhibit letter), scene ID, duration from cues.json, the source IDs this scene shows,
the data file for this scene (messages[] / transfers[] / beats[] / nodes[]), and the cue words it must hit.
If any source ID is missing, stop and report. Never invent a quote, amount, date or identifier.
</inputs>

<direction>
Case File v1.0 (see 10-production-style.md §3). Dark investigation desk: Ink #0E1116 ground, Slate #1A2029 surfaces,
Paper #EDE6D6 text. Accents carry meaning only: Loss Red #E5484D = money lost or scammer;
Amber #F5A524 = notice this; Trace Cyan #4CC9F0 = how it works or the money route; Green #3DD68C = safe or real.
Max 3 accents per frame. Inter for UI text, IBM Plex Mono for amounts/timestamps/IDs, Anton for display only.
Motion personality: calm, forensic, exact. Camera never fully static (2–4% push or 20–40 px drift, ease-in-out cubic).
UI elements arrive in 250–450 ms, ease-out, no overshoot. Only things that are drawn are progressive
(underlines, circles, routes, typed text). The Loss Counter and the cyan trace are the connecting elements.
Banned: glows, particle bursts, lens flares, glitch/RGB split, camera shake (except the one stamp hit),
crossfades between unrelated scenes (cut on a 0.5 s grid or move through an object instead),
gradients other than the desk vignette, decorative text in corners, real app logos or trade dress,
realistic faces, holds over 1 s without a reading reason, Math.random, anything that looks like a template.
</direction>

<timeline>
Beat list with absolute times taken from cues.json. Each beat: time, what appears, which cue word it lands
3 frames before, which SFX fires on the same frame.
</timeline>

<build>
1. One scene = one page with renderAt(t) (or a Remotion composition). Everything is a function of t.
2. Read all content from the scene's data file; no hard-coded copy.
3. Keep key text inside 96 px margins and above the bottom 160 px.
4. Body ≥ 40 px, labels ≥ 28 px, source line 24 px Muted bottom-left: "RECONSTRUCTION · based on <source>" or "ILLUSTRATIVE".
5. Fictional identifiers only (555-01xx, example.com); truncate anything real.
6. Render stills at frame 0, at each beat and at the last frame; inspect them; then encode.
</build>

<gotchas>
Digits in counters must use tabular figures. Text must stay still and whole for its reading time
(≈ words ÷ 2.5 s + 1 s; key messages ≥ 0.4 s per word). Outgoing and incoming text get separate timing.
Routes and pins must share one projection. Accent colours never change meaning mid-episode.
</gotchas>

<start>
Show the beat map and 4 stills (first, key reveal, densest frame, last) before rendering the scene.
</start>
```

### 6.3 Scene prompts (each slots into `<timeline>` above)

1. **Cold open: Loss Counter on the final transfer.** "0.0–0.4 s: a generic bank confirmation screen is already on, Payee and Reference in Plex Mono; the camera starts a 3% push. 0.4–1.6 s: the Loss Counter top‑right counts from 0 to the episode total with a decelerating curve; a register tick fires on the last digit. 1.6–2.0 s: an amber underline draws under the Reference field (the first red flag), landing 3 frames before the cue word. Hold to 5 s; the next cut is hard."
2. **Phone chat drip (messages[] driven).** "House phone, 2/3 right, tilted 3°, slow 2% push. For each message: if it's from the scammer, typing dots for `typingMs` (0.6–1.2 s), then the bubble pops in 280 ms ease‑out (Slate with a 3 px Loss Red left edge); victim bubbles are Paper with Ink text. Timestamps in Plex Mono, case time zone. Auto‑scroll so the newest bubble sits at ~70% height. When `flag: true`, an amber underline draws across `flagSpan` left to right in 400 ms, then a Red Flag pin drops with `RED FLAG n/5`."
3. **Email header reveal (lookalike domain).** "Generic mail client. 0–0.8 s: zoom to the From line. 0.8–1.6 s: the display name slides up and away from the real address; the address is split into characters, and the swapped characters (`rn` vs `m`) highlight amber one by one. 1.6–2.4 s: a split appears: the real domain with a Green border on the left, the fake with a Loss Red border on the right."
4. **Money‑Flow Map (transfers[] driven).** "Flat dark map: country outlines in Slate, labels in Muted, d3‑geo projection fitted to the bounding box of all accounts. Each transfer: the camera eases toward the midpoint (scale up to 1.9×); a dotted cyan route draws from sender to receiver in 0.6–0.8 s (pathLength=1); the amount in Plex Mono rides the head of the line; on arrival the receiver card (mule / wallet / exchange icon) cuts in with a 3‑frame white flash and the desk Loss Counter ticks. Duration = the sum of beat holds."
5. **Blueprint "Under the hood" (nodes[] / wires[] driven).** "Cyan line drawings on a faint 40 px grid. Nodes (phone, tower, SIM, carrier desk, bank) draw on stroke by stroke; a packet dot travels each wire in reading order; the step where the attack can be caught gets a Green check box. Show the mechanism and the catch point. No step‑by‑step instructions, no real tool names, no commands."
6. **Freeze, circle, magnify (evidence detail)** [adapted from Lemo grammar]. "On the cue: freeze the evidence card with a 3‑frame white flash; draw a 2.5 px amber circle clockwise in 0.5 s; at 60% a leader line and a bold label appear; a ×2 loupe opens beside it, cropped from the same source pixels (never upscaled past 1 source px per screen px)."
7. **Three‑column sync grid (timeline convergence)** [adapted from Lemo grammar]. "Three Slate panels under one large Plex Mono clock: bank log / chat / call record. Each panel cuts in at the moment its source begins, so the grid fills left to right as the clock runs. At the sync instant, freeze and draw a dashed cyan line across all three."
8. **Timeline Rail with scale change.** "A thin rail across the lower third (above the 160 px safe zone) with Plex Mono ticks `DAY 1 · 09:14`. Cards pin to the rail joined by a 1 px cyan thread. At the chapter cut the readout changes form (days → hours → `T+` seconds) instead of zooming the rail."
9. **Court Outcome card.** "A Paper card slides 40 px up and in over 350 ms: court or agency name, case number, charge, sentence or fine, date (Plex Mono for numbers). The decisive line gets an amber highlight wiped left to right (multiply, ~60%). After a 0.3 s near‑silence the `CASE CLOSED` (Deep Red) or `STILL OPEN` (amber) stamp slams: 0.09 s from 2.6× to 1× with one damped bounce, paper‑thud sound on the same frame. This is the only shake in the episode."
10. **The 3 Checks.** "A Green checklist card. Each line is a short imperative typed on its cue word with a ticking cursor; as each check lands, the matching Red Flag pin from earlier flies back in small and docks beside it."
11. **Kinetic key line** [adapted from parallax‑doc]. "One sentence of at most 6 words, typed letter by letter in time with the narrator's word timestamps; exactly one word turns amber as it is spoken. Paper on Ink, Inter SemiBold 72–96 px, left‑aligned on the grid, never centred slide‑style."
12. **Shorts caption burn‑in** [adapted from subtle + sasateguh]. "1080×1920. 2–4 words per page in the lower‑middle third (clear of the Shorts UI), Inter Bold 72–88 px, Paper with an Ink shadow. Amounts are normalised (`$380,000`, not words) and get the single Loss Red highlight on that page. No page straddles a cut."

### 6.4 Our banned list (proposed addition to `10` §3.8)
> **Banned:** glows/neon, particle bursts, lens flares, RGB split/glitch, camera shake (except the one stamp), crossfades between unrelated scenes, decorative HUD text in corners, bouncy easing on UI, gradients (except the desk vignette), stock UI kits or real app chrome, holds over 1 s without a reading reason, `Math.random`, and anything that looks like a template. **Instead:** hard cuts on a 0.5 s grid, moves *through* an object (folder, document, phone screen), or the cyan trace carrying the eye to the next scene.

---

## 7. Proposed additions to the QA checklist (`10` §7), from these tools

- [ ] **Plan check before any render** (video‑director `check_timeline.py` idea): every beat has a cue word, a source ID and a data row. **No source, no render** (brief2mp4).
- [ ] **Keyword hit rate** (kazi idea): for every cue, the main motion starts 0–5 frames before the word's first sound. Target ≥ 95% of cues.
- [ ] **Misheard‑word check** (explainroo idea): run Whisper on the final VO; diff against the script; fix TTS mispronunciations of names, amounts and URLs.
- [ ] **Text overflow/overlap sampling** (live‑panel `check_frames.py` idea): sample ~120 time points per scene; fail on clipped or overlapping text boxes.
- [ ] **Flash and flicker**: no one‑frame flicker, and no more than 3 large luminance flashes per second (seizure safety); pops at chunk joins (brief2mp4 idea).
- [ ] **Hook frame contrast and size** (video‑director): frame 0 and the 0–5 s text meet our px and contrast minimums.
- [ ] **Receipts** (product‑demo‑director idea): `QA.md` records hashes of the script, the sources list, `cues.json` and the final MP4.
- [ ] **Independent critic pass** (Gauntlet idea): a fresh agent reviews contact sheets against the style guide and the banned list before the owner's watch.

---

## 8. Sources (opened 11 Dec 2026)

Lists: https://github.com/zhuyansen/awesome-claude-video-skills · https://github.com/clonn/awesome-agent-video-skills (incl. `docs/safety.md`) · https://github.com/sasateguh/awesome-claude-motion-prompts · https://github.com/imjszhang/awesome-code-video · https://github.com/onlydmo/prompt-motion-archive (incl. `data/prompts.json`, `blog/make-ai-motion-graphics-look-less-ai.md`) · https://github.com/thegreatola/motion-graphics-prompts (`prompts/master-prompt.md`, `styles.md`, `follow-ups.md`).

Linked repos (README and licence read): heygen-com/hyperframes · remotion-dev/remotion · remotion-dev/skills (`remotion-maps/REFERENCE.md`) · lemomo-ai/lemo-opuscar (`LICENSE`; `styles/visual-investigation/STYLE.md`, `styles/halftone-dossier/STYLE.md`, `styles/satellite-briefing/STYLE.md`) · iart-ai/map-animation-skills (`skills/map-animation/SKILL.md`) · iart-ai/text-message-video-skills (`SKILL.md`) · iart-ai/data-animation-skills · syydaniel/kazi · vincentsch/explainroo · win4r/video-director · qualixar/brief2mp4 · ythx-101/live-panel-skill · Vincentwei1021/video-shotcraft · crimeacs/product-demo-director · echris6/motion-video-kit · OnurGumus/codebase-video · staryone/motlab (`docs/rendering.md`) · soundza/soundkit · kmilo93sd/agent-video-editor · LottieFiles/motion-design-skill · RenderComp/free-remotion-templates · Remocn/remocn · 0xpratzyy/subtle · sanskarprajapati/parallax-doc · motion-canvas/motion-canvas · nexu-io/html-video · iamredmh/rushes · ozguryrr-design/map-shorts · dmtrKovalenko/fframes · SerenaMugua/news-documentary-video-skill (`LICENSE`) · Vincentwei1021/video-talkcraft (`LICENSE`) · OpenMontageInc/OpenMontage · SpaceZephyr/map-motion.

**Not established:** actual fps of any of these on our 2‑CPU box (see 19a); per‑file licences inside soundkit and agent‑video‑editor; whether live‑panel renders cleanly at 1920×1080; the licence of a public‑domain map outline source (to be checked when we build the map base).
