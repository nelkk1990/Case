
# 9 · Build pipeline {#build-pipeline}

## 9.1 Machine and stack

| Item | Value |
|---|---|
| Machine (as tested) | 2 vCPU arm64 sandbox, 7 GB RAM, no GPU. Foreground shell calls stop at ~120 s, so every long job is chunked and resumable. |
| Picture | **Remotion 4.0.549, pinned** (`@remotion/cli`, `@remotion/renderer`, `@remotion/three` all `^4.0.549`; React 19.2; three 0.187; TypeScript). `node_modules` is symlinked from `work/render-test/node_modules`. ⚠ Pin the exact version in `package.json` (remove the caret) before episode 1 so an install can't drift. |
| Finish | ffmpeg (filters in 7.8; encode in 9.4) |
| Voice | Kokoro-82M ONNX (section 6) |
| Speech check | faster-whisper `base.en` + jiwer |
| Images | `generate_image` → Real-ESRGAN x4v3 upscale → Depth Anything V2 Small depth → `recon.py` parallax |
| Maps | Natural Earth 1:50m / 1:10m (public domain) → `geo/mapgen.py` (halftone land, coast glow, graticule; borders computed with shapely) |
| Documents | `pdftoppm -r 300` page renders, toned and pre-blurred copies |
| Fonts | Anton, IBM Plex Mono (Regular, Medium), Inter variable, loaded via `FontFace` in `src/fonts.ts` with `delayRender` |

## 9.2 Project structure

The pilot lives in `work/pilot/`. Each episode copies this shape into `episodes/<slug>/` (⚠ the `episodes/` folder does not exist yet; create it with the first episode).

```
work/pilot/
├── rm/                         Remotion project
│   ├── package.json            remotion 4.0.549 deps
│   ├── remotion.config.ts      Config.setVideoImageFormat('jpeg')
│   ├── src/
│   │   ├── index.ts            registerRoot
│   │   ├── Root.tsx            <Composition id="Pilot" fps=30 1920x1080 durationInFrames=TOTAL>
│   │   ├── Pilot.tsx           CUTS[] (shot boundaries in frames) → <Sequence> per shot
│   │   ├── Shots.tsx           one component per shot (S1File, S7P14, S18Dd …)
│   │   ├── kit.tsx             palette, Stage/useCam (3D camera), Desk, Paper, Hi, Box, Lamp,
│   │   │                       Bug, Source, Type, DateChip, Fade
│   │   └── fonts.ts            Anton / Plex Mono / Inter loader
│   ├── public/                 img/ (300-dpi pages + _blur copies, desk.png), clips/, maps/, fonts/, audio/
│   ├── build/                  bundled site (render input)
│   ├── render_v2.sh            chunked render → out_v2/pilot_raw.mp4
│   └── stills.mjs              QA stills: node stills.mjs <outDir> <frame> <frame> …
├── v2/  vo/ audio/ mix_v2.py finish_v2.sh static_check_v2.py finish_bench.sh
├── ai/ plates/ depth/ clips/   AI stills → x4v3 plates → depth maps → parallax clips
├── geo/mapgen.py               map plates
├── qa/                         static_check*.json, contact sheets, phone quads, stills
└── chapman_coldopen_v2.mp4     master;  _preview.mp4 phone preview;  _contact.jpg
```

**Timeline rule:** the cut list (`CUTS` in `Pilot.tsx`, frames at 30 fps) is derived from the VO segment marks (`partNN_marks.json`), so every cut lands on a narration beat. VO starts at 0.5 s in the pilot (target ≤0.3 s for episodes).

## 9.3 Render settings

| Setting | Value |
|---|---|
| Canvas | 1920×1080, 30 fps, square pixels, SDR Rec.709 |
| Bundle | once per change, into `rm/build/` (`npx remotion bundle` ⚠ confirm the exact flags for 4.0.549) |
| Render | `npx remotion render build <CompId> out.mp4 --frames=<a>-<b> --concurrency=2 --crf=12 --log=error` |
| Chunking | **300-frame chunks**, each saved as `chunk_NN.mp4`; skipped if it already exists (resumable) |
| Join | `ffmpeg -f concat -safe 0 -i list.txt -c copy pilot_raw.mp4` (stream copy; keep the same 90k timescale when re-encoding one chunk) |
| Image format | JPEG frames (`remotion.config.ts`) |
| Raw output | CRF 12 H.264, the input to the finish pass |

**Fixing one shot:** re-render only its frame range, re-encode only the chunk that contains it (CRF 12, same timescale), stream-copy the rest, then re-finish. In the pilot this took 24 s instead of a 13-minute full render.

## 9.4 Finish and encode

1. **Lens pass** over the raw render (filters in 7.8), then **two-pass loudnorm** on the mix (8.7), then mux: AAC 320k, `+faststart`, BT.709 tags.
2. **Master encode (pilot):** `libx264 -preset medium -crf 19 -tune grain`. About 25 Mb/s because grain is expensive (44.9 s = 146 MB).
3. **Episode default (recommended, measured):** `-preset veryfast -crf 17`, no `-tune grain`, with bloom and lens dirt computed at quarter resolution (480×270) then upscaled. YouTube re-encodes everything, so the slow encode buys nothing after upload. Measured: **−43% finish time** with no visible difference (SSIM 0.971, dominated by random grain).
4. **Phone preview:** CRF 24, AAC 160k, faststart (pilot: 21.3 MB).
5. **Optional [J]:** upscale the final encode to 2560×1440 (Lanczos) so YouTube serves a higher-bitrate stream and small text stays crisp; test once on episode 1 and keep it only if it looks sharper on a phone.

## 9.5 Timings and how to speed them up

**Measured on the pilot** (2 vCPU):

| Step | Time |
|---|---|
| Remotion bundle | 14–22 s |
| 16 QA stills | 20 s |
| Remotion full render, 1,347 frames | 4.7 min uncontended (v1); 13.1 min when another job shared the CPU (v2) |
| One-shot re-render (99 frames) | 24 s |
| VO for the cold open (17 lines) | ~28 s |
| Mix | 12–14 s |
| Finish, uncontended | 6.3 min for 44.9 s (8.4 s per second of video) |
| Phone preview encode | 1.5–2 min |
| Static check | 20 s |

**A 16-minute (960 s) episode on this box, uncontended:** Remotion ≈ 88 min + finish ≈ 135–150 min at pilot settings (≈ **3.7–4 h**), or ≈ 85 min with the faster finish (≈ **2.9 h**). The earlier "2.5 h" estimate was too optimistic.

**Speed-ups, ranked by payoff:**

1. Mezzanine encode (`veryfast`, CRF 17, no tune grain). Measured, one-line change.
2. Bloom and lens dirt at quarter resolution. Measured −13%.
3. **Cache renders per shot**, keyed by a hash of each shot's props and assets; re-render only changed shots; finish per chapter with grain and flicker loops offset by chapter start so seams don't show. Biggest real saving over 3–5 revision rounds.
4. **Review on 960×540 proxies**; render 1080p once at the end.
5. Pre-composite grain and flicker into one overlay; grade in planar RGB once (≈10–15%, untested).
6. Cheaper Remotion frames: pre-scale `desk.png` (drawn at 9000×5600) and the 2550×3300 page images to the largest size they appear; drop CSS `blur()` focus pulls for the pre-blurred copies (untested).
7. Pipeline chapters (finish N while N+1 renders) on a machine with more than 2 cores.
8. **More CPU:** an 8-core machine would take ≈2.9 h to under 1 h. It costs money, so it is the owner's call (section 14).

**Never start a render in the final 24 hours before a slot.** Bank rules in section 12.

## 9.6 Technical QA checklist

- [ ] **Static-frame check** (`static_check_v2.py` on the **pre-grain** raw render): frames scaled to 480×270 grey; per-frame mean absolute luma difference; **flag any run longer than 60 frames (2 s) below 0.08/255**, except a deliberate silence window that still moves. Report per-shot mean motion; investigate any shot below ~0.5.
- [ ] `freezedetect` and `silencedetect` on the final: no freeze >2 s, no silence >2 s that isn't a planned Silence Rule window.
- [ ] Loudness: `ebur128=peak=true` reads **−14 LUFS ±1, ≤ −1.5 dBTP**, LRA <10 LU.
- [ ] Music under VO measured at 3 spots (solo and meter): 24–30 dB under.
- [ ] Silence Rule windows measured: ≥25 dB quieter than speech.
- [ ] Contact sheet (20–36 frames from the final file) reviewed with eyes, not just generated.
- [ ] **Phone check:** 8 frames at 780 px wide; every label, sub-line and source strip reads.
- [ ] Detail check: 4 frames at full resolution (text edges, highlight alignment, no OCR-typed quotes, no unredacted data).
- [ ] Every on-screen string checked against its source page (numbers, dates, quotes, labels, tiers).
- [ ] Redaction pass against the case's master list (4.5).
- [ ] Shot-list counts: cuts in the first 45–60 s (target 15–20), AI share ≤20%, own + maps + documents ≥60%, text ≤25%.
- [ ] Captions: SRT built from the script and aligned to the VO marks; spot-check sync at 5 points.
- [ ] **Fresh-eyes review:** a reviewer who did not write the script watches the whole episode on a TV-sized screen and on a phone, timestamps every moment attention wanders, and each mark gets a fix or a cut. Then a second pass by the independent QA reviewer signs `QA.md`.
- [ ] **Mute test** of 0:00–0:10.
- [ ] Human listen of music, stings and the voice at chunk joins.
- [ ] Files hashed and logged before upload.

**What fresh eyes found on the pilot (examples of what to look for):** labels unreadable over bright paper (fixed with solid chips); a box stopping one word short ("IT" instead of "IT workers"); a counter caption colliding with the trust chip and saying "MORE THAN 300+"; an invented IP fragment; a stamp implying an exhibit that doesn't exist; the city tease printed twice on a page; a map too dark and zoomed into empty ocean.

# 10 · Packaging {#packaging}

## 10.1 What the data says

- **The look doesn't make the hit; the premise does.** Ten weaker videos from channels with a breakout used **the same thumbnail system** as the hit; what separated them was a famous subject (Challenger, Binance, Labubu) or one absurd concrete fact (90 laptops that each had a job).
- **House numbers from 55 niche breakouts:**

| Measure | Breakouts | Weaker videos |
|---|---|---|
| Title length (median) | **7 words / 42 characters** | 9.5 words / 51.5 characters |
| Title contains a number | 29% | 60% |
| Title is a question | 5% | — |
| Thumbnail text (median) | **2 words** (31% none) | — |
| Small channels showing real evidence in the thumbnail | 14 of 26 | — |
| Median thumbnail brightness | luma 84/255 | 60.5/255 |

- Outside studies disagree on text, faces and colour because they use different baselines. We follow the within-channel study (Eden, 507K videos): text short but present, no presenter or shocked face, no saturation chasing, titles of 40–60 characters with a specific claim.

## 10.2 Title rules

- **40–60 characters**, the hook inside the first 40, US English, the named case or brand near the front.
- **No question mark** in titles; questions live on the thumbnail.
- No profanity (moderate profanity in a title turns ads yellow; strong profanity turns them red), no "how to [commit crime]", no "AI", no guilt claim beyond the record.
- Mechanism jargon goes in the description, not the title.
- Write **at least 10**, keep 3.
- **Five frames, in rotation** (no frame 3 times in a row; title pattern differs from the last 2 episodes; **kill any title that opens with the same template as any of the last 4 uploads**):

| Frame | Pattern | Example |
|---|---|---|
| 1 · Two-sentence twist | "[Actor] [did concrete thing]. [Twist]." | "They Turned On His Webcam. Someone Else Was There" (49) |
| 2 · Contrast ledger | "$[big] [verb]. $[small] [verb]." | "$17.1 Million Generated. $20,057 Ordered Repaid." (48) |
| 3 · Quote | "'[Admitted words]': The [case object]" | "'I Can Go to Federal Prison': The $17M Laptop Farm" (50) |
| 4 · Role + absurd act | "The [role] Who [absurd act]" | "The Engineer Who Coded His Own Firing Into the System" [illustrative] |
| 5 · How + authority | "How [authority/actor] [did the impossible]" | "How the FBI Built a Fake Crypto Token as a Trap" [illustrative] |

## 10.3 Thumbnail rules

- **One exhibit object** with open space around it: a document, log, order, form or object, on the desk or mounted on a manila exhibit card. It must read at **160 px**.
- **Real artefact first** (public domain or safe to use); otherwise a labelled reconstruction. Never an AI face, never a news-broadcast frame or an unlicensed agency photo, never a victim. Redact per the case list.
- **Text: 2–4 words, ≤18 characters**, black condensed caps on an **amber highlighter strip** in the upper third, as part of the document. It adds a verdict, question or new fact; it **never repeats the title**.
- **Amber only.** Red appears only as a figure printed inside a document.
- **House marks:** a small grey docket stamp (e.g. `1:24-cr-00220`) and a page or exhibit tag in a bottom corner; a thin case-file tab edge reading `FILE 0NN`. No logo, flag, presenter or shocked face. Never the word "REAL".
- **First frame of the film = the thumbnail's object, in motion.** Every arm's promise is paid by 0:30.
- Keep at least **2 thumbnail layouts** in rotation; never the same dollar-number layout 3 times in a row; the layout differs from at least one of the last two episodes.

## 10.4 The packaging process (every episode)

1. **Premise gate.** One sentence, ≤7 words: the famous subject or the one absurd concrete fact. If neither exists, re-angle or return the case to the bank.
2. **Distinctness check (10 minutes).** List every video on the case with >50K views in the last 12 months or any upload in the last 90 days. Our lead title's key noun or number and our thumbnail's focal object must differ from all of them. Prefer facts from primary documents that rival transcripts don't contain. Log it in the episode folder.
3. **Titles:** 10+ drafts → 3 kept, each on a different frame.
4. **Thumbnails:** 3 genuinely different concepts (object / number / twist), never three colour variants.
5. **160-px test:** each concept side by side with the top 10 rival thumbnails for the case, at 160 px wide. It must plausibly win the click.
6. **Imputation test** (4.2) on title + thumbnail + first 30 s.
7. **Stranger test:** would a stranger click this over a MrBeast video?
8. File `package.md`.

## 10.5 The Empty Chair collision (the lesson)

Our planned lead package for Chapman was the real FBI photo of shelves of laptops with "WHO'S TYPING?". On **19 Nov 2026** a two-week-old UK channel in exactly our lane, **The Empty Chair** (2.12K subscribers), published "The FBI Found 90 Laptops in Her House. Every One Had a Job." with that photo, a red "REAL EVIDENCE PHOTO" chip and "WHO WAS TYPING?". It reached **627K views**. Shipping ours afterwards would have read as a copy to the exact audience that had just watched theirs.

**What changed:**

- The shelf photo and "90 laptops" are **retired as lead packaging**; the photo appears in the film for ≤5 s, sticky notes painted out.
- The cold open moved to an exhibit no rival had shown (the company's own webcam capture described in the sworn affidavit).
- Three new arms built on unused facts: **Lead** "They Turned On His Webcam. Someone Else Was There" (webcam viewfinder, `WRONG FACE`) · **B** "'I Can Go to Federal Prison': The $17M Laptop Farm" · **C** "$17.1 Million Generated. $20,057 Ordered Repaid." (the real restitution order, `THAT'S IT?`).
- Chapman is **not** episode 1: a non-overlapping case defines the look first.
- ⚠ Verify the affidavit's own pronoun for the fake hire before using "his" (if neutral: "They Turned On the Webcam. Someone Else Was There", 48). ⚠ Verify the restitution-order image blurs all four individual victims' names.

**How we look unlike them, permanently:**

| Element | The Empty Chair | The Soft Heist |
|---|---|---|
| Subject | Full-bleed scene photo | A single exhibit on the desk or an exhibit card |
| Provenance | Red "REAL ___" chip | Grey docket stamp and exhibit tag; never "REAL" |
| Headline | White + red rounded sans, bottom centre | Black condensed caps on an amber highlighter strip, upper third |
| Accent | Red + yellow labels | Amber only |
| Titles | Two-sentence twist every time | Five-frame rotation |
| Cases | Same-week news hits, re-uploads | Documents rivals didn't read |

**Standing rule:** if any rival publishes our angle before launch, switch the lead to the next unused fact, or swap the episode for the next case. Re-check at the go/no-go gate.

## 10.6 A/B testing (Test & Compare)

- Run **Test & Compare from the moment of publish** on every long-form, with the **3 genuinely different** title + thumbnail pairs. It needs advanced features (ID verification).
- It judges by **watch-time share**, so the intro must pay off all three arms within 30 s.
- **Let it finish.** Editing during a test stops it. Read the result at **7 days**; log which variant type won (object / number / twist).
- Outcomes are close to a coin flip (the original was kept 45% of the time in one study): the test picks the better option but doesn't rescue a weak premise.

## 10.7 Repackaging limits

| Rule | Limit |
|---|---|
| Packaging changes before 72 h | None, except a factual or obvious error |
| Manual change, early window | **At most one**, only inside the first 72 h, and only if CTR <2% at ≥1,000 impressions **and** 0:30 retention ≥55% (people stay but don't choose it) |
| A video failing both CTR and retention | No repackage; its lesson goes into the next video |
| 28-day "second bump" | One, if the video is <50% of the channel median at 28 days; expected value low |
| Lifetime | **Never more than 2 packaging changes** in a video's life; each must still pass the distinctness check (3+ retitles flop at twice the rate) |

# 11 · Upload and policy {#upload-and-policy}

## 11.1 Channel setup (once, before launch)

- [ ] **A new Google account in the owner's real name** owning a **Brand Account channel**. It shares no owner, manager, AdSense account or cross-promotion with any existing channel. (A separate account removes mechanical links and wrong-channel uploads; YouTube still enforces against the *person*, so the old channels' risk level matters too.)
- [ ] 2-Step Verification with a passkey or authenticator.
- [ ] ⛔ **Phone verification** during setup (unverified channels cannot upload over 15 minutes or set custom thumbnails, and our format is 14–20 min).
- [ ] **ID verification attempt on day 0** for advanced features (Test & Compare, chapters, clickable links, Related video on Shorts). Two rejections lock it for 30 days.
- [ ] Country **Australia**. Language **English (United States)**. Not made for kids.
- [ ] Upload defaults: description template, category, comments held for review (11.6), **Automatic dubbing → Publish manually**.
- [ ] Name, handle, banner ("New case files every Saturday & Tuesday" or the agreed cadence), 800×800 mark (owner's approval).
- [ ] **About text**, honest and specific: "Each episode is researched from court records, agency releases and reporting, with sources listed in every description. Visuals are original reconstructions and annotated documents; narration is a synthetic voice; AI illustrations are labelled. Corrections are pinned and noted." Never "no AI", never a team or credentials that don't exist, no personal name.
- [ ] Season playlist created; channel trailer slot ready for E1.
- [ ] Later, when eligible: one AdSense for YouTube account in the owner's own name (one per payee: reuse an existing one if he has it) and a W-8BEN.
- [ ] **One owner, one pipeline:** only this channel's own account uploads; no second tool ever posts.

## 11.2 Description template

```
<Line 1–2: the case in plain viewer words, matching the title and the main search phrase.>

CHAPTERS
00:00 <named as the question it answers>
00:45 …                                     (≥3 chapters, each ≥10 s)

SOURCES
• U.S. v. <Name>, <court>, <case no.> — <document> (CourtListener link)
• <Agency> release, <date> — <link>
• <Outlet>, <date> — <link>

CREDITS
Music: <track> by <artist> (CC0) — <source page>.  Maps: Natural Earth (public domain).
Contains public sector information licensed under the Open Government Licence v3.0. (if used)

GET HELP / REPORT
US: ic3.gov · UK: Report Fraud · AU: cyber.gov.au · CA: Canadian Anti-Fraud Centre

Researched from court records and agency releases. Narration uses a synthetic voice.
Reconstructions are illustrations. Research, script, sourcing and visuals are original work by The Soft Heist.
```

No tag lists in the description, no sensitive-event keywords, no "AI" in the title, thumbnail or pinned comment.

## 11.3 Upload sequence (every episode)

1. **Upload as Private.** Title, description, chapters, en-US language, SRT captions, end screen (next episode + season playlist), cards, playlist, Test & Compare arms, **dubbing: Publish manually**.
2. **Answer AI use honestly:** **Yes** if the episode contains any photoreal AI plate or AI-altered real footage; otherwise No. Never leave it unanswered. A synthetic narrator depicting no real person does not by itself require Yes. Expect YouTube to auto-label photoreal AI anyway (it reads C2PA and SynthID); a label from C2PA or YouTube's own tools cannot be removed and does not cost reach or ads. Never strip metadata to avoid detection.
3. **Self-certification:** dishonest behaviour → documentary/journalistic; violence or controversial issues if present. Accurate ratings build trust in our answers.
4. Paid promotion: declare any sponsor every time (none planned).
5. **Wait for the checks:** HD processing, the **ad-suitability check** (up to 24 h; private uploads can get a human review), and **Content ID**. Request human review on any yellow icon; a fixed title or thumbnail can flip it.
6. Run the compliance checklist (`episodes/<slug>/compliance.md`, 11.7); every box ticked or N/A with a reason.
7. The T‑48h status gate (3.6).
8. **Schedule** in ET (Studio stays in ET so daylight-saving changes in either country can't cause mistakes).

## 11.4 Content ID on CC0 music

CC0 lets anyone fold a track into their own release, and a distributor can then register it in Content ID, so our video can be claimed even though we have every right to the music. A claim is not a strike.

- Upload private or unlisted first and wait for Content ID to finish before going public.
- **Dispute** with the official source URL plus the dated licence snapshot from `sound/licences/`. The claimant must respond within **30 days**.
- Rotate beds so one bad registration can't hit every episode.
- If a claim won't clear before the slot: replace the track (the procedural brand sounds and overlays carry zero risk) and re-check.
- Stop new uploads until any copyright claim, policy strike, age restriction or limited-ads icon is resolved (D15). A strike or channel-level notice goes to the owner the same day.

## 11.5 The November–December 2026 enforcement wave

- **No rule changed; enforcement did.** From ~16 Nov 2026 a review wave cut monetisation for "repetitive" (138 public replies), "unsatisfying or off-putting" (109), "reused" (14) and "mass-produced" (8) content. Replies named no specific videos; most said "a significant portion of your channel".
- **The test is sameness of substance at channel level**, not AI, not faceless, not the voice. Hand-made channels were cut; AI and faceless channels with a different subject every upload were reinstated. The commonest pattern among cut channels was **titles built from one formula** (37 of 82 in a vendor's sample; ⚠ vendor index, unverified).
- **Our closest comparables:** a true-crime records channel (EWU) was demonetised for "repetitive or generic" and reinstated in 2 days; a scam investigator (Danny de Hek) was **terminated under the scams policy** he reports on, then reinstated. **For us the bigger tail risk is being classified as the scam**, so: defang and blur everything, never run a scam pitch at length without our framing, hold link and phone comments, and keep the source pack ready for a one-shot appeal.
- **What protects us:** a different case, mechanism, structure and victim journey every episode; rotating title frames, thumbnail layouts, music and cold-open types; ≤2 long-forms a week; synthesis from ≥3 sources with original analysis; sources in every description; honest About text.

## 11.6 Comments

- Hold for review anything with links, phone numbers or emails, and the keywords "recovery", "hacker", "funds recovery", "recover your", "WhatsApp", "Telegram" (blocked-words list). Episodes about live-promoted schemes: hold all comments for review.
- Never invite viewers to contact or pile on anyone named ("go flood his comments").
- Remove personal details of named people.
- Log, weekly, how many comments say "AI", "slop", "robot" or similar (D13 fires at ≥3 a week or ≥5% of comments).
- Corrections requested in comments go to the legal log; real errors get a pinned correction.

## 11.7 The compliance checklist (gate before scheduling)

**A · Topic** ⛔ final outcome; AU no live proceedings; orders checked · scam type differs from last episode; structure differs from last two · child-victim decision made · no live sensitive event.

**B · Script** ⛔ every factual sentence in the source log (court + agency + journalism) · ⛔ not a reading of one source; originality layer ≥40% · ⛔ explains, never instructs · ⛔ narrator reports, never advises, claims no credentials · ⛔ no first-person voice of any real person · deaths brief and non-descriptive with a support line · protective context spoken · hook differs from the last 3.

**C · Visuals** ⛔ no AI image, video or voice of any real, identifiable person · ⛔ every number, email, URL, wallet, QR, account and victim identifier blurred or defanged · AI plates case-specific, ≤20%, labelled, logged → AI use Yes · no plate, B-roll loop or music bed reused from an earlier episode (the title device and transitions excepted) · third-party footage ≤10 s per clip, ≤30 s total, credited, none in the first 60 s · scam pitches only as labelled short excerpts · no gore, weapons, child in distress · no agency seals or bank logos.

**D · Audio** narration passed voice QA; one voice · music licensed/CC0 only, no fully AI-generated music, logged · profanity bleeped.

**E · Packaging** ⛔ no profanity, gore, weapons or child imagery; no guilt beyond the record; no "how to [crime]" · ⛔ no unlicensed broadcast frame or agency photo; no AI face · ⛔ thumbnail promise visible in the first 30 s · title pattern differs from the last 2; layout differs from 1 of the last 2 · description complete (sources, process line, credits, reporting resources) · no sensitive-event keywords.

**F · Upload settings** AI use answered · self-certification accurate · paid promotion declared if any · private first, checks clear · comment filters on.

**G · First 7 days** daily watch for Content ID, privacy, likeness and legal complaints · AI-voice comment count logged · case status re-checked.

## 11.8 Monthly self-audit and the appeal kit

Once a month (and before applying to YPP), do what a reviewer does: open the channel logged out and play the **5 newest** back to back (could any two swap titles? does any line repeat across openings?); grid the last 12 thumbnails (more than 4 sharing one layout → rotate); list the last 10 titles (any pattern >40% → rotate); re-read the About text; check the AI-plate share log and any auto-labels.

Keep an **appeal kit** current: a ~4-minute unlisted process video (source pack → script draft with edits → reconstruction build in the editor → voice pass), with the channel URL in the first 30 s. The first appeal is the only cheap chance: there is **no second appeal**, reapplication waits 90 days, and from **1 Feb 2027** the YPP entry bar rises to 8,000 watch hours in 365 days. Don't delete videos before appealing: the channel is reviewed "in its current state".
