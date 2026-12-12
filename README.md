# Soft Heist — channel production system

Production system for a faceless YouTube channel of **tech & cyber deception investigations**: named, court-documented cases (fraud, social engineering, insider schemes, scams) told as cinematic case files. This repo holds the research behind the format, the production handbook, the scripts, and the code that turns a script into narration timing, overlays, maps and a Remotion render.

It is a working repo, not a library. Paths inside some scripts still point at the original sandbox (`/workspace/...`); adjust them to your checkout.

## Folder map

```
research/            Strategy and evidence, numbered in the order it was written
  01–18              algorithm, niche, outliers, packaging, launch ops, competitors, demand,
                     legal/policy/sourcing, production style, monetisation, stress test,
                     AI voice, account isolation, names, teardowns, dossiers, ops plan
  19a–19d            Remotion ecosystem, agent video skills, render-stack benchmark
  20a–20d            retention science, visual teardown, audience voice, cinematic production
  21–25              pilot case (US v. Chapman): facts, brainstorm, kit, script, cold-open build
  26–27, autopsy/    why channels fail; audit of earlier channels (IDs redacted)
handbook/            The production handbook
  parts/*.md         source chapters (edit these)
  build.py           parts -> .md -> .html -> .pdf
  style.css, fonts/, img/
  soft-heist-production-handbook.{md,html,pdf}   built output
web/downloads/       Reference transcripts (.srt / .md) of competitor videos used in teardowns
work/                Code, data and working files
  pilot/rm/          Remotion project for the Chapman cold open
    src/             current composition (Pilot.tsx, Shots.tsx, kit.tsx, fonts.ts, Root.tsx)
    src_v1/          previous version, kept for comparison
    public/          fonts, court-exhibit stills (+ blurred plates), map plates + framing JSON
    render.sh, render_v2.sh, stills.mjs, remotion.config.ts, tsconfig.json, package.json
  pilot/             everything around the render: vo/ and v2/vo/ (Kokoro TTS + word marks),
                     audio/ (cue sheets + mix.py), geo/ (Natural Earth map generator),
                     recon.py, finish.sh (mastering), qa/ (static checks + contact sheets),
                     ai/ depth/ plates/ (generated plates and depth tests), logs/
  scriptcraft/       script_lint.py, tts_prep_kokoro.py, render_kokoro.py, kokoro_lexicon.json,
                     tts_prep.py (Gemini variant), stats; chapman/ holds full_script.md,
                     the three cold-open variants (co_A/B/C), lint reports, timing and WER checks
  kit/               overlays/ (gen_overlays.py, fx.py), composite/, upscale/ (bench + scripts),
                     sound/ (catalog.csv, manifests, normalize.py, verification, brand SFX
                     generator, analysis/music_shortlist.md, licences/ = licence page snapshots)
  sources/chapman/   SOURCE_LOG.md, court filings (docket/, exhibits/, related/: PDFs + text
                     extracts; US federal court records, public domain), DOJ press releases (web/)
  voice/             TTS bake-off scripts and metrics (Kokoro, Kitten, Pocket, Qwen3, Soprano, Supertonic)
  render-test/, 19a-bench/, cinematic-test/   render-stack benchmarks (Remotion vs Pillow vs three.js, parallax)
  yt/, packaging/, teardown/, teardowns/, growth22c/, caseb/, brainstorm/, names/, legal/, policy22e/
                     research data: channel/video metadata pulls, outlier scoring, case pipeline,
                     policy text extracts, name checks
```

## Rebuild the handbook

Needs Python 3, `pandoc` and `weasyprint`.

```bash
pip install weasyprint
python3 handbook/build.py      # writes .md, .html and .pdf next to build.py
```

Edit `handbook/parts/*.md`, never the built `.md`. Fonts (Anton, IBM Plex Mono, Inter) are under the SIL Open Font License 1.1, which allows redistribution.

## Remotion: install and render

Remotion is pinned to **4.0.549**. Use Node 20+ and ffmpeg.

```bash
cd work/pilot/rm
npm install --save-exact remotion@4.0.549 @remotion/cli@4.0.549 @remotion/renderer@4.0.549 \
  react@19 react-dom@19 typescript
npx remotion browser ensure                      # downloads Chrome Headless Shell
npx remotion studio src/index.ts                 # preview
npx remotion bundle src/index.ts --out-dir build # bundle once
./render_v2.sh                                   # chunked render: 300-frame chunks, 2 workers, CRF 12,
                                                 # stream-copy concat -> out_v2/pilot_raw.mp4
```

Then mix and master with `work/pilot/v2/mix_v2.py` and `work/pilot/v2/finish_v2.sh` (see research/24 and research/19d for the settings and why). `stills.mjs` renders review stills; `work/pilot/qa/` holds the static checks used before sign-off.

Remotion is free for individuals and companies of up to three people; larger teams need a company licence (remotion.dev/license).

## Script linter and Kokoro voice step

```bash
# 1. Lint a script (line-level QA from research/22d §5)
python3 work/scriptcraft/script_lint.py work/scriptcraft/chapman/full_script.md --wpm 155

# 2. Turn the linted script into per-chapter Kokoro parts (pauses, speeds, lexicon respellings)
python3 work/scriptcraft/tts_prep_kokoro.py work/scriptcraft/chapman/full_script.md \
  --out parts.json --voice am_michael --base-speed 1.04

# 3. Render narration (one WAV per chapter + word marks)
pip install kokoro-onnx soundfile numpy
python3 work/scriptcraft/render_kokoro.py parts.json --outdir vo_out
```

`render_kokoro.py` expects `kokoro.onnx` and `voices.bin` (Kokoro-82M ONNX, Apache-2.0) from the kokoro-onnx releases; set the model path at the top of the file. `tts_prep_kokoro.py` refuses to export if a digit, symbol or unknown tag would reach the voice; fix the script, don't bypass it.

## Deliberately left out

| Left out | Why |
|---|---|
| Rendered video (`.mp4`, `.mov`, …) | Large, rebuildable from source, and finished episodes belong on the channel, not in git |
| All audio (`.wav`, `.mp3`, `.ogg`, …) | Licence terms: several music/SFX sources (notably Mixkit) forbid redistributing the raw files, even privately. `work/kit/sound/catalog.csv`, the manifests and `licences/` record what each file is and where to re-download it |
| Model weights (`.onnx`, `.pth`, `.bin`, HF caches) | Large and published by their authors; download them |
| `node_modules`, Remotion `build/` bundles, Chrome binaries, Python venvs, caches | Reinstallable |
| Cloned third-party repos | Their own upstreams |
| Competitor thumbnails and storyboard frames | Third-party copyrighted images; the notes and metadata from them are kept |
| PDF page renders, raw scraped HTML, third-party papers | Rebuildable or not ours to redistribute; text extracts are kept |
| Any file over 10 MB, images over 2 MB | Repo size |
| Account details and the owner's other channel IDs | Privacy; replaced with `[owner-account]` / `[redacted]` |
