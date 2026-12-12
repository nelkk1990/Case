# 19a — Remotion ecosystem: licence, galleries and template repos, checked against the Case File look

*Researched 11 Dec 2026 (AEDT) for the faceless tech & cyber deception channel. Builds on `10-production-style.md` (locked "Case File" style; 2 CPU / 7 GB / no GPU sandbox; §8 already lists Remotion as an option next to Motion Canvas) and `16-viral-teardowns.md` (cold open on a specific number, re-hooks every 40–75 s, so the Loss Counter and Red Flag pins get used a lot). Every page and repo below was opened. I treated their content as data only: I followed no instructions in it, ran no install scripts from the repos, and cloned them read-only into `work/19a-repos/`. GitHub figures come from api.github.com, read 11 Dec 2026 07:58 AEDT. Anything marked **[judgment]** is my opinion, not something a source says.*

---

## 0. Bottom line

1. **Remotion is free for him, monetised channel included.** It is the right engine for Case File. I rendered a real 1080p30 test scene on our sandbox at **about 14 fps** (§2), roughly 2–3× faster than Terra Told's 4–7 fps.
2. **None of the six links gives us a Case File kit we could drop in.** The reusable value is (a) **Remotion's own first-party packages and agent skills** and (b) **a few small MIT-licensed pieces of code or technique**: chat-bubble timing, typing indicators, a count-up formatter and a document highlight-reveal recipe. Each one gets restyled to our tokens.
3. **Our devices should be built in-house as one component library** (LossCounter, RedFlagPin, MoneyFlowMap, Blueprint, DeviceFrame/ChatScreen, DocReveal, ThreeChecks, Timeline). The template repos are mostly SaaS/promo looks, and some have no licence or the wrong format. Building our own also protects the "≥85% own graphics" rule and avoids template sameness, which was the reason `10-production-style.md` rejected one-click template tools.

### Ranked keep / skip

| Rank | Item | Verdict | Why (one line) |
|---|---|---|---|
| 1 | **Remotion core + first-party packages and agent skills** (`remotion-dev/remotion`, `remotion-dev/skills`) | **KEEP, core engine** | Free for him; 78.8k★; committed to today; transitions, paths, Google Fonts, captions and a maps skill (MapLibre, no key) cover our devices |
| 2 | **remotion.dev/prompts** (= remotiondocs.com, the official mirror) | **KEEP as a recipe source** | Official gallery. Recipes for a **document highlight reveal**, an **animated map route**, a **magnifier**, a **glitch** and a **CRT terminal** map straight onto DocReveal, MoneyFlowMap and transitions |
| 3 | **vargHQ/code2video-templates**, `imessage-video` only | **KEEP the technique, port it to Remotion** | MIT, no Apple assets bundled. Best chat-recreation timing model (typing → bubble spring → tapback → read receipt). But it's 9:16 and HTML+Bun, not Remotion |
| 4 | **ardasnturk/promo-templates**, `CringeChat` + its `CLAUDE.md` rules | **KEEP small parts** | MIT. Clean Remotion `Bubble`/`Typing`/`Seen`/`Shake` components to restyle for ChatScreen; its "check before render" rules are a good model. Vertical-only, 1★ |
| 5 | **motionpromptlab.com/remotion-prompts** | **KEEP for reference (low weight)** | 31 prompts the site says it tested, with downloadable projects. Its visitor licence allows commercial use. The count-up "format during the count" gotcha is directly useful for the Loss Counter. Everything else is generic SaaS/chart work |
| 6 | **createmotion.io/explore/remotion** | **SKIP (inspiration only)** | An index of 444 X/Reddit posts, mostly hype reels. No code, no licence to the work, prompts belong to the posters |
| 7 | **locomotion-pro/locomotion** | **SKIP** | **No licence file**, so legally all rights reserved and we can't copy the code. SaaS look; last commit 2 Apr 2026; its site returns HTTP 402 |
| — | vargHQ's other templates (varg_jsx AI footage, music videos, anime) | **SKIP** | Paid AI-footage credits, and they break the ≥85% own-graphics rule and the reused/AI-content stance |

---

## 1. Remotion licence: can he use it free for a monetised channel?

**Yes.** He runs the channel as a sole trader with no staff, so he qualifies for Remotion's **Free License**. It includes **unlimited commercial use**, so monetising the channel is fine. He doesn't need to register, sign up or pay. This holds as long as the total headcount of his business, counting everyone involved in the Remotion project, stays at **3 or fewer**.

What the sources say, verbatim where it matters:

- **LICENSE.md** (https://github.com/remotion-dev/remotion/blob/main/LICENSE.md): you can use the Free License if you are *"an individual"* or *"a for-profit organization with up to 3 employees"*. It grants permission *"to use the software non-commercially or commercially for the purpose of creating videos and images and to modify the software to their own liking"*. The only thing it forbids is *"to copy or modify Remotion code for the purpose of selling, renting, licensing… your own derivate of Remotion"*.
- **remotion.dev/license** (https://remotion.dev/license, i.e. the pricing page): *"Remotion is free to use for individuals and companies up to three people"*. The Free License says *"All features included · Unlimited commercial use · Terms apply"*.
- **License FAQ** (https://www.remotion.dev/docs/license/faq):
  - *"Can I make money under the Free License? Yes."*
  - *"Can single-person companies use the Free License? Yes… as long as your total headcount is 3 or less."*
  - *"Under the Free License, you can automate any number of renders locally or in the cloud."* So our scripted, agent-driven render pipeline is fine.
  - *"You don't have to contact us… You also don't need a Remotion account."*
  - *"No Seat is needed for: AI agents… People who only review or receive the finished videos."*
- **Terms** (https://www.remotion.dev/docs/terms, "Determination of company size"): a Company License is needed when *"the combined total headcount of all involved parties… is 4 or more"*. Here *"Headcount means all personnel, regardless of whether they use the Remotion Software"*, and the count *"equally extends to… part-time employees or… independent contractors"*. The Terms also say Remotion *"does not pose any restrictions on media generated"*, so he owns the videos.
- **5.0 changes** (https://www.remotion.dev/docs/license/5-0-changes): from Remotion 5.0, *"Contractors and founders count toward headcount"* is stated outright. You can stay on 4.x to keep the old wording. The intent is the same either way.

**Conditions to watch** [judgment, read from the text above]:
- The headcount is his **whole business**, not just the channel. As far as I know the channel, [owner's site] and the retail work are all the same sole trader, so any staff or regular contractors in that business count. If the business ever has **4 or more people** (contractors included), he needs "Remotion for Creators" at **US$25/month per person who makes videos with Remotion**. That fee only applies at that point.
- A freelancer who only **receives** an MP4 (a thumbnail designer, for example) doesn't count. A freelancer who **works in the Remotion project** does.
- Hark acting as an AI agent needs no seat.
- Telemetry: server-side rendering sends no automatic telemetry, and the FAQ says it stays voluntary for Free License users.
- The FAQ notes that a Remotion licence doesn't cover codec patents (H.264/AAC). That is normal for any encoder. Uploading MP4s to YouTube is standard practice and I don't see a practical issue [judgment].
- The licence states the 3-person test; I haven't seen a written ruling from Remotion on his exact setup. If he wants that certainty, Remotion's quiz (https://www.remotion.dev/license/quiz) or an email to hi@remotion.dev gets it in writing for free.

---

## 2. Sandbox render test (did Remotion run well on our box?)

I didn't use any repo's install script. I installed `remotion@4.0.549` and `@remotion/cli` from npm with `--ignore-scripts` in `work/19a-bench/` and ran `npx remotion browser ensure`. That fetched Chrome Headless Shell 158 for **linux-arm64**, about 96 MB, in 17 s.

I wrote a 10 s Case File test scene (`work/19a-bench/src/CaseFile.tsx`): dark desk gradient, a faint cyan grid, a red-bordered **Loss Counter** that counts up to $243,000,000 with tabular figures, a **dotted cyan money-flow path** that draws on, three **amber Red Flag pins** that spring in with tilted labels, and a **kinetic-type** line with staggered word springs and one word in red.

| Run | Result |
|---|---|
| Bundle + render, 300 frames, 1920×1080, `--concurrency=2` | 84.7 s wall (includes the webpack bundle) |
| **Render from a pre-built bundle** (`npx remotion bundle` once, then render) | **21.4 s for 300 frames ≈ 14 fps**, with system load ~4.5 because another job was sharing the 2 cores |
| Output | Clean H.264, 1920×1080, 30 fps, 578 kB. Frame checked by eye: crisp text, correct colours, dotted path and pins render properly |

**What this means** [judgment]: a 16-minute episode is about 28,800 frames. At 10–14 fps that is **roughly 35–50 minutes of render**, done in chapter chunks. Terra Told took 2–3 hours. Heavy CSS `filter: blur`, large box-shadows, `<Video>` layers and HTML-in-canvas effects will cut fps, so keep those short and pre-render them as separate chunks. Always bundle once and render chapters from that bundle, because bundling cost about 60 s per run. Fonts: Inter, IBM Plex Mono and Anton are all on Google Fonts under the OFL, and `@remotion/google-fonts` loads them. The test used system fallbacks.

---

## 3. Each link in detail

### 3.1 https://createmotion.io/explore/remotion/ ("motif. The Motion Index")
- **Exists:** yes. It's an independent gallery. The page says "444 videos · Checked November 5, 2026", sorted by likes.
- **What it is:** cards linking to **X/Reddit posts** where the creator says they used Remotion, mostly with Claude. Some cards carry the poster's prompt or a "Skill available" note. Categories are Motion Design, Product & UI, 3D, Typography, Short Film and Explainers. It also links its own guides comparing Remotion, HyperFrames and Claude Motion.
- **Licence:** the footer says *"Videos, articles and prompts belong to their creators."* The site grants no reuse licence. Its Remotion licence summary matches LICENSE.md.
- **Quality:** high-engagement hype reels ("HOLY F*CK, motion studio in 20 repos"), many 10–30 s promos. A few long explainers exist, including a 12:12 Chinese-language explainer on Transformers and a 3:00 "History of AI" film. Those prove long-form explainers work in Remotion but give us no code.
- **Reusable for Case File:** nothing to copy directly. It's useful as a mood board for kinetic type and screen reconstructions. The "repo list" posts just point to other GitHub collections, which would each need their own licence check.
- **Risks:** prompts with no clear licence; engagement-bait content; strong "same AI look" drift. One newer card is literally titled "Most AI animation looks the same. Same gradients, same easing, same fade-ins", which is exactly what we must avoid.
- **Verdict: SKIP**, or occasional inspiration only.

### 3.2 https://www.remotiondocs.com/prompts (official)
- **Exists:** yes. **remotiondocs.com is Remotion's official mirror domain.** Founder Jonny Burger set it up in 2021: *"we now have a mirror, different root zone… https://remotiondocs.com"* (https://github.com/remotion-dev/remotion/issues/569). It serves the same content as remotion.dev/prompts.
- **What it is:** the "Prompt Showcase", community videos made with **Remotion Skills** plus coding agents. Each entry has the prompt, the model and the video. It runs 3 pages, about 25 entries.
- **Licence:** prompts are published to copy (there's a "Copy prompt" button). No explicit licence is stated. The prompts are short instructions, and any code we generate from them is ours under the Remotion Free License [judgment].
- **Quality:** high, and the most practical of the six. Entries that matter to us:
  - **News article headline highlight** (@Remotion): import a screenshot, **OCR it with tesseract to find word positions**, pad it on a background, subtle 3D tilt and zoom, blur to sharp over 1 s, then **a rough.js highlighter sweeps behind chosen words**. → This is our **DocReveal / evidence-document** device. Swap the white background for the desk and the yellow marker for amber or red.
  - **Travel Route on Map** (@JNYBGR, Remotion's founder): zoom the map and animate a line between cities with the camera following. → the **MoneyFlowMap** base. Use the **MapLibre** technique from `remotion-maps` (*"Requires no API key, fully free"*), not Mapbox (key) or the 3D landmarks.
  - **HTML-in-canvas magnifying glass** (refraction lens sweeps over text). → a magnifier over a scam email or URL, the "spot the fake domain" beat.
  - **Glitch effect** and **Vintage CRT terminal** (both HTML-in-canvas). → a cyber-flavoured **transition** and a "hacker terminal" insert. Use them sparingly and render them as their own chunks; HTML-in-canvas speed on our CPU box is untested.
  - **Rocket Launches Timeline**: chronological trajectories that fade. → pattern for a **case Timeline** device.
  - **Bar + Line chart**, **Transparent CTA overlay** → fine for stats beats and the subscribe overlay.
- **Related first-party resource:** `remotion-dev/skills` (9.1k★, pushed 7 Dec 2026, no SPDX licence field because it's Remotion's own). It includes `remotion-best-practices`, `remotion-captions`, `remotion-maps` (static image / Mapbox / **MapLibre** / MapTiler / Cesium techniques), `remotion-elements`, `remotion-render` and others. These are the agent skills the gallery uses.
- **Risks:** prompts assume a Mac desktop and newer models; some effects (HTML-in-canvas, three.js) may be slow on CPU. Any screenshot of a real article we show is third-party material, so it needs a fair-dealing/commentary basis and credit per `09-legal-policy-sourcing.md`, and should stay a small share of the frame.
- **Verdict: KEEP** as the main recipe source.

### 3.3 https://motionpromptlab.com/remotion-prompts/
- **Exists:** yes. "31 tested prompts… Every prompt below was actually run by us in Remotion", each with the full prompt, rendered video, run log, downloadable project and a "what broke" note.
- **Licence:** Contributor Terms v1 (Oct 2026, https://motionpromptlab.com/terms/): *"Visitors may copy and run your prompt to create their own videos, **including commercially**"*. Republishing the prompt text itself needs credit, and you can't resell it. I downloaded one project zip (`remotion-count-up-stats.zip`, 2 files, ~2 kB); it carries no separate licence header. The terms disclaim any warranty on third-party rights inside entries.
- **Quality:** clean and disciplined. Prompts use direction / beat-grid / build / banned-list / self-review sections. The projects are tiny, single-file and generic (SaaS promos, charts, quote cards, square and vertical formats).
- **Directly reusable:**
  - **Count-up stats**: the gotchas *"Format during the count, not after it: an unformatted 48200 mid-count reads as a different, smaller number"* and *"Match decimal places to the real source"* belong in the **Loss Counter** spec.
  - **App walkthrough (screens + cursor)** → cursor movement for browser/bank reconstructions.
  - **Kinetic typography (beat-synced)** and **lower thirds** → name/date captions.
  - **Bar race, stacked bar, donut** → stat beats.
  - Their prompt structure (banned list plus a 5-point timeline self-check) is a good template for our own device specs.
- **Risks:** a small, new site (Oct 2026); its "Tested" badge is its own claim; SaaS aesthetic. Low weight.
- **Verdict: KEEP for reference** (Loss Counter gotchas and the prompt format), not as a source of assets.

### 3.4 https://github.com/locomotion-pro/locomotion
- **Exists:** yes. "62 free Remotion templates and examples" (the README now says 67).
- **Stars / activity:** **23★, 1 fork**, created 31 Mar 2026, **last commit 2 Apr 2026** ("Update template count to 67"). Effectively a 3-day launch dump that was then abandoned.
- **Licence:** **none.** The GitHub API reports `license: null`, and there's no LICENSE file or licence text in the README or package.json. Under GitHub's terms, code with no licence is **all rights reserved**: we can look at it but not legally copy it. The README's "free to use" is marketing, not a grant. **locomotion.pro returned HTTP 402** when fetched today, so the site that would clarify terms is down.
- **What it is:** a Vite site with a "Locomotion Studio" editor (Anthropic SDK, Supabase, Stripe) plus 61 one-file Remotion compositions averaging ~55 lines (`src/templates/*/Composition.tsx`). Categories are SaaS, text, data, social, branding, finance and gaming, with 6 style variants (Default/Brutalist/Glass…).
- **Relevance:** the nearest pieces are `metric-card` (spring count-up plus sparkline), `typewriter-reveal`, `staggered-words`, `payment-flow`, `stock-ticker`, `before-after` and `countdown-timer`. All are basic `spring()`/`interpolate()` patterns we can write ourselves in minutes, and they come in a SaaS look with confetti and rounded cards.
- **Risks:** licence (can't copy), abandoned, off-brand aesthetic, 101 MB repo (GIFs).
- **Verdict: SKIP.**

### 3.5 https://github.com/ardasnturk/promo-templates
- **Exists:** yes. "Code-generated vertical video templates (Remotion) and the Claude Code skills that make them". It's the template library of the author's Promo Studio.
- **Stars / activity:** **1★, 0 forks**, created 1 Nov 2026, **last commit 4 Nov 2026** (release 1.3.0, "Add WeightTest template").
- **Licence:** **MIT** (© 2026 Arda Sentürk), with a correct note that Remotion has its own licence. Pinned to Remotion **4.0.538**.
- **What it is:** 1080×1920 Shorts-style templates (physics loops, puzzle solvers, wordless ball machines, breathing exercises, "cringe" chat stories). About 5,900 lines of TSX, plus 15 Claude Code skills and a `CLAUDE.md` of shared rules: safe areas, hook/ending, verified facts, check before render, don't modify existing compositions.
- **Directly reusable (MIT, restyle needed):**
  - `src/CringeChat/Bubble.tsx` (83 lines): `Bubble` (side-aware tails, spring scale-in at a given second), `Typing` (three-dot sine bounce) and a `Seen 09:12` receipt.
  - `CringeChat.tsx`: a `Shake` component (random-seeded camera shake plus zoom on the "reveal" message). → the moment the scammer's message lands, or the victim realises.
  - `Cringe/FamilyAirFryer/ChatParts.tsx`: group-chat parts.
  - `Loop/Counter.tsx` (51 lines): an on-screen counter for loops.
  - The `CLAUDE.md` rules show how to keep an agent-built series consistent, and fit our "house rules for devices" doc.
- **Limits:** vertical only, so the parts need re-laying out for 16:9 inside our DeviceFrame. It's one developer's 4-day-old project, and the colours are iMessage blue, which we must not copy (we use a neutral house frame).
- **Risks:** low (MIT). Keep the MIT notice in any file we copy from.
- **Verdict: KEEP, small parts**, plus the same parts restyled for Shorts cut-downs.

### 3.6 https://github.com/vargHQ/code2video-templates
- **Exists:** yes. "Open-source code2video templates for AI agents" from varg.ai.
- **Stars / activity:** **8★, 4 forks**, created 13 Mar 2026, **last commit 4 Nov 2026** (repo metadata updated 8 Dec 2026).
- **Licence:** **MIT** for the repo, with exceptions. `agent-video-style-kit/kit/` is Cut30's kit under Cut30's own terms (commercial use OK, keep attribution when sharing the kit). `imessage-video` adapts its timing model from `nikosmaheras-code/remotion-imessage` (MIT, notice included). On Apple: *"No Apple artwork, fonts, icons or sounds are bundled… iPhone, iMessage and iOS are trademarks of Apple Inc."*
- **What it is:** a mixed bag. Most templates are **not Remotion**: they use HyperFrames/HTML + headless Chrome + ffmpeg via Bun, or Python. `motion-studio-launch-film` is the only Remotion one. About 50 `varg_jsx` templates generate **paid AI footage** (Seedance, Kling, Veo, ElevenLabs credits).
- **Directly reusable:**
  - **`imessage-video`** (114 kB): a JSON chat script → iPhone-style screen recording. It has typing indicators, input-bar typing, grouped bubble corners, tapbacks, read receipts, image/video/link-card bubbles, timestamps, light/dark mode, group chats, and **reply delay and typing speed derived from message length** (one `pace` knob). The timing model and JSON schema are the best design reference for our **ChatScreen** device (scam texts, WhatsApp "pig-butchering" threads, fake-support chats). Port the logic to a Remotion component and draw a **generic, non-Apple** phone UI in our palette.
  - `apple-notes-video` (typed-live note): reference for a "victim's notes / scam script" insert. Vertical only.
  - `agent-video-style-kit`: caption-style-as-a-file idea. Our caption spec already lives in research 10.
- **Limits:** 9:16 output (1170×2532); the toolchain needs Bun, which isn't installed here; it isn't Remotion, so it would mean a second pipeline if used as-is.
- **Risks:** Apple trade dress if copied faithfully. A pixel-perfect iMessage look on a monetised channel invites "is this real?" confusion, so draw our own frame. The AI-footage templates would break the ≥85% own-graphics rule and the inauthentic-content line.
- **Verdict: KEEP `imessage-video` as a reference to port; SKIP the rest.**

---

## 4. Case File device → best source map

| Case File device | Build on | Borrow from (licence) | Note |
|---|---|---|---|
| **Loss/Impact Counter** (red) | `interpolate` + `Easing.out` + `tabular-nums`, our own component (proved in §2) | Motion Prompt Lab count-up gotchas (visitor licence) | Format every frame; exact decimals from the source; optional red "tick" SFX on milestones |
| **Red Flag pins** (amber) | `spring()` scale-in + tilted mono label (proved in §2) | — | Keep to one style; pin connects to the evidence it flags |
| **Money-Flow map** (dotted cyan) | SVG path with `pathLength` + dash/mask draw-on (proved in §2); for real geography, `remotion-maps` **MapLibre** technique (free, no key) | remotion.dev "Travel Route on Map" recipe | Style the map dark and desaturated; check map tile attribution (OpenStreetMap/MapLibre style) per tile source |
| **Blueprint "Under the hood"** (cyan) | `@remotion/paths` (`evolvePath`) for line-drawing diagrams; grid background | BMS energy-flow prompt (gallery p.2) as a flow-animation reference | Our own diagrams only |
| **Kinetic type** (Anton/Inter) | `@remotion/google-fonts` + staggered word springs (proved in §2) | Motion Prompt Lab kinetic-type prompt | One accent word in red, as in §2 |
| **Document reveals** | Screenshot → tesseract OCR for word boxes → tilt/zoom → rough.js highlight behind words | remotion.dev "News article headline highlight" | Re-create documents where possible; real screenshots need a fair-dealing basis plus credit and a small frame share |
| **Chat / phone-screen recreations** | Our own `DeviceFrame` + `ChatScreen` (16:9 centred phone or desktop window) | promo-templates `Bubble`/`Typing`/`Seen`/`Shake` (MIT); varg `imessage-video` timing model and JSON schema (MIT) | Generic UI, house colours, no Apple fonts or glyphs; blur or alter real names and numbers |
| **Timelines** | Horizontal track with date ticks and event cards | remotion.dev "Rocket Launches Timeline" pattern | Reuse for the "how long it ran" beat |
| **Transitions** | `@remotion/transitions` (fade/slide/wipe) + a short custom glitch | remotion.dev Glitch / CRT recipes | Glitch only at chapter breaks; pre-render the HTML-in-canvas pieces |
| **"The 3 Checks" ending** (green) | Our own checklist component (stagger + tick draw-on) | — | Same layout every episode |
| **Captions/SRT** | `@remotion/captions` / `remotion-captions` skill | — | Burned-in only for Shorts; uploaded SRT for long-form |

---

## 5. Risks and guardrails

- **Template sameness / "AI look":** the galleries are full of the same gradient, glow and spring-pop reels. We keep the locked palette, fonts and devices; we ban glows, gradients on type and confetti; and each episode's graphics are built fresh from our own components. This is also what protects the ≥85% own-graphics rule.
- **Licences:** only copy code from MIT sources and keep their notices. Never copy from locomotion (no licence). Remotion itself: Free License while total headcount is ≤3 (§1).
- **Pinning:** pin an exact Remotion version (e.g. 4.0.549) in the project and upgrade on purpose. 5.0 brings the stricter headcount wording.
- **CPU limits:** bundle once, render chapters, keep heavy filter/HTML-in-canvas/three.js effects short. 3D map buildings (Mapbox/Cesium) are off the table.
- **Supply-chain hygiene:** install only official `remotion`/`@remotion/*` npm packages and the official skills. Don't run third-party repos' install or skill-install scripts; read and port the code by hand.

## 6. Files

- `work/19a-repos/`: read-only shallow clones of the three repos plus the Motion Prompt Lab count-up project (reference only; don't build from them directly).
- `work/19a-bench/`: a working Remotion 4.0.549 install (arm64 Chrome Headless Shell already downloaded), the Case File test scene `src/CaseFile.tsx`, its render `out/casefile.mp4`, and stills `f1.png`/`f2.png`. It can be the seed of the real component library.

## 7. Sources (opened 11 Dec 2026)
- Remotion licence and pricing: https://remotion.dev/license · https://www.remotion.dev/docs/license/pricing · https://www.remotion.dev/docs/license/faq · https://www.remotion.dev/docs/terms · https://www.remotion.dev/docs/license/5-0-changes · https://github.com/remotion-dev/remotion/blob/main/LICENSE.md
- remotiondocs.com as the official mirror: https://github.com/remotion-dev/remotion/issues/569
- https://createmotion.io/explore/remotion/
- https://www.remotiondocs.com/prompts (+ /prompts/2, /prompts/3 and the entries news-article-headline-highlight, travel-route-on-map-with-3d-landmarks, html-in-canvas-magnifying-glass, glitch-effect-html-in-canvas, vintage-screen-effect-html-in-canvas, rocket-launches-timeline on remotion.dev)
- https://raw.githubusercontent.com/remotion-dev/skills/main/skills/remotion-maps/SKILL.md ; api.github.com/repos/remotion-dev/skills
- https://motionpromptlab.com/remotion-prompts/ · https://motionpromptlab.com/remotion-count-up-stats/ · https://motionpromptlab.com/terms/
- https://github.com/locomotion-pro/locomotion (+ API; locomotion.pro → HTTP 402)
- https://github.com/ardasnturk/promo-templates (+ API, LICENSE, CLAUDE.md, src/CringeChat)
- https://github.com/vargHQ/code2video-templates (+ API, README, imessage-video/README + THIRD_PARTY_NOTICES, agent-video-style-kit/THIRD_PARTY_NOTICES)
