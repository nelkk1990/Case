# work/voice — local TTS bake-off (11 Dec 2026)

Supports `research/13-ai-voice.md`. Everything here was generated on Hark's sandbox (2 CPU, 7 GB RAM, no GPU), with other agents sharing the CPU at the same time, so timings are conservative.

## Scripts
- `coldopen.txt` — the 59-word Arup cold open used for every sample.
- `longform.txt` — a 278-word, ~1.5–2 min passage used for long-form stability checks.
- `t_kokoro.py`, `t_pocket.py`, `t_supertonic.py`, `t_kitten.py`, `t_soprano.py` — one generator per engine. Piper was run from its CLI (`piper -m <voice>.onnx --sentence-silence 0.3`).
- `t_long.py <pocket|supertonic|kokoro> <voice>` — long-form render, paragraph by paragraph with 0.55 s gaps.
- `t_qwen3_part.py` — Qwen3-TTS 0.6B attempt. **Did not finish**: loading the 2.4 GB checkpoint from network storage did not complete inside the 120 s tool window (twice). Not benchmarked.
- `measure.py`, `measure_long.py` — objective proxies: Whisper base.en word error rate (with digits normalised to words), F0 spread in semitones (a rough "is the pitch moving" proxy; octave errors inflate it), and words per minute.
- `master_vo.sh in.wav out.wav [tempo]` — the VO-stem mastering chain from the rulebook (48 kHz, HPF 70 Hz, −2 dB @250 Hz, +2 dB @3.5 kHz, de-ess, 2:1 comp, faint room tone, loudnorm −16 LUFS / −1.5 dBTP).

## Outputs
- `results_coldopen.csv` — one row per cold-open WAV (engine, licence, audio length, generation time, RTF, wpm, WER, "Arup" pronounced right, F0 spread).
- `metrics.json`, `metrics_long.json` — raw measurements incl. the Whisper transcripts.
- Cold-open WAVs: `kokoro_*`, `piper_*`, `pocket_*`, `supertonic3_*`, `kitten2mini_*`, `soprano11.wav`.
- Long-form WAVs: `long_pocket_george.wav`, `long_supertonic_M1.wav`, `long_kokoro_am_michael.wav`.
- Mastered demos: `coldopen_supertonic3_M1_mastered.wav`, `coldopen_pocket_george_mastered_t090.wav` (tempo 0.90), `long_supertonic_M1_mastered.wav`, `long_pocket_george_mastered_t088.wav` (tempo 0.88).

## Re-running
Model caches were deleted afterwards to keep the workspace small (3.1 GB). To re-run: `python3 -m venv /tmp/vv && . /tmp/vv/bin/activate && pip install kokoro-onnx piper-tts pocket-tts supertonic kittenml soprano-tts faster-whisper librosa jiwer soundfile` plus CPU torch (`pip install torch --index-url https://download.pytorch.org/whl/cpu`). Kokoro weights live at `/workspace/work/ep15/kokoro.onnx` + `voices.bin`. Piper voices: `rhasspy/piper-voices` en_US john/norman/joe/bryce medium. Watch the root disk (6.3 GB); point `HF_HOME` at workspace storage for big models.
