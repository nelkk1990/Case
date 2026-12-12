# render-test — Case File render-stack benchmark (11 Dec 2026)

Write-up: `../../research/19d-render-stack-test.md`.

## Layout
- `package.json` / `package-lock.json` — pinned: remotion, @remotion/cli, @remotion/renderer, @remotion/three 4.0.549; react/react-dom 19.2.0; three 0.187.0; @react-three/fiber 9.8.2.
- `node_modules/` (580 MB, incl. Remotion's own Chrome Headless Shell 158.0.8127.2 in `node_modules/.remotion/`, 224 MB). Lives on /workspace, so it survives sandbox resets.
- `public/fonts/` — Anton, IBM Plex Mono (Regular/Medium), Inter variable (all OFL), loaded locally via `src/fonts.ts` (FontFace + delayRender, no network at render time).
- `src/CaseFile.tsx` — 15 s 1080p30 test scene (desk, Anton title, typed Plex Mono text, Loss Counter to $25,600,000, Red Flag pin drop + stamp, dotted cyan money line). Input props: `{"lite":true}` strips shadows; `{"nocam":true}` disables the whole-frame camera drift.
- `src/DeskThree.tsx` — @remotion/three tilted document + camera dolly (render with `--gl=swangle`).
- `src/DeskCSS3D.tsx` — same shot with CSS 3D transforms (no WebGL).
- `pil_casefile.py` — same scene in Pillow, raw frames piped to ffmpeg.
- `mon.py` — runs a command and records wall time + peak RSS of the process tree → `bench.jsonl`.
- `out/` — renders; `sheets/` + `render_test_contact.png` — contact sheets.

## Commands
```
npm ci                                   # ~75 s cold
npx remotion bundle src/index.ts --out-dir=build   # ~11 s
npx remotion render build CaseFile out/x.mp4 --concurrency=2
npx remotion render build CaseFile out/a.mp4 --concurrency=2 --frames=0-224   # chunk
npx remotion render build DeskThree out/t.mp4 --gl=swangle --concurrency=1
python3 pil_casefile.py out/p.mp4
```
Concat chunks: `ffmpeg -f concat -safe 0 -i chunks.txt -c copy out.mp4`.

Note: `out/casefile_long60s_c2.mp4` was rendered before the dotted-line clip fix; use them as timing benchmarks only. `out/casefile_remotion.mp4` is the corrected scene.
