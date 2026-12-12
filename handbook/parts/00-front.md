```{=html}
<section class="cover">
  <div class="cover-img"></div>
  <div class="cover-inner">
    <div class="cover-tab">FILE 000 · HOUSE RULES</div>
    <h1 class="cover-title">THE SOFT HEIST</h1>
    <div class="cover-sub">Production Handbook</div>
    <div class="cover-line">How every episode is chosen, sourced, written, voiced, built, checked, packaged, uploaded and judged. Exact numbers, files, commands and checklists.</div>
    <div class="cover-meta">
      <div><b>Version</b> 1.0 · 12 December 2026 (AEDT)</div>
      <div><b>Channel name</b> <span class="warn-inline">working name, not yet approved by the owner</span></div>
      <div><b>Status</b> Pre-launch. Nothing has been uploaded or published. Pilot cold open built as a private test.</div>
      <div><b>Built from</b> project research files 01–27, the scriptcraft tools, the sound kit and the Remotion pilot</div>
    </div>
  </div>
</section>
```

```{=html}
<nav class="toc-page" id="contents">
<h1 class="toc-title">Contents</h1>
<ol class="toc-list">
<li><a href="#how-to-use-this-handbook">How to use this handbook</a></li>
<li><a href="#the-whole-process-on-one-page">The whole process on one page</a></li>
<li><a href="#channel-concept-audience-and-why-the-old-channels-failed">1 · Channel concept, audience, and why the old channels failed</a></li>
<li><a href="#case-selection">2 · Case selection</a></li>
<li><a href="#research-and-sourcing">3 · Research and sourcing</a></li>
<li><a href="#legal-and-ethics-rules">4 · Legal and ethics rules</a></li>
<li><a href="#script-craft">5 · Script craft</a></li>
<li><a href="#voice">6 · Voice</a></li>
<li><a href="#visual-style-the-evidence-room">7 · Visual style: the Evidence Room</a></li>
<li><a href="#sound">8 · Sound</a></li>
<li><a href="#build-pipeline">9 · Build pipeline</a></li>
<li><a href="#packaging">10 · Packaging</a></li>
<li><a href="#upload-and-policy">11 · Upload and policy</a></li>
<li><a href="#launch-and-growth">12 · Launch and growth</a></li>
<li><a href="#per-episode-master-checklist">13 · Per-episode master checklist</a></li>
<li><a href="#open-decisions-for-the-owner">14 · Open decisions for the owner</a></li>
<li><a href="#appendix-a-the-chapman-cold-open-v2-script">Appendix A · The Chapman cold open (v2)</a></li>
<li><a href="#appendix-b-file-map">Appendix B · File map</a></li>
<li><a href="#appendix-c-glossary">Appendix C · Glossary</a></li>
</ol>
</nav>
```

# How to use this handbook

This is the house manual for **The Soft Heist**, a faceless YouTube documentary channel about real tech and cyber deception cases, told from court records. It is written so that any competent person or tool can make an episode the same way we do, to the same standard, without re-reading the 27 research files behind it.

**Conventions used throughout**

| Mark | Meaning |
|---|---|
| **⛔** | A hard gate. Failing it blocks publishing, whatever else scores well. |
| **⚠ UNVERIFIED** | A number, rule or fact that has not been confirmed from a primary source, or a setting that has not been tested end to end. Check it before relying on it. |
| **[J]** | A judgement call made by the research, not a measured fact. Revisit with real channel data. |
| `monospace` | A file path, command, setting or exact on-screen string. Paths are relative to the project folder unless they start with `/`. |
| ET / AEDT | US Eastern time (where YouTube publish slots are set) / Canberra summer time. Canberra is ET + 16 h until 13 Mar 2027. |

**The four sentences that matter most**

1. The premise wins the click, not the template: every episode must be a famous case **or** carry one absurd, concrete fact that fits in a seven-word title.
2. Everything said on air is traceable to a page of a court record or an official release, and the certainty of every verb matches the evidence tier.
3. Every frame lives in one lit, dark, physical world, moves, and carries a trust label; nothing looks like a slide.
4. Vary the substance of every episode (structure, title shape, thumbnail layout, music, mechanism) while keeping the viewer, the voice and the house marks constant.

**Where things stand (12 Dec 2026).** The channel does not exist yet. A 44.9-second pilot cold open (Chapman, "The Camera", v2) and a full 16:25 narration of the same episode have been built and checked privately. The owner reviewed the cold open and said the video and sound are good. Nothing has been uploaded, published or bought. Everything in section 14 still needs the owner's decision.

# The whole process on one page {#the-whole-process-on-one-page .nobreak}

| Stage | Output | Hard gate | Section |
|---|---|---|---|
| 0 · Topic gate | `topic.md` GO | Final outcome exists; no live AU case; no suppression order; demand proof; distinct angle; rotation passes | 2, 4 |
| 1 · Source pack | `SOURCE_LOG.md`, PDFs | ≥1 court record + ≥1 agency release + ≥1 independent outlet | 3 |
| 2 · Packaging first | `package.md` (10+ titles, 3 thumbnail concepts) | Premise gate, distinctness check, 160-px test | 10 |
| 3 · Script | `script.md`, `claims.csv`, `script_qa.md` | Linter 0 flags; every REVIEW cleared; rubric ≥85/100, no ⛔ | 5 |
| 4 · Voice | Kokoro parts, chapter WAVs, mastered VO | Whisper WER <3%, 0 unresolved proper nouns | 6 |
| 5 · Animatic | Low-res proxy, shot list coded R/E/M/A/N/P/T | Pace curve, "PowerPoint test", template test | 7, 9 |
| 6 · Build | Remotion chunks, finish pass, mix | Static-frame check, loudness −14 LUFS / −1.5 dBTP | 8, 9 |
| 7 · QA | `QA.md`, contact sheet, phone check | Fresh-eyes review; mute test; every box ticked | 9, 13 |
| 8 · Upload | Private upload → checks → schedule | Ad check, Content ID clear, AI-use answered, compliance.md | 11 |
| 9 · Judge | KPI rows at 24 h / 72 h / 7 d / 28 d | Decision rules D0–D19, tripwires | 12 |

**Typical clock for one 16-minute episode** on the current 2-vCPU sandbox: research and source pack 1–2 days; script and QA 1 day; voice 15–30 min plus checks; Remotion render ≈ 88 min; finish ≈ 85 min with the faster settings (≈ 2.9 h total render, ≈ 3.7–4 h at pilot settings). Start every episode at least **7 days** before its slot and never start a render in the final 24 hours.

**Where the research disagreed, this handbook follows what was built.** Earlier files planned Gemini TTS and red accents; the pilot uses Kokoro and amber. One file gives the AI-plate ceiling as 25–30% of runtime, the pilot 20%; this handbook uses **20%**. One fact-file row cites the wrong page for a concert detail, which was dropped from the script.

# 1 · Channel concept, audience, and why the old channels failed {#channel-concept-audience-and-why-the-old-channels-failed}

## 1.1 What the channel is

**One line:** cinematic, court-record investigations of real tech and cyber deceptions, where nobody broke in: someone was persuaded to open the door.

| Element | Decision |
|---|---|
| Name | **The Soft Heist** (`@TheSoftHeist`, thesoftheist.com). Handles, both .coms, X, TikTok `@thesoftheist` and USPTO came back clear in Dec 2026. **Working name only; the owner has not approved it.** Instagram and IP Australia checks still to run. `@softheist` on TikTok is taken, so use `@thesoftheist` everywhere. |
| Taglines | Primary: "No masks. No guns. Just a message that looked real." Short: "Real heists. No break-in required." |
| Format | Long-form documentaries of **14–20 minutes** (pilot: 16:25), one case per episode, told in numbered "Exhibits". Never padded. |
| Pillars (per 8 episodes) | 3 tech frauds and scam empires · 2 breaches and outages · 2 consumer scam reconstructions · 1 hacker history |
| Look | "Evidence Room": a dark, lit, physical world of real court pages, maps and filmed screens, one amber accent, film texture (section 7) |
| Voice | One synthetic narrator, Kokoro `am_michael` (section 6). Reports and attributes; never claims to be a person, an expert or an adviser. |
| Promise to the viewer | "We rebuild real cases from the court record." Every claim sourced on screen and in the description. |
| Tone | Forensic, calm, exact. Warm about people, quietly angry at schemes, never at victims. One small smile of irony per chapter at most. |
| Series marks | `FILE 0NN` case-file tab, docket stamp, trust labels, the S-O-F-T DTMF brand sting, "Case closed." / "Case still open." |

## 1.2 Who it is for

- **Core viewer:** adults in the US, UK, Canada and Australia who worry about fraud and hacks, for themselves or their parents. They like true crime, business-collapse stories and explainers, and they distrust sensationalism.
- **Tier-1 target:** at least **60%** of long-form views from US/UK/CA/AU (decision rule D9). Most cases are US federal cases because their records are public domain and richly documented.
- **What they reward** (audience research, 20c): facts they can check, real documents, victims treated with dignity, a clear payoff, no filler.
- **What drives them away** (20c top turn-offs): invented facts; stock footage that doesn't match; robotic or mispronouncing TTS; filler; slow intros and title sequences; templated sameness; pretending to be human; sound-alike voices of famous narrators; sensationalising victims; clickbait that attracts the wrong crowd.
- **Keep the viewer constant.** Vary structure and packaging every episode, but never vary the target viewer. Watch the hacker-history pillar in particular: it may pull a younger, gaming-adjacent Suggested neighbourhood [J].

## 1.3 Why the owner's earlier channels failed

A read-only Studio audit of his four existing channels (12 Dec 2026) found the same pattern everywhere: videos were shown to a small test audience, about 2% of them clicked, and YouTube stopped showing them.

| Channel | What it was | Lifetime result | Main failure |
|---|---|---|---|
| Terra Told | 30 "What If" long-forms (5–10 min) plus 114 Shorts | 31.5K impressions, **2.1% CTR**; long-forms 5–190 views; average view duration about 1:00–2:30 (13–28%) | Crowded generic format; 71% of impressions from Suggested at 2.5% CTR next to unrelated build videos; off-niche uploads; thumbnail style kept changing; slow intros; daily volume then gaps; 25K Shorts views produced 4 long-form views |
| Dead Unicorns | 47 fraud docs in 45 days (10 Oct–24 Nov 2026), up to 2 a day | 8.2K impressions, **2.1% CTR**; most videos under 30 impressions; 0–63 views | Obscure cases (Zentoshin, Bankai, Alta Bank); three title templates repeated ("Nobody Saw…", "Secret…", "The Real…"); volume diluted every upload; country of residence never set |
| The Human Story | 6 long-forms (6–8 min) | 3.1K impressions, 2.1% CTR; 8–96 views | Retention of 16–17% by 0:35–0:50 on the weak ones |
| SnipHaus | 30 Shorts of game/streamer clips | 444 impressions | Age-restriction notice (26 Nov 2026); reused-clip risk on the same Google account |

**The diagnosis, in six lines**

1. **Shown, then dropped.** About 2% CTR told YouTube nobody wanted the video, so impressions stopped at tens per video.
2. **Premise problem, not just style.** Obscure cases and generic "What If" topics gave strangers no reason to click.
3. **Formula plus volume.** 47 near-identical 8-minute videos in six weeks match the November 2026 "repetitive / mass-produced" review pattern exactly.
4. **Openings leaked.** Several videos lost 80%+ of viewers within 50 seconds; the best kept about 50% at 0:30 (our target is 60%+, ideally 65%+).
5. **Wrong length.** 5–9 minute explainers sit in the most crowded format and are below the 8-minute mid-roll line.
6. **Account risk.** A clip channel with an age restriction on the same account reinforces the separate-account plan.

## 1.4 How this channel avoids each failure

| Failure | What we do instead | Where |
|---|---|---|
| Obscure or generic premise | Famous or fresh court cases with measured demand; a premise gate before any design work; target first-week CTR **≥4%** | 2, 10 |
| Same title template | Five title frames in rotation; **kill any title that uses the same opening template as any of the last 4 uploads**; no frame 3× in a row | 10 |
| Volume | **Max 2 long-forms a week**, ≥48 h apart, never daily; launch as a 3-episode season | 12 |
| Leaky openings | 45-second cold-open spec, voice at 0.3 s, frame 1 = thumbnail object; target **0:30 retention ≥60%** (healthy ≥65%) | 5, 7 |
| Short crowded format | 14–20 minute cinematic documentaries | 5 |
| Changing look | One locked "Evidence Room" look with house marks; only thumbnails get tested | 7 |
| Shorts that never convert | **No Shorts until the long-form engine is proven** (≥3 long-forms with ≥1,000 impressions, median CTR ≥3%, median 0:30 ≥60%, and not before E6) | 12 |
| Shared account | A separate Google account owning a Brand Account channel; shares no owner, manager, AdSense or cross-promotion with the old channels | 11, 14 |
| Waiting two months to react | Tripwires at episode 6; decisions at 72 h, 7 d and 28 d | 12 |
| Uncontrolled second uploader | One owner, one pipeline: only the channel's own account uploads; no second tool ever posts | 11 |
| AI-claims trust gap | Honest About text and description line; never claim "no AI" or "human-made" | 11 |

**Pre-launch premise test (from the autopsy).** Every episode title must pass "would a stranger click this over a MrBeast video?" and score on the packaging checklist in section 10 before scripting starts.

# 2 · Case selection {#case-selection}

## 2.1 The topic gate (go / no-go)

Nothing is scripted until it passes all of these. Log the answers in `episodes/<slug>/topic.md`.

| # | Check | Pass condition |
|---|---|---|
| G1 ⛔ | Final outcome | Conviction or guilty plea **plus sentence**, or a final civil order. Charged-only cases are parked. |
| G2 ⛔ | Australia | No live proceedings (including appeal or retrial) for anyone we name. AU criminal cases only after verdict and sentence, ideally after appeal time. |
| G3 ⛔ | Orders and bans | No suppression or non-publication order; no identifiable sexual-offence complainant; no child at the centre as victim or defendant. |
| G4 | Demand proof | A rival video with large views on the premise, rich case-specific autocomplete, or a live news peg (2.3). |
| G5 | Gap | Coverage is Open or Thin (2.3), **or** we hold an angle from primary documents that rival transcripts don't contain. |
| G6 | Premise | Famous subject **or** one absurd concrete fact that fits in a 7-word title. |
| G7 | Rotation | Not the same scam type as the previous episode; not the same story structure as either of the last two; pillar mix holds. |
| G8 | Sensitive events | Not riding a live disaster or attack for keyword traffic. |
| G9 | Ads | If a child victim is central: decide now to accept a yellow icon or re-angle. |
| G10 | Visual rights | At least a handful of usable primary visuals (public-domain court and agency documents, OGL material), otherwise our own reconstructions. |

## 2.2 The scoring rubric (0–100)

Each factor is scored 1–5, then weighted. The weights live in `work/caseb/score22a.py`.

| Factor | Weight | 5 means | 1 means |
|---|---|---|---|
| Demand | 25% | 10/10 case-specific autocomplete in US/GB/AU, rival videos at 100K+ | No search signal at all |
| Coverage gap | 25% | Open: nothing on YouTube above ~5K views | Saturated: several videos over 500K |
| Hook | 20% | One absurd concrete fact a stranger repeats after hearing it once | Needs explaining before it's interesting |
| Legal finality | 15% | Sentenced, no appeal found | Charged or sued only |
| Sourcing / visual rights | 10% | Rich public-domain record, exhibits, judgments | Mostly copyrighted media |
| News freshness | 5% | Sentencing or ruling in the last 3 months | Story is years old with no new event |

Legal finality uses this ladder: **5** sentenced, no appeal found · **3** convicted or pleaded but appeal or sentencing pending, or civil settlement without admission · **1–2** charged or sued only.

Coverage labels: **Open** = nothing on the case above about 5K views · **Thin** = only news clips or one small explainer under 50K · **Covered** = at least one explainer at 50K–500K · **Saturated** = several videos above 500K.

**Thresholds [J]:** ≥80 is a strong candidate; 70–79 is a later-season slot or needs a sharper angle; below 70 needs a special reason. A score never overrides a ⛔ gate.

## 2.3 Demand checks (free, ~20 minutes per case)

1. **YouTube search**, relevance and view-count sort, US/English. List every video on the case with views, age and channel size. Note anything >50K views in the last 12 months or any upload in the last 90 days (the distinctness list for section 10).
2. **YouTube autocomplete** for the case name in US, GB and AU sessions. Rich = up to 10 case-specific suggestions ("bodycam", "documentary", "trial", "court"). Generic or marketing suggestions count as noise.
3. **News peaks**: the latest sentencing, ruling or appeal and whether wide outlets picked it up.
4. **Google Trends** set to YouTube Search, United States, where a term has enough volume. ⚠ UNVERIFIED for most individual defendants: name-level Trends usually reads near zero, and it was not run for the current bank.
5. **Studio Research tab** and vidIQ free once the channel exists.
6. Log the check in the episode folder. Views are public counts on the day; they are not Studio data.

## 2.4 The 31-case bank (as of 12 Dec 2026)

Ranked by the rubric. **Every status line must be re-checked within 48 hours of publishing.** Sources and URLs per case are in `research/22a-case-pipeline.md`.

| # | Case | Score | Coverage | Status note (12 Dec 2026) |
|---|---|---|---|---|
| 1 | UK SMS blasters: fake phone masts in car boots | 88 | Open | Four UK sentences in 6 months (latest 8 Dec 2026). UK defendants only; Toronto angle needs its own check |
| 2 | Zhimin Qian: 61,000 bitcoin, Britain's biggest seizure | 88 | Thin | Sentenced 11 Nov 2025 (11 y 8 m). **Civil recovery fight live**: report fairly, predict nothing |
| 3 | Matthew Lane: the PowerSchool breach | 87 | Open | Sentenced 14 Oct 2025 (4 years). Never show or describe any child's data |
| 4 | Davis Lu: the Eaton "kill switch" | 85 | Open | Sentenced 21 Aug 2025 (4 years). No appeal found; re-check 6th Cir docket |
| 5 | Gotbit / Operation Token Mirrors (the FBI's own token) | 85 | Open | Founder sentenced Jun 2025. 18 charged across the operation: **name only the convicted** |
| 6 | Michael Smith: AI songs + bot streams | 83 | Thin | Sentenced Oct 2026 (18 months). Unnamed co-conspirators stay unnamed |
| 7 | Ayeni ring: $19.6M from 231 homebuyers | 83 | Open | 10 years, affirmed 30 Sep 2025. Two co-defendants charged, not in custody: "charged" only |
| 8 | LockBit / Operation Cronos | 82 | Thin | Mixed: two pleaded guilty; alleged developer awaiting trial; alleged leader charged and at large. Spine = the police operation |
| 9 | NullBulge: fake AI-art tool → Disney's Slack | 81 | Open | Sentenced May 2026 (15 months) ⚠ UNVERIFIED: CDCA sentencing release not yet opened. Victim employee never named |
| 10 | Carl Rinsch: Netflix's $11M "White Horse" | 81 | Covered | 30 months; **appeal pending** (2nd Cir) |
| 11 | Amazon "Iliad" / $2.5B FTC settlement | 79 | Thin | Settled **without admission**. Recreate the flow; no Amazon UI screenshots |
| 12 | Cameron Wagenius: the soldier who hacked AT&T | 78 | Open | 70 months (25 Sep 2026) |
| 13 | Ohio "phantom hacker" laundering ring | 78 | Thin | All 8 sentenced (last Sep 2025) |
| 14 | Karim Baratov: Yahoo hack for FSB officers (CA) | 77 | Thin | 60 months (2018). Co-defendants charged, at large |
| 15 | Kevin Poulsen: radio phone lines for a Porsche | 77 | Open | 51 months (1995). Living public figure; stick to the record |
| 16 | "Invictus Obi" Okeke: Forbes cover to $11M BEC | 77 | Covered | 10 years (2021). Custody status not checked |
| 17 | Albert Gonzalez: the informant behind TJX | 76 | Covered | 20 years (2010). Custody status not checked |
| 18 | Nate: "AI" app run by people | 75 | Open | **Charged only; pleaded not guilty. Hold.** |
| 19 | Kubient: AI fraud-detector CEO faked revenue | 73 | Open | 1 year + 1 day (2025). Pair with Nate later |
| 20 | Noah Urban "King Bob": SIM swaps | 73 | Open | 10 years (2025). Appeal not checked |
| 21 | Connor Moucka: Snowflake | 73 | Thin | Pleaded guilty; **sentencing 27 Jan 2027** |
| 22 | Malone Lam: $245M bitcoin heist | 73 | Saturated | Pleaded guilty 8 Sep 2026; no sentencing date |
| 23 | Kentucky grandparent ring (Canadian call centres) | 72 | Thin | Final defendant sentenced Jun 2025 |
| 24 | Charlie Javice: Frank's fake customers | 72 | Covered | 85 months; on bail; **appeal pending** |
| 25 | LabHost: phishing by subscription | 69 | Thin | 8.5 years (Apr 2025, UK) |
| 26 | SafeMoon: the "locked" liquidity | 69 | Saturated | 100 months; **2nd Cir argument 27 Jan 2027** |
| 27 | Ozy Media: fake YouTube exec on the call | 67 | Covered | Sentence commuted; conviction stands; appeal pending. Politically charged |
| 28 | Raccoon Infostealer | 66 | Open | 60 months (Dec 2024) |
| 29 | Linwei Ding: Google AI secrets | 64 | Covered | **Acquitted of all 7 espionage counts**; convicted of trade-secret counts; cross-appeals live. Never "spy" or "espionage" |
| 30 | Maxwell Ikebudu: Victorian email-hijack scam (AU) | 62 | Open | Leave to appeal refused Dec 2025. **Read the VSCA judgment and check for suppression orders before scripting** |
| 31 | Crypto ATMs / Athena Bitcoin | 60 | Covered | **Allegations only** (DC AG suit) |

**Excluded as brand-unsafe:** Clapsis, Pikesville, Schulte, Conor Fitzpatrick / BreachForums. Hushpuppi: saturated.

**Also in hand, outside the 31:** the three launch dossiers in `research/17-episode-dossiers.md` (Arup deepfake call, MGM Resorts help-desk call, Christina Chapman laptop farm) and the 50-idea bank in `research/08-demand-idea-bank.md`.

## 2.5 The top 10 uncovered by YouTube

Suggested production order, with the reason each sits where it does:

1. **Zhimin Qian** — the biggest demand of the uncovered set (10/10 autocomplete in all three markets), a live legal news hook, and no English documentary above 15K views.
2. **UK SMS blasters** — four fresh UK sentences; every UK-focused video is under 200 views. Explain "fake base station" at red-flag level only.
3. **PowerSchool / Matthew Lane** — parents and teachers; strong human arc; only local-news clips exist. Needs a story title, not a keyword title.
4. **Davis Lu** — short, clean, universal insider-revenge story. "Kill switch" search is swamped by car tutorials, so the title must carry the story. Show the function's name only, never working code.
5. **Token Mirrors** — the FBI built its own crypto token as a sting. Wide open (max 2.7K views).
6. **Amazon "Iliad"** — mass-audience consumer angle; settlement without admission; our own recreation of the cancel flow.
7. **Michael Smith** — AI songs and fake listeners; package around the person, not the jargon.
8. **LockBit / Cronos** — police seized the gang's own leak site; handle the mixed statuses carefully.
9. **Ayeni homebuyers** — the fear of losing a house deposit at closing.
10. **NullBulge** — Disney plus "the AI tool was malware".

Mix of the top 10: UK 2, US 7, global 1. Australian and Canadian coverage comes later from Baratov, Moucka and Ikebudu.

**Status caveats that change the narration:** Ding (espionage acquittal), Rinsch, Javice and Watson (appeals), Lam (no sentencing date), Moucka (sentencing 27 Jan 2027), SafeMoon (argument 27 Jan 2027), Qian (civil recovery appeal), Token Mirrors co-defendants. Each needs a fresh docket check within 48 hours of publishing.

## 2.6 Variety mix

- **Pillar mix over every 8 episodes:** 3 tech frauds and scam empires · 2 breaches and outages · 2 consumer scam reconstructions · 1 hacker history. Never drop a pillar below 1 per 8 before video 40. **Never two consecutive episodes on the same scam type.**
- **Story skeletons:** at least 4 different skeletons in any 5 episodes; never the same skeleton twice in a row (section 5.3).
- **Cold-open type, title frame, thumbnail layout and music beds** rotate independently (sections 5, 8, 10).
- **Geography:** mostly US federal cases (public-domain records), with UK cases where OGL or Open Justice material exists, and AU/CA cases only when concluded. **No re-uploads of a topic**; if a rival ships our angle first, switch to the next unused fact or case.
- **Variety audit before E5, E10, E15…** on 7 axes: skeleton, title frame, thumbnail layout, music bed and cues, pacing (intro length, chapter count, reveal position), pillar or mechanism, and audience coherence (median on-topic suggesting videos per pillar). Any axis with 4 or 5 identical values out of the last 5 changes in the next video. Log it in `ops/decisions-log.md`.
