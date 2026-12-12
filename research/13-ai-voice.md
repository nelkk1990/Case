# 13 — AI narration: policy evidence, every option compared, local tests, and the voice rulebook
### Faceless "tech & cyber deception investigations" channel · tier‑1 viewers · 14–20 min episodes · owner will not narrate

*Researched and written 11 Dec 2026 (AEDT). Builds on `10-production-style.md` §4 (narration) and `06-terra-told-postmortem.md` (RC9 "flat synthetic voice", rule 13). Sources were opened before quoting and are listed in §11. **[judgment]** marks my recommendation rather than something a source states. Prices are USD list prices as published on the dates shown; multiply by roughly 1.5 for A$ (exchange rate not checked today). Nothing was signed up for and no card was entered.*

---

## 0. Decisions at a glance

| Question | Answer |
|---|---|
| Will an AI voice get the channel demonetised? | **Not by itself.** No YouTube policy names AI voices, TTS or narration as a reason to refuse monetisation, and YouTube staff have said so repeatedly (2024, Jul 2025, Feb 2026, Jul 2026). In the Nov–Dec 2026 wave, TeamYouTube's ~265 public replies cited "generic or repetitive" and "unsatisfying or off‑putting" content, never the voice, and hand‑made channels were hit too. **The risk is the channel feeling templated, not the voice.** |
| Does an AI voice cost views? | **It can, through viewers, not the algorithm.** A June 2026 study of YouTube found an "AI" callout appearing in top comments cuts views ~10% on average (worst on small channels); in an experiment, labelling a video as AI cut the chance of it being chosen by 23% and an AI callout during viewing cut watch time 14%. So the target is a voice nobody calls out, not "a voice that's allowed". |
| **Primary voice** | **Google Gemini 3.8 Flash TTS** (Gemini API / AI Studio), **one fixed studio voice + a fixed "narrator bible" style prompt**, directed per paragraph with style notes, `<breath>`/`<short pause>` tags and IPA for names. #8 of 109 on the Artificial Analysis blind‑vote arena (Elo 1284, 9 Dec 2026), far above Chirp 3 HD (1062) and Kokoro (1058). **Cost: free tier** (Google account only, no card; ~10 requests/day reported) for the pilot; **paid ≈ US$0.30 per 15‑min episode incl. retakes through 31 Dec 2026, ≈ US$0.61 from 1 Jan 2027** ⚠ (needs a Cloud billing account + card; owner approval) |
| **Backup voice** | **Fish Audio S3 Pro** via pay‑as‑you‑go API (Elo 1334, statistically level with ElevenLabs v4 at 1338) at **≈ US$0.32/episode** ⚠ (paid credit needed; the free model is non‑commercial). Used only if Gemini becomes unavailable or fails the blind test, and switched at a season boundary, never mid‑series. |
| Premium upgrade (only if a blind test says so) | **ElevenLabs v4** (Elo 1338). Creator **US$22/mo** ⚠ = 121K credits ≈ 5–6 episodes/month with retakes; more episodes need extra credits or Pro (US$99). Commercial licence from Starter (US$6) up; the free plan is non‑commercial. |
| $0, offline, no‑account fallback / scratch voice | **Supertonic 3 (voice M1)** or **Kyutai Pocket TTS (voice "george")**, both tested here on CPU. Clean and stable, but a clear step below the cloud models. Use for **animatic timing and emergencies only**. Pocket replaces Kokoro as the scratch voice (fastest: 0.33× real time). |
| Ruled out | OpenAI TTS (all speech models **shut down 6 Jan 2027**, and its policy requires telling listeners the voice is AI), **Hume Octave (shut down 13 Nov 2026)**, **PlayHT (shut down 2025)**, Fish/F5/XTTS/VibeVoice open weights (non‑commercial or research‑only), Piper (robotic; best voices non‑commercial), Chatterbox (archived Aug 2026, 7.5 GB RAM on CPU), Orpheus/Dia/Sesame CSM/Qwen3‑TTS (GPU‑class on our 2‑CPU box; Orpheus and CSM also carry the Llama licence and gated downloads) |
| Change to `10-production-style.md` | Its fallback "Chirp 3 HD" should be **replaced by Gemini 3.8 Flash TTS**: in blind votes Chirp 3 HD (1062) is no better than the Kokoro voice blamed for Terra Told's drop‑off (1058). |

**What needs the owner:** (1) a yes to the voice shortlist blind test (§7, ~10 minutes of listening); (2) approval for a Google Cloud billing account only if/when the free tier's ~10 requests/day becomes the bottleneck (≈ US$3–6/month at 2 episodes a week); (3) nothing else costs money unless the blind test favours Fish or ElevenLabs.

---

## 1. Evidence: do AI‑voiced faceless documentary channels get demonetised or suppressed in 2026?

### 1.1 What YouTube's own pages say (read 11 Dec 2026)

**Monetisation policy (support.google.com/youtube/answer/1311392).** The July 2025 "inauthentic content" rename is now three headings (rolled out 16 Jul 2026):
- *Generic or Repetitive Content*: "content that looks like it's made with a template, or that may feel repetitive to viewers after watching several videos in a row from the same channel." Not allowed includes "AI‑generated content made with generic or unoriginal templates giving the impression of mass production without adding the creator's original, authentic insights or perspective." Allowed: "Same intro and outro for your videos, but the bulk of your content is different" and "a series… in which each video has a distinct storyline, focus, or concept."
- *Unsatisfying or Off‑putting Content*: "relies heavily on emotionally manipulative formulas, mimics existing formats or stories to a degree that the videos feel interchangeable, or appears designed to shock or surprise viewers for the sole purpose of getting views." Allowed: "Content that utilizes creative tools to assist in delivering a unique, well‑researched, or creative narrative."
- *AI Personas Related to Sensitive Topics*: channels "that use AI‑generated personas to deliver information on sensitive topics… any content that presents itself as a human expert providing advice… health, legal issues, finances, or politics."
- Reused content (unchanged): not allowed includes "Content that exclusively features readings of other materials you did not originally create, like text from websites or news feeds."
- The words "voice", "narrator", "text‑to‑speech" and "synthetic" do not appear as reasons for refusal. Voiceover appears once, as an **allowed** reuse example.

**Disclosure (support.google.com/youtube/answer/14328491).** Disclosure is required for realistic content that "makes a real person appear to say or do something they didn't do", "alters footage of a real event or place", "generates a realistic scene that didn't actually occur", or AI music. Not required for "Cloning one's own voice to create voice overs or dubs" or "production assistance… script, thumbnail, title". "Labels may appear in the expanded description for non‑music AI‑generated audio." "Disclosing AI content alone won't limit a video's audience or impact its eligibility to earn money." Since May 2026 YouTube "may automatically apply an AI label" for content with C2PA metadata or that "our internal systems detect"; C2PA‑based labels cannot be removed. YouTube also runs a public checker for Google **SynthID** watermarks and C2PA (youtube.com/verify-ai).

### 1.2 What YouTube staff have said

| When | Who | Quote / gist |
|---|---|---|
| Apr 2024 | Rob, TeamYouTube (Reused Content FAQ) | Using AI "to create a voiceover" will "Not necessarily" get you suspended; channels using AI "can still be eligible for monetization" if content is "clearly original". |
| 10 Jul 2025 | Sarah, TeamYouTube; Rene Ritchie video | "We welcome creators using AI tools to enhance their storytelling, and channels that use AI in their content remain eligible to monetize." Examples of mass‑produced: "narrated stories with only superficial differences between them"; "slideshows that all have the same narration". |
| 16 Feb 2026 | YouTube insider interview ("If I make a video with some AI B‑roll and an AI voice, is that monetizable?") | "those policies apply whether like you shoot it with a camera… whether you use AI… it's not the tool that's important, it's the quality of the work." |
| 16–20 Jul 2026 | Matt Halprin, VP Trust & Safety (Creator Insider; TechCrunch) | "no change in our underlying policy"; repetitive content "can be easily made with AI, CGI, or templates, with little variation from video to video"; AI personas on finance/legal/health can't monetise. |
| 20 Nov–3 Dec 2026 | TeamYouTube replies on X | "Generic or Repetitive Content refers to content that looks like it's made with a template…"; "reviews are done internally". A reply on reinstatement apologised to Brad Smith, a creator with ALS who narrates with an AI clone of his own voice. |

### 1.3 The late‑Nov 2026 demonetisation wave: what it actually hit

- **Cliptude tally** (65 public TeamYouTube replies, 20–24 Nov): generic/repetitive **33**, unsatisfying/off‑putting **~25**, reused **2**, mass‑produced inauthentic **1**, reinstated **1**. Hit channels included a hand‑drawn‑maps history channel (GeoHistories, 189K), a team of human animators (The Scribble Scholar), and a 30‑person film studio (Lumz Cinema, later reinstated). Network operator @wannercashcow reported 14 channels made with one automated engine demonetised in a day and ~320 automated channels unlinked.
- **r/aitubers analysis** (265 replies to 260 creators, 20 Nov–3 Dec): "Repetitive content: 138 · Unsatisfying or off‑putting: 109 · Reused: 14 · Mass‑produced: 8". 15 channels publicly reinstated, including **The Resurrectionists** (235K, faceless folklore docs "researched by one person"), **Apex Psychology** (160K, faceless), **Lazarus Films** (AI creature films) and Brad Smith. A hand‑made Star Trek channel's appeal was rejected. Conclusion in the post: "The bigger risk appears to be making videos that feel interchangeable, rather than simply using AI or running a faceless channel."
- **Earlier case: Sleepy Time Historian** (175K, AI sleep history, demonetised for inauthentic content in late 2025, readmitted 8 Aug 2026). The owner kept the AI voice and changed four things: no repeated topics/near‑duplicate titles; slideshows replaced by "motion graphics, on‑screen text, and real stock footage"; thumbnails varied so the channel page doesn't look like one template; dropped the fixed schedule and added regular personal channel updates. His conclusion: YouTube "penalizes channels that appear fully automated, with no human involvement."
- **What Cliptude advises** (a vendor, so treat as opinion): its list of "generic" signs includes "The same voice, music bed, transitions and pacing on every upload" and it suggests "Add a person: a short host intro, a real voice…". **[judgment]** That conflicts with how every human‑hosted channel works (same voice every episode). The policy text targets interchangeable *substance*. Our answer: one fixed voice as the "host", but the *performance* (direction, pace, emotion) and the *story structure* vary per case (§5–6).

### 1.4 Viewer reaction (the real risk)

| Evidence | Finding | Weight |
|---|---|---|
| Fong, Lam & Natan, SSRN 6885980 (Jun 2026): YouTube videos + comments, plus a controlled experiment | When an AI mention first appears in a video's top comments, **views fall 10%** on average, concentrated in **smaller channels**. Labelling a video as AI **cut selection 23%**; an AI callout during viewing **cut watch time 14%** and willingness to watch more from the creator. | Strong (academic, causal design). Applies to "AI" generally, not voice specifically |
| AIR Media‑Tech dubbing tests (Sep 2026) | YouTube auto‑dub AI tracks held viewers **4–10× less** than human‑dubbed tracks of the same videos (e.g. 1:22 vs 5:19 AVD). | Real data, but auto‑dub is machine translation + stock voice with no direction, not a directed narrator |
| Crowd React Media radio panel (Jul 2026) | Clips rated similarly blind; after the reveal, 20% of AI‑voice listeners felt worse about what they'd heard (4% for human). | Survey, radio context |
| TechSmith training‑video study (Oct 2026) | Quiz recall was highest with a **high‑quality AI voice** (71%) and *lowest* with a high‑quality human voice (61%). | Learning, not YouTube retention |
| r/aitubers thread (Nov 2026) | Creators report AI‑voiced long‑forms at 1.2–1.4M views with no comments about the voice; the recurring advice: "it's a script written for a human voice", "stock voices everyone has heard a thousand times… people spot those in two seconds", "if the creator can't be bothered to fix minor mispronunciations then I am out", "stick with one voice per channel; a switch gets noticed more than the voice itself". | Anecdotal but consistent |
| provenstartups.com (Sep 2026) | A kids'‑gaming operator ($330K lifetime) believes YouTube links the **same recognisable ElevenLabs stock voice across many channels**; advice: don't use the default voices everyone uses. | Anecdote; plausible given "generic template" wording |

### 1.5 Successful AI‑voiced documentary channels, and what they do

| Channel | Voice | Status / scale | What they do that matters |
|---|---|---|---|
| **Boring History** and sister channels (Adavia Davis; Fortune, Jan 2026) | ElevenLabs, calm British narrator | Network $40–60K/month | Very long "history to sleep to" videos via an automated pipeline. **Caution:** this exact sleep‑history genre was a demonetisation target in late 2025, and his peer channel below lost monetisation. Not our model |
| **Sleepy Time Historian** | AI voice (designed "British documentary narrator") | Demonetised → readmitted Aug 2026; ~$21K/month incl. Spotify | Research mode with sources in the description, varied topics, motion graphics instead of slideshows, varied thumbnails, personal channel updates |
| **The Resurrectionists** (235K) | Faceless (voice type not stated) | Demonetised for "repetitive", reinstated ~1 month later | One person researches each folklore case; each episode a different story |
| **Barely Sociable** (1.38M, from `10`) | Human, "a voice like hot butter" | Thriving | Proves faceless evidence‑trail docs work; the bar for our voice |
| **Blackfiles** (469K, our direct competitor, from `07`/`10`) | Directed AI voice: its production company says narration "goes through direction passes: pacing for tension, emphasis on the load‑bearing sentence, pauses before reveals, retakes when a line lands wrong" (Sentris Media Group) | vidIQ showed **"Not monetized"** in Dec 2026 (cause unknown) | Shows that a well‑directed AI voice is not enough if the channel runs 3 uploads/week on one 3D template. Their voice process is still the right one to copy |

**Verdict [judgment].** An AI narrator is compatible with YouTube monetisation in Dec 2026 when (a) each episode is a distinct, researched, sourced story (our "Case File" format is built for this), (b) the narrator never poses as a human expert giving financial advice, and (c) the voice is good enough that viewers don't call it out. Our controllable risks are therefore **voice quality and direction** (to avoid the 10–23% viewer penalty) and **channel‑level sameness** (handled in `10` §9). The voice choice below optimises for blind‑test naturalness first, then cost.

---

## 2. Every option compared (Dec 2026)

**How to read the quality column.** "AA Elo" = Artificial Analysis Speech Arena, blind pairwise votes on each provider's own voices, snapshot 9 Dec 2026 (109 models; via the garo‑pro/aa‑leaderboards mirror of AA's data API). Gaps under ~25 points are within the confidence intervals. TTS Arena V2 (Hugging Face) uses a different scale (centred on 1500) and is quoted separately where useful. **Cost/episode** assumes a 15‑min episode ≈ 2,325 words ≈ 14,000 characters ≈ 900 s audio, ×1.5 for retakes (21K characters / 1,350 s).

### 2.1 Cloud APIs

| Option | AA Elo (rank /109) | Long‑form stability | Prosody / emotion control | Licence for monetised YouTube | Price → per episode | Status / notes |
|---|---|---|---|---|---|---|
| **Qwen‑Audio‑3.1‑TTS‑Plus** (Alibaba) | **1352 (#1)** | Not documented by us | Not checked | Alibaba Cloud Model Studio terms (not checked) | ~$19.3/M chars (third‑party list) → ~$0.41 | Newest #1; not evaluated further (account on Alibaba Cloud International, terms unchecked) |
| **ElevenLabs Eleven v4** / v4 Turbo | **1338 / 1343 (#3 / #2)** | Up to 10,000 chars per generation in the web app; Studio for long projects | Strong: tags and expressive v3/v4 models; voice design; Professional Voice Clone from Creator | Free plan: non‑commercial (+ attribution) → **unusable**. **Starter $6+ includes "Commercial License"** | Starter $6/mo 30K credits (~1.4 ep); **Creator $22/mo 121K (~5.7 ep)**; Pro $99 600K. API: v4 ~$80/M chars (third‑party) → ~$1.70 | Best‑known, most‑heard stock voices: use a designed/custom voice, not a library favourite |
| **Fish Audio S3 Pro** | **1334 (#4)** | "Steady delivery and accurate pronunciation of names and numbers" (model card, 2 Dec 2026) | `[bracket]` natural‑language directions, scoped tags | Terms: "if you are a user of Paid Services, you are licensed to use the Services for commercial uses"; **free plan and `s3-pro-free` are personal/testing only** | **$15/M UTF‑8 bytes → ~$0.32**; API pay‑as‑you‑go, no subscription | Released 2 Dec 2026. Terms allow training on your content |
| Cartesia Sonic 3.6 | 1294 (#7) | Built for real‑time agents | Emotion controls | Commercial licence from Pro ($5/mo); free plan non‑commercial | Pro $5 = 100K credits (~4.7 ep); overage $38–65/M → ~$0.80–1.40 | Agent‑oriented; trains on content unless you opt out |
| **Google Gemini 3.8 Flash TTS** (Preview) | **1284 (#8)** | Google positions it for "long‑form audio generation that holds a steady voice" | **Best direction tooling we found:** per‑part `style` field, inline `<breath>` `<sigh>` `<short pause>` `<long pause>` tags, CAPS/punctuation, `/IPA/` pronunciation, 30 studio voices + 2,000+ library voices, Voice Design from a text prompt | Gemini API terms: "Google won't claim ownership over that content"; for "professional or business purposes"; 18+; free‑tier inputs/outputs may be reviewed and used to improve Google products; every clip carries an imperceptible **SynthID** watermark | **Free tier: $0** (reported 3 RPM / 10K TPM / 10 requests/day since 3 Nov 2026). Paid: $0.50/M text + **$9/M audio tokens (25 tokens/s) → ~$0.30 through 31 Dec 2026; $18/M → ~$0.61 from 1 Jan 2027**; Batch −50% | Preview model: pin the version and keep reference renders. Also on Google Cloud TTS (no free tier there) |
| Gemini 3.8 Flash‑Lite TTS | 1269 (#12) | — | Same syntax | Same | $6/M audio → ~$0.20 (Dec) / ~$0.41 (2027) | Cheaper sibling; no free‑tier difference |
| MiniMax Speech 2.8 HD / Speech‑02‑HD | 1172 / 1103 on AA; **#1 on TTS Arena V2 (1584)** | — | Emotion presets | App terms reportedly say personal/non‑commercial; API terms not checked | Not verified | Two arenas disagree; not pursued |
| Microsoft Azure HD 2.5 / Neural | 1155 / 1033 | 10 min audio per request | Full SSML (styles, rate, pitch, emphasis) | Commercial API | Neural $15/M (0.5M chars/month free, F0) → $0 within free; HD $22/M → ~$0.46 | Free tier is Neural only (Elo 1033) |
| Google Chirp 3 HD | **1062** | — | Limited | Commercial API | 1M chars/month free, then $30/M → **$0** (billing account required) | **No better than Kokoro (1058) in blind votes**, so dropped as our fallback |
| Amazon Polly Generative / Long‑Form | 1062 / 1028 | Long‑Form engine exists | SSML subset | Commercial API | Generative $30/M (100K chars/month free for 12 months) → ~$0.63; Long‑Form $100/M | Middling quality |
| OpenAI gpt‑4o‑mini‑tts | ~1183 (Design Arena); tts‑1‑hd 1108 on AA | Max 2,000 input tokens per request | `instructions` field | **Usage policy requires "a clear disclosure to end users that the TTS voice they are hearing is AI‑generated"** | ~$0.0144/min → ~$0.32 | **Deprecated: shuts down 6 Jan 2027** → excluded |
| Hume Octave / Octave 2 | 1038 / 1058 | — | Emotion‑led | — | — | **Shut down 13 Nov 2026** (6 weeks' notice, account voices deleted) → excluded, and a warning about vendor risk |
| PlayHT | — | — | — | — | — | **Shut down** (acquired by Meta Jul 2025; service closed by end 2025) |

### 2.2 Open models (free, self‑hosted)

| Model | Licence (weights) | CPU on our box? | Quality signal | Verdict |
|---|---|---|---|---|
| **Kyutai Pocket TTS** (100M, Jan 2026; v4.0) | MIT code, **CC‑BY‑4.0** weights; preset voices CC‑BY‑4.0 (VCTK, Alba) or **CC0** (LibriVox voices Peter Yearsley, Stuart Bell…); Cosette/Jean are **CC BY‑NC → avoid**. Prohibited: impersonation/cloning without consent, presenting output as genuine recordings | ✅ **Tested: 0.33–0.36× real time** | Not on AA; our WER 1.7% | **Scratch/animatic voice; emergency fallback**. Credit Kyutai + recording source |
| **Supertonic 3** (99M) | MIT code, **OpenRAIL‑M** weights: commercial OK, but restriction (e) forbids disseminating content "without expressly and intelligibly disclaiming that the information and/or content is machine generated", plus no impersonation | ✅ **Tested: 0.38–0.40×** | erogol CPU bench: UTMOS 4.47, WER 3.3%; our WER 0–3.3% | **Emergency fallback**; requires a "synthetic voice" line in the description |
| **Kokoro‑82M** (Terra Told's voice) | Apache‑2.0 | ✅ Tested: 0.53–0.61× | **AA 1058** | Retire as the channel voice (RC9) |
| Kitten TTS 2 Mini (82M) | Apache‑2.0 (Kitten TTS 2 1.7B is a different, revenue‑capped licence) | ✅ Tested: ~0.50× | erogol: UTMOS 4.45 | Character‑y presets (e.g. "Rumbling blues musician"); none suits a narrator; mispronounced "Arup" in all 9 |
| Soprano 1.1 (80M) | Apache‑2.0 | ✅ Tested: 0.40× | Single voice | Fast, one fixed voice; read "15/200/25" as digits fine; worth a listen only |
| Piper | GPL‑3 engine; **voice data licence varies**: Ryan (CC BY‑NC‑SA), Alan (all rights reserved), HFC (BY‑NC‑SA), Lessac (Blizzard research licence) are out; John/Norman/Bryce (public domain) and Joe (CC0) are usable | ✅ Tested: **0.07×** (fastest) | Highest WER (6.7–10%), mangled "Hong Kong" (Joe/Norman) | Too robotic for narration |
| Qwen3‑TTS 0.6B / 1.7B | Apache‑2.0 | ⚠ Tried; checkpoint load did not finish in 120 s; published CPU speed 1.5–4× slower than real time | Voice design by text | Not practical here |
| Chatterbox / Turbo | MIT, **archived Aug 2026**, watermark on every file | ✗ Picovoice measured 7.5 GB peak RAM, 13 cores for real time | AA 1022 | Exclude |
| Orpheus 3B | Apache tag on a Llama 3.2 fine‑tune → **Llama 3.2 Community Licence also applies**; gated | ✗ 3B on 2 CPUs is far below real time [judgment] | — | Exclude |
| Dia 1.6B / Dia2 | Apache‑2.0 | ✗ GPU‑tested only; Dia2 max 2 min per generation, voice changes per run without a prefix | — | Exclude |
| Sesame CSM‑1B | Apache‑2.0 but **needs gated Llama‑3.2‑1B** (sign‑up), CUDA | ✗ | — | Exclude |
| NeuTTS Air | Apache‑2.0, watermark, gated | Possible (GGUF) | AA "Neuphonic TTS" 942 | Not worth it |
| Fish Speech / OpenAudio S1‑mini, F5‑TTS, XTTS‑v2, VibeVoice | Non‑commercial / research‑only | — | — | Exclude (licence) |

---

## 3. Sandbox test (task 3): same cold open on every free, commercially licensed, CPU‑runnable model

**Cold open used (59 words, all facts from Hong Kong police statements and Arup's own confirmation):**
> January 2024. A finance worker in Arup's Hong Kong office joins a video call with the company's chief financial officer. The faces are familiar. So are the voices. Then the instructions come: fifteen transfers, two hundred million Hong Kong dollars, about twenty‑five million US. The money goes out. There's just one problem. Nobody else on that call was real.

**Method.** Each engine generated the text sentence‑by‑sentence (or whole, where the engine chunks itself) on the 2‑CPU sandbox. Measured: generation time and real‑time factor (RTF = seconds of compute per second of audio; lower is faster), speaking rate, Whisper base.en word error rate after normalising digits to words (intelligibility), whether "Arup" was heard as "Arup", and F0 spread in semitones (a rough "is the pitch moving" proxy; octave errors inflate it). **These are proxies. Nobody has listened yet; the ear test in §7 decides.** Other agents shared the CPU during the runs, so speeds are conservative.

| Engine · voice | Audio (s) | Gen (s) | RTF | wpm | WER | "Arup" | F0 spread | Notes |
|---|---|---|---|---|---|---|---|---|
| **Supertonic 3 · M1** | 27.0 | 10.5 | 0.39 | 131 | **0.0%** | ✅ | 4.1 | 44.1 kHz output; best overall proxies |
| Supertonic 3 · M2 / M4 | 26.6 / 25.6 | 10.4 / 9.8 | 0.39 / 0.38 | 133 / 138 | 0.0% | ✅ | 2.8 / 3.7 | |
| Supertonic 3 · M3 / M5 / F1 | 22.7–27.0 | 8.8–10.9 | 0.38–0.40 | 131–156 | 3.3% | ✗ | 2.4–4.7 | |
| **Pocket TTS · george** | 20.9 | 7.1 | 0.34 | 170 | 1.7% | ✗ ("Arab's") | 2.8 | Fast talker; slow 0.88–0.90× in mastering |
| Pocket TTS · peter_yearsley (CC0) | 25.2 | 8.4 | 0.33 | 140 | 1.7% | ✗ | 8.8* | *Likely pitch‑tracker octave errors |
| Pocket TTS · stuart_bell (CC0) / paul / michael / alba | 21.8–27.4 | 7.1–9.6 | 0.34–0.36 | 129–178 | 1.7% | ✗ | 3.0–7.9 | |
| Soprano 1.1 (single voice) | 19.6 | 7.8 | 0.40 | 181 | **0.0%** | ✅ | 3.9 | Too fast for docs without slowing |
| Kokoro · am_michael / am_fenrir / af_heart | 24.8–28.8 | 14.8–17.7 | 0.59–0.61 | 123–143 | 1.7% | ✗ | 2.9–4.8 | The Terra Told family |
| Kokoro · bm_george / bm_fable (British) | 30.3 | 16.0–16.9 | 0.53–0.56 | 117 | 5–6.7% | fable ✅ | 4.1–6.8 | |
| Kitten TTS 2 Mini · 9 voices | 19.9–22.2 | 10.0–11.2 | ~0.50 | 159–178 | 3.3% | ✗ | 1.9–4.2 | Presets are character voices |
| Piper · john / bryce (PD) | 28.2 / 31.7 | 2.2 / 2.3 | 0.08 / 0.07 | 126 / 112 | 6.7% | ✗ | 2.5–2.9 | Robotic |
| Piper · joe (CC0) / norman (PD) | 26.9 / 24.4 | 1.9 / 2.0 | 0.07–0.08 | 131 / 145 | 10% | ✗ ("Han Khan") | 2.8–2.9 | |
| Qwen3‑TTS 0.6B | — | — | — | — | — | — | — | Did not load within the tool's 120 s limit (2.4 GB) |

**Long‑form stability (278‑word passage, ~1.5–2 min, generated paragraph by paragraph):**

| Engine · voice | Audio | wpm | WER | F0 spread | RTF* |
|---|---|---|---|---|---|
| Supertonic 3 · M1 | 118.8 s | 140 | **1.8%** | 4.6 | 0.88* |
| Kokoro · am_michael | 111.6 s | 149 | 2.9% | 3.8 | 0.96* |
| Pocket TTS · george | 92.0 s | 181 | 2.9% | 3.0 | 0.33 |

*Supertonic and Kokoro long runs ran at the same time and shared 2 cores, roughly doubling their RTF; solo they run at ~0.4 and ~0.6. No drift, skipped words or voice changes appeared in any long run.

**What the test shows.**
1. On this box, **a 15‑minute episode renders in ~5 min (Pocket), ~6 min (Supertonic) or ~9 min (Kokoro)**: local TTS is no longer a bottleneck.
2. **Proper nouns are the main failure**: 23 of 31 samples said "Arup" as "Arab's", "a Rupp's" or "a Rup's". A pronunciation lexicon is mandatory whatever engine we use (§6.4).
3. Pocket's preset voices run fast (~170–180 wpm) for a documentary; they need slowing to ~150–155 wpm.
4. Among free local engines, **Supertonic 3 M1** has the best intelligibility proxies and the widest pitch movement of the stable voices; **Pocket george** is the fastest and most flexible (supports voice cloning from consented audio). Both are below the cloud leaders (Kokoro, the one local model on the arena, sits at 1058 vs Gemini 3.8 Flash 1284).

**Files** (all in `/workspace/projects/0d24d0f1-af4d-4253-bb2c-bb4c3a66b522/work/voice/`): 31 cold‑open WAVs (`supertonic3_*.wav`, `pocket_*.wav`, `kokoro_*.wav`, `kitten2mini_*.wav`, `piper_*.wav`, `soprano11.wav`), 3 long‑form WAVs (`long_*.wav`), 4 mastered demos (`*_mastered*.wav`), `results_coldopen.csv`, `metrics.json`, `metrics_long.json`, generator and measurement scripts, `master_vo.sh`, and `README.md`.

**Not tested in the sandbox (needs an account or GPU):** Gemini 3.8 Flash TTS, Fish S3 Pro, ElevenLabs v4, Chirp 3 HD, Azure, Polly. The blind test in §7 adds them, generated from the owner's own free accounts.

---

## 4. Recommendation: primary, backup, upgrade, scratch

### 4.1 Primary: Gemini 3.8 Flash TTS, one studio voice, fixed direction
**Why.** Near the top of blind votes (1284, #8 of 109) at the lowest real cost of any top‑15 model; a genuinely free tier; the richest *direction* controls (per‑paragraph style, breaths, pauses, IPA), which is exactly what fixes Terra Told's "flat voice" problem; Google positions it for long‑form stability; Google claims no ownership of output and imposes no "say it's AI" licence condition.

**How it runs.**
- **Voice:** one prebuilt studio voice chosen in the blind test (audition 4–5 English studio/library voices: low‑to‑mid register, calm, slightly textured; Google's guide describes Algenib as "a slightly gravelly male voice", a good starting candidate). Prefer a prebuilt voice over Voice Design: designed voices are saved per project and remixing needs a paid tier [reported], and a prebuilt ID is easier to re‑create if a project is lost.
- **Requests:** one request per chapter (2–3 min), using multi‑part input so each paragraph carries its own `style` note. A 15‑min episode ≈ 6–8 requests. The free tier (reported 10 requests/day; Google doesn't publish TTS free limits) fits **one episode per day plus a couple of chapter retakes**, which is enough at 1–2 episodes/week. Generate over two days if needed.
- **Pin** `gemini-3.8-flash-tts` (Preview). Keep a 60‑s "voice reference" render of the cold open; every new episode's first chapter is compared to it (§5 QA gate). If Google changes or retires the model, re‑audition before the next season.
- **Data note:** on the free tier Google may use and human‑review inputs/outputs. Our scripts are public anyway; never put unpublished private victim details or anything confidential into a request.
- **Cost:** $0 on the free tier. If the daily cap bites, enabling billing makes it **~US$0.30/episode (to 31 Dec 2026) / ~US$0.61 (from 1 Jan 2027)**, ~US$3–6/month at 2/week (⚠ needs Cloud billing + card; owner approval; set a A$5 budget alert).

### 4.2 Backup: Fish Audio S3 Pro (paid API, ~US$0.32/episode)
Statistically level with ElevenLabs v4 on blind votes (1334 vs 1338) at about a fifth of ElevenLabs' API price, no subscription, bracket‑style directions, strong on names and numbers. **Commercial use only with paid credit** (the `s3-pro-free` model is for testing, the free plan is non‑commercial). Use it (a) if Gemini fails the blind test, (b) if Gemini's preview is withdrawn or degrades. **Never switch voices mid‑season**; if a switch is forced, do it at a season boundary with a one‑line pinned comment ("new narrator voice from Season 2").

### 4.3 Premium upgrade: ElevenLabs v4 (only if the blind test clearly prefers it)
Creator US$22/month ⚠ covers ~5–6 episodes/month with retakes. Use a designed or custom voice, not a famous library voice (the "same stock voice across channels" risk). Commercial rights come with any paid tier; output created while paid stays usable (per `10`).

### 4.4 Free offline fallback and scratch voice
- **Scratch/animatic timing:** Pocket TTS "george" (or "peter_yearsley", CC0), slowed to 0.90×. Fastest local engine (0.33× real time). Replaces Kokoro in the pipeline.
- **Emergency publishable fallback:** Supertonic 3 M1 (best local proxies; needs the "synthetic voice" description line, which we include anyway).

### 4.5 Cost summary (per 15‑min episode incl. ×1.5 retakes; at 2 episodes/week ≈ 9/month)

| Setup | Per episode | Per month (≈9 eps) | Card needed? |
|---|---|---|---|
| Gemini 3.8 Flash TTS, free tier | **$0** | **$0** (cap: ~1 ep/day) | No |
| Gemini 3.8 Flash TTS, paid | ~$0.30 → ~$0.61 from 1 Jan 2027 | ~$2.70 → ~$5.50 | Yes ⚠ |
| Fish Audio S3 Pro (backup) | ~$0.32 | ~$2.90 | Yes ⚠ |
| ElevenLabs v4, Creator | ~$3.85 (plan cost ÷ ~5.7 eps) | $22 covers ~5–6 eps; 9 eps needs extra credits or Pro $99 | Yes ⚠ |
| Supertonic 3 / Pocket TTS, local | $0 | $0 | No |

---

## 5. A fixed voice identity ("narrator bible")

Write this once, store it as `brand/voice-bible.md` in the brand kit, and never change it within a season.

| Element | Spec |
|---|---|
| **Role** | "The investigator who has read the whole file." Calm, exact, quietly angry at scammers, never at victims. **Never claims to be a person, an expert or a professional** ("I've investigated…", "as a fraud analyst…") and never gives personal financial advice: the AI‑personas policy. "The 3 Checks" stay general safety steps. |
| **Voice** | One model + one voice ID (e.g. `gemini-3.8-flash-tts` + chosen studio voice). Same for long‑forms, Shorts and community voice posts. |
| **Base style string** (sent with every part; per‑scene notes are appended, never replace it) | *"Documentary narrator, late 30s, warm low‑mid register, measured and precise, conversational not announcer‑y, controlled intensity, slight smile on irony, never theatrical."* |
| **Scene modes** (append to the base string) | **Hook:** "lean‑in, slightly quicker, clipped final words" · **Exposition:** "relaxed, explanatory, even pace" · **Reconstruction:** "hushed, present tense, tension rising" · **Reveal:** "slow, deliberate, pause before the number" · **Under the hood:** "clear, teacherly, crisp consonants" · **Court outcome:** "flat, matter‑of‑fact" · **The 3 Checks:** "warm, direct, reassuring". Max 7 modes: variety of performance inside one identity. |
| **Tempo** | 150–160 wpm overall (fern 164); hooks up to 170, reveals down to 130. |
| **Pauses** | Sentence 0.30–0.45 s; paragraph 0.6–0.8 s; chapter 1.0–1.4 s; before a dollar reveal 0.8–1.2 s. |
| **Signature lines** | Fixed cold‑open formula (date + place + what the victim saw), fixed chapter phrasing ("Exhibit two."), fixed sign‑off ("Case closed." / "Case still open."). Identity through repetition of *structure words*, not of whole scripts. |
| **Pronunciation lexicon** | `brand/lexicon.csv`: word → IPA or respelling → engine‑tested ✓. Starts with company names, places, currencies, crypto/security terms (e.g. Arup, Hong Kong, phishing, BEC, SIM, USDT, pig butchering). |
| **Sound** | Same mastering chain and room tone every episode (§6.7); same music mood family (`10` §3.9). |
| **QA gate per episode** | First chapter vs the 60‑s reference render: median pitch within ±1 semitone, speaking rate within ±5%, loudness within ±1 LU, and an ear check. Fail → regenerate before continuing. |

---

## 6. Rulebook: make AI narration sound human

### 6.1 Write for the ear (the biggest lever)
1. **One idea per sentence; 8–18 words.** Vary length deliberately: three short, one long. Never more than two sentences in a row of the same length.
2. **Front‑load the subject and verb.** "Fifteen transfers went out" not "It was after a series of meetings that…".
3. **Contractions everywhere** ("there's", "didn't") except for emphasis ("They did not check.").
4. **Write numbers the way you'd say them** in the TTS copy: "two hundred million Hong Kong dollars, about twenty‑five million US". Keep digits on screen, words in the voice script. Dates: "January twenty‑twenty‑four".
5. **Kill brackets, slashes, "e.g.", "i.e.", "&", URLs, acronyms the engine may spell wrong.** Expand once ("business email compromise, or B‑E‑C"), then use the spoken form.
6. **Quotes from documents:** introduce, then quote briefly ("The message said, simply: 'Are you at your desk?'"). Read the quote in a "Reconstruction" mode, not a new voice. **Never synthesise a real person's voice** (policy, defamation and the Pocket/Supertonic licences).
7. **Questions and turns:** end chapters on a real question or a fact that reopens the story. Write rhetorical questions sparingly (one per chapter).
8. **No AI‑script tells:** ban "delve", "tapestry", "in today's digital landscape", "it's important to note", "buckle up", "let's dive in", "little did they know", "but here's the kicker", triple adjectives. Run a banned‑phrase grep before TTS.
9. **Read it aloud once** (or listen to the Pocket scratch). Anything you stumble on, rewrite.

### 6.2 Pacing and structure
- Target 150–160 wpm; measure it from the render (words ÷ minutes) and correct with style notes, not by time‑stretching more than ±8%.
- Generate **per chapter** with a **per‑paragraph style note**; never one request for the whole episode (drift, and no cheap retakes).
- Insert real silence in the edit for big beats (0.8–1.5 s) rather than relying on the model.

### 6.3 Direction syntax by engine
- **Gemini 3.8 TTS:** text is spoken verbatim except `<tags>` and `|pipes|`. Put delivery in `speech_metadata.style` per part. Useful tags for documentary: `<breath>` (start of a long sentence, max ~1 per 20–30 s), `<short pause>` / `<long pause>`, rarely `<sigh>` (once per episode at most), `/IPA/` after a tricky name. CAPS for one stressed word per paragraph at most. Google's own advice: "first test your transcript with an empty style… most requests need no direction at all": add direction only where the flat read fails.
- **Fish S3 Pro:** `[bracket]` natural‑language directions before a line (e.g. `[calm, low, deliberate]`); same rules.
- **ElevenLabs v4:** audio tags in brackets and a stability setting; keep stability mid (too low = wobbly, too high = flat).
- **Azure/Polly (only if ever used):** SSML `<break time="400ms"/>`, `<prosody rate="-5%">`, `<emphasis level="moderate">`, `<phoneme alphabet="ipa" ph="…">`, `<say-as interpret-as="date">`.
- **Local engines** (Supertonic/Pocket/Kokoro): no tags. Control with punctuation (commas, full stops, em‑dashes), sentence splitting, inserted silence, and per‑sentence speed.

### 6.4 Pronunciation
- Maintain `brand/lexicon.csv`; feed IPA (Gemini `/…/`, SSML `<phoneme>`) or respellings ("AH‑rup") for local engines.
- **Automated check:** transcribe each rendered chapter with Whisper and diff against the script (the `measure.py` method). Any proper noun that doesn't round‑trip is re‑rendered. In our test this caught "Arup" → "Arab's" in 23 of 31 samples.

### 6.5 Breaths and texture
- Cloud models: a `<breath>` before long sentences after a pause, never on every line.
- Local models: optionally splice a soft, quiet breath sample (−30 to −35 dB under speech) before ~1 in 4 paragraph starts. Never inside a sentence.
- Keep a faint room tone (≈ −60 dBFS pink noise, band‑limited) under the whole VO so silences aren't digital zero (included in `master_vo.sh`).

### 6.6 Music bed
- From `10` §3.9: one mood family, low and tense, no vocals, YouTube Audio Library "attribution not required".
- Music **18–24 dB under the voice** while talking; sidechain‑duck (attack ~10 ms, release ~300 ms); swell 4–6 dB only in gaps. Low‑cut the bed under 120 Hz and dip it 2–3 dB at 2–4 kHz so it doesn't mask consonants.
- Change bed per chapter; silence before reveals beats a sting.

### 6.7 Mastering chain (VO stem → mix → master)
1. **VO stem** (`work/voice/master_vo.sh`): resample 48 kHz → (optional tempo 0.92–1.05) → high‑pass 70 Hz → −2 dB at 250 Hz (mud) → +2 dB at 3.5 kHz (presence) → de‑ess → compressor 2:1, −20 dB threshold, 8 ms attack, 120 ms release → room tone → loudness −16 LUFS, −1.5 dBTP. Use **two‑pass loudnorm** for production (the one‑pass demo landed −16.2 to −17.1 LUFS).
2. **Mix:** VO bus −16 LUFS‑ish, music ducked as above, SFX peaks ≥ 6 dB under VO peaks.
3. **Master:** **−14 LUFS integrated ±1, ≤ −1 dBTP, LRA < 10 LU** (`10` §3.9).
4. Check on phone speaker + earbuds; the voice must be intelligible at 50% volume over the music.

### 6.8 QA checklist (add to `10` §7)
- [ ] Banned‑phrase grep clean; numbers written as spoken.
- [ ] Every chapter rendered with the bible's model, voice ID and base style string.
- [ ] Whisper diff: 0 unresolved proper‑noun errors; WER < 3% after number normalisation.
- [ ] First chapter passes the reference gate (pitch ±1 st, rate ±5%, loudness ±1 LU).
- [ ] No double breaths, clicks, chopped word endings at chunk joins (listen at every join).
- [ ] 150–160 wpm overall; hook ≤ 30 s.
- [ ] Master −14 LUFS ±1, ≤ −1 dBTP.
- [ ] Description carries the voice line (§6.9) and any CC‑BY credits.
- [ ] Week 1 after publish: read comments for "AI voice"/"robot"/"slop"; log count in the weekly review (`06` rule 13).

### 6.9 Disclosure **[judgment]**
- YouTube's policy does not require the "AI use" setting for a synthetic narrator that depicts no real person; it does for realistic AI depictions of real people or events. Answer the upload question honestly per that test, and never add realistic AI imagery or voices of real people (`10` §3.7).
- YouTube may auto‑label AI audio anyway (Gemini audio carries SynthID; YouTube runs a SynthID/C2PA checker). For non‑music AI audio, the label sits in the expanded description, which is low‑visibility. Don't fight it.
- Put one plain line at the end of every description: *"Narration uses a synthetic voice. Research, script, sourcing and visuals are original work by [channel]."* This satisfies Supertonic's OpenRAIL‑M clause, any future OpenAI‑style rule, and Pocket's CC‑BY credit (add "Voice: Kyutai Pocket TTS (CC BY 4.0), recording: [source]" if used). Never claim "no AI" anywhere (`06` RC9).
- Keep "AI" out of titles, thumbnails and pinned comments: the SSRN experiment shows the cost comes from *salient* labels and callouts.

---

## 7. Blind test before launch (decides primary vs backup vs upgrade)

1. **Candidates (6):** Gemini 3.8 Flash TTS (2 voices), Fish S3 Pro (1 voice), ElevenLabs v4 (1 designed voice, generated on the free plan for testing only, never published), Supertonic 3 M1 and Pocket george (already rendered here, mastered versions in `work/voice/`).
2. **Script:** the cold open in §3 plus the 278‑word passage (`work/voice/longform.txt`), directed per §6, all mastered with `master_vo.sh` to the same loudness.
3. **Listeners:** the owner plus 3–5 people in the US/UK/AU if possible; randomised file names; question: "Which one would you keep listening to for 15 minutes?" and "Did any sound AI?".
4. **Decision rule:** pick the most‑preferred voice unless it's ElevenLabs and wins by less than ~2 of 6 votes (then take the cheaper one). Record the result in the voice bible.
5. **After launch:** test the first 30 s retention of the first 3 episodes against the channel's other hooks (`06` rule 13); a voice switch only at a season boundary and only with retention evidence.

---

## 8. Changes this file makes to earlier research
- `10-production-style.md` §0 and §4: replace "Fallback if he won't record: Google Cloud TTS Chirp 3 HD" with **Gemini 3.8 Flash TTS** (Chirp 3 HD is 1062 on blind votes, level with Kokoro at 1058). Its "Qwen3‑TTS… need a GPU" note is confirmed (could not load within the tool limit here). Its Chatterbox "retired" note is confirmed. Add OpenAI (shutting 6 Jan 2027), Hume (shut 13 Nov 2026) to the excluded list. Add the narrator bible (§5) and the voice QA lines (§6.8) to its QA checklist. *(Not edited here; that file belongs to another workstream.)*
- The owner has said he will not narrate, so `10`'s "1st choice: the owner's own voice" no longer applies.

## 9. Gaps and caveats
- **No cloud model was rendered in the sandbox** (each needs an account; the brief said no sign‑ups). Gemini/Fish/ElevenLabs quality claims rest on blind‑vote leaderboards and vendor docs; the §7 test closes this.
- **Gemini free‑tier limits** (3 RPM / 10K TPM / 10 requests per day) come from a Google AI forum thread (Nov 2026), not a published Google page; the maximum audio length per request was not found. Gemini 3.8 Flash TTS is a **Preview** model; prices double on 1 Jan 2027.
- **Local quality numbers are proxies** (WER, pitch spread), not listening tests. Speeds were measured with other agents using the same CPU.
- ElevenLabs API per‑character price and Qwen‑Audio price are from third‑party price trackers, not the vendors' pages. MiniMax pricing/terms were not verified.
- The SSRN study measures AI content generally, not AI narration specifically; AIR's dubbing data is about auto‑translation, not directed narration.
- Creator case studies (Sleepy Time Historian, Boring History, Reddit tallies) are self‑reported or compiled by vendors; TeamYouTube replies are public but a non‑random sample.
- Arup's pronunciation in the lexicon ("AH‑rup") should be confirmed against the firm's own media before use.

## 10. Files
- This report: `/workspace/projects/0d24d0f1-af4d-4253-bb2c-bb4c3a66b522/research/13-ai-voice.md`
- Test kit, WAVs, metrics and scripts: `/workspace/projects/0d24d0f1-af4d-4253-bb2c-bb4c3a66b522/work/voice/` (see its `README.md`)

## 11. Sources (opened 11 Dec 2026 unless dated)
**YouTube policy and statements**
- YouTube channel monetization policies: https://support.google.com/youtube/answer/1311392
- Disclosing use of GenAI content (incl. automatic detection): https://support.google.com/youtube/answer/14328491
- YouTube Blog, Improving AI labels (27 May 2026): https://blog.youtube/news-and-events/improving-ai-labels-viewers-creators
- YouTube AI verification (SynthID/C2PA checker): https://www.youtube.com/verify-ai/
- TeamYouTube, Response to creator questions about YPP policies (Jul 2025): https://support.google.com/youtube/thread/356734251
- TeamYouTube Reused Content FAQ (Rob, 2024): https://support.google.com/youtube/community-guide/271248162
- "YouTube Insider Explains" interview (16 Feb 2026): https://www.youtube.com/watch?v=JSYNPjcDakA
- Tubefilter, three categories (13 Jul 2026): https://www.tubefilter.com/2026/07/13/youtube-inauthentic-content-monetization-policy-update/
- TechCrunch, YouTube clarifies policies (20 Jul 2026): https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/

**Demonetisation wave and creator cases**
- Cliptude, every reason TeamYouTube gave, Nov 2026: https://cliptude.com/learn/youtube-demonetized
- r/aitubers, "I Studied 260 Demonetized Channels" (Dec 2026): https://www.reddit.com/r/aitubers/comments/1ygmpif/
- r/aitubers, "do ai voiceovers still hurt retention" (Nov 2026): https://www.reddit.com/r/aitubers/comments/1xt39i1/
- Sleepy Time Historian remonetisation (facelessjourney video summary, 9 Nov 2026): https://skip.watch/en/5jkxV80V6-8
- Adavia Davis / Boring History (Fortune via AI Paid Me, VnExpress): https://aipaidme.com/stories/faceless-youtube-history-channels-claude-elevenlabs/ ; https://e.vnexpress.net/news/tech/personalities/22-year-old-college-dropout-earns-700-000-a-year-from-faceless-youtube-channels-5006157.html
- Sentris Media Group on directing AI voice for Blackfiles (Jun 2026): https://sentrismg.com/blog/how-to-make-ai-documentaries
- provenstartups, ElevenLabs voice reuse anecdote (Sep 2026): https://provenstartups.com/blog/built-with-ai/voice-apps-built-with-elevenlabs

**Viewer evidence**
- Fong, Lam & Natan, Stated and Revealed Preferences for AI‑Generated Content, SSRN (Jun 2026): https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6885980
- AIR Media‑Tech dubbing retention cases (Sep 2026): https://air.io/en/creators-spotlight/ai-dubbing-retention-3-youtube-case-studies
- Crowd React Media listener test (Jul 2026): https://crowdreactmedia.com/radio/ai-voiceover-2026
- TechSmith AI voices study (Oct 2026): https://www.techsmith.com/blog/ai-voices-avatars-in-training-videos

**Leaderboards**
- Artificial Analysis Speech Arena data (snapshot 9 Dec 2026, 109 models): https://github.com/garo-pro/aa-leaderboards/blob/main/tables/text-to-speech.md
- 17NAS summary of AA + TTS Arena V2 (8 Dec 2026): https://17nas.com/tts-leaderboard.php?lang=en-US
- TTS Arena V2 (Benchmark Almanac mirror): https://www.benchmarkalmanac.com/benchmarks/tts-arena-v2/
- Picovoice on‑device TTS benchmark: https://picovoice.ai/docs/benchmark/tts/
- Eren Gölge small CPU TTS benchmark (Nov 2026): https://erogol.com/small_tts_bench/

**Vendors: pricing, licences, terms**
- Google Cloud TTS pricing (Chirp 3 HD, Gemini TTS): https://cloud.google.com/text-to-speech/pricing
- Gemini API pricing: https://aistudio.google.com/docs/pricing
- Gemini 3.8 TTS developer guide (23 Sep 2026): https://aistudio.google.com/learn/gemini-3-8-flash-tts-developer-guide
- Gemini 3.8 TTS launch post (SynthID, consent): https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-8-text-to-speech
- Gemini API Additional Terms: https://aistudio.google.com/docs/terms
- Gemini free‑tier TTS limit thread (Nov 2026): https://discuss.ai.google.dev/t/ai-studio-generate-speech-gemini-tts-11-3/198051
- ElevenLabs pricing: https://elevenlabs.io/pricing
- Fish Audio API pricing & S3 Pro: https://docs.fish.audio/developer-guide/models-pricing/pricing-and-rate-limits ; https://docs.fish.audio/developer-guide/models-pricing/models/s3-pro ; terms: https://fish.audio/terms
- Cartesia pricing: https://www.cartesia.ai/pricing
- Azure Speech pricing: https://azure.microsoft.com/en-us/pricing/details/speech
- Amazon Polly pricing: https://aws.amazon.com/polly/pricing/
- OpenAI TTS guide (deprecation 6 Jan 2027; disclosure rule): https://developers.openai.com/api/docs/guides/text-to-speech
- Hume and PlayHT shutdowns: https://www.stork.ai/blog/playht-alternatives-2026 ; https://affitrove.online/7-best-hume-octave-alternatives-in-2026/
- Kyutai Pocket TTS: https://huggingface.co/kyutai/pocket-tts ; https://github.com/kyutai-labs/pocket-tts ; voice licences: https://github.com/Section9Labs/LibroxTTS/blob/main/Integrations/PocketTTS/VOICE-LICENSES.md
- Supertonic 3 licence (OpenRAIL‑M): https://huggingface.co/Supertone/supertonic-3/blob/main/LICENSE
- Kitten TTS: https://github.com/KittenML/KittenTTS
- Piper voice model cards: https://huggingface.co/rhasspy/piper-voices
- Chatterbox (archived): https://github.com/resemble-ai/chatterbox
- Dia2: https://github.com/nari-labs/dia2 ; Sesame CSM‑1B: https://huggingface.co/sesame/csm-1b ; Orpheus licence note: https://www.cartesia.ai/learn/open-source-tts
- Local‑model speed/licence roundup (Oct 2026): https://www.ma-no.org/en/software/mastering-local-text-to-speech-models-the-best-choices-in-2026
