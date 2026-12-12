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

# 3 · Research and sourcing {#research-and-sourcing}

## 3.1 The minimum source pack (every episode)

| Required | What counts | Saved as |
|---|---|---|
| ⛔ ≥1 primary court record | Judgment, sentencing remarks or transcript, plea agreement, Statement of Offense, judgment and commitment order, final civil judgment or consent order | PDF in `work/sources/<slug>/docket/` with URL and date accessed |
| ⛔ ≥1 official agency release | DOJ / USAO, FBI, FTC, SEC, CPS, SFO, NCA, City of London Police, CDPP, AFP, ASIC | Text or PDF in `work/sources/<slug>/web/` |
| ⛔ ≥1 independent journalism source | Reuters, AP, BBC, ABC, Guardian, WSJ, Bloomberg, specialist security press. Ideally two | Link and date in the source log |
| The defence side | Plea, denials, defence sentencing memo, allocution, appeal filings | So the episode is fair and the fair-report defence holds |
| Status | Appeals, resentencing, pardons or commutations, related civil suits, co-defendants | Status table in the source log, dated |

**The originality rule ⛔.** The script must synthesise several sources into our own narrative. No passage of more than about two sentences may track one press release's wording, and the originality layer (how it worked, the red flags, what the record shows, why it matters) must make up at least 40% of runtime. Reading a DOJ release aloud over graphics is a "reused content" pattern even though the text is public domain.

## 3.2 Where to find records (all free first)

**United States**

- **CourtListener / RECAP Archive** (`courtlistener.com`): free copies of millions of PACER filings and docket alerts. **Start here.** The Chapman source pack was built entirely from RECAP, DOJ, State and BOP pages for **$0**.
- **PACER** (`pacer.uscourts.gov`): $0.10 per page, maximum $3 per document; fees are waived if you accrue ≤ $30 in a quarter. Search by case number to avoid search charges. Buy only what RECAP lacks, and only with the owner's approval (any spend).
- **DOJ press releases** (`justice.gov/news`) and every US Attorney's Office (`justice.gov/usao`): sentencing announcements with case numbers. Public domain.
- **FBI** press releases and **IC3** PSAs; **FTC** cases and proceedings; **SEC** litigation releases (watch for "neither admit nor deny"); CFPB, US Postal Inspection Service and Secret Service newsrooms.
- **BOP inmate locator** for custody and projected release dates.

**United Kingdom:** CPS news, SFO case pages, City of London Police and NCA news (Crown copyright: use only where the page says OGL v3), **Find Case Law** (`caselaw.nationalarchives.gov.uk`, Open Justice Licence), Judiciary.uk sentencing remarks, Report Fraud.

**Australia:** CDPP case reports, AFP news, ASIC newsroom, ACCC/National Anti-Scam Centre (Targeting Scams report, CC BY 4.0), AustLII (browser only; it blocks scripted access), NSW Caselaw, Federal Court judgments.

**Canada / NZ:** CanLII (browser), Canadian Anti-Fraud Centre (alerts, not a court source), NZ NCSC.

## 3.3 The PACER → CourtListener → DOJ workflow

1. **Find the case number** from the DOJ/USAO release (for example `1:24-cr-00220-RDM`).
2. **Open the CourtListener docket** (search by case number). Note the RECAP prefix (for example `gov.uscourts.dcd.268378`). Every filed document follows the pattern `https://storage.courtlistener.com/recap/<prefix>/<prefix>.<ECF>.<attachment>.pdf`.
3. **Download every available entry** into `work/sources/<slug>/docket/` as `ecf<N>.<att>.pdf`. Priority order: indictment or information; plea agreement; Statement of Offense; both sides' sentencing memos and exhibits; judgment; sentencing transcript; forfeiture and restitution orders; search-warrant affidavits (often filed in a related district, e.g. a magistrate case such as `2:23-mb-06160`).
4. **Extract text.** Text-layer PDFs go to `docket/txt/`. Scanned PDFs are OCR'd (Tesseract) to `docket/ocr/`. **OCR has character errors** ("Tijn", "T do it", "Icast", "J don't" in the Chapman set): every on-screen quote is typed from the page image, never from OCR.
5. **Render pages at 300 dpi** for anything that will appear on screen (`pdftoppm -r 300 -png`), then tone to paper in the build (section 7).
6. **List what is missing** (entries not in RECAP, sealed items, the presentence report, which is never public). Only buy from PACER with approval.
7. **Cross-read the agency release against the record.** Where they differ, the court record wins, and the script says "according to the court". Example: DOJ's forfeiture figure carried a typo; the court's $284,666.92 is the one used.
8. **Related cases:** co-defendants, the people the scheme served (aliases, John Does), sister cases (for Chapman, the Didenko docket) and any civil suits.

## 3.4 The source log format

One file per case: `work/sources/<slug>/SOURCE_LOG.md`. Header block, then tables.

```
# Source log — <Name> (U.S. v. <Name>, <court> <case no.>, Judge <name>)
Compiled <date>. Cost: $<n>. Paths relative to work/sources/<slug>/.
Text: docket/txt/*.txt (text layer) and docket/ocr/*.txt (OCR; check page image before quoting).
CourtListener docket: <url> (RECAP prefix <prefix>).
Not in RECAP: <ECF list>.

## A. Docket
| ECF | Filed | pp | What it is (key paragraphs and pages) | Local file | URL |

## B. Agency releases   ## C. Journalism   ## D. Related cases   ## E. Status (dated)
```

The **claim log** sits beside the script as `episodes/<slug>/claims.csv`, one row per factual sentence or number:

`clock, sentence, tier (R/A/C/I), source doc, page/¶, on-screen source strip, REVIEW word cleared? (y/n + why)`

Rubric line 16 fails if any spoken sentence lacks a row. An auto-built log (the Chapman one has 158 rows) still needs a **human pass reading each row against its page**.

**Rights log** (`episodes/<slug>/rights.csv`): every visual → creator, licence (public domain / OGL / Open Justice / CC BY / CC0 / Mixkit / fair dealing purpose / our original / AI-generated), attribution text, where it is used, AI tool + prompt + date for any generated image.

## 3.5 Verifying numbers

- Use the **stipulated** figure where one exists (Statement of Offense, plea) and tier it COURT RECORD. Example: Chapman's company count is "more than 300" from Statement of Offense ¶10, not the sentencing memo's 309; the money figure is "at least $17.1 million of revenue", worded exactly as the record words it.
- Say what a number **is**: "revenue the scheme generated, by the IRS's estimate", never "stolen" when the record doesn't say stolen.
- Show revisions openly ($6.8M at indictment → $17.1M later, struck through and re-typed).
- Benchmarks we compute ourselves get an **"OUR MATH"** label and a cited basis (Chapman: $952,109 in wages ÷ BLS median full-time pay of $64,064 a year = 14.9 years, "about fifteen years of typical pay").
- Search the whole docket text for any figure before using or dropping it (the "296" check in the pilot found it only in an unrelated wage cell).

## 3.6 The 48-hour status recheck ⛔

Within **48 hours of publishing** (the T‑48h gates run Mon 09:00 and Fri 09:00 Canberra), re-check and log:

- [ ] The docket: new entries, appeal notices, resentencing, sealed filings.
- [ ] BOP locator or equivalent for custody and release date (any "as of December 2026" line must still be true).
- [ ] Every co-defendant, alias and John Doe named in the script: still charged / at large / convicted?
- [ ] Pardons and commutations (Ozy's sentence was commuted; the conviction stands).
- [ ] New suppression or non-publication orders.
- [ ] Newer events that change a spoken claim (for Chapman: newer DOJ laptop-farm sentences would break "seventh and eighth such sentences in five months").
- [ ] Rival uploads on the same angle in the last 7 days (section 10 distinctness).

**If anything changed:** pull the episode from the schedule, publish the next banked episode instead, and re-script before it can go out (decision rule D14).

# 4 · Legal and ethics rules {#legal-and-ethics-rules}

*This is how we work, not legal advice. The owner lives and holds assets in the ACT, so a video watched in Australia is published in Australia (Dow Jones v Gutnick) and Australian defamation, contempt and privacy law are our biggest exposure. A pre-publication defamation consult (about A$770) is recommended before the first episode naming an Australian (⚠ quote from research, not confirmed with a firm).*

## 4.1 The ten hard rules

1. **Only tell finished stories as fact.** State guilt only where there is a conviction, a guilty plea, or a court or regulator finding against that person. "Scammer" and "fraudster" go only on convicted or adjudicated people.
2. **Report the record; don't add to it.** Narration must read as a fair summary of the judgment, sentencing remarks, indictment or release. Anything we add (opinion, colour, inference) is outside the fair-report and public-documents defences and must stand on its own truth.
3. **No live criminal cases from Australia.** Once someone is charged, publishing anything with "a real and definite tendency" to prejudice the trial is contempt, even if true. AU criminal cases only after verdict and sentence.
4. **Check for suppression and non-publication orders and identification bans before every episode.** Never identify a sexual-offence complainant or a child in criminal proceedings, in any country.
5. **Victims are anonymous by default**, by initials exactly as the record uses them. Name a victim only if they went public themselves and it adds something. Never show a victim's face, phone, email, address, account numbers or handwriting.
6. **Blur all personal contact data, including the scammer's**: phone numbers, emails, wallet addresses, URLs, QR codes, account numbers, names on screenshots.
7. **Explain how a scam worked; never how to run it.** Psychology and red flags only. No step order, commands, configs, tool names that enable the attack, or working links. Defang any URL shown (`hxxps://example[.]com`) or blur it.
8. **Put the protective context inside the video**: the outcome, the red flags, where to report. YouTube's documentary exception looks at what is in the video.
9. **Use only material we have rights to** (4.6). Default to our own reconstructions.
10. **No AI likeness or voice of any real person, ever** (tightened in Dec 2026 because likeness detection is now open to any adult on mobile and likeness claims can block a video).

## 4.2 Wording by evidence tier ⛔

Every factual sentence carries a tier tag in the script (`{R}` `{A}` `{C}` `{I}`), and the verb must match it.

| Tier (on-screen label) | Use | Never use |
|---|---|---|
| **RECORD** — plea, judgment, finding (`COURT RECORD`) | "admitted", "she pleaded guilty to", "the judge found", "her plea admits" | "allegedly" |
| **ALLEGED** — indictment, affidavit, prosecution memo (`PROSECUTORS ALLEGE`) | "prosecutors say", "the indictment alleges", "an FBI agent swore", "the affidavit says" | "she did" as a flat fact |
| **CLAIMED** — her account, the defence, a company (`HER POSITION`, `HIS POSITION`) | "she says", "her lawyers wrote", "she told the judge", "Radio-Canada and the CBC reported" | "in fact" |
| **INFERENCE** — ours (`OUR MATH`, `WE THINK`) | "we think", "it looks like" — rarely, always flagged in the claim log | anything presented as fact |

- **Attribution comes first**: "Prosecutors say the workers were North Korean", never "The workers were North Korean, prosecutors say."
- **"Reportedly" is banned.** Name the source: "Bloomberg reported", "an FBI agent swore".
- **"Convicted" only after a plea or verdict.** Charged people are "charged… presumed innocent" with their plea and current status.
- **Settled civil cases:** "settled without admitting or denying" when that's what the order says; never upgrade to "admitted" or "convicted".
- **Acquittals and dropped charges lead.** A new video that recounts an allegation without the acquittal conveys a fresh, indefensible imputation.
- **Status tag at first mention ⛔**, spoken: "Christina Chapman. Convicted. Says she never knew…" / "Charged under an alias. Presumed innocent. Still at large."
- **Dated status:** say "as of [month year]" for anything that can change.
- **Titles, thumbnails, Shorts hooks and the first 30 seconds are judged as part of the publication.** Run the imputation test: watch only those. What would an ordinary viewer conclude about each named person (guilt / reasonable grounds to suspect / grounds to investigate)? Can the record prove that level?

## 4.3 Who may be named, and how

| Person | Name them? | How to describe |
|---|---|---|
| Convicted / pleaded guilty, final | Yes | "pleaded guilty to…", sentence; quote the judge. Re-check appeal status. |
| Convicted, appeal pending | Yes, carefully | Same, plus "is appealing". |
| Charged, not tried | Avoid as lead subject; if essential, attributed | "was charged with… prosecutors allege… has pleaded not guilty". AU: not until verdict. |
| Civil defendant, settled | Yes, precisely | "settled without admitting wrongdoing". |
| Civil defendant, complaint only | Avoid, or strictly attributed | "the SEC's complaint alleges…" plus status and response. |
| Acquitted / dropped | Only with the outcome stated prominently | Lead with the acquittal. No "got away with it". |
| Uncharged helpers, associates, mules, family ⛔ | **No** | Chapman: "two assistants… Neither was charged, and neither is named here." Never shown. |
| Companies the record anonymised ⛔ | **No** | "an insurer", "an aerospace company", "a top-five television network". |
| Uncharged occupants or bystanders | No | Chapman's late-twist raid: occupant never named; city only; "hasn't been charged, and the court records are sealed", attributed to Radio-Canada/CBC. |
| Victims | No by default | Initials as in the record ("Cody W."), or "a 72-year-old retiree from Ohio". Never minors; never sexual-offence complainants. |
| Executives of breached firms | Only as the record names them | Never depicted; never framed as wrongdoers unless the record says so. |

## 4.4 Victims and real people on screen

- **Victims come first.** They appear before the perpetrator's details and luxury, are introduced by what it cost them, are never blamed, and are never asked "why didn't you…". Banned: "fell for", "gullible", "should have known", "naive", "how could anyone", "duped".
- **No first-person voice for any real person ⛔.** Never voice a victim (YouTube removes content that realistically simulates deceased *or abused* individuals describing what happened to them). Never clone or imitate a defendant.
- **The Silence Rule.** A perpetrator's or victim's own written words appear **on screen in silence** (2–3 s, music out), never voiced. Chapman's pilot uses it four times ("I do it practically EVERYDAY!", "I did my best to copy your signature.", "I am willing to try one more time.", "I can go to FEDERAL PRISON…"). Other messages are paraphrased in the third person with the exact text on screen.
- **Profanity is bleeped** on screen and in audio, and never appears in a title or thumbnail.
- **Deaths and self-harm:** brief, non-descriptive, attributed, with a support line on screen. Never the method.
- **Sensitive personal history** (including the perpetrator's) only where it explains the mechanism, only from the person's own public account, and briefly.
- **Emotional register:** steady, not sentimental. Music never "cries" over a victim card. Silence does the work.

## 4.5 Redactions (build a per-case master list before any visual work)

Example: the Chapman redaction master list.

1. Identity-victim full names wherever they appear: use initials only, as the Statement of Offense does.
2. SSN fragments, card fragments, account numbers, US Marshals numbers.
3. Home street addresses, phone fragments, every email address, the Gmail URL on a receipt.
4. Sticky notes on FBI evidence photos (paint them out).
5. Uncharged assistants: never named, never shown.
6. Signatures of private people (victims; the defendant optional). Judges' and prosecutors' signatures may stay.

**Page discipline.** Show only pages you have checked line by line; prefer pages the court already redacted. Keep a "never show" list (Chapman: affidavit pp1, 8, 19). A spouse's first name and an email header inside a victim statement are blurred. Software brand names in exhibits are blurred where they would act as a how-to (remote-desktop tool on a release-conditions page).

## 4.6 Copyright and material rights

| Material | Status | Rule |
|---|---|---|
| US federal works: DOJ/FBI/FTC/SEC text, federal opinions, indictments, plea agreements, federal agency video | Public domain (17 U.S.C. §105) | Free to show and quote. **Not** their seals or logos, third-party photos inside filings, or Canadian RCMP images inside US affidavits. |
| US filings by private lawyers | Not government works | Quote briefly in commentary. |
| UK gov material | Open Government Licence v3 where stated | Attribute: "Contains public sector information licensed under the Open Government Licence v3.0." Logos excluded. |
| UK judgments (Find Case Law) | Open Justice Licence | Quotable, including commercial use. |
| Australian judgments | Crown/court copyright | **Australia has no fair use.** Only fair dealing for reporting news or criticism/review, with acknowledgement. Quote extracts; no footage. |
| ACCC Targeting Scams report | CC BY 4.0 | Credit it. |
| News broadcast footage | Owned and Content-ID'd | ≤10 s per clip, ≤30 s per episode, only when discussing that coverage, credited on screen, **never in the first 60 s, never in thumbnails**. |
| State court TV, Court TV, Law&Crime feeds, bodycam | Owned / varies by state | Treat as licence-needed. |
| Agency photos and news frames in thumbnails | — | Never, unless licensed (*Richardson v Townsquare*, 2d Cir. 2026: screenshots as header images were not de minimis). |
| Company UIs (e.g. Amazon's cancel flow) | Company copyright | Recreate as our own graphic. |

## 4.7 "How a scam worked, never how to run it"

| Do | Don't |
|---|---|
| One hop per sentence, at the level of what the victim saw and felt | Step order a viewer could follow |
| Name the category: "remote-access software", "a fake base station", "an unpatched VPN" | Name the tool, version, config or command |
| Show the function name only (Davis Lu: `IsDLEnabledinAD`) | Show working code |
| Explain the failure ("the help desk reset the password on a phone call") | Explain the exploit chain |
| Red flags and where it could have been caught | Where to buy the kit, how to avoid detection |
| Scam pitches only as short excerpts labelled "Scam pitch, shown for analysis" | A pitch as a standalone segment |
| Defanged or blurred URLs, numbers, wallets | Any live link or contact detail |

YouTube's advertiser guidelines put "content meant to educate viewers on how to gain unauthorized access" in the **no-ads** category, so this rule protects both the audience and the revenue.

## 4.8 The narrator is a reporter, not an adviser

- Never claims to be a person, an expert, a detective, a former agent, a lawyer or a financial adviser. No name, no backstory, no "I". "We" = the desk, at most about 4 times an episode.
- "Protect yourself" segments stay general and attributed to agencies ("the FTC says never pay by gift card").
- No legal interpretation in our own voice: "this is illegal under…" becomes "prosecutors charged him under…".
- The 3 Checks end with "General safety information, not advice."

## 4.9 If a complaint arrives

1. Log it the same day (complainant, video, timestamp, imputation alleged).
2. For privacy complaints: answer with the public-record basis, or use Trim/Blur. Don't make the video private as a first move.
3. For an Australian **concerns notice**: unlist or trim while assessing, reply within days, and get legal advice before the 28-day offer-to-make-amends window closes.
4. Never pay anyone offering to "stop" complaints; report them. Log repeat complainants (weaponised complaints are a documented pattern against exposé channels).
5. Corrections: pinned correction, Studio-editor fix where possible, a note in the description.
6. Review old episodes once a year for appeals or acquittals.

**Structural protections [J]:** publish through a company rather than personally; consider media liability insurance once there is revenue; keep source packs indefinitely (the AU limitation period is one year from upload, extendable to three).

# 5 · Script craft {#script-craft}

## 5.1 Targets at a glance

| Measure | Target | Pilot (Chapman, measured) |
|---|---|---|
| Runtime | 14–20 min; default 16:00 | 16:25.7 rendered |
| Spoken words | ~2,450 at 155 wpm (16 min) | 2,552 |
| Cold open | ≤45 s, 100–120 words, 160–170 wpm | v2: 44.9 s, 105 words |
| Sentence length (body) | mean **10–13** words, SD **≥5**, **18–32%** ≤6 words, **≤5%** ≥25 words | mean 10.5 · SD 5.9 · 30% · 1% |
| Sentence length (cold open) | mean **6–10** | 6.6 |
| First number or date | by word **10** (ideally word 0–2) | word 1 |
| Micro re-hooks ⟲ | **13–20**, no gap >75 s | 20 ⟲; longest gap 69 s |
| Premise returns ◆ | every 2–3 min | 7 (two gaps over 3 min: lost a point) |
| Chapter cliffhangers ▲ | 4–5, each worded fresh | 4 |
| Promise 1 paid | 40–55% of runtime, with Promise 2 opened in the same breath | 46% |
| Late twist | 85–92% | chapter at 84%, key beat at 90% |
| but/so links | ~7–12 per 1,000 words; "and then" = 0 | 7.1 per 1k; 0 |
| Questions | ≤2 per chapter | — |
| Rubric | ≥85/100, no ⛔ | 90/100 |

These numbers come from measuring 12 reference documentaries (`work/scriptcraft/stats.json`). The narrated, faceless 2025–26 hits closest to our format (Blackfiles, fern, Fortune & Fall, Hadalogy, Cold Brew Files) sit at a mean of 9.8–13.9 words per sentence. Presenter-led channels that write 17–21-word sentences (LEMMiNO, MagnatesMedia) get away with it because of a distinctive human voice; a synthetic voice reading 30-word sentences sounds like a news reader.

## 5.2 The 25 rules

**L** = the linter checks it · **H** = a human checks it with the rubric.

**A · The opening (0:00–0:50)**

| # | Rule | Check |
|---|---|---|
| R1 | Line one is a dated, specific moment: a day, a place and one concrete action, with a number or date in the first 10 words. Never background, never a greeting. | L (no date in 20 words → COLD OPEN flag) + H |
| R2 | A stakes number in the voice (and on screen) by ~0:25, ideally 0:12, and **benchmarked** ("roughly $150,000 for a toy"). | L (a spoken hundred/thousand/million/billion/percent/dozen within 60 words) + H |
| R3 | The reversal by ~0:20, shown not announced ("The camera found a woman in Arizona."). Never "you won't believe what happened next". | L bans announcing phrases + H |
| R4 | Open the information gap on purpose by 0:35–0:45: name what is missing ("one login, from a city on the North Korean border"), not just that something is missing. | H; L reports ?P1 timing |
| R5 | Hand over the **what** early and withhold the **how**. By 1:30 the viewer knows the scale, the people and the outcome; they stay for mechanism and motive. | H |
| R6 | Cold open ≤45 s and 100–120 words. No greeting, logo, sponsor or "in this video". | L |

**B · Structure and momentum**

| # | Rule | Check |
|---|---|---|
| R7 | Restate the core question in **new words** at every chapter turn. Same question, never the same sentence. | H (◆ markers); L caps questions at 2 per chapter |
| R8 | Re-hook every 45–75 s and mark it: ⟲ micro re-hook (a new fact that changes the stakes, a "but", a dated number), ◆ premise return to the cold-open moment, ▲ chapter cliffhanger (a statement with a new fact). | L (RE-HOOK GAP >75 s) |
| R9 | Pay Promise 1 at 40–55% and open Promise 2 in the same breath. Late twist at 85–92%. Never resolve one question unless another is visibly open. | L prints ?P/!P timing as % |
| R10 | Link beats with **but** and **so/therefore**, never **and then**. Every beat answers "it moves forward because…". | L (AND-THEN; counts) + H |
| R11 | Mechanisms one hop per sentence, at the level of psychology and red flags. Never a how-to. ⛔ | H |
| R12 | End with the echo line, then a spoken bridge, then a hard cut. No recap, no "thanks for watching". | H; L bans the phrase |

**C · Sentences and words**

| # | Rule | Check |
|---|---|---|
| R13 | Short and uneven rhythm (targets in 5.1); never three sentences in a row within ±2 words of each other. | L (FLAT RHYTHM, LONG >25) |
| R14 | One idea per sentence; subject next to its verb; no stacked clauses. | L (LONG) + H |
| R15 | Numbers are spoken words in the VO, digits on screen only. No more than two big numbers per sentence. Round on air, exact on screen. | L (DIGIT/SYMBOL, NUMBER-DENSE ≥3) |
| R16 | Benchmark every number that matters: a ratio, a per-person figure, a familiar object, "fifteen years of typical pay". | H |
| R17 | Attribution first. | H + claim log |
| R18 | Certainty words match the evidence tier, every time (4.2). ⛔ | H; L raises REVIEW |
| R19 | Name the source; never "reportedly", "experts say", "some say", "many believe", "it is said". | L (BANNED) |
| R20 | No AI tells, filler, victim-blame or genre clichés (5.9). | L |

**D · People and the law**

| # | Rule | Check |
|---|---|---|
| R21 | Every person gets a spoken status tag at first mention. ⛔ | H |
| R22 | Victims before perpetrators' details, initials only, never blamed. Perpetrators' own words on screen in silence (Silence Rule), never voiced. Profanity bleeped. ⛔ | H; L bans victim-blame words |
| R23 | Never name uncharged helpers; anonymised companies stay anonymous; add no colour the record doesn't hold. ⛔ | H |

**E · Voice**

| # | Rule | Check |
|---|---|---|
| R24 | Write each VO line exactly as the voice should say it: no digits, symbols, brackets, slashes, "e.g.", "i.e.", "etc."; only the four pause tags; CAPS on at most one word per paragraph; spell out anything the voice might misread. | L + `tts_prep_kokoro.py` refuses export |
| R25 | Read it aloud, render it, round-trip it: Whisper transcript diffed against the script, WER <3%, 0 unresolved proper-noun errors. Rewrite any line you stumble on. | H + voice QA |

## 5.3 Structure: five rotating skeletons

Never the same skeleton twice in a row; at least 4 different skeletons in any 5 episodes. Suggested rotation for the first 8: S1 → S4 (victim clock) → S3 → S2 → S4 (heist) → S5 → S1 → S3.

| Skeleton | Best for | Shape (% of runtime) |
|---|---|---|
| **S1 · The One Question** (from Cold Brew Files) | Embezzlement, BEC/invoice fraud, insider fraud, elder fraud caught by a teller | 0–8 discovery moment → scale → "three failures" → thesis · 8–25 who they were, how trust was built · 25–45 the mechanism, one transaction end to end · 45–55 contrast re-hook, return to discovery · 55–75 investigation → arrest · 75–88 plea, sentence, what came back · 88–96 late twist (institutions, where they are now) · 96–100 checks → echo → bridge |
| **S2 · The Detail** (from Hadalogy) | Famous breaches retold; "what investigators found in the logs" | 0–5 one tiny artefact reverses the public story → two questions · 5–15 people, then setting · 15–30 the event as the public saw it → myth correction · 30–45 method → answer Q1 · 45–70 Q2 → forensics → institutional failure · 70–85 official finding · 85–95 late new fact · 95–100 callback |
| **S3 · The Textbook Mistake** (from Fortune & Fall) | Company or platform failures, crypto collapses, a security product that made things worse | 0–6 peak → crash → eliminate the obvious → paradox · 8–20 origin · 20–40 the machine in 3 labelled layers · 40–48 steelman the decision → why it was fatal · 48–65 collapse in dated numbers → second paradox · 65–85 now · 85–97 "our view" (fenced as opinion) → 3 checks · 97–100 bridge |
| **S4 · Two Stages** (from Blackfiles + Caser) | Crypto heists, SIM-swap crews, fake-support takeovers, voice-clone calls | 0–5 present tense at the moment money moves → pre-announce the downfall · 5–10 the whole mechanism in 60 s · 10–45 three planning chapters, each ending on a double question · 45–60 minute-stamped execution · 60–75 where the money went · 75–90 the human slip · 90–100 what came back → checks → echo. **Victim-clock variant** (our core): the same skeleton from the victim's phone, "11:02 a.m., the first text". |
| **S5 · Inside the Machine** (from WSJ + fern) | Laptop farms, scam compounds, deepfake factories, any case with rich exhibits | 0–4 a real artefact that shows the deception · 4–8 voice montage of the cast (quotes on screen) → thesis and what our evidence is · 8–30 thread A, operators · 30–50 thread B, the facilitator · 50–70 thread C, the victim · 70–82 follow the money → how they got caught · 82–92 evolution and stakes · 92–100 victim now → checks → bridge |

Also rotate the **ending type** (echo line / quiet callback / open sequel / ironic line / victim's present day), the **chapter count (5–9)** and the **midpoint position (40–55%)**.

## 5.4 The 16-minute template (default S5 braided)

Copy into `episodes/<slug>/script.md`. Word budgets are ±10%. Clock times are at 155 wpm.

| Clock | Chapter | Words | Must contain |
|---|---|---|---|
| **00:00** | COLD OPEN (mode: Hook) | 100–120 | Dated moment by word 10; reversal by 0:20; stakes number by word 60; status tag; named gap `?P1` by 0:45 |
| **00:45** | TITLE CARD | — | `FILE nnn · U.S. v. NAME · docket no.`, ≤2 s, brand sting |
| **00:50** | EXHIBIT A — the offer / the start | ~330 | A scene, dated (no context dump); victim or human detail; channel promise in one line at ~1:30 plus one soft subscribe ask; ◆ ~2:15; ▲ ~3:00 |
| **03:00** | EXHIBIT B — the names / the victims | ~370 | Victims first, initials; ⟲ ~3:45, ~4:20; ◆ ~5:00; ▲ ~5:30. Natural mid-roll after 5:30 |
| **05:30** | EXHIBIT C — the machine / in their own words | ~350 | Silence Rule here (3 s); ⟲ every 30–35 s; ◆ ~7:25 |
| **07:40** | MIDPOINT (mode: Reveal) | ~170 | `!P1` answer shown on a map or document (48–55%); `?P2` in the same breath |
| **08:50** | EXHIBIT D — what they knew / the defence | ~300 | Steelman plus defence card; ▲ ~10:45 (natural mid-roll) |
| **10:45** | EXHIBIT E — how it ended / the slip | ~270 | Told honestly (if the record doesn't rank the threads, say so and order them by date); late subscribe ask tied to a cliffhanger, once |
| **12:30** | EXHIBIT F — the Ledger (mode: Court outcome) | ~180 | Charges, plea, sentence vs guidelines, recovered vs lost, "status as of month year" |
| **13:40** | LATE TWIST (mode: Reveal) | ~160 | A fact the viewer didn't see coming; `!P2` (85–92%) |
| **14:40** | THE 3 CHECKS (mode: The 3 Checks) | ~140 | For institutions / for you / for someone you love, each tied to a fact in this file; reporting lines on screen; "General safety information, not advice." |
| **15:35** | ECHO | ~40 | Restate the cold-open action as the theme; "Case closed." / "Case still open." |
| **15:50** | BRIDGE | ~25 | The shared question → the next episode by name → hard cut |

**Before writing a word**, fill the promises block at the top of the script:

```
<!-- PROMISES
emotional:  tense / eye-opening, never melodramatic
interest:   exact case + exact mechanism
structural: a journey: how X happened
P1 (opened by 0:45, paid 40–55%): the named gap
P2 (opened at P1 payoff, paid by the twist/end): the bigger question -->
```

**Reporting lines for the 3 Checks** (on screen only; the VO says "on screen now"): US **IC3** (ic3.gov) · UK **Report Fraud** (replaced Action Fraud on 4 Dec 2025 for England, Wales and NI; Scotland: Police Scotland 101) · Australia **cyber.gov.au** ("Submit a report") · Canada **CAFC**. Re-check each link per episode.

## 5.5 Cold-open rules, second by second

| Clock | Voice | Picture | Sound |
|---|---|---|---|
| 0:00.0–0:00.3 | First word lands by 0.3 s. No breath, no music lead-in | **Frame 1 = the thumbnail's focal object, already moving.** No black frame, logo or title | A diegetic sound under the first word (paper slide, notification) |
| 0:00–0:05 | Line 1: the dated, specific moment | One continuous action; camera pushes in on the key detail | Room tone and diegetic sound; music absent or near-inaudible |
| 0:05–0:12 | Line 2: stakes, with a benchmark | A cut to the human (victim or worker, labelled reconstruction) | A low pulse fades in ≥28 dB under the voice |
| 0:12–0:20 | Line 3: the reversal | Hard cut on the reversal word to the overlooked object, highlight drawn | A hit (~10 dB under the voice), then 0.5 s of music drop |
| 0:20–0:35 | Line 4: Promise 1 as a named question, and what's withheld | Tease 2–3 **real** later scenes (≤2 s each): the filing, the map, the order | The episode's mood cue establishes |
| 0:35–0:45 | Line 5: why it matters + the gap | Pull out from the detail; source line visible | Music rises 2–3 dB for 2 s, settles |
| 0:45–0:50 | Silence or one-word sting | Title card ≤2 s (optional; drop it if the edit flows better without) | Brand sting |
| 0:50 | Chapter 1 starts with a **scene**, not background | New location or screen | New cue or same bed |

**Hard bans in 0:00–0:50:** "In this video", any greeting, channel logo or intro sting, a sponsor, a subscribe ask, a static frame longer than 2 s, any number we can't source, music louder than −20 dB relative to the voice, announcing the twist.

**Mute test:** with sound off, the first 10 seconds alone must tell a viewer what the video is about (autoplay previews often play muted).

**Hook library** (rotate; never the same pattern in consecutive episodes): H1 witness at the moment of discovery · H2 one detail reverses the known story · H3 peak → crash → paradox · H4 escalating list · H5 primary audio of the crime (released court audio only) · H6 the detection test · H7 in media res, present tense, "and it's theatre" · H8 demonstrate the deception on the viewer (disclose) · H9 start at the arrest, then rewind · H10 marvel → lies (weakest; second line only) · H11 three institutional failures · H12 benchmark the number · H13 eliminate the obvious · H14 pre-announced downfall (as a second line) · H15 two questions answered at different times.

**The Chapman example.** "May the eighth, twenty twenty-three. An insurer watches a new hire's laptop." Date at word 1. The reversal ("The camera found a woman in Arizona.") lands at 0:19 after a true 2-second silence over the affidavit line. The stakes numbers come from the stipulated plea ("more than three hundred companies… at least seventeen point one million dollars"). The status tag is "Christina Chapman. Convicted." Her position and the prosecution's follow, each tiered. The gap closes the open: "It also describes one login, from a city on the North Korean border." The city is redacted on the map and defocused on the page, and is paid off at 46% ("It was in Dandong."). The full script and shot list are in Appendix A.

Earlier drafts led with the FBI photo of laptop shelves. A rival channel's 627K-view video already owns that image, so the opener moved to an exhibit no rival had shown. **Always open on material only you have.**

## 5.6 Re-hook cadence across 16 minutes

| Layer | Cadence | What counts |
|---|---|---|
| Narrative question | Opened by 0:35, answered at the twist or end | Restated in a new form at every chapter turn |
| Segment conflict | One per 40–90 s segment | A specific obstacle with an uncertain outcome, in the segment's first sentence |
| ⟲ micro re-hook | every 45–75 s (13–20 per episode) | A new fact that changes the stakes, a "but", a dated number |
| ◆ premise return | every 2–3 min (about 2:30, 5:00, 7:30, 10:30, 13:00) | One line linking back to the cold-open moment with one new fact |
| ▲ chapter cliffhanger | every 3–4 min | A **statement** with a new fact, worded differently every time |
| Promise 1 payoff + Promise 2 | 40–55% (6:30–8:30) | In the same breath |
| Late twist | 85–92% (13:40–14:45) | A fact the viewer didn't see coming |
| Overlap rule | always | Never close one question unless another is visibly open |

**Ordering rule:** never open on the weakest material even if it came first chronologically. The strongest single moment goes late (the twist); the first chapter after the cold open carries the second-strongest.

## 5.7 Midpoint, late twist, ending and bridge

- **Midpoint (40–55%).** Pay Promise 1 visibly (a map, a document), drop the music 1–2 s before, land the line dry, and open Promise 2 in the next sentence. Chapman: "It was in Dandong." (46%), then the judge's finding about what she knew becomes Promise 2 (paid at 60%).
- **Late twist (85–92%).** Something new and verified: a 2026 case using the same trick, money that never came back, a scheme that didn't close. Chapman's twist chapter, "The farm didn't close", starts at 84% and lands its key beat (a new raid in Surrey, B.C.) at 90%, attributed to Radio-Canada/CBC, occupant unnamed and uncharged.
- **Ending.** Twist → 3 Checks → **echo line** (restates the cold-open action as the theme) → "Case closed." or "Case still open." → **spoken bridge** naming the next episode → hard cut to the end screen. No recap, no outro music build, no thanks. The last tenth of a video loses about 8 points of audience when it signals "over".
- **Subscribe asks:** two at most, soft, once at ~1:30 tied to the channel promise and once at ~12:25 tied to a cliffhanger. Never in the cold open.

## 5.8 Signature phrases and narrator stance

Identity comes from structure words, not repeated scripts. Each phrase at most once per episode, except the status tag (once per person) and the Exhibit cue (once per chapter).

1. "Here's what the record says." 2. "[Name]. Convicted. Says [stated defence]." / "Charged. Presumed innocent." 3. "Exhibit [B]." 4. "In [her] own words." (then the Silence Rule) 5. "Admitted, in [her] plea." / "Alleged, and never proven." 6. "Keep that number in mind." 7. "The record goes quiet here." 8. "Nobody broke in." (brand line, once, at the mechanism reveal) 9. "That was the slip." (only when the record supports naming one slip; Chapman's doesn't, so it wasn't used) 10. "Case closed." / "Case still open."

**Gaps are content.** "The record goes quiet here. We don't know who was typing on any one laptop on any one day. Here's what we do know…" Never fill a gap with invented specifics. When sources disagree, show both on a split card.

## 5.9 Banned words and what to say instead

The linter list (`BANNED` in `script_lint.py`):

- **AI-script tells:** delve · tapestry · in today's digital landscape · it's important to note · buckle up · let's dive in · little did they know · here's the kicker · let that sink in · plot twist · game-changer · unprecedented · without further ado · a tale as old as time · isn't just / is not just / wasn't just / more than just · in a world where · stands as a testament · navigate the complexities · the stakes have never been higher · sent shockwaves
- **YouTube filler:** in this video · hey guys · welcome back · smash that like · thanks for watching · you won't believe · shocking · insane · the truth about · stay tuned
- **Victim-blame:** fell for · gullible · should have known · naive / naïve · how could anyone · duped
- **Lazy clichés:** dark web (unless literal) · shadowy · faceless hackers · lurking · mastermind · evil genius
- **Weak attribution:** reportedly · experts say · some say · many believe · it is said

**REVIEW words** (allowed only if the claim log shows the tier and source): she knew · he knew · they knew · scammer · fraudster · hacker · hacked · spy · espionage · funded · nuclear · weapons · stole · allegedly · North Koreans (as a group verb).

| Instead of | Say |
|---|---|
| "reportedly", "sources say" | "Bloomberg reported", "an FBI agent swore" |
| "she knew it was North Korea" | "the judge found she knew she was helping *an* enemy of the United States" |
| "stole $17 million" | "the jobs brought in seventeen point one million dollars, by the IRS's estimate" |
| "hackers" (for a non-hack) | "workers using borrowed or stolen identities" |
| "funded nukes" | "prosecutors say the money benefited North Korea's government" |
| "and then…" | "but…", "so…", or a new sentence starting with the consequence |
| "In this video, we'll…" | the dated scene itself |
| "the victim fell for it" | "the company hired someone it never met", or the victim's own words on screen |

Also avoid: triple adjectives, "isn't just X, it's Y" in any form, recycled transition phrases (any one phrase at most once every 4 episodes), and any wording a rival used for the same case.

## 5.10 Script markup (what the tools read)

```
## 03:00 EXHIBIT B - THE NAMES          chapter heading (clock optional)
<!-- mode: Reveal -->                    scene mode for the voice (optional; auto from heading)
Plain lines                              spoken narration
[SCREEN: ...] [SILENCE 3s] [CLIP: ...] [SFX ...] [NOTE ...] [SHOT: ...]   not spoken
<short pause> <long pause> <breath> <sigh>                                pause tags only
⟲ re-hook · ◆ premise return · ▲ cliffhanger
?P1 ?P2 promise opened · !P1 !P2 promise paid
{R} {A} {C} {I} evidence tier on every factual line
<!-- src: ECF 23 p3 ¶10 -->              source comment per line (feeds claims.csv)
```

Lines starting with `#` (other than `## ` headings), `>` and anything inside `<!-- -->` are ignored by the linter.

## 5.11 Running the linter

```
# full script at the default 155 wpm, then again at 150 wpm (slower read)
python3 work/scriptcraft/script_lint.py episodes/<slug>/script.md
python3 work/scriptcraft/script_lint.py episodes/<slug>/script.md --wpm 150
# cold open or any excerpt
python3 work/scriptcraft/script_lint.py <excerpt>.md --partial --wpm 165
```

What it reports: words, estimated runtime, sentence count; sentence mean / median / SD / % ≤6 / % ≥25 against the targets; re-hook marker count; each issue with a clock; P1/P2 timing as % of runtime; the first number's word position; but/so link density.

**Flags that must be zero:** BANNED, DIGIT/SYMBOL in VO, ABBREV, AND-THEN, PASSIVE ("was/were… -ed by"), LONG (>25 words), NUMBER-DENSE (≥3 big-number words), QUESTIONS (>2 per chapter), FLAT RHYTHM, RE-HOOK GAP (>75 s), PROMISE (opened but never paid, or paid but never opened), COLD OPEN (no date in the first 20 words, or no spoken number in the first 60).

**REVIEW items** are not failures, but each must be cleared in `claims.csv` with its tier and page. Example from the pilot: "But he found she knew she was helping some enemy of the United States." → cleared: the judge's finding, sentencing transcript p32, RECORD tier.

Run it at 165 wpm and again at 150 wpm: Kokoro's real pace varies by chapter, and gaps that pass at one speed can fail at the other.

## 5.12 The QA rubric (Gate 2, 100 points)

Ship only when **Gate 1 is clean** (0 linter flags, every REVIEW cleared, TTS export without errors), **Gate 2 has no ⛔ fail and scores ≥85**, and **Gate 3 passes**. File it as `episodes/<slug>/script_qa.md`.

| # | Check | Pts |
|---|---|---|
| 1 | Line 1 dated and specific; number or date ≤ word 10 | 5 |
| 2 | Stakes number benchmarked by 0:25 (full points by 0:12) | 5 |
| 3 | Reversal by 0:20, shown not announced | 5 |
| 4 | Named gap by 0:45; cold open ≤45 s and ≤120 words | 5 |
| 5 | What handed over by 1:30; how withheld | 4 |
| 6 | Core question restated in new words at each chapter turn | 4 |
| 7 | 13–20 ⟲, gaps ≤75 s, ◆ every 2–3 min, 4–5 ▲ worded fresh | 6 |
| 8 | Promise 1 paid at 40–55% with Promise 2 opened; twist at 85–92% | 6 |
| 9 | Every beat passes "moves forward because…" | 5 |
| 10 ⛔ | Mechanisms explained, never instructed | 6 |
| 11 | Echo line → bridge → hard cut | 4 |
| 12 | Rhythm inside the R13 band | 4 |
| 13 | One idea per sentence; read-aloud with no stumbles | 4 |
| 14 | Every important number benchmarked; ≤2 per sentence | 4 |
| 15 | Attribution first | 3 |
| 16 ⛔ | Certainty words match tier on every claim; claim log complete | 8 |
| 17 ⛔ | Status tag for every named person at first mention | 4 |
| 18 ⛔ | Victims: initials, first, unblamed; Silence Rule; profanity bleeped | 6 |
| 19 ⛔ | No uncharged helper named; anonymised companies anonymous; no invented colour | 6 |
| 20 | TTS-ready (tags, CAPS, lexicon entries for new names) | 3 |
| 21 | Whisper round trip: 0 proper-noun errors, WER <3% | 3 |
| | **Total** | **100** |

**Gate 3 — packaging match:** the thumbnail's focal object is frame 1 of the cold open, in motion; the title's promise is visible within 30 s; the title frame differs from the last two episodes.

**Also before render:** the hook (first sentence) differs from the last 3 episodes' first sentences; no phrase from the transition blacklist; read the whole script aloud once with a timer.

# 6 · Voice {#voice}

## 6.1 The locked voice

| Setting | Value |
|---|---|
| Engine | **Kokoro-82M**, ONNX build, Apache-2.0 licence, runs locally on CPU (no cost, no account) |
| Voice ID | **`am_michael`**, language `en-us` (chosen because it had the lowest word error rate of the male Kokoro voices in the bake-off, `work/voice/results_coldopen.csv`) |
| Base speed | **1.04** |
| Scene-mode multipliers | Hook ×1.02 · Exposition ×1.00 · Reconstruction ×0.98 · Reveal ×0.95 · Under the hood ×1.00 · Court outcome ×0.98 · The 3 Checks ×0.97 |
| Mode selection | Automatic from the chapter heading (COLD OPEN → Hook; MIDPOINT, TWIST, ECHO → Reveal; LEDGER → Court outcome; CHECKS → The 3 Checks), or set explicitly with `<!-- mode: Reveal -->` under a heading |
| Model files | `/workspace/work/ep15/kokoro.onnx` + `voices.bin` (outside the project folder; copy them in or note the path on a new machine). Install: `pip install kokoro-onnx soundfile numpy` |
| Status | The owner reviewed the v2 cold open and said the video and sound are good, so `am_michael` is treated as the channel voice. ⚠ Earlier plans (13, 18) recommended Gemini TTS or a paid voice after a blind test; that test was never run. See section 14. |

**One voice, forever.** Same model, voice ID and base speed for every long-form, every Short and every community voice post. Never mix voices inside a video. Never use a voice that resembles a famous narrator.

## 6.2 How Kokoro differs, and what the tools do about it

Kokoro has no style prompt and no inline tags, and it uses espeak for pronunciation. `tts_prep_kokoro.py` handles all three:

**1 · Style → speed.** Each scene mode becomes a speed multiplier (6.1).

**2 · Tags → real silence** between rendered segments:

| Script tag | Silence inserted |
|---|---|
| `<short pause>` | 0.30 s |
| `<long pause>` | 0.80 s |
| `<breath>` | 0.25 s |
| `<sigh>` | 0.50 s (at most once per episode; never over a victim beat) |
| sentence end | 0.28 s |
| end of a script line (a beat) | 0.34 s |
| chapter tail | 0.80 s |
| `[SILENCE Ns]` | N s of silence, also logged as an edit cue |

**3 · Pronunciation** through `work/scriptcraft/kokoro_lexicon.json`: `respell` changes the audio text only (on-screen text keeps the real spelling); `ipa` swaps espeak's phonemes for a word at render time.

**Refusals.** The tool will not export if any digit, symbol (`$ % £ € & / @ # [ ] { }`) or unknown `<tag>` would reach the voice.

## 6.3 Commands

```
# 1. Script → per-chapter parts (one part per "## " chapter)
python3 work/scriptcraft/tts_prep_kokoro.py episodes/<slug>/script.md \
        --out episodes/<slug>/kokoro_parts.json --voice am_michael --base-speed 1.04

# 2. Render (resumable; segment cache keyed by text+voice+speed+IPA; stops itself after --budget s)
python3 work/scriptcraft/render_kokoro.py episodes/<slug>/kokoro_parts.json \
        --outdir episodes/<slug>/vo --budget 100
#    re-run the same command until it prints ALL DONE; or render one chapter: --chapter 3

# 3. Master each chapter (or the stitched file) to the VO stem standard
sh work/voice/master_vo.sh episodes/<slug>/vo/part03.wav episodes/<slug>/vo/part03_m.wav
```

Outputs: `partNN.wav` plus `partNN_marks.json` (segment timings, used to cut picture to the voice) and a render log with each chapter's duration and speech-only words per minute.

The 120-second shell limit is why rendering is chunked and cached. Run long renders detached when a machine allows it.

## 6.4 Pace

- **Targets:** 150–160 wpm overall; hooks up to 170; reveals down to 130 with a 0.6–1.0 s pause after.
- **What Kokoro actually did on the pilot** (speech-only rate): cold open 169, Exhibit A 181, B 171, C 172, Midpoint 171, **Exhibit D 191 (too fast)**, E 177, Ledger 160, Twist 150, Checks 182, Echo 190, Bridge 200.
- **Known issue:** Kokoro runs fast on short reported-speech sentences. If a chapter sounds rushed, add `<!-- mode: Reconstruction -->` (×0.98) or give it its own speed, or split its longest reported-speech lines. Either adds about 3–6 s.
- Never time-stretch the master more than ±8%. Fix pace in the script and the mode, not in the edit.
- The linter estimates time at 155 wpm by default; check re-hook gaps at both 165 and 150.

## 6.5 Writing for this voice (TTS prep rules)

- **No digits or symbols in VO lines.** "Seventeen point one million dollars", "twenty twenty-three", "May the eighth". Digits live on screen only.
- **Dates:** "May the eighth, twenty twenty-three". Years as spoken ("twenty twenty-five").
- **Money:** round on air ("about two hundred and eighty-five thousand dollars"), exact on screen (`$284,666.92`).
- **Acronyms:** add to the lexicon as spaced letters (`U.S.` → "U S", `IRS` → "I R S"). Expand anything unfamiliar once.
- **No hyphenated ranges.** "Monday-to-Friday" was read as "Monday or a Friday"; write "Monday to Friday".
- **Mid-sentence initials** ("Dong C. landed") are handled by the tool so they don't end the sentence.
- **Don't over-fix.** The respelling "Exhibit Ay" made Kokoro say "Exhibit I"; raw "Exhibit A." reads correctly. Test every lexicon entry.
- **CAPS:** at most one stressed word per paragraph. On-screen quotes keep the record's own caps ("FEDERAL PRISON") but are never voiced.
- **Contractions everywhere** ("didn't", "there's") except for emphasis ("They did not check.").
- **Quotes:** introduce, then quote briefly, in the narrator's voice, attributed first. Never a new voice.

## 6.6 Pronunciation list (current lexicon)

| Word | Entry | Type | Status |
|---|---|---|---|
| U.S. | "U S" | respell | ✓ |
| IRS | "I R S" | respell | ✓ |
| Haoran Xu | "How-rahn Shoo" | respell | ✓ |
| Shenyang | "Shun-yahng" | respell | ✓ |
| Yanji | "Yen-jee" | respell | ✓ |
| Abuja | "Ah-boo-jah" | respell | ✓ |
| Dandong | `dˈɑːndˈʊŋ` | IPA | ⚠ needs a human ear check |
| Busan | `buːsˈɑːn` | IPA | ✓ |
| Didenko | `dɪdˈɛŋkoʊ` | IPA | ⚠ needs a human ear check |
| Oleksandr | `ˌoʊlɛksˈɑːndɚ` | IPA | ✓ |
| Seychelles, Chapman | espeak default (`/seɪʃˈɛlz/`) | — | ✓ checked |

Every new proper noun in an episode gets an entry, a test render and a round-trip check before the full render. Transcribers write some correctly voiced non-English names oddly in context ("Don Dung", "Dydenko", "Howran Shou", "Abu Jia"), so a human ear decides those.

## 6.7 The speech-to-text check (≤3% WER)

1. Transcribe every rendered chapter with **faster-whisper `base.en`** (CPU, int8). Model cache: `work/.hf/`.
2. Normalise: lowercase, strip punctuation, turn digits in the transcript into words, map lexicon respellings back to their real spelling.
3. Compute word error rate per chapter and overall with `jiwer` (Chapman scripts: `work/scriptcraft/chapman/roundtrip.py`, `wer.py`).
4. **Pass:** overall WER **<3%**, no chapter wildly out of line, and **0 unresolved proper-noun errors** (each miss either fixed or confirmed correct by ear).
5. The pilot: overall **2.0%** (52 errors in 2,560 words). The Midpoint chapter ran 6.1% because of names; everything else 0–2.8%.

## 6.8 Voice QA checklist

- [ ] Banned-phrase grep clean; numbers written as spoken.
- [ ] Every chapter rendered with `am_michael`, base speed 1.04, the right mode.
- [ ] Whisper round trip: WER <3%, 0 unresolved proper nouns.
- [ ] First chapter against the 60-s reference render: median pitch within ±1 semitone, speaking rate within ±5%, loudness within ±1 LU, plus an ear check.
- [ ] No double breaths, clicks or chopped word endings at chunk joins (listen at every join).
- [ ] Each chapter's speech-only wpm logged; anything above ~185 reviewed by ear.
- [ ] VO stem mastered with `master_vo.sh` (6.9).
- [ ] Description carries the voice line (section 11).

## 6.9 VO mastering chain (`work/voice/master_vo.sh`)

resample to 48 kHz → optional tempo (0.92–1.05) → high-pass 70 Hz → −2 dB at 250 Hz (mud) → +2 dB at 3.5 kHz (presence) → de-ess (`deesser=i=0.4`) → compressor 2:1, threshold −20 dB, attack 8 ms, release 120 ms, +2 dB make-up → faint band-limited pink-noise room tone (200 Hz–6 kHz, amplitude 0.0012, so silences are never digital zero) → loudnorm **−16 LUFS, −1.5 dBTP, LRA 7** → 48 kHz / 24-bit WAV.

Usage: `sh work/voice/master_vo.sh in.wav out.wav [tempo]`. The final mix is mastered separately to −14 LUFS (section 8).

# 7 · Visual style: the Evidence Room {#visual-style-the-evidence-room}

```{=html}
<figure class="wide"><img src="img/detail_quad.jpg" alt="Four frames from the v2 pilot"><figcaption>Four frames from the v2 Chapman cold open: a sentencing-transcript page with an amber highlight and boxed phrase (top left), the affidavit line typed into a quote strip (top right), the stipulated $17.1 million line pushed in until the document is the number card (bottom left), and the redacted-city map tease with the FILE 001 lockup (bottom right). Every frame carries a trust label top left and a source strip bottom left.</figcaption></figure>
```

## 7.1 The idea

Nobody at the top of this genre makes slides. Every successful channel builds a **world the camera moves through** and puts the evidence **inside** it, under its light. Our flat motion-graphics test was rejected as "PowerPoint template-like" for exactly this reason. The Evidence Room is the achievable cinematic recipe on a CPU-only, free-tool pipeline: real public-record pages, photographed-screen reconstructions, 2.5D depth, macro inserts, one accent colour, heavy film texture and big-number moments, in the family of Cold Brew Files, Hadalogy, Barely Sociable and LEMMiNO's map falls.

## 7.2 The world

- **Two spaces only:** (1) a dark walnut desk under a single warm lamp, where documents, folders and cards lie; (2) a black "evidence void" with a floor and haze, for big numbers and counters. Screens are monitors **in a room**, shot at an angle. Maps are dark relief maps the camera falls into from orbit.
- **Light is motivated:** the lamp pool, screen glow, a map pin's pulse. Everything outside the light falls away to black.
- **Dark-dominant:** target a median frame luma of about **40–70 / 255**. Paper is the brightest thing in frame.
- **Depth on every shot:** at least two layers (foreground evidence + background desk or blur). Far page edges fall out of focus.

## 7.3 Palette and type (as built in `rm/src/kit.tsx`)

| Token | Hex | Use |
|---|---|---|
| Ink | `#0A0C0E` | Void, backgrounds, text backplates |
| Bone | `#E9E2D3` | Primary on-screen text, RECORD bug square |
| Grey | `#8D969E` | Secondary text, RECONSTRUCTION bug |
| **Amber** | `#F2A93B` | **The single accent**: highlighter sweeps, drawn boxes, ALLEGE labels, map lines and pins, the counter |
| Amber deep | `#C98318` | Amber on light paper where contrast needs it |
| Text backplate | `rgba(6,7,8,0.74)` | Solid chip behind every bug and source strip (gradients alone failed on bright paper) |

- **One accent, used only on what matters.** No red headline text (that is the closest rival's look). A red figure may appear only where the document itself prints it.
- **Desk plate grade:** brightness 0.55, saturation 0.7. Any non-original image is graded into the palette (desaturated, blacks lifted to Ink).
- **Fonts** (all SIL Open Font Licence): **Anton** for display words and big numbers only; **IBM Plex Mono** (Medium 500) for labels, dates, case numbers, source strips, quote strips; **Inter** for UI text inside reconstructions. Never Anton for sentences.
- **Five text styles, never more:** date/place chip (mono, typed on, bottom-left), source strip (mono, bottom-left, amber rule), trust bug (top-left), quote strip (mono on dark plate, typed from the page image), lower-third / number card. Text types on, wipes on a rule, scale-pops or highlight-sweeps. It never bounces, spins or flies in.

## 7.4 Real documents

- **Render real court PDFs at 300 dpi** (`pdftoppm -r 300`), tone them to warm paper, lay them on the desk tilted 2–6°, with a soft drop shadow.
- **Focus falloff:** a pre-blurred copy of the page is masked in above and below the focus band (`Paper` component, `focus=[y0,y1]`, soft edge 14%). Don't use CSS `filter: blur()` for focus pulls; it is slow.
- **Highlighter:** amber, multiply blend, 0.85 opacity, swept left to right over ~14 frames, positioned at **word coordinates measured from the ink**, never guessed.
- **Drawn box:** amber stroke 9 px, rounded, drawn on over 16 frames, with a soft glow.
- **Push in until the document is the number.** The pilot's $17.1M beat pushes into the stipulated line on the real Statement of Offense until the line fills the frame; this replaced a separate number card and read far better.
- **Quote strips are typed from the page image**, not OCR, and are checked against the page before render.
- **Show what the page says, exactly.** The pilot removed an invented IP fragment (the record redacts the whole address, so the screen says `src [REDACTED]`) and renamed a stamp "EXH. 14" to "AFFIDAVIT · p.14" because no exhibit 14 exists.
- **Protect the tease:** lines that would spoil a later reveal are kept defocused and darkened (the city name on affidavit p20).
- Don't let a graphic (e.g. a CONVICTED stamp) cover record text you aren't quoting. ⚠ The v2 stamp sits over the judgment's "78 months" text; move it before any public use.

## 7.5 Trust labels (on every shot)

| Label (bug, top-left) | Square | Use | Example sub-line |
|---|---|---|---|
| `COURT RECORD` | solid Bone | Plea, judgment, stipulated facts, court findings | `STATEMENT OF OFFENSE ¶10 · AGREED IN HER PLEA` |
| `PROSECUTORS ALLEGE` (amber text) | amber outline | Indictment, affidavit, prosecution memo, prosecutor in court | `SWORN FBI AFFIDAVIT · D. ARIZ. · OCT 2023` |
| `HER POSITION` / `HIS POSITION` | hatched grey | The defendant's stated account | `AS STATED IN GOVT. SENTENCING MEMO p.8` |
| `RECONSTRUCTION` | dashed grey | Anything we built that depicts an event | `AI-GENERATED ILLUSTRATION · NO REAL PEOPLE` / `NOT THE REAL LOG` / `IMAGE NOT IN THE PUBLIC RECORD` |
| `OUR MATH` (sub-line) | — | A figure we computed | `% IS OUR MATH` |

Plus a **source strip** bottom-left on every evidence shot: `U.S. v. CHAPMAN · ECF 23 · p.3 · FEB 2025`. Tier the shot by its **weakest** element: a strip mixing a plea figure and a memo figure is not COURT RECORD.

## 7.6 Label sizes that read on a phone (1080p canvas)

| Element | Size |
|---|---|
| Trust-bug label | **48 px** (Plex Mono 500, letter-spacing 4) |
| Bug sub-line | 38 px |
| Source strip | 40 px |
| Date chip | 54 px |
| Map labels | 58 / 42 / 38 px |
| Quote strip | 48 px |
| Lower-third sub-line | 44 px |
| Viewfinder text | 42 / 46 px |
| Brand lockup | 34 / 88 px |
| Big numbers | ~300 px (Anton) |

Everything sits on a solid dark chip. **Phone check:** export frames at **780 px wide** (a 390-pt portrait phone at 2×) and confirm every sub-line reads. At true phone size the 38–40 px lines are about 8 pt: small but legible, and tertiary by design. Keep key information out of the bottom 160 px where player controls and captions sit (the source strip is tertiary and may sit there). Maximum about 6 words of free-floating text per frame (quoted records exempt).

## 7.7 The camera

- **Every shot moves.** A CSS-3D stage (`perspective 2200`, origin 50% 45%) with keyframed camera position, zoom and rotation, eased with `bezier(0.45, 0, 0.25, 1)`.
- **Hand-held drift** on top: about ±6 px x, ±5 px y and fractions of a degree of rotation, from layered sines. It must never be readable as shake.
- **Grammar:** push-in = look closer; hold = tension; pull-out = scale reveal; satellite fall (log-space zoom, e.g. 0.36 → 5.0) into maps; rack focus as a reveal. Cap uniform slow drifts at **40% of shots** so it doesn't feel templated.
- **Motion inside the frame too:** a highlighter sweeps, text types out, an LED switches on, a screen flickers, a pin pulses, a counter rolls.
- **Transitions carry meaning:** hard cut = reveal or contradiction; dissolve = time passing; dip to black = chapter turn; white flash ≤1 per episode; no decorative whoosh-zooms.

## 7.8 Texture: the lens pass (applied over the whole film in the finish)

| Layer | Setting (from `v2/finish_v2.sh`) |
|---|---|
| Highlight bloom through lens dirt | highlights isolated with `curves 0/0 0.62/0 0.85/0.55 1/1`, `gblur sigma=28`, multiplied by `lens_dirt.png` (contrast 1.6, brightness +0.06), screen-blended at **0.65** |
| Dust motes | `dust_motes.mp4`, screen at **0.55**, **desk and room shots only** (time-gated) |
| Film flicker | `flicker_film.mp4`, soft light at **0.22** |
| 35 mm grain | `grain_35mm.mp4`, soft light at **0.45** |
| Edge chromatic aberration | `rgbashift rh=-1 bh=1` (1 px) |
| Colour balance | warm mids / teal shadows: `colorbalance rm=0.025 bm=-0.02 rs=-0.01 bs=0.02` |
| Vignette | `vignette angle=PI/5` |

Scanlines only on screen content. Grade order matters: the pilot's first render had a magenta cast because `eq` ran on planar RGB.

## 7.9 Cadence: how often the picture changes

A **visual change** is a hard cut, a new element entering with action (typed, drawn, stamped, slid), a change of camera move, or a highlight landing on a word. A slow drift on the same still stops counting after 4 s.

| Window | Changes per minute | Max time without a change | Median shot |
|---|---|---|---|
| Cold open 0:00–0:50 | **16–20** (15–20 cuts in the first minute) | 4 s | 3–4 s |
| 0:50–3:00 | 12–15 | 6 s | 4–5 s |
| 3:00–10:30 | 8–12, with bursts of 5–8 quick changes at each re-hook | 10 s (up to 20 s on a held evidence shot with an active camera move and a timed highlight) | 5–7 s |
| 10:30–14:45 | 8–12, burst into the twist | 10 s | 5–7 s |
| 14:45–end | 6–10 | 12 s | 6–8 s |

**No static frame longer than 2 s, ever** (the deliberate Silence Rule shot still moves: a highlight sweep and a push). The pilot: 17 cuts in the first 45 s, average shot about 2.5 s; every shot passed the static check.

## 7.10 Shot types

**Codes for the shot list** (no more than 2 consecutive shots of one code; every 60-s window has ≥3 codes):

| Code | Type | Max share of runtime |
|---|---|---|
| R | Screen reconstruction: the scam happening on a monitor, phone, email, bank UI, video call | 35% |
| E | Evidence document with a highlight drawn as narrated | 25% |
| M | Map, money-flow or timeline trace | 15% |
| A | Real archival photo or ≤10 s clip, attributed | 15% |
| N | Number moment: counter, benchmark comparison | 5% |
| P | People: public-record photo or labelled silhouette/reconstruction | 10% |
| T | Text card (quote, date stamp, chapter card) | **≤8%** |

**The built shot library (from the pilot, `rm/src/Shots.tsx`):**

| Shot | What it is |
|---|---|
| Case folder | `FILE 0NN` tab, docket caption, amber highlighter strip with the stakes figure, grey page stamp, a judgment page peeking out; date chip types on |
| Room reconstruction | AI-generated empty room, laptop glow, webcam LED breathing, depth parallax dolly (labelled) |
| Monitor at an angle | A SOC-style alert screen on a monitor in the room; rows type in; the key line in amber (labelled NOT THE REAL LOG) |
| Monitor macro | Same screen, macro, rack focus to one log line |
| Map push and pin | Stylised dark relief map; pin pulse with a 3-line mono label |
| Webcam macro | AI macro of a webcam bezel; the LED switches on (rendered in source so it tracks the camera) |
| Affidavit page + quote strip | Real page, amber sweep across the line, quote strip types the line from the page image |
| Page tracking | Camera tracks along a line; sequential highlights |
| Viewfinder | Camera-viewfinder reconstruction with a shutter flash; `IMAGE NOT IN THE PUBLIC RECORD` |
| State outline | Map; a state outline draws on in amber |
| Counter on the void | Number rolls with ticks to its value; tiles light in sequence; "+" pops for "more than" |
| Document push to number | Real page, highlight, push in until the line is the number card |
| Judgment + lower third | Judgment caption page, highlighted sentence, lower third `NAME / PLEADED GUILTY · SENTENCED TO N MONTHS`, stamp |
| Two pages, two positions | Her position on one page; the prosecution's page slides over it; each highlighted and labelled |
| Satellite fall | Fall from orbit to a border; border line draws on; redacted city pin; brand lockup |

Also in the toolkit for episodes: money-flow maps with dotted routes, a timeline rail with timestamps, a Ledger card (charges, plea, sentence vs guidelines, forfeiture vs restitution), The 3 Checks cards, macro B-roll (hands turning a page, pen, laptop lid) and, in small doses, public-domain archive (DOJ press conferences, FBI field-office exteriors from DVIDS/FBI.gov). The pilot's honest weakness: no real human footage at all. Aim for 3–5 s of real archive or macro B-roll per cold open.

## 7.11 AI reconstruction policy

| Rule | Limit |
|---|---|
| Case-specific AI reconstructions | **≤20% of runtime** (pilot v2: 10.4%) |
| Own reconstructions + maps + annotated real documents | **≥60% of runtime** (pilot v2: ~90%) |
| Generic or stock AI stills | ≤10% |
| Real faces or voices of any real person ⛔ | **Never** — defendant, victim, executive, official, journalist |
| People in AI plates | No faces at all: empty rooms, screens, hands, backs, silhouettes |
| Every AI plate | On-screen `RECONSTRUCTION · AI-GENERATED ILLUSTRATION · NO REAL PEOPLE`; logged with tool, prompt, date |
| AI video | Not used on the free path. If ever approved: ≤6–12 environmental "hero" beats (rain, screen glow, camera move), no walking or talking people |

**Making AI plates that don't look like slop:** one fixed prompt grammar (dark, low-key, teal-charcoal, one warm source, haze); every plate specific to the case (city, season, office type, time of day); hide any pseudo-text by compositing our own UI onto screens; check hands; reject logos; hold 3–5 s and always pay the plate off with real evidence; add motion with overlays (rain on glass, dust, screen flicker) and depth parallax (Depth Anything V2 → `recon.py`/`parallax.py`).

**Upscaling:** default **x4v3** (Real-ESRGAN general v3), about 28 s per still on this box; make plates at **2560×1440** whenever a push-in follows. Use x4plus only for one or two hero stills (7 min each).

**Disclosure:** any photoreal AI plate means **AI use: Yes** in Studio for that episode (section 11). The generic AI desk texture under the documents is disclosed in the build notes too.

## 7.12 The five checks to run on every picture

1. **"What's happening?"** Every shot has a verb (arrives, types, traces, stamps, reveals). Shots that only illustrate a sentence get replaced or cut.
2. **PowerPoint test:** grab 12 random frames; if 3 or more look like a centred title-plus-icon slide, redesign those scenes.
3. **Template test:** watch this episode's first 2 minutes back to back with the previous episode's. If they feel interchangeable, change the opening scene type and chapter 1's visual world.
4. **Text share:** on-screen text ≤25% of runtime and never a transcript of the narration (the one exception: the key word or number highlighted as it is spoken).
5. **Human per chapter:** a human appears (photo, voice clip of public record, or labelled reconstruction) at least once per chapter.

# 8 · Sound {#sound}

## 8.1 The kit (`work/kit/sound/`)

- **117 normalised files** (48 kHz / 24-bit WAV) plus 5 procedural brand sounds; `catalog.csv` has a row for each with description, length, source URL, licence, status and measured loudness.
- **Licences:** CC0 Freesound ×47, Mixkit Sound Effects Free License ×55 (commercial use and YouTube allowed, no credit needed, **no standalone redistribution**), CC0 music ×15, own work ×5. Dated licence snapshots in `sound/licences/`.
- **Categories:** glitch, paper, impact, whoosh, typing, riser, counter, heartbeat, shutter, city night, mouse, notify, rain on glass, boom, room tone, cardboard, laptop fan, phone buzz, server hum, stamp, tape, drone.
- **Loudness standards in the kit:** one-shots −1 dBFS sample peak and ≤ −1 dBTP true peak; beds −23 ±1 LUFS, ≤ −2 dBTP; music −16 ±1 LUFS, ≤ −1 dBTP (normalised music in `norm/music/`). One sparse typing bed is held at −25 LUFS on purpose.
- **Excluded on purpose:** a Freesound item of unclear provenance and one titled after a commercial song (Content ID risk). 8 Mixkit items are 128k MP3 previews: fine under the VO, never for exposed hero moments.
- **Adding sounds:** run `normalize.py` → `verify_norm.py --fix` → `fix_beds.py` → `finalize_catalog.py`, in that order. Download only from the official Freesound, FMA or OpenGameArt pages, never re-uploads.

## 8.2 Music beds (all CC0, no vocals)

Measured from spectrum, loudness and tempo; **nobody has listened to them yet** ⚠. Give the shortlist one human listening pass before episode 1, and confirm every loop join by ear.

| # | Track (artist) | Character | Use | Notes |
|---|---|---|---|---|
| 1 | **Menacing Otherworld** (Ruskerdax) | ~66 BPM slow throb, sub-heavy; only 5% energy in the voice band | **Default bed under dense VO**; explainer and timeline sections | Loop 36.8 → 86.9 s |
| 2 | **The Creep** (Ruskerdax) | ~81 BPM creeping pulse | Following the money; the scheme being built | Loop 59.7 → 154.9 s |
| 3 | **The Stalker** (Ruskerdax) | ~89 BPM dark electronic pursuit | The net tightens; tracking sequences | Fades in; loop 34.1 → 55.5 s |
| 4 | **Omen** (Ruskerdax) | ~99 BPM, most driving | Act-2 escalation; the run to the arrest | Loud master (−8.4 LUFS raw): duck hard |
| 5 | **Pondering the Cosmos** (Ruskerdax) | Cold, reflective synth | Cold open; "how the tech works"; outro reflection | Use 0:19–2:45 only |
| 6 | **Bleak Terminal** (Ruskerdax) | Bleak, digital | Terminal or screen scenes; aftermath | Short; loop 33 → 90 s |
| 7 | **Ghosts in the Machine** (Ruskerdax) | Haunted-network ambience | Intros, chapter cards | Start at ~0:29 (quiet fade-in) |
| 8 | **SomeWhere In The Dark** (HoliznaCC0) | Steady dark arpeggio | Process explainers, data walk-throughs | Weakest loop: crossfade 1–2 s |
| 9 | **Creepy Piano 1** (HoliznaCC0) | Piano in the voice band | Human cost, victim beats, **in VO gaps only** | Under speech: duck 4–6 dB extra and cut 1–3 kHz by ~3 dB |

Not shortlisted: Creepy Piano 3 (alternate sting), Dangerous Voyage (adventure feel), Somethings Out There (melodic lead; teaser use only), Ancient Grudge (fantasy), Approach (stop-start; inspired by a game soundtrack, small Content ID risk), We're Lost (ducks badly).

**Rotation:** don't use the same bed in back-to-back episodes, so the channel never sounds like one loop. ⚠ Two research files disagree on how many tracks per episode (≤2 beds vs a new cue at every chapter turn, 6–8 cues). House rule [J]: **6–8 cue changes per episode** (a cue change is a new track, a new section of a track, or a drop-out and re-entry), using **no more than 3–4 distinct tracks**, at least one of them different from the previous episode. Crossfade loop joins 0.5–1.5 s, equal power.

## 8.3 Levels

| Element | Level |
|---|---|
| VO stem | −16 LUFS (pre-master), steady, small loudness range |
| **Music bed under narration** | **24–30 dB under the voice** (short-term LUFS). Pilot: music stem −40.5 LUFS vs VO stem −16.4 LUFS ≈ 24 dB |
| Music swells | +4–6 dB, only in VO gaps ≥1 s |
| SFX | about 10 dB under the VO; peaks ≥6 dB under VO peaks |
| Hit on a reversal | about 10 dB under the voice, then 0.5 s of music drop |
| Short brand sting on chapter cards | about −20 LUFS short-term (pure tones are loud by nature) |

**Ducking:** prefer a fixed low bed. Use gentle sidechain ducking only on music-forward passages (cold-open tease, montage). Never let pumping be audible under continuous speech. **Dense explanation passages** (the money trail, an attack chain step by step) get near-silence or a texture-only pad with no melody between 300 Hz and 3 kHz.

## 8.4 The Silence Rule, as engineered

When a real person's own words appear on screen (2–3 s), the audio is genuinely silent:

- Music and **every** SFX hard-gated to zero across the window, with **30 ms ramps just outside it** so no tails leak in.
- No shutter clicks, hits, fans or typing landing on the cut into it.
- The room-tone bed dips **20 dB** for the gap (150 ms down, 300 ms back up).
- What remains: faint room tone and the VO stem's own −67 dB noise floor.
- **Target:** the gap at least ~25 dB quieter than speech. Pilot v2 measured **−46.4 dB mean / −34 dB max** against −17.1 dB over speech (≈29 dB quieter).
- Also use deliberate silence **1–2 s before** each major reveal (Promise 1 payoff, late twist). Maximum 3 full drops per episode so they keep their force. Risers build 3–6 s **before** a reveal, never on it; at most one per chapter.

## 8.5 SFX rules

- **Every on-screen event makes its sound:** paper slide, highlighter, stamp, notification, keyboard, mouse click, LED, shutter, counter tick. Short, synced to the frame, ~10 dB under the VO.
- **No fake drama:** no suspense music over a scene with nothing at stake, and nothing over a victim beat (no stings, sighs or crying music).
- The pilot cue list (72 cues in 44.9 s) is in `work/pilot/v2/audio/cues.json`; the mixer is `work/pilot/v2/mix_v2.py`.

## 8.6 The brand sound

| File | Length | What it is | Where |
|---|---|---|---|
| `brand_sting_softdtmf.wav` | 1.72 s | Phone keys **7-6-3-8** (S-O-F-T on a keypad), 115 ms tones with 45 ms gaps, phone-line filtered (320–3300 Hz), landing on a low pitch-drop hit | Title card / end lockup (pilot: 42.91 s, under the FILE 001 lockup) |
| `brand_sting_softdtmf_short.wav` | 0.75 s | Tones only | Chapter cards, at about −20 LUFS |
| `brand_hit_low.wav` | 1.30 s | The hit alone | Case stamp, hard cuts (never into a Silence Rule window) |
| `counter_tick.wav` | 0.05 s | One mechanical tick | Repeated while a number rolls |
| `counter_land.wav` | 0.90 s | Tick, latch clack, sub thump, brief metallic ring | The number lands |

All synthesised in numpy (no third-party rights); a DTMF decoder reads the sting back as 7638. The 38–60 Hz sub vanishes on phones, but the 90–150 Hz body and the click carry the hit.

## 8.7 Mastering

| Target | Value |
|---|---|
| Integrated loudness | **−14 LUFS** (±1; pilot −14.0) |
| True peak | **−1.5 dBTP** (pilot −1.5) |
| Loudness range | <10 LU (pilot 1.7–1.8 LU) |
| Format | 48 kHz, AAC 320k in the master file |
| Listening | Phone speaker and earbuds; voice intelligible at 50% volume over the music; one human listen of every bed for mood and Content ID risk |

Two-pass loudnorm on the mixed WAV (as in `finish_v2.sh`):

```
# pass 1: measure
ffmpeg -i mix_pre.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null -
# pass 2: apply the measured values (linear mode), then verify with ebur128=peak=true
ffmpeg -i mix_pre.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=<i>:\
measured_TP=<tp>:measured_LRA=<lra>:measured_thresh=<thresh>:offset=<offset>:\
linear=true,aresample=48000" -ar 48000 a.wav
```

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

# 12 · Launch and growth {#launch-and-growth}

## 12.1 How a new channel gets (or doesn't get) seen

- With no history, YouTube matches what it understands a video is **about** to viewers' topical interests and shows it to some of them. If they don't choose it, "maybe that video just won't get more impressions" (Creator Insider, Sep 2026). There is no published "test pool".
- **Being shown is rarely the hard part; being chosen by strangers is.** YouTube says it reserves some top-of-Home slots for new channels.
- **The commonest killer is audience mismatch in Suggested**, not the thumbnail: lots of impressions, the wrong neighbouring videos, CTR under 1–2.5% (Terra Told: 71% of impressions from Suggested at 2.5% CTR beside unrelated build videos).
- **Low CTR is the gate; low average view duration caps the ceiling.** Half of channels sit at 2–10% CTR. High CTR with low view duration is YouTube's own clickbait signature.
- **Never delete, private or re-upload a flop.** Deleting cuts the connection to everyone who watched; re-uploading can be treated as spam. The only exits are legal or factual (unlist or Studio-editor fix) and policy.
- **Make the topic legible:** the named case or brand and the plain-words mechanism in the first 40 title characters, the first description line and the first spoken sentence ("North Korean IT workers", "deepfake video call"). Chapters named as questions.

## 12.2 Season plan and launch window

**Bank gate:** at least **8 fully audited episodes** banked by the go/no-go date (target 10). If the gate fails, launch slips a week; the bar never drops to hold the date.

| ET | Canberra | Action |
|---|---|---|
| Wed 13 Jan 2027 | Thu 14 Jan | **Go/no-go:** ≥8 audited; advanced features on; E1–E3 uploaded Private → Scheduled with checks clear; distinctness re-check on Chapman |
| **Sat 16 Jan, 2 PM** | Sun 17 Jan, 06:00 AEDT | **S1E1 — Arup** (the deepfake video call). Day-0 Community post: a real document card + a poll on the next two cases |
| **Mon 18 Jan, 2 PM** | Tue 19 Jan, 06:00 | **S1E2 — Chapman** (Test & Compare arms from 10.5) |
| **Wed 20 Jan, 2 PM** | Thu 21 Jan, 06:00 | **S1E3 — MGM Resorts** (the help-desk call). Season playlist complete |
| Sat 23 / Tue 26 Jan, 2 PM | Sun 24 / Wed 27 Jan, 06:00 | E4, E5; steady **Sat + Tue** from here. Variety audit before E5 |
| from E6 (~Sat 30 Jan) | — | Earliest possible Short, only if the Shorts gate (12.4) is met |
| after E10 (~Sat 13 Feb) | — | First Collaboration outreach, with the owner's OK |

- Season 1 is titled *Who's Really There?*; each end screen points to the next episode, with a spoken bridge. The channel-trailer slot holds E1.
- ⚠ The season line-up (Arup / Chapman / MGM) and dates come from the plan of 11–12 Dec 2026 and need the owner's sign-off; the 31-case bank's top 10 (section 2) are candidates for E4 onward. Chapman's pilot carries `FILE 001` although it is slotted as E2; renumber before upload (section 14).

**Publish slot conversions** (Studio stays in ET):

| Period | Sat 2 PM ET | Tue 2 PM ET |
|---|---|---|
| to 13 Mar 2027 (ET + 16 h) | Sun 06:00 AEDT | Wed 06:00 AEDT |
| 14 Mar → 3 Apr 2027 (+15 h) | Sun 05:00 AEDT | Wed 05:00 AEDT |
| 4 Apr → 2 Oct 2027 (+14 h) | Sun 04:00 AEST | Wed 04:00 AEST |

## 12.3 Cadence rules

- **3 long-forms in week 1** (the season), then **2 a week, Sat + Tue**, held steady.
- Long-forms **≥48 hours apart**; never two on the same day; **never daily**.
- A third weekly slot only on the bull path (12.8), and only if the bank and QA can hold it for 8+ weeks.
- **Bank rule:** always ≥2 audited episodes in hand plus ≥2 in production; start each episode ≥7 days before its slot. If audited stock drops below 2, **skip the slot** rather than ship unaudited (D16). Two skips in a row → formally drop to 1 a week for at least 4 weeks and say so on the banner.
- No buying views, no sub-for-sub, no mass sharing, no Reddit seeding (Reddit is listen-only).
- **Community posts from day 1:** a real document card with its source line, plus polls; then 1–2 a week. Never promotional filler.
- **Measurement hygiene:** read data in Studio and via the APIs; never repeatedly load our own public watch pages while signed in, and never "test" a video by watching it. Off-site links use the standard `youtube.com/watch?v=` URL, not an embed.

## 12.4 The Shorts hold

No Shorts until **≥3 long-forms each have ≥1,000 impressions with median CTR ≥3% and median 0:30 retention ≥60%**, and never before E6 (earliest about week 3). Then:

- **Trailer Shorts only**, cut from a long-form's strongest 72-hour retention moment, with the Related-video link set.
- **≤30% of uploads** (no more than 3 Shorts per 8 long-forms), ≥4 h from any long-form and preferably on a different day.
- Expected Shorts → long-form click-through: **0.3–2%** of engaged viewers. Below 0.3% after 4 weeks → cut to 1 a fortnight and change the cut type (D10a). ≥1% → keep at the cap (D10b).
- If subscribers gained from Shorts exceed those from long-form over 28 days and long-form returning viewers aren't rising → pause Shorts for 4 weeks (D10c).
- Why: Terra Told's 25K Shorts views produced 4 long-form views; another faceless channel's 37K produced 14. Shorts don't penalise long-form algorithmically, but on a new channel they teach the system the wrong viewer.

## 12.5 What to read, when

Checkpoints for every long-form: **T+24 h, 72 h, 7 d, 28 d**. Read at 24–72 h to **diagnose**; make verdicts at **7 d and 28 d**. Typical videos get 72% of their first week by 48 h, but breakouts only ~56%, and about a quarter of breakouts start slow.

| Metric | Healthy | Borderline | Dying |
|---|---|---|---|
| Impressions at 48 h (new channel) | ≥1,000 | 100–1,000 | <100 |
| CTR overall (after ≥1,000 impressions) | ≥4% | 2–4% | <2% |
| CTR on Suggested | ≥3.5% | 2.5–3.5% | <2.5% |
| Retention at 0:30 | ≥65% (top third ≥80%) | 55–65% | <55% (<50% = fix now) |
| Average % viewed, 14–18 min | ≥30% | 22–30% | <20% |
| Clickbait signature | — | — | CTR ≥6% with 0:30 <50% |
| On-topic "suggesting" videos (top 10) | ≥6/10 | 3–5/10 | ≤2/10 |
| Day-1 views vs own median (after ~10 videos) | ≥1.25× | 0.5–1.25× | <0.5× |

**Also logged per video:** traffic sources (Browse + Suggested ≥60% is healthy; Search 15–25% on named cases), tier-1 share (≥60%), TV share, new vs returning, subscribed vs not, end-screen click rate, likes ratio, AI-voice comments, Test & Compare winner. Judge on **per-source** numbers (Browse, Suggested, Search separately); external and embedded traffic is noise for decisions. Once the channel has ≥100 subscribers, add Subscriptions-feed CTR and view duration as the control.

**Where the numbers come from:** Studio (first 24–48 h, intro retention, Test & Compare); the YouTube Analytics API (views, watch time, retention curve via `audienceWatchRatio`, sources, geography, devices; **no impressions or CTR**); the YouTube Reporting API (`channel_reach_basic_a1`, `channel_reach_combined_a1` for impressions and CTR by source). Store in `ops/kpi-videos.csv` (one row per video per checkpoint) and `ops/kpi-channel.csv` (weekly).

## 12.6 Diagnosis: not shown vs not clicked vs not watched

Work through this order before touching anything:

1. **Not shown — impressions <100 at 48 h.** Run **D0 eligibility first:** age restriction, copyright claim, Community Guidelines "limited" status, audience setting (not made for kids), HD processing done, visibility public, ad icon. Fix or appeal. Then check topic legibility (D5).
2. **Shown but not clicked — impressions ≥500, CTR <2%.** Open "Content suggesting this video". **Wrong neighbours** → audience mismatch (D19): re-anchor the entities in title, description line 1 and spoken line 1 to how the big existing videos name the case; point end screens only at on-topic episodes; don't start with a thumbnail redesign. **Right neighbours** → packaging (D3, Test & Compare).
3. **Clicked but not watched — CTR fine, 0:30 <55%.** Promise/opening mismatch (D1, D2): the first frame must be the thumbnail object; pay the title off by 0:05. Trim slow seconds in Studio's editor (keeps the video ID).
4. **Good CTR and 0:30, but impressions plateau** (CTR ≥5%, 0:30 ≥65%, impressions grow <20% from day 3 to day 7) → small topic pool (D5b). **Don't touch the packaging.** Push the next slot to a bigger named case.
5. **Mid-video sag** (average % viewed <25% at 7 d on 3 in a row) → re-hook cadence; cut padding; next episode 2–3 minutes shorter (D6).
6. **Ending drop** >8 points in the last tenth → tighten the bridge.

## 12.7 Decision rules (pre-committed; log every firing in `ops/decisions-log.md`)

"Rolling channel median" = median of the last 10 long-forms at the same checkpoint age.

| # | Trigger | Action |
|---|---|---|
| D0 | <100 impressions at 48 h | Eligibility checks first (12.6 step 1) |
| D1 | 0:30 <55% on 3 consecutive long-forms (≥100 views each) | Re-cut the intro template; rewrite the next 2 openings before render |
| D2 | One video <50% at 0:30 | Fix that opening pattern before the next video; check first frame vs thumbnail |
| D3 | CTR <3% at 72 h with ≥1,000 impressions | Let Test & Compare finish, or start one with 3 different premises; see repackaging limits (10.7) |
| D4 | CTR ≥6% but 0:30 <50% | Clickbait signal: make title and thumbnail more literal |
| D5 | <500 impressions at 72 h | Named case/brand into the first 40 title characters and description line 1; link from the best end screens; log a demand miss |
| D5b | CTR ≥5% and 0:30 ≥65%, impressions +<20% day 3→7 | Leave packaging alone; log a small-pool topic; bigger case next |
| D6 | Average % viewed <25% at 7 d, 3 in a row | Script review; next episode 2–3 min shorter |
| D7 | ≥2× channel median views at 7 d | Outlier: 2–3 follow-ups in the same shape (different case, varied structure) within 6 slots; end screens point at it |
| D8 | <50% of channel median at 28 d | One "second bump" repackage (within the lifetime limit) |
| D9 | Tier-1 share <60% over 28 days | Shift the slate toward US cases and US framing; <40% for 2 months → pivot test |
| D10a/b/c | Shorts conversion / Shorts subs | See 12.4 |
| D11 | Shorts >30% of uploads over 28 days | Hold Shorts |
| D12 | One pillar's views per impression ≥2× another's over ≥8 videos | Re-weight the next 8 slots; no pillar below 1 per 8 before video 40 |
| D13 | ≥3 AI-voice/"slop" comments a week, or ≥5% of comments | Blind 10-second hook test of an alternative voice; any paid voice needs the owner's approval; never mix voices in a video |
| D14 | T‑48h check finds an appeal, overturned conviction, new charges or an order | Pull from the schedule; publish the next banked episode; re-script |
| D15 | Copyright claim, strike, age restriction or limited ads | Stop new uploads until resolved; fix or appeal; strikes to the owner the same day |
| D16 | Bank <2 audited | Skip the slot |
| D17 | 28-day long-form views <10K at video 20, or AVD <3:00 | Checkpoint action (12.8) |
| D18 | Before E5, E10, E15… | 7-axis variety audit (2.6) |
| D19 | Suggested CTR <2.5% at ≥1,000 Suggested impressions **and** ≤2/10 on-topic suggesting videos (check at 72 h and 7 d) | Audience mismatch fix (12.6 step 2). Three in a row → review the slate's case choice |

## 12.8 Tripwires and checkpoints

**Tripwire at E6 (about two and a half weeks in):**

- If **E1–E6 each get <500 impressions in their first 7 days** (after D0 passes) → a topic-understanding or demand failure, not packaging. Pause the slate after E6, re-run the topic gate on the next 6 cases (bigger named cases, stronger on-topic neighbourhoods), and rewrite the About text for topic legibility.
- If impressions are healthy but **median CTR <2% across E1–E6 with ≤2/10 on-topic suggesting videos** → audience mismatch: apply D19 across the board before E7.

**Checkpoint 1 — video 20** (≈ Sat 20 Mar 2027 ET at the revised cadence; the original plan said Tue 16 Mar). Read the last 10 videos, diagnosing packaging → hook → demand:

- **On track:** median CTR ≥4% on Browse/Suggested, median 0:30 ≥60%, average % viewed ≥30%, ≥1 video at 2× median, tier-1 ≥60%. Continue; double down on the leading pillar within the variety floor.
- **Packaging problem:** CTR <3% while retention is fine → full thumbnail-system test. The film style stays locked.
- **Hook problem:** CTR fine, 0:30 <55% → D1; rebuild the intro template.
- **Volume problem:** 28-day long-form views <10K or AVD <3:00 → re-cut openings, rotate structures, move 2 of the next 8 slots to the best pillar.

**Day-90 verdict — Fri 16 Apr 2027** (≈27 long-forms): continue and scale / fix packaging / fix hooks / pivot only after those fixes fail / kill only after a 6–10-video pivot test also fails. Typical results at day 90 are subscribers in the hundreds: **judge rates, not totals.** A median first long-form gets about 180 views in 30 days; that is normal, not failure.

**Checkpoint 2 — video 40** (≈ Sat 29 May 2027 at the revised cadence): bear path (<~600 watch hours a month) → shift toward the leading pillar; base path (~800–1,100 h/month) → consider manual dubs, sponsors and the newsletter kit; bull path → a third weekly slot only if the bank holds.

**Money clock [J]:** YPP needs 1,000 subscribers plus 8,000 watch hours in 365 days for new applicants from 1 Feb 2027. Base case around month 10; rough odds within 12 months 50–55%.

## 12.9 The weekly rhythm (Canberra time)

| When | What |
|---|---|
| Mon 08:00 | Weekly review: pull every metric, apply the rules, write a 5-line owner summary (what shipped; best and worst with why; the rule that fired; what changes next week; anything needing him), adjust the next 2 scripts and packages |
| Mon 09:00 / Fri 09:00 | T‑48h gates for the Tue and Sat slots |
| Mon–Fri 07:30 | Production run: advance every episode one stage |
| Tue–Thu | Script, fact and legal passes for the episode due in ~7 days |
| Thu 09:00 | Independent QA review of the next finished episode |
| Wed / Sun 06:00 | Videos go live (auto) |
| 06:30 and 18:30 daily | Analytics sweep: run whichever checkpoint is due; fire rules |
| 1st Monday | Monthly: plan the next 8–10 episodes, geography audit, competitor watch, reviewer self-audit, rights log check |

None of these scheduled tasks exist yet; they are created at launch with the owner's standing approval.

# 13 · Per-episode master checklist {#per-episode-master-checklist}

*Copy into `episodes/<slug>/CHECKLIST.md`. Nothing moves to the next stage with an open ⛔ box.*

**Stage 0 — Topic (T‑21 days or earlier)**

- [ ] ⛔ Final outcome (plea/verdict + sentence, or final civil order)
- [ ] ⛔ AU: no live proceedings for anyone named · ⛔ no suppression/identification order · ⛔ no child or sexual-offence complainant at the centre
- [ ] Rubric score logged (2.2); demand checks done (2.3); coverage label assigned
- [ ] Premise gate: famous subject or one absurd concrete fact in ≤7 words
- [ ] Rotation: scam type ≠ previous; skeleton ≠ last two; pillar mix holds
- [ ] `topic.md` GO

**Stage 1 — Sources (T‑18)**

- [ ] ⛔ ≥1 court record + ≥1 agency release + ≥1 independent outlet, saved with URL and date
- [ ] Defence side recorded; status table dated
- [ ] Pages for screen rendered at 300 dpi; OCR text extracted; quotes to be typed from images
- [ ] `SOURCE_LOG.md` complete; redaction master list written; rights log started

**Stage 2 — Packaging first (T‑16)**

- [ ] Distinctness check logged (videos >50K in 12 months or any in 90 days)
- [ ] 10+ titles → 3 kept on different frames; none repeats the opening template of the last 4 uploads
- [ ] 3 thumbnail concepts (object / number / twist); 160-px test vs top 10 rivals; imputation test; stranger test
- [ ] `package.md`

**Stage 3 — Script (T‑14 to T‑10)**

- [ ] Promises block written first; skeleton and cold-open type chosen and logged
- [ ] Cold open: dated line ≤ word 10, reversal ≤0:20, benchmarked stakes ≤0:25, named gap ≤0:45, ≤45 s, ≤120 words; frame 1 = thumbnail object
- [ ] Status tag at every first mention; victims first, initials; Silence Rule beats marked `[SILENCE Ns]`
- [ ] Tier tag and `src` comment on every factual line; `claims.csv` built and **read by a human against each page**
- [ ] `script_lint.py` at 155/165 and 150 wpm: **0 flags**; every REVIEW cleared
- [ ] Rubric ≥85/100, no ⛔; Gate 3 packaging match; first sentence differs from the last 3 episodes
- [ ] Read aloud once with a timer; `script_qa.md`

**Stage 4 — Voice (T‑10)**

- [ ] Lexicon entries for every new proper noun, each test-rendered
- [ ] `tts_prep_kokoro.py` exports with no errors; `render_kokoro.py` → ALL DONE
- [ ] Whisper round trip: WER <3%, 0 unresolved proper nouns; ear check on flagged names
- [ ] Per-chapter speech wpm logged; fast chapters fixed
- [ ] Reference gate: pitch ±1 semitone, rate ±5%, loudness ±1 LU
- [ ] Chapters mastered (`master_vo.sh`); marks exported for the cut list

**Stage 5 — Animatic (T‑9)**

- [ ] Shot list coded R/E/M/A/N/P/T: ≤2 same-code in a row, ≥3 codes per minute, T ≤8%
- [ ] AI plates ≤20%, case-specific, labelled, logged; own + maps + documents ≥60%
- [ ] Proxy render (960×540): pace curve within 7.9; "what's happening?" pass; PowerPoint test; template test vs last episode; human in every chapter

**Stage 6 — Build (T‑8 to T‑6)**

- [ ] Remotion 4.0.549 bundle; chunked render; per-shot cache
- [ ] Mix: music 24–30 dB under VO; 6–8 cue changes; Silence Rule windows gated; SFX for every on-screen event; brand sting
- [ ] Finish (lens pass) and two-pass loudnorm → **−14 LUFS / −1.5 dBTP**
- [ ] Master + phone preview + contact sheet

**Stage 7 — QA (T‑5)**

- [ ] Static check: 0 runs >2 s · freeze/silence detect clean · loudness verified
- [ ] Every on-screen string checked against its page; redaction pass; tiers on every shot
- [ ] Phone check (780 px) and full-res detail check
- [ ] Captions aligned
- [ ] Fresh-eyes review (TV + phone) with timestamped fixes; mute test
- [ ] Independent reviewer signs `QA.md`

**Stage 8 — Upload (T‑4 to T‑3)**

- [ ] Private upload; all metadata; chapters as questions; SRT; end screen; playlist; Test & Compare arms; dubbing manual
- [ ] AI use answered; self-certification accurate
- [ ] Ad check green (or human review requested); Content ID clear (or disputed with snapshot)
- [ ] `compliance.md` complete (11.7)
- [ ] Scheduled in ET

**Stage 9 — Publish gate (T‑2)**

- [ ] ⛔ 48-hour status recheck logged (3.6); rival-upload check
- [ ] Comment filters on; Community post drafted (document card or poll)

**Stage 10 — After publishing**

- [ ] T+24 h: impressions, CTR, intro retention; complaints sweep
- [ ] T+72 h: D0/D3/D4/D5/D19 checks; one early packaging change only if allowed (10.7)
- [ ] T+7 d: verdict row; Test & Compare winner; retention curve with chapter marks; AI-voice comment count; lesson written into the next script
- [ ] T+28 d: verdict row; D8 if due
- [ ] Rights and claims log closed; source pack archived

# 14 · Open decisions for the owner {#open-decisions-for-the-owner}

Everything below needs the owner. Nothing here has been done, bought or created.

| # | Decision | Options / what's recommended | Blocks |
|---|---|---|---|
| 1 | **Channel name** | "The Soft Heist" is the working name (clean handle, domain and trademark screens; Instagram and IP Australia checks still to run). Alternates: Ruse Desk, Loss Forensics | Brand kit, banner, every lockup |
| 2 | **New Google account and channel** | A new account in his real name owning a Brand Account channel; needs his phone for verification; then phone verification (hard gate) and the ID check | Any upload over 15 min, custom thumbnails, Test & Compare |
| 3 | **The voice, for good** | Kokoro `am_michael` (free, local, his "sound is good" on the pilot) vs running the planned blind test against Gemini TTS or a paid voice (ElevenLabs ~US$22/mo). Pilot critique: `am_michael` is clear but has narrow pitch movement and "Convicted." lands without weight | Every episode; D13 |
| 4 | **Season 1 line-up and dates** | Arup / Chapman / MGM on Sat 16 / Mon 18 / Wed 20 Jan 2027 ET, or swap in top-10 bank cases; confirm the 8-episode bank gate | Launch |
| 5 | **Chapman numbering** | The pilot reads `FILE 001` but Chapman is slotted E2 (it should not be E1: a non-overlapping case should define the look first) | Final render |
| 6 | **Standing approvals** for this channel | Autonomous upload, scheduling, packaging tests and repackaging within the limits here; free newsletter account. Spending, deletions, new accounts, name/handle and first public upload stay with him | Daily operations |
| 7 | **Real footage and B-roll** | Add 3–5 s of public-domain archive or macro B-roll per cold open (free sources first) | Top-tier look |
| 8 | **Music listen** | One human listen of the 9 shortlisted beds (mood, loop joins, Content ID risk) | Episode 1 |
| 9 | **Faster rendering** | Stay on the free 2-vCPU box (~2.9 h per episode render) or pay for more CPU (an 8-core machine brings it under ~1 h) | Cadence resilience |
| 10 | **Defamation consult** | About A$770 for a pre-publication review before the first episode naming an Australian (⚠ figure from research, not a quote) | AU cases |
| 11 | **Publishing entity** | Publish through a company and consider media liability insurance once revenue starts | Legal exposure |
| 12 | **The older channels** | What happens to Terra Told's volume and to the other channels on the old account; whether an AdSense account already exists (one per payee) | Spillover risk; AdSense |
| 13 | **Shorts** | Confirm the Shorts hold (none before E6 and the engine gate) | Growth plan |
| 14 | **Collaborations** | Approve outreach after video 10, under the channel brand only | Growth plan |

**Pilot fixes still open before any public use:** move the CONVICTED stamp off the judgment's "78 months" text; blur the fake identity's Las Vegas ZIP on affidavit p13 if zero risk is wanted; verify the affidavit's pronoun for the Lead title; verify all four victim names are blurred on the restitution-order image; human ear check on "Dandong" and "Didenko"; re-time Exhibit D (191 wpm); human read of all 158 claim-log rows; re-open the late-twist sources (DOJ 6 May 2026; Radio-Canada/CBC 2 Dec 2026) within 48 h of publish; build the remaining episode assets (49-arc map, Ledger counters, earnings-record card, 3 Checks cards).


# Appendix A · The Chapman cold open (v2 script) {#appendix-a-the-chapman-cold-open-v2-script}

*"The Camera". 44.9 s, 105 spoken words, 17 cuts, Kokoro `am_michael` at 1.04. Linter (`--partial`): 0 flags, 0 REVIEW items, mean 6.6 words per sentence, first date at word 1. Private test only.*

```
## 00:00 COLD OPEN A - THE CAMERA
<!-- mode: Hook -->
May the eighth, twenty twenty-three. An insurer watches a new hire's laptop. {A}
Day one. It tries to install remote-access software. A login attempt arrives from the Seychelles. {A}
Security switches on the camera. {A}
[SILENCE 2s]
[SCREEN: FBI affidavit p14, highlighted: "turned on the laptop's camera. The camera captured
 a screenshot of CHAPMAN." · bug PROSECUTORS ALLEGE · SWORN FBI AFFIDAVIT]
He'd said he was recovering from surgery, at his parents' place. {A}
The camera found a woman in Arizona. ⟲
Her plea admits more than three hundred companies were hit. {R}
The workers made at least seventeen point one million dollars. {R} ⟲
Christina Chapman. Convicted. {R}
She says she didn't know they were North Korean. {C} Prosecutors say they were. {A}
The FBI affidavit describes that photo. {A}
It also describes one login, <short pause> from a city on the North Korean border. ?P1
```

**Shot list (VO starts at 0.5 s; silence 13.61–15.61 s)**

| # | In–out (s) | Voice | Picture | Trust label |
|---|---|---|---|---|
| 1 | 0.00–2.63 | "May the eighth, twenty twenty-three." | Case folder; strip `300+ COMPANIES · $17.1M`; date chip types on | COURT RECORD · SoO ¶10 · AGREED IN HER PLEA |
| 2 | 2.63–5.37 | "An insurer watches a new hire's laptop." | AI room, laptop glow, LED breathing, parallax dolly | RECONSTRUCTION · AI-GENERATED · NO REAL PEOPLE |
| 3 | 5.37–7.07 | "Day one. It tries to install…" | Alert screen on a monitor at an angle; rows type in | RECONSTRUCTION · NOT THE REAL LOG |
| 4 | 7.07–8.93 | "…remote-access software." | Monitor macro, rack focus; `src [REDACTED]` | RECONSTRUCTION |
| 5 | 8.93–11.70 | "A login attempt arrives from the Seychelles." | Map push; pin `VICTORIA, SEYCHELLES · LOGIN ATTEMPT · 38 MIN LATER` | PROSECUTORS ALLEGE ¶23 |
| 6 | 11.70–13.63 | "Security switches on the camera." | AI webcam macro; LED switches on | RECONSTRUCTION · AI-GENERATED |
| 7 | 13.63–15.73 | **2.0 s true silence** | Affidavit p14; amber sweep; quote strip types the line | PROSECUTORS ALLEGE · SWORN FBI AFFIDAVIT |
| 8 | 15.73–19.43 | "He'd said he was recovering from surgery, at his parents' place." | Affidavit p13; camera tracks the line; highlights | PROSECUTORS ALLEGE p13 ¶21 |
| 9 | 19.43–20.77 | "The camera found…" | Viewfinder reconstruction, shutter flash; `IMAGE NOT IN THE PUBLIC RECORD` | RECONSTRUCTION ¶24 |
| 10 | 20.77–22.03 | "…a woman in Arizona." | US Southwest map; Arizona outline draws on | PROSECUTORS ALLEGE ¶21 |
| 11 | 22.03–25.33 | "Her plea admits more than three hundred companies were hit." | Void counter rolls to 300, "+" pops; tiles light | COURT RECORD · SoO ¶10 |
| 12 | 25.33–29.07 | "The workers made at least seventeen point one million dollars." | Statement of Offense p3 ¶10; push into "$17.1 million of revenue" | COURT RECORD · SoO ¶10 |
| 13 | 29.07–31.23 | "Christina Chapman. Convicted." | Judgment p2; lower third; stamp | COURT RECORD · JUDGMENT ECF 44 |
| 14 | 31.23–33.63 | "She says she didn't know they were North Korean." | Government sentencing memo p8 highlight | HER POSITION · GOVT. SENTENCING MEMO p.8 |
| 15 | 33.63–35.37 | "Prosecutors say they were." | Sentencing transcript p17 slides in; highlight + box | PROSECUTORS ALLEGE · TRANSCRIPT p.17 |
| 16 | 35.37–38.37 | "The FBI affidavit describes that photo." | p14 again, new angle; box on "screenshot of CHAPMAN." | PROSECUTORS ALLEGE p14 |
| 17 | 38.37–40.50 | "It also describes one login," | Affidavit p20; the city lines kept defocused | PROSECUTORS ALLEGE ¶38(b) |
| 18 | 40.50–44.90 | "…from a city on the North Korean border." | Satellite fall to the Yalu; border draws on; redacted city pin; sting at 42.91 s; `FILE 001 · THE SOFT HEIST` lockup; fade | PROSECUTORS ALLEGE ¶38(b) |

**Runtime shares:** AI case reconstructions 4.67 s = **10.4%** (cap 20%) · real court documents 46.7% · own graphics and maps 42.9%. **Measured:** −14.0 LUFS, −1.5 dBTP, LRA 1.7 LU; music ≈24 dB under the voice; silence gap −46.4 dB mean; static check 0 runs over 2 s.

**How the full episode continues** (16:25.7 rendered, 2,552 words, 12 chapters): Cold open 0:00 · Exhibit A — The Offer 0:52 · Exhibit B — The Names 3:03 · Exhibit C — The House 4:42 · Midpoint — The Border 6:47 (P1 paid at 46%: "It was in Dandong.") · Exhibit D — What She Knew 8:02 (P2 paid at 60%: the judge's finding) · Exhibit E — The Slip 10:04 (threads ordered by date because the record doesn't rank them) · Exhibit F — The Ledger 11:46 · Late twist — The Farm Didn't Close 13:48 · The 3 Checks 15:03 · Echo 15:55 · Bridge 16:13. Script: `work/scriptcraft/chapman/full_script.md`. Rubric 90/100, no ⛔.

```{=html}
<figure class="wide narrow"><img src="img/contact_v2.jpg" alt="Contact sheet of the v2 cold open"><figcaption>Contact sheet of the v2 cold open (23 frames taken from the final file).</figcaption></figure>
```


# Appendix B · File map {#appendix-b-file-map}

Paths are relative to the project folder unless they start with `/`.

| Path | What it is |
|---|---|
| `research/01–27*.md`, `research/autopsy/` | The research behind every rule here (algorithm, niche, packaging, legal, voice, visuals, scripts, launch, failure analysis) |
| `research/22a-case-pipeline.md` | The 31-case bank with sources and status |
| `research/22b-packaging-lab.md` | Packaging data, template, Empty Chair analysis |
| `research/22d-script-craft.md` | The 25 rules, rubric and template |
| `research/22e-policy-2026.md` | Policy wave, compliance checklist, monthly audit |
| `research/24-coldopen-build.md` | Pilot build notes, v2 fixes, timings, speed-ups |
| `research/25-chapman-full-script.md` | Full Chapman narration, linter output, Kokoro parts, rubric |
| `research/26-why-channels-fail.md` | Failure checklist, benchmarks, decision-rule changes |
| `work/scriptcraft/script_lint.py` | Script linter (v2) |
| `work/scriptcraft/tts_prep_kokoro.py`, `render_kokoro.py`, `kokoro_lexicon.json` | Kokoro export, render and pronunciation |
| `work/scriptcraft/tts_prep.py` | Gemini TTS exporter (kept as a fallback) |
| `work/scriptcraft/chapman/` | `full_script.md`, `claims.csv`, `full_kokoro_parts.json`, `kokoro_render/`, `roundtrip.py`, `wer.py` |
| `work/scriptcraft/stats.json`, `first150_*.txt` | Reference-documentary sentence metrics and openings |
| `work/voice/master_vo.sh` | VO stem mastering chain |
| `/workspace/work/ep15/kokoro.onnx`, `voices.bin` | Kokoro model files (outside the project folder) |
| `work/sources/chapman/SOURCE_LOG.md`, `docket/`, `exhibits/` | The model source pack |
| `work/caseb/` | Case research raw data and `score22a.py` |
| `work/packaging/` | Packaging dataset, thumbnail notes, contact sheets |
| `work/kit/sound/` | SFX, beds, music (`norm/`), `catalog.csv`, `licences/`, `brand/`, `analysis/music_shortlist.md` |
| `work/kit/overlays/out/` | Grain, dust, flicker, light leaks, scanlines, rain, `lens_dirt.png` |
| `work/kit/upscale/`, `work/kit/composite/` | Upscaler (x4v3 default) and rain-composite test |
| `work/pilot/rm/` | Remotion project (src, public, render scripts) |
| `work/pilot/v2/` | v2 VO, mix, finish, static check, bench |
| `work/pilot/geo/mapgen.py`, `recon.py` | Map plates; depth parallax reconstructions |
| `work/pilot/qa/` | Static-check JSON, contact sheets, phone and detail quads |
| `work/pilot/chapman_coldopen_v2.mp4` (+ `_preview.mp4`, `_contact.jpg`) | The pilot master, phone preview and contact sheet |
| `handbook/` | This handbook (markdown, PDF, build files) |
| `episodes/<slug>/` *(to create)* | Per-episode: `topic.md`, `package.md`, `script.md`, `claims.csv`, `rights.csv`, `script_qa.md`, `QA.md`, `compliance.md`, `CHECKLIST.md`, vo/, rm/ |
| `ops/` *(to create)* | `kpi-videos.csv`, `kpi-channel.csv`, `decisions-log.md` |

# Appendix C · Glossary {#appendix-c-glossary .nobreak}

| Term | Meaning |
|---|---|
| **AVD** | Average view duration |
| **Bank** | Finished, audited episodes waiting for a slot (minimum 2 in hand) |
| **Benchmark** | Turning a number into something familiar ("fifteen years of typical pay") |
| **Bridge** | The spoken last line that names the next episode |
| **Bug** | The trust label in the top-left corner of a shot |
| **Claim log** | `claims.csv`: one row per factual sentence with tier and page |
| **Cold open** | The first ≤45 s, before the title card |
| **CourtListener / RECAP** | Free archive of US federal court filings |
| **CTR** | Impressions click-through rate |
| **D-rules** | Pre-committed decision rules D0–D19 |
| **Distinctness check** | Making sure our lead noun/number and thumbnail object differ from recent rival videos on the case |
| **ECF** | Electronic Case Filing number of a docket entry |
| **Echo line** | The ending line that restates the cold-open action as the theme |
| **Evidence Room** | The house visual style: a lit, dark, physical world of real documents |
| **Exhibit** | Our chapter unit ("Exhibit B") |
| **Imputation test** | Reading title, thumbnail and first 30 s for what they imply about each person |
| **LUFS / dBTP** | Loudness units relative to full scale / decibels true peak |
| **P1 / P2** | Promise 1 and 2: the questions the episode promises to answer |
| **Premise gate** | Famous subject or one absurd concrete fact in ≤7 words |
| **Re-hook ⟲ / ◆ / ▲** | Micro re-hook / premise return / chapter cliffhanger |
| **REVIEW word** | A linter-flagged word allowed only with a cleared claim-log row |
| **Silence Rule** | A real person's own words shown on screen in silence, never voiced |
| **Skeleton** | One of the five episode structures S1–S5 |
| **SoO** | Statement of Offense (facts the defendant agreed to in the plea) |
| **Status tag** | The spoken legal status at a person's first mention |
| **Test & Compare** | YouTube's built-in thumbnail/title A/B test |
| **The 3 Checks** | The protective segment near the end: for institutions, for you, for someone you love |
| **Tier** | RECORD / ALLEGED / CLAIMED / INFERENCE, matched by verb and label |
| **Tier-1** | US, UK, Canada, Australia |
| **WER** | Word error rate in the speech-to-text check |
| **YPP** | YouTube Partner Program |
