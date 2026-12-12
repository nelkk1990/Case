# What this pipeline borrowed from the shared links (and what it did not)

Full notes: research/19a-remotion-ecosystem.md, 19b-agent-video-skills.md, 19c-curated-lists.md, 19d-render-stack-test.md.

## Used directly
- **Remotion 4.0.549 (pinned)** - the renderer for every shot. Free licence for teams of 3 or fewer.
- **Kokoro TTS (am_michael)** - local, free voice; the engine several of the shared agent repos use.
- **ffmpeg** - join, mix, two-pass loudnorm to -14 LUFS / -1.5 dBTP.

## Ideas ported (rewritten in our own scripts, nothing installed)
- **petergyang/video-explainer**: the automatic QA suite (motion-liveliness / static-frame check, black-frame check `blackdetect d=0.03 pix_th=0.08`, contact sheets, opening grid, scene-boundary frames), a "fresh eyes" reviewer pass, sound cues anchored to words, word alignment for timing.
- **cinematic-skill**: script -> beat table discipline with a linter (lines over 22 words, digits in spoken text, words both typed and spoken, time going backwards after the cold open); "never a stand-in face", "a recreation says recreation".
- **claude-animation-skills**: time-warp easing for camera moves.
- **vargHQ** iMessage logic, **promo-templates** chat pieces, **iart-ai** map/data ideas (MIT, adapted).
- **rea-video**: used only as a measuring idea (cuts per minute, shot-length histogram) to set pacing targets from rival videos.

## Deliberately NOT used
- Any `curl | bash` install script (several symlink themselves into every agent folder).
- HyperFrames (telemetry on by default).
- yt-dlp web-clip fetching (reused-content / copyright risk).
- The 60-75 s short-video pacing rules and per-line TTS calls (sound stitched on long-form).

## Why output quality differs (it is mostly process, not tools)
1. Real court documents rendered at 300 dpi as the visual spine (the "Evidence Room" spec, handbook section 7) instead of stock or generic AI images.
2. Script written to rules first (handbook section 5): cold open <=45 s, re-hook every 45-75 s, linter + 100-point rubric before any rendering.
3. One locked look: lit dark desk world, single amber accent, every shot moving, no static frame >2 s, 15-20 changes in the first minute, film grain/vignette.
4. Sound mixed by rule: music 24-30 dB under voice, deliberate silences, mastered loudness.
5. QA gates on every render (contact sheets, static/black-frame checks, phone-size label check, a separate reviewer pass) and re-render of failing shots only.
Give your other agent handbook/soft-heist-production-handbook.pdf plus this repo; tell it to follow the handbook's per-episode checklist (section 13) step by step and not skip the QA gates.
