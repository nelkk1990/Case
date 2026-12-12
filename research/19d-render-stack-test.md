# 19d — Render stack test: Remotion, three.js, CSS 3D and Pillow on our 2‑CPU box

*Tested 11 Dec 2026 (AEDT) in the production sandbox: 2 CPU cores (**aarch64/arm64**), 7 GB RAM (about 3 GB free when the tests started), no GPU, Node 22.23.5, ffmpeg 7.1.6. Builds on `10-production-style.md` (Case File style, §3) and `06-terra-told-postmortem.md` (lost renders, monolithic builds). All numbers below come from my own runs, logged in `work/render-test/bench.jsonl`. Anything marked **[judgment]** is my opinion. Another subagent wrote `19a-remotion-ecosystem.md` on the same day; its 14 fps figure and my 7–12 fps figures differ for a reason explained in §3.4.*

---

## 0. Verdict

| Question | Answer |
|---|---|
| Can Remotion render Case File on this box, CPU only? | **Yes.** Real fonts, the full test scene, 1080p30 H.264: **7.3–7.7 fps** with a constant whole‑frame camera drift, **11.7 fps** without it. A 16‑min episode is about **45–65 min of render**, plus ~1 min of chunk overhead. Terra Told ran at 4.4–7 fps. |
| RAM | Peak **≈1.3 GB** for the whole process tree at `--concurrency=2`. It stayed flat over a 60 s (1,800‑frame) render, so no leak showed up. Free RAM never fell below 1.5 GB. |
| three.js (via `@remotion/three`)? | **Works under SwiftShader (`--gl=swangle`) but costs 2.4× more**: 3.2 fps, and more workers don't help. Use it only for a few hero shots (map extrusion, globe), ≤10% of the runtime. |
| Best way to get the 2.5D "desk" look | **CSS 3D transforms inside Remotion**, with no WebGL. The same tilted‑document shot with a camera dolly ran at **11.2 fps** (3.5× faster than three.js), and its text stayed crisper. |
| Pillow + ffmpeg? | **17 fps**, so 2.3× faster, but it looks worse and each effect has to be coded by hand. Keep it for thumbnails and simple stills only. |
| Recommended stack | **Remotion 4.0.549 (pinned) + React + DOM/SVG/CSS 3D**, rendered from a pre‑built bundle in **~1‑minute chunks at `--concurrency=2`**, joined with `ffmpeg concat -c copy`. Add `@remotion/three` + `--gl=swangle --concurrency=1` only for the hero 3D chunks. |

---

## 1. Research summary

### 1.1 three.js
- **Licence:** MIT, "Copyright © 2010‑2026 three.js authors". Free for commercial use; keep the notice in the source. https://raw.githubusercontent.com/mrdoob/three.js/dev/LICENSE
- **What it's good for:** a JavaScript WebGL/WebGPU scene graph with cameras, lights, PBR materials, shadows, glTF/SVG/font loaders and post‑processing. For us, the useful parts are `PlaneGeometry` + `CanvasTexture` for paper documents, **`ExtrudeGeometry` + `SVGLoader`** for extruded country maps and money‑flow routes, `TubeGeometry`/`Line2` for 3D routes, and `SpotLight` shadows for the desk lamp. All are listed in the current docs index (https://threejs.org/docs/). Current npm version: 0.187.0.
- **Headless CPU rendering:** Chrome falls back to **SwiftShader** (a software GL) when there is no GPU. Remotion 4 recommends `--gl=swangle` "on a machine with no GPU… Rendering might be slow". From Remotion 5.0, `angle` becomes the default and falls back to SwiftShader on its own. Remotion warns that **"memory leaks are a known problem with angle… split up long renders into multiple parts"**. https://www.remotion.dev/docs/gl-options
- **`@remotion/three` integration:** `<ThreeCanvas>` wraps React Three Fiber's `<Canvas>` so `useCurrentFrame()` drives the scene (no `useFrame()` loop). `width`/`height` props are required, and `<Sequence>` inside it needs `layout="none"`. During rendering it sets `frameloop="never"` and draws once per frame. Install with `three @react-three/fiber @remotion/three @types/three`. https://www.remotion.dev/docs/three , https://www.remotion.dev/docs/three-canvas
- **Arm64:** works. Remotion ships `@remotion/compositor-linux-arm64-gnu` and downloaded an arm64 Chrome Headless Shell (158.0.8127.2) on its own.

### 1.2 Remotion licence (checked again today)
- **Free licence "for individuals and companies of up to 3 people"**, with "unlimited commercial use", so a monetised channel is fine. Companies of 4+ pay ($25/seat/month for Creators). https://www.remotion.dev/docs/license/pricing
- **Remotion 5.0 change:** "Contractors and founders count toward headcount". Automators (render‑volume products) must set up usage telemetry. Staying on 4.x keeps the 4.0 terms. https://www.remotion.dev/docs/license/5-0-changes
- **[judgment]** Pin 4.0.549. Before any upgrade to 5.x, count everyone who works on his businesses (contractors included) against the 3‑person limit.

### 1.3 Does 2.5D suit Case File better than plain 2D?
**[judgment, from the renders in §3]** Yes, but in small doses and done with CSS 3D:
- A slight tilt and a camera dolly over the desk make evidence feel physical, matching the locked "flat 2.5D" (§2 of the style file). The CSS 3D version keeps DOM text sharp because the browser rasterises text at the right resolution. In the three.js version, document text is a canvas texture, which goes soft when viewed at an angle (visible in `three_c2_contact.png`).
- three.js adds real lighting, but at 2.4× the render cost, and its shadows were weak under SwiftShader in this test. It is worth it only where CSS can't produce the shot: **extruded maps / 3D money routes / a globe**. Even there, a pre‑rendered still with a CSS dolly is often enough.
- Plain 2D stays the base for the screen reconstructions (phone, email, bank UIs). Those must be crisp and readable, and tilting them hurts legibility.

---

## 2. Test setup (what was built)
Folder: `/workspace/projects/0d24d0f1-af4d-4253-bb2c-bb4c3a66b522/work/render-test/` (README inside).

- **Install:** `npm install` of remotion, @remotion/cli, @remotion/renderer, @remotion/three 4.0.549, react/react-dom 19.2.0, three 0.187.0, @react-three/fiber 9.8.2, typescript. **73 s, 266 packages.** On the first render, Remotion downloaded its own Chrome Headless Shell into `node_modules/.remotion/` (224 MB). The first still took 61 s versus 6 s afterwards, so the download took about **45 s** (estimate). `node_modules` total is **580 MB**.
- **Bundle:** `npx remotion bundle` takes **11 s**. All renders below use the pre‑built `build/` folder, so bundling time is excluded.
- **Fonts:** Anton, IBM Plex Mono (400/500) and Inter variable, all from google/fonts (OFL). They are stored in `public/fonts/` and loaded with `FontFace` + `delayRender`, so a render never needs the network.
- **Scene `CaseFile` (450 frames, 15 s, 1920×1080, 30 fps):** dark desk (radial gradient, faint grid, two tilted background documents with slow parallax); Anton title "THE VIDEO CALL / EXHIBIT A" with a spring slide‑in; a Slate message card with Plex Mono typed text and a blinking cyan caret; an amber underline drawing under "confidential"; a Loss Red counter ticking **$0 → $25,600,000** with a glow and an end pulse; an amber pin dropping with a spring bounce and a "RED FLAG 1/5" stamp slamming in; two account nodes and a **dotted cyan bezier line** drawing between them, with marching dots and a glowing head; a source line; a whole‑frame camera drift (scale 1.0→1.045) and a fade‑out.
- **Scene `DeskThree` (300 frames):** `@remotion/three` with a desk plane, two paper planes (one with a court‑filing `CanvasTexture`), a pin sphere, a spotlight with 1024² shadow maps, an ambient light and a cyan rim light, and a camera dolly. Rendered with `--gl=swangle`.
- **Scene `DeskCSS3D` (300 frames):** the same shot with CSS `perspective` + `rotateX/rotateZ/translateZ`, box‑shadows and DOM text.
- **Pillow version:** `pil_casefile.py` draws the same CaseFile scene (static desk pre‑rendered, then crop/scale for the drift) and pipes raw RGB into ffmpeg libx264 `-preset medium -crf 18`.
- Every run went through `mon.py` (wall time, peak RSS of the whole process tree, lowest MemAvailable). Runs were sequential, and nothing else heavy was running (load average 1.6–1.9 before runs).

---

## 3. Results

### 3.1 Raw numbers

| Run | Frames | Wall | **fps** | Peak RAM (tree) | Output |
|---|---|---|---|---|---|
| Remotion CaseFile, `--concurrency=1` | 450 | 80.0 s | **5.6** | 1,048 MB | — (deleted, pre‑fix) |
| Remotion CaseFile, `--concurrency=2` | 450 | 61.6 s / 60.4 s | **7.3–7.5** | 1,297 MB | `out/casefile_remotion.mp4` (4.2 MB, 2.2 Mb/s) |
| Remotion CaseFile, `--concurrency=3` | — | refused | — | — | "concurrency is set higher than the amount of CPU cores available" |
| Remotion CaseFile **60 s** (looped ×4), c2 | 1,800 | 234.8 s | **7.67** | 1,313 MB (flat) | `out/casefile_long60s_c2.mp4` (timing only; rendered before the line fix) |
| Same, **2 chunks** (`--frames=0-224`, `225-449`) + `concat -c copy` | 450 | 67 s | 6.7 | ~1.3 GB | `out/casefile_chunked_concat.mp4`: exactly 450 frames, 15.000 s |
| CaseFile with **no shadows/glows** (`--props='{"lite":true}'`) | 450 | 58.6 s | 7.7 | 1,360 MB | `out/casefile_lite_noshadows.mp4` |
| CaseFile with **no whole‑frame camera drift** (`{"nocam":true}`) | 450 | **38.3 s** | **11.7** | 1,234 MB | `out/casefile_nocam.mp4` |
| **three.js** DeskThree, swangle, c2 | 300 | 93.2 s | **3.2** | 1,452 MB | `out/three_c2.mp4` |
| three.js DeskThree, swangle, c1 | 300 | 92.7 s | 3.2 | 1,153 MB | `out/three_c1.mp4` |
| **CSS 3D** DeskCSS3D, c2 | 300 | **26.7 s** | **11.2** | 1,228 MB | `out/css3d_c2.mp4` |
| **Pillow → ffmpeg** (1 process) | 450 | 26.2 s | **17.2** | 484 MB | `out/casefile_pillow.mp4` |

### 3.2 What the numbers say
1. **Two workers beat one by 30%** (5.6 → 7.5 fps). Three is blocked by Remotion's own core check.
2. **A constant whole‑frame camera move is the single biggest cost: about 35% of render time.** Scaling the whole layer means the browser repaints every element at a new scale on every frame. Shadows and glows cost almost nothing (≈3%).
3. **three.js under SwiftShader ignores `--concurrency`** (92.7 s at c1 vs 93.2 s at c2). SwiftShader already uses both cores, so use c1 for 3D chunks: same speed, 300 MB less RAM.
4. **Chunking overhead is about 3.5 s per chunk** (browser start). With ~1‑minute chunks that is about 1.5%. A lossless `-c copy` concat gave a frame‑exact result.
5. **Memory is not the constraint.** About 1.3 GB peak with 1.5–2 GB still free. It is safe on this box as long as no other heavy job shares it.

### 3.3 Episode estimates (16 min = 28,800 frames, 1080p30, render + H.264 encode)

| Mix | Estimate |
|---|---|
| All Remotion 2D with a constant camera drift (test scene as built), c2 | 28,800 / 7.67 ≈ **63 min** (+ ~1 min chunk overhead) |
| Same, c1 | ≈ 86 min |
| All Remotion 2D, **camera moves only where a shot needs one** | 28,800 / 11.7 ≈ **41 min** |
| **Realistic mix [judgment]:** 60% held shots, 30% drift/dolly or CSS 3D desk, 10% three.js hero shots | ≈ 25 + 14 + 15 = **≈ 55 min** |
| All three.js | ≈ 150 min (not recommended) |
| Pillow, 1 process (2 processes about 15–18 min, not tested) | ≈ 28 min |

**[judgment] Budget 1–1.5 h of unattended render per episode.** Real episodes have denser frames than this test (phone UIs, maps, more text), and the upload encode and audio mux come on top (Terra Told's encode took ~6 min). That is roughly half of Terra Told's 2–3 h, and every chunk can resume.

### 3.4 Why 19a measured ~14 fps
19a timed a simpler scene with system fallback fonts. Its 15‑s output was 578 kB, against 4.2 MB for mine, which is a rough sign of how much is on screen. My scene uses the real fonts and all five motifs at once. **Plan with 7–12 fps**, not 14.

---

## 4. Quality review (I looked at the frames)
Contact sheets: `work/render-test/render_test_contact.png` (one row per engine), plus `sheets/casefile_remotion_contact.png`, `sheets/casefile_pillow_contact.png`, `sheets/three_c2_contact.png`, `sheets/css3d_c2_contact.png`, and full‑size frames `sheets/remotion_f345.png` / `sheets/pillow_f345.png`.

- **Remotion 2D: good, broadcast‑clean.** Anton and Plex Mono render sharply, the counter uses tabular digits (no width jitter while ticking), the soft glow on the counter and the pin shadow look right, the stamp spring reads well, and the dotted line marches and draws cleanly. **Bug found and fixed:** my first version clipped the dotted line with CSS `clip-path: inset()`, which on an SVG path is measured against the path's own bounding box, so the line stopped a third of the way. Replacing it with an SVG `<clipPath>` rect fixed it. That is the kind of error the contact‑sheet QA step exists to catch. **Weaknesses (design, not engine):** the background documents read as grey slabs at a glance, and the frame is busy, with six elements on screen by the end. Real episodes should show fewer at once (the style guide's 6‑word rule).
- **Pillow: clearly lower quality.** Rounded rectangles have hard edges, the variable Inter font renders at its default weight unless extra code sets the axis, the stamp box sizing is off, there are no soft shadows or glows (Gaussian blur per frame would erase the speed advantage), and the camera drift is faked by moving only the background while the text stays fixed to the screen. Every animation, ease and layout has to be hand‑coded. It is fine for thumbnails or a simple still, but not for a whole episode.
- **three.js: works, generic‑looking.** It has real perspective and lighting, but the document text (a canvas texture) is softer at an angle, shadows from the spotlight were barely visible under SwiftShader, and the paper looked over‑lit until I tuned the light. A first attempt also had the lower half of the document sinking into the desk (z‑fighting) until I lifted it. It reads like a product mockup, so it needs art direction per shot.
- **CSS 3D: the sweet spot.** It gives the same tilted‑document dolly, with crisp DOM text, box‑shadow depth and real perspective, at 11 fps. One limit: a round "pin" laid flat on the desk plane gets squashed by perspective, so upright objects need to be counter‑rotated (`rotateX(-angle)`) or drawn as 2D sprites.

---

## 5. Recommendation: stack and settings

**Stack:** Remotion **4.0.549 pinned** (`package-lock.json` committed) + React 19.2 + DOM/SVG/CSS for all Case File components. CSS 3D transforms for the desk / document‑tilt / parallax shots. `@remotion/three` + three 0.187 + R3F 9.8.2 **only** for hero shots that CSS can't do: an extruded money‑flow map or globe, at most ~1.5 min per episode. ffmpeg handles concat, audio mux (voice + music, loudness to –14 LUFS as in the style file), the upload encode and QA. Pillow is used only for thumbnails.

**Settings:**
- Run `npx remotion bundle src/index.ts --out-dir=build` once per episode version, then render from `build/`. This saves ~11 s per chunk, and ~60 s when bundling is cold.
- Use `--concurrency=2` for 2D/CSS chunks. Use `--gl=swangle --concurrency=1` for three.js chunks, rendered as their own chunks so a SwiftShader problem can't kill a 2D chapter.
- Use **chunks of ~1 min** (`--frames=a-b`) written to `chNN_partMM.mp4`. Skip any chunk file that already exists (resume), log each finished chunk to `PROGRESS.md`, then `ffmpeg -f concat -safe 0 -i list.txt -c copy video.mp4`, and mux audio after that.
- Keep the defaults: JPEG frames and H.264 CRF 18 (2.2 Mb/s on the test scene). Re‑encode for upload as the Terra Told runbook does.
- **Camera discipline (a speed and readability rule):** no constant whole‑frame zoom/drift. Move the camera only on transition and establishing shots, and drift the *background* layer instead of the whole frame while text is on screen. This alone takes ~35% off render time.
- Load fonts locally with `staticFile` + `FontFace` + `delayRender`, so a render needs no network.
- Render only when no other heavy job is running in the sandbox. Two jobs on 2 cores roughly halve throughput.

---

## 6. Risks and how to handle them

| Risk | What I saw | Mitigation |
|---|---|---|
| **Sandbox reset wipes system packages** | Uptime was 41 min when I started, so the box had reset. `/usr/bin/chromium`, which Terra Told's renderer depended on, **is gone**. `~/.npm` (320 MB) sits on the root overlay and is lost on reset. | Keep everything on /workspace. Remotion's Chrome lives in `node_modules/.remotion/` **inside the project folder**, so it survives. |
| **Reinstall time if node_modules is lost** | `npm install` 73 s + Chrome download ~45 s + bundle 11 s ≈ **2–2.5 min** cold. | Commit `package-lock.json` and use `npm ci`. Optionally keep a `node_modules.tar.zst` snapshot on /workspace for an offline restore. Pre‑flight check at the start of every render run: `npx remotion versions` + one still. |
| **Render killed mid‑episode** (reset, timeout, OOM) | — | 1‑min chunks, resume by skipping existing chunk files, `PROGRESS.md`. A lost chunk costs ~2 min, not the episode. |
| **Root disk is small** | `/` is 6.3 GB with 2.3 GB free. | Write node_modules, frames, chunks and temp files under /workspace. If Remotion's temp files fill `/tmp`, point them elsewhere (Remotion documents a temporary‑directory option; not tested here). |
| **SwiftShader/ANGLE memory leaks** | None seen in 300‑frame runs (1.45 GB peak). Remotion's docs warn about leaks on long `angle` renders. | Keep three.js chunks short (≤ 1 min), concurrency 1. |
| **Scenes slower than the test** | Dense frames and whole‑frame transforms slow renders. Video layers and `filter: blur` weren't tested. | Run a 10‑s still/timing check of each new component before using it widely. Budget 1–1.5 h per episode and keep the 2‑episode buffer. |
| **arm64 box** | Remotion and Chrome are fine. | Before adding any npm package with native code, check it has a linux‑arm64 build. |
| **Licence drift** | 4.x is free for ≤3 people. 5.0 counts contractors and founders. | Stay pinned to 4.0.549. Re‑check headcount before upgrading. |
| **Two engines to maintain** (Remotion + Terra Told's old canvas/Playwright pipeline) | — | Use Remotion for the new channel only. Don't port Terra Told mid‑stream. |

---

## 7. Files
- Report: `/workspace/projects/0d24d0f1-af4d-4253-bb2c-bb4c3a66b522/research/19d-render-stack-test.md` (this file)
- Project: `/workspace/projects/0d24d0f1-af4d-4253-bb2c-bb4c3a66b522/work/render-test/` (`README.md`, `src/`, `public/fonts/`, `pil_casefile.py`, `mon.py`, `bench.jsonl`, `logs/`)
- MP4s (`work/render-test/out/`): `casefile_remotion.mp4` (main Remotion test), `casefile_pillow.mp4`, `three_c2.mp4` (three.js), `css3d_c2.mp4` (CSS 3D), `casefile_nocam.mp4`, `casefile_lite_noshadows.mp4`, `casefile_chunked_concat.mp4`, `casefile_long60s_c2.mp4` (timing only)
- Contact sheets: `work/render-test/render_test_contact.png`, `work/render-test/sheets/*.png`

## 8. Sources
- three.js licence: https://raw.githubusercontent.com/mrdoob/three.js/dev/LICENSE
- three.js docs index (ExtrudeGeometry, SVGLoader, CanvasTexture, SpotLightShadow): https://threejs.org/docs/
- @remotion/three: https://www.remotion.dev/docs/three ; `<ThreeCanvas>`: https://www.remotion.dev/docs/three-canvas
- GL backends / SwiftShader / leak warning: https://www.remotion.dev/docs/gl-options
- Remotion pricing: https://www.remotion.dev/docs/license/pricing ; 5.0 licence changes: https://www.remotion.dev/docs/license/5-0-changes
- npm registry (versions read 11 Dec 2026): remotion 4.0.549, @remotion/three 4.0.549, three 0.187.0, @react-three/fiber 9.8.2
