# Dark investigative music beds: shortlist (12 Dec 2026)

Source data: `music_analysis.json` / `music_analysis.csv` (made by `analyse_music.py` and `analyse_music2.py`), spectrograms in `spec/` (`sheet_spec_a.png`, `sheet_spec_b.png`).
Normalised files to use: `../norm/music/music_<site>_<slug>.wav` (−16 LUFS / −1 dBTP). Under VO, duck about 14–18 dB so the bed sits near −30 to −34 LUFS.

How I measured it: raw loudness and LRA from ffmpeg ebur128. Tempo from spectral-flux autocorrelation, 60–180 BPM (octave errors are possible on tracks with weak pulse, shown as low "pulse"). Darkness from the median spectral centroid and the share of energy below 250 Hz. "Voice band" is the energy share in 300–3400 Hz; lower is better because the bed fights the narrator less. Stationarity is the 10–90 percentile spread of 3-second loudness across the body of the track. Section changes come from novelty peaks. Loop points come from a 3-second, 32-band log-spectral sequence match at least 20 s apart (1.0 = identical). Vocals were checked with Silero VAD v5: no track has more than 0.09% frames above 0.5, the max p99 is 0.07, and the spectrograms show no vocal formants or vibrato. **No vocals in any of the 15 tracks.**
Caveat: mood notes come from the metrics, the spectrograms and the artists' own descriptions. Nobody has listened to these tracks yet. Give the shortlist one listening pass before the first episode.

## Shortlist (9)

| # | Track (artist) | Len | Tempo / pulse | Centroid · <250 Hz · voice band | Stationarity | Loop (corr, in→out s) | Mood / use |
|---|---|---|---|---|---|---|---|
| 1 | **Menacing Otherworld** (Ruskerdax, OGA) | 4:04 | ~66 BPM, slow throb | 90 Hz · 93% · 5% | 1.0 dB (very steady) | 0.995, 36.8→86.9 | Default bed under dense VO. A sub-heavy, near-static menace that leaves the voice band almost empty. Use for the explainer and timeline sections. |
| 2 | **The Creep** (Ruskerdax, OGA) | 4:34 | ~81 BPM pulse | 163 Hz · 77% · 20% | 2.7 dB | 0.966, 59.7→154.9 | Creeping tension with a steady pulse. Use for "following the money" and the scheme being built. |
| 3 | **The Stalker** (Ruskerdax, OGA; "dark electronic vibes") | 3:20 | ~89 BPM | 90 Hz · 90% · 7% | 3.8 dB (fades in) | 0.942, 34.1→55.5 | Dark electronic pursuit. Use for the investigation closing in, for OSINT/tracking sequences, and for "the net tightens". |
| 4 | **Omen** (Ruskerdax, OGA; NIN/horror-inspired) | 3:46 | ~99 BPM drive | 174 Hz · 85% · 9% | 1.8 dB | 0.965, 25.2→210.0 | The most driving track. Use for act-2 escalation, montage of victims or losses, and the run-up to the arrest. Loud master (−8.4 LUFS raw), so duck it hard. |
| 5 | **Pondering the Cosmos** (Ruskerdax, OGA; old-school synth) | 4:33 | ~78 BPM | 147 Hz · 84% · 10% | 9.7 dB (two sections) | 0.990, 45.7→70.3 | Cold, reflective dark sci-fi. Use for the cold open, "how the tech works" and the outro reflection. Use 0:19–2:45 (the plucked pulse enters about 2:45). |
| 6 | **Bleak Terminal** (Ruskerdax, OGA) | 1:52 | ~72 BPM | 192 Hz · 78% · 15% | 9.7 dB | 0.944, 33.4→90.1 | Bleak and digital. Use for terminal or screen-recording scenes and the aftermath or consequences. Short, so loop 33→90 s. |
| 7 | **Ghosts in the Machine** (Ruskerdax, OGA; Halloween ambient) | 4:24 | weak pulse | 94 Hz · 89% · 11% | 11.2 dB | 0.974, 194.3→228.7 | Haunted-network ambience for intros, chapter cards and "the hacker vanishes". Long, quiet fade-in (head −45 dB), so start at about 0:29. |
| 8 | **SomeWhere In The Dark** (HoliznaCC0, FMA) | 1:59 | ~103 BPM arp (weak) | 326 Hz · 75% · 21% | 1.0 dB | 0.880, 36.5→96.0 | Steady, dark arpeggiated bed for process explainers and data walk-throughs. It has the weakest loop match, so crossfade 1–2 s at the join. |
| 9 | **Creepy Piano 1** (HoliznaCC0, FMA) | 2:17 | ~86 BPM | 651 Hz · 3% · 96% | 3.4 dB | 0.991, 15.7→103.4 | Human-cost / victim-story cue. The piano sits right in the voice band, so use it in VO gaps and on emotional beats, or duck an extra 4–6 dB and cut 1–3 kHz by about 3 dB under speech. |

## Not shortlisted
- **Creepy Piano 3**: like #9 but less steady (5.1 dB spread, 15 dB dynamic range). Keep as an alternate piano sting.
- **Dangerous Voyage**: tempo reads as 152 BPM and busy. It feels like adventure, not investigation.
- **Somethings Out There**: strong melodic lead, raw −8.7 LUFS with LRA 11.6 and a 16 dB dynamic range. Too foreground for a bed. Could serve as a title or teaser cue.
- **Ancient Grudge**: fantasy/"something old" character, 9.6 dB spread, six section changes.
- **Approach**: 11 section changes in 5:21 (stop-start structure). The artist says it was inspired by the Brigador soundtrack, a small similarity/Content ID risk. Fine as an edited stinger, not as a bed.
- **We're Lost**: sparse, 29 dB dynamic range, weak pulse. It would duck badly under VO.

## Mix notes
- Rotate beds: no more than two per episode, and don't use the same bed in back-to-back episodes, so the channel doesn't sound like one loop.
- At the loop joins listed above, crossfade 0.5–1.5 s (equal power). Even the loop matches above 0.99 were found by matching the spectrum, not by checking the beat grid. Confirm by ear.
- All tracks are mastered dark (almost nothing above 4 kHz). The VO can keep its 3–8 kHz presence without EQ carving.
