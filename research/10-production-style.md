# 10 — Production style, narration, sound and pipeline
### Faceless scam & cyber‑fraud case investigations, tier‑1 audience

*Researched and written 11 Dec 2026 (AEDT). Builds on `06-terra-told-postmortem.md` (RC4 hooks, RC5 a different art style every episode, RC9 flat synthetic voice, RC10 slow fixes) and `05-launch-ops.md` (policy, disclosure, tool stack). Sources were opened before quoting and are listed in §11. Anything marked **[judgment]** is my recommendation, not something a source states. Costs are in USD unless marked A$.*

**Hard constraint discovered while writing:** Hark's production sandbox (where Terra Told was built) has **2 CPU cores, 7 GB RAM and no GPU** (checked 11 Dec 2026). Terra Told's illustrated scenes rendered at only 4–7 fps and took 2–3 h of compute per episode (`/workspace/work/daily/RUNBOOK.md`). Any style needing 3D, GPU TTS or heavy particle work would repeat that fragility. The recommendation below is built to render fast on that box.

---

## 0. Decisions at a glance

| Area | Decision | Why (one line) |
|---|---|---|
| **Visual style (locked)** | **"Case File"**: dark investigation‑desk world in flat 2.5D motion graphics, with screen reconstructions (phone, email, browser, bank, call) inside one house device frame, plus four recurring devices: the **Loss Counter**, **Red Flag pins**, the **Money‑Flow map** and **Blueprint "Under the hood"** diagrams | Fits the niche (evidence, screens, money), is 100% original per episode, stays the same look every time, and renders cheaply on a CPU‑only box |
| Rejected styles | 3D (fern/Mustard/Blackfiles), stock‑footage B‑roll (ColdFusion/Magnates), bodycam compilations (Fraud Watch HQ), AI‑image slideshows, and one‑click "Screen Trail" template tools | Cost and GPU need; reused/inauthentic‑content risk; AI auto‑labels; template sameness |
| **Narration** | **1st choice: the owner's own voice** (free, the most "authentic" under YouTube's rules, no licence risk), cleaned with free tools. **Fallback if he won't record: Google Cloud TTS Chirp 3 HD** (1M free characters a month, commercial API; card on file needed). **Paid upgrade only if a blind test says so: ElevenLabs Creator US$22/mo** (⚠ cost) | The flat Kokoro voice was a likely 0–30 s drop trigger on Terra Told (RC9). Kokoro is kept only for scratch timing |
| **Music** | YouTube Audio Library, **standard licence / "Attribution not required" filter only**. One mood family: low, pulsing, tense, unresolved | The only free source where YouTube itself says no Content ID claims |
| **SFX** | Sonniss GDC 2026 bundle (no credit, commercial OK), YouTube Audio Library SFX, Freesound **CC0** only | Clear licences. Avoid BBC (non‑commercial), Pixabay music (Content ID claims) and Freesound CC BY‑NC |
| **Episode spec** | 12–16 min, 1920×1080, 30 fps, about 155 wpm (≈1,900–2,500 words), **–14 LUFS integrated, –1 dBTP**, accurate US‑English SRT | Mid‑roll eligible; matches YouTube playback normalisation |
| **Pipeline** | 16 stages, about **20–26 h of agent time and 1.5–3 h of owner time** per episode. Build in chapter chunks with checkpoints, and keep a **2‑episode buffer** | Terra Told stalled on monolithic renders and had no buffer (RC5, RC6) |
| **Cost** | **A$0 baseline.** Optional: USB mic (≈A$100–180, rough, check before buying), ElevenLabs Creator (US$22/mo) | Owner prefers free |

---

## 1. How the top channels look, and what each look costs to make

Costs are a **mix of sourced facts and estimates**. Each row says which.

| Channel / look | What it looks like | What makes it work | How it's made and what it costs | Fit for us |
|---|---|---|---|---|
| **fern** (5.6M subs) — cinematic 3D "armchair documentary" | Stylised, desaturated 3D scenes, maps and reenactments. ~15.3 cuts/min (a shot every 2.8 s), 164 wpm narration, median 25 min | Film‑grade visuals plus a newsroom process: research, scripting, an editor‑in‑chief and a dedicated fact‑check team | **Sourced:** "500 to 1,000 hours" per video; ~100 people across its channels, with art directors and 2D/3D animators; partnered with Electrify in 2025 (fern's own video, via Glasp; fern About page; ReelPantry teardown) | ✗ **Way out of budget.** Copy its **process** (fact‑check step, art direction locked before production), not its look |
| **Mustard** (2.4M) — engineering history in 3D | Detailed 3D aircraft and ship models, archival photos, licensed rare footage. Median ~7M views per video | Painstaking 3D plus a strong story arc | **Sourced:** two brothers; originally SketchUp + Lumion + After Effects, now Unreal Engine 5; 6–8 weeks per video in 2019; "Operation Bolo" took most of 2025 with 50+ cinematic renders (Patreon posts) | ✗ GPU‑heavy, slow cadence |
| **Blackfiles** (469K) — hacker and con‑artist histories | "Minimalistic 3D figures, red vs. black colour schemes, bold typography"; 26–31 min | One narrow theme ("the story they tried to bury"), a strong colour identity, volume | **Sourced:** a 3D documentary channel with a team (it recruits paid "Story Hunter" researchers); 3 videos/week in early 2026. vidIQ showed it **"Not monetized"** in Dec 2026, which is worth noting for a 3D‑figure, high‑volume format (cause unknown) | ⚠ Direct competitor on hacker stories. Its look is 3D and it is already owned. **Learn from its red/black identity; don't clone it** |
| **Coffeezilla** (4.8M) — presenter‑led scam investigations | Host at a desk in a virtual cyberpunk/film‑noir "detective office", walls of screens, document inserts, a robot‑bartender CGI character | The investigator persona, receipts on screen, his own interviews | **Sourced:** green screen with real‑time compositing (Aximmetry, Blender‑rendered sets, Mo‑Sys camera tracking); a small team of one editor and one CGI artist; 4–7 review iterations on big intros (VP Land; Patreon) | ✗ Needs a face and a studio. **Borrow the "evidence on screen" grammar and the desk/office metaphor** |
| **Barely Sociable** (1.38M) — dark‑web and internet mysteries | Screen captures, documents, forum posts, maps, archival material; moody grade; 27–48 min (one is 3 h 17 min); ~0.1 uploads/week; median ~2.3M views | Depth, a calm and distinctive voice ("a voice like hot butter"), and the investigative process itself | **Sourced:** pseudonymous solo creator (Wikitubia, Grokipedia). **Estimate [judgment]:** months per video, mostly research. Visual cost is low; research cost is very high | ✓ **Closest spirit to us**: the story is the evidence trail. Proves a faceless voice + documents can carry long videos |
| **ColdFusion** (5.25M) — tech/business history | Cinematic stock and archive B‑roll, restrained on‑screen text, calm narration. About **4.3 cuts/min** (median shot ~10 s) in a sampled video, frequent black "loading" interstitials | Tone is the product: measured voice, premium pacing, one clip per claim | **Sourced:** voice‑only host; B‑roll matched to claim density (faceless.my; ZeroStudio shot analysis). **Estimate:** stock subscription + 1 editor | ⚠ Stock‑heavy is a **reused‑content risk** for a new channel and too slow‑cut for our hook targets |
| **MagnatesMedia** (1.86M) — rise‑and‑fall business docs | Parallax "moving photo" cut‑outs in After Effects, animated maps, money and data visuals, dramatic narration | Thriller structure: sets up the fall in the first 30 s | **Sourced:** freelance motion designers animate whole chapters in After Effects and Photoshop; larger episodes use a small studio crew (LinkedIn of its senior motion designer). Uses licensed B‑roll (Storyblocks/Artgrid) | ◐ Parallax photo look needs licensed photos of real people, which is a rights and defamation risk for us. **Borrow the money visuals and chapter structure** |
| **Wendover Productions** (4.3M) — systems explainers | Custom animated maps, clean consistent fonts and colour grade, archival footage | A recognisable, consistent visual system over years | **Sourced:** credits list a writer, an editor, 3 animators, a designer, 2 sound people and a thumbnail artist; ~30 mini‑docs/year (pod atlas credits; editor's CV) | ◐ The **map animation** language is exactly what our money‑flow segments need, kept flat and 2D |
| **Fraud Watch HQ** (12K, launched Feb 2026) — consumer‑fraud cases | Victim photos with a red "INVESTIGATION" tag, a big white‑on‑black dollar headline, bodycam and store‑camera stills, bank letters and court records; ~34–40 min; 3.5 uploads/week | **Exact dollar amounts in titles** ("$380,000 Retirement Home Was Sold", 464K views); finance‑level RPM (est. $9.58) | **Sourced (third‑party estimate):** ~688K views/month (Cliptude, Nov 2026). Leans on **police bodycam footage** (its own channel description) | ⚠ Proves the demand and the title formula. Its bodycam reuse is a **reused‑content and age‑restriction risk** we must not copy |
| **"Evidence board" genre** (true crime) | Cork or dark board, pinned photos, red string, slow zooms on documents, grain and fog overlays | Instantly reads as "investigation"; cheap | **Estimate:** low cost; widely templated by AI‑video tools (faceless.directory guide) | ◐ Use as **one motif** (the case timeline), never the whole look, because it is the most cliché faceless style |
| **Screen‑recording reconstructions** (scam‑baiter channels, Cliptude's "Screen Trail Look") | Chats, emails, posts and bank screens rebuilt on a clean stage, findings read word by word, red/green bar charts | Shows the scam exactly as the victim saw it, which is the most useful thing a viewer can learn | **Sourced:** Cliptude now sells a one‑click "Screen Trail Look" for this exact niche (Cliptude niche guide, Nov 2026). **Estimate:** cheap to make | ✓ **Core of our format**, but must be hand‑designed per case. A sellable one‑click template means many channels will look identical, which is the "AI‑generated content made with generic or unoriginal templates" YouTube refuses to monetise |
| **2D motion graphics / map animation** (Kurzgesagt, Wendover‑style) | Flat vector shapes, eased motion, a fixed palette, animated routes | A fixed palette builds brand recall (Terra Told `market.md`) | **Estimate:** the cheapest high‑polish look to render; scales with a reusable component library | ✓ **The engine for everything else** |

**What the winners share [judgment, from the table]:** (1) **one** visual system held for years; (2) visuals are *evidence*, not decoration; (3) a distinctive human voice; (4) research depth is the moat. The losers in this niche are template channels; Cliptude's own competition list shows faceless scam explainers other than Fraud Watch HQ earning under ~$530/month.

---

## 2. Recommendation: ONE locked style — "Case File"

**What it is:** every episode happens on the same dark **investigation desk**. Evidence arrives as objects: a phone, an email, a bank statement, a court filing, a call waveform. The camera drifts over them, slides into a screen to **reconstruct exactly what the victim saw**, pulls back to a **money‑flow map** when the money moves, and cuts to a **cyan blueprint** when we explain how the technology worked. A red **Loss Counter** ticks up every time money leaves. Amber **Red Flag** pins mark each warning sign the victim (and the viewer) could have caught. The episode ends with a **court outcome card** and "**The 3 Checks**" in green.

**Why this one:**
1. **The niche *is* screens and documents.** A reconstruction is both the visual and the lesson, so visuals never become filler (fixes RC5's "pretty but generic").
2. **Original every episode, same look every episode.** The look is locked (palette, type, frame, motifs), but the content of every frame is built from that case's own messages, amounts, dates and routes. That is the policy line: YouTube allows the "same intro and outro… but the bulk of your content is different" and series "in which each video has a distinct storyline" (monetisation policy).
3. **Cheap and robust to render.** Flat vector + text + eased transforms render fast on 2 CPUs, unlike Terra Told's particle‑heavy illustrated scenes. No GPU, no 3D, no AI video.
4. **No disclosure trap, no reuse trap.** No realistic AI imagery of people or events (so no "altered or synthetic" label needed), and no bodycam, news footage or stock reels as the main content.
5. **Distinct from the rivals.** Blackfiles = 3D red/black figures; Fraud Watch HQ = victim photos + bodycam; Coffeezilla = host in CGI office; Barely Sociable = moody archive. A clean, forensic "case desk" with a ticking loss counter is unclaimed **[judgment]**.

**Change control:** the style is **frozen for the first 20 episodes**. Only thumbnails are A/B tested. Any change to the style guide needs A/B or retention evidence, written into this file with a date (rule 8 of the post‑mortem).

---

## 3. Style guide (v1.0, locked 11 Dec 2026)

### 3.1 Brand pillars (what every frame must feel like)
- **Forensic, calm, exact.** The investigator never sneers at victims; the anger is aimed at the scammers.
- **Show the receipt.** Every claim on screen carries its source line.
- **Viewer as detective.** We plant red flags early and let the viewer spot them before we say so.

### 3.2 Palette (fixed; checked for contrast with WCAG maths)

| Token | Hex | Use | Contrast |
|---|---|---|---|
| **Ink** (base background) | `#0E1116` | The desk and void; 70–80% of every frame | — |
| **Slate** (surfaces) | `#1A2029` | Cards, device bodies, panels | — |
| **Paper** (documents, primary text) | `#EDE6D6` | Documents, emails, court papers, main on‑screen text | 15.2:1 on Ink |
| **Muted** (secondary text) | `#8B95A5` | Timestamps, labels, source lines | 6.2:1 on Ink |
| **Loss Red** | `#E5484D` | Money lost, scammer messages, the Loss Counter, "SCAM" stamps | 4.8:1 on Ink (use ≥24 px) |
| **Deep Red** (red on paper) | `#B4232A` | Red marks on Paper documents | 5.3:1 on Paper |
| **Red‑Flag Amber** | `#F5A524` | Red Flag pins, highlights on suspicious details, underlines | 9.3:1 on Ink |
| **Trace Cyan** | `#4CC9F0` | Blueprint "Under the hood", network lines, money routes, the cursor | 9.8:1 on Ink |
| **Verified Green** | `#3DD68C` | "The 3 Checks", safe actions, real/official versions in side‑by‑sides | 10.1:1 on Ink |

Rules: max **3 accent colours in one frame**. Red always means loss or scammer, green always means safe or real, amber always means "notice this", cyan always means "how it works". Never use the accents decoratively. Grade any non‑original image to Ink/Paper (desaturate ~70%, lift blacks to Ink).

### 3.3 Typography (all free, SIL Open Font Licence, so commercial use and embedding in video are fine)
- **Inter** (Regular/SemiBold/Bold): all UI text inside reconstructions, captions, labels.
- **IBM Plex Mono** (Medium): timestamps, amounts on the Loss Counter, case numbers, code, URLs, phone numbers.
- **Anton**: big display words only (chapter numbers, thumbnail text, "CASE CLOSED"). Never for sentences.
- Sizes at 1080p: body ≥ 40 px, labels ≥ 28 px, source lines 24 px Muted, display 120–220 px. **Max 6 words of free‑floating text per frame** (reconstructed message content is exempt).

### 3.4 Frame, grid and technical master
- Master **1920×1080, 30 fps, square pixels**, SDR Rec.709. [judgment] Optionally upscale the final encode to 2560×1440 (lanczos) so YouTube serves its higher‑bitrate codecs, which keeps small UI text crisp; test once on episode 1 and keep it only if it looks sharper on a phone.
- Safe margins **96 px** all round. Keep the bottom **160 px** free of key text (player controls and captions sit there).
- 12‑column grid. A device frame sits on 6–8 columns; the source line is always bottom‑left at 96/1000 px.

### 3.5 Recurring motifs (the brand) — each must appear in every episode
1. **The Case Desk (opening and chapter transitions).** A top‑down dark desk. A folder labelled `CASE 0xx · [SCAM TYPE]` slides in; chapters are "Exhibits" (`EXHIBIT A — THE TEXT`). The same 1.5 s transition is used every time. *Allowed repetition: the same intro/outro device.*
2. **The Loss Counter.** A Plex Mono dollar figure in Loss Red, top‑right, that appears in the **first frame** (cold open on the total) and then **ticks up from $0** through the story every time money moves, with a soft "register" sound. It is our signature [judgment]: it turns the timeline into tension and matches the "exact dollar figure" title formula.
3. **Red Flag pins.** Each warning sign gets an amber pin and a small stamp `RED FLAG 1/5`. Viewers count them. They pay off in "The 3 Checks" at the end.
4. **The Timeline Rail.** A thin horizontal ruler with timestamps in Plex Mono (`DAY 1 · 09:14`), used whenever time compresses. Doubles as the "evidence board" moment: pinned cards connected by a thin **cyan** thread (not red string, to avoid the cliché look).
5. **The Money‑Flow Map.** A flat, dark world/region map (no terrain, country outlines in Slate, labels in Muted). Accounts are small cards; money moves along **dotted cyan routes**, and the amount rides the line. Mule accounts, crypto wallets and exchanges have fixed icons.
6. **Blueprint "Under the hood".** Cyan line drawings on a faint grid for the technical segment: spoofed caller‑ID path, SIM swap flow, lookalike domain, voice‑clone pipeline, remote‑access tool, invoice redirect. **Defensive framing only**: show *why it works and where it can be caught*, never step‑by‑step "how to do it" (Community Guidelines prohibit instructional scam content; see `02-niche.md`).
7. **Court Outcome card.** A Paper document card with the court/agency name, case number, charge, sentence/fine and date, and a red `CASE CLOSED` or amber `STILL OPEN` stamp.
8. **The 3 Checks.** A green checklist card, three short imperative lines, each tied back to a Red Flag from the story.

### 3.6 Screen reconstructions (the heart of the format)

**General rules**
- One **house device frame** for each device type, designed once: a generic phone (rounded rectangle, no notch logo, no Apple/Samsung trade dress), a generic laptop browser, a generic desktop mail client. Never imitate a real app's exact UI, icons or logo (trademark and "implied endorsement" risk) **[judgment]**.
- Corner tag on every reconstruction: `RECONSTRUCTION · based on [source short name]` in 24 px Muted. Verbatim text is used **only** where the source quotes it (indictment, court judgment, agency press release, the victim's own public account). Otherwise the content is paraphrased and the tag says `ILLUSTRATIVE`.
- **Fictional identifiers only:** US phone numbers 555‑0100 to 555‑0199; UK Ofcom drama numbers (07700 900000–900999); Australian ACMA fiction‑use numbers (check ACMA's current list before first use; **not verified here**); email domains `example.com` / `example.org` / `example.net` (reserved for documentation). Never show a real person's number, email, account or wallet in full; truncate to the last 4 characters.
- **Private victims are anonymised**: initials or a role ("a retired teacher in Ohio"), a silhouette avatar in Slate, and no photos. Real names only for people named in public court or agency records, and only for what the record says.
- Real company names may be **spoken and written in plain text** when the record names them; never show their logos. Banks are shown as a generic "Bank" UI with a text label.

**Phone chat (SMS / WhatsApp‑style / dating app / Telegram‑style)**
- Phone frame centred or 2/3‑right, slight 3° perspective tilt, slow 2% push‑in.
- Scammer bubbles Slate with a **Loss Red 3 px left edge**. Victim bubbles Paper with Ink text.
- Message arrival: typing dots for 0.6–1.2 s, a bubble pop (ease‑out 280 ms) and a soft, *generic* notification tick (never a real phone's sound).
- Timestamps in Plex Mono, local to the case, shown as the case's time zone, e.g. `9:14 PM EST`.
- The narrator reads only the key line. The other bubbles are on screen long enough to read (≥ 0.4 s per word for important lines).
- When a red flag appears in a message, the phrase gets an **amber underline that draws left‑to‑right**, then the Red Flag pin drops.

**Email (business email compromise, invoice redirect, phishing)**
- Generic desktop mail client. The camera zooms to the **From** line; a "header reveal" animation splits the display name from the actual address, and the lookalike characters are highlighted amber (`rnicrosoft` vs `microsoft`).
- Side‑by‑side "real vs fake" uses a Verified Green border on the real one and Loss Red on the fake one.

**Fake website / app / trading dashboard**
- Browser frame with the URL bar always visible; lookalike domains get a character‑diff highlight.
- Fake investment dashboards: a balance line climbs in green, then a Loss Red `WITHDRAWAL PENDING` / `TAX FEE REQUIRED` banner appears. The Loss Counter on the desk keeps the **real** loss, which is the dramatic irony.

**Phone calls (impersonation, voice clone, tech support)**
- A call card (caller ID as shown to the victim, with a fictional number) plus a Cyan waveform. Transcript lines appear as captions in Inter. **No synthetic re‑creation of a real person's voice.** If a real call recording was published by an agency or court, it may be quoted briefly with its source on screen.

**Bank and payment screens**
- A generic banking UI: amount, reference, "Payee", and a confirmation tick. Each transfer triggers the Loss Counter.

**Court and agency documents**
- Real public documents (e.g. DOJ press releases, court filings) are shown as cropped Paper cards with the key line highlighted amber, under 6 lines visible at once, with the source line. [judgment] US federal government works are generally public domain; other countries' documents are quoted briefly for news reporting and criticism. Keep it short and credited.

### 3.7 B‑roll and imagery rules
| Allowed | Limit | Notes |
|---|---|---|
| Our own motion graphics and reconstructions | ≥ 85% of runtime | The originality log records each scene |
| Public‑record documents, agency charts, court exhibits | As needed, cropped and credited | Treated as evidence cards |
| Stock video/photos (Pexels, Pixabay, free licences) | ≤ 10% of runtime, establishing shots only (a city skyline, a call‑centre exterior) | Graded to the palette. Never identifiable people in a negative context (Pexels licence forbids it) |
| News clips | Avoid; if essential, ≤ 5 s with commentary and a credit | Fair dealing/fair use, not a licence. Content ID risk |
| AI‑generated imagery | Only non‑realistic textures/backgrounds (paper grain, map texture) | Never realistic people, places or events. Log the tool. C2PA metadata can auto‑apply an AI label |
| Bodycam / CCTV / victim social media | **Never as content** | Reused‑content and privacy risk |
| Real logos and app UIs | Never | Generic house UI only |

### 3.8 Motion and pacing
- **Narration speed:** target **150–160 wpm** (fern runs 164 wpm; ColdFusion is slower). A 12–16 min episode is about **1,900–2,500 words**.
- **Visual change cadence:** every **2–3 s in the first 30 s**, every **3–5 s in the body** (≈12–18 visual events/min). An "event" can be a new bubble, a zoom, a highlight, a counter tick; it doesn't need a hard cut. fern's measured rate is ~15 cuts/min; ColdFusion's ~4.3. We sit between them, closer to fern in the hook.
- **Camera:** never fully static. A 2–4% push or 20–40 px drift per shot; ease‑in‑out cubic.
- **UI motion:** pops and slides at 250–450 ms, ease‑out. No bouncy overshoot, no spinning text, no glitch transitions (cheap‑looking, and a seizure risk).
- **Episode rhythm map:**

| Time | Block | Visual mode |
|---|---|---|
| 0:00–0:05 | **The amount + the moment the money left** (title promise paid at once) | Loss Counter at full total over the final transfer screen |
| 0:05–0:30 | The single detail that should have been a red flag; the open question | Phone/email reconstruction, first amber flag; "how did this happen?" |
| 0:30–1:30 | Who the victim was and the normal day it started | Desk, anonymised case card, Timeline Rail; counter resets to $0 |
| 1:30–8:00 | The scam unfolds, beat by beat (re‑hook every 60–90 s) | Reconstructions, counter ticks, flags 2–4, money‑flow map |
| ~3:00 and ~6:00 | Re‑engagement beats (a twist, a bigger amount, a new player) | A new device or map scale‑up |
| 8:00–10:30 | **Under the hood**: how the tech actually worked, and where it could be caught | Blueprint |
| 10:30–12:30 | The catch: investigation, arrests, court outcome | Documents, Court Outcome card |
| 12:30–14:00 | **The 3 Checks** + a spoken bridge to the next case | Green checklist; end screen in the last 20 s |

### 3.9 Sound design and music mood
- **Mood:** low, pulsing, tense, unresolved; dark ambient, minimal electronic or sparse piano/synth pads, 70–100 BPM, **no vocals**, no epic trailer hits. One **bed per chapter**, with a change of bed at each Exhibit card.
- **Signature sounds (same every episode):** the "case stamp" (paper thud + stamp, ~1 s) on Exhibit cards; a soft "register" tick for each Loss Counter jump; a dry pin‑drop for Red Flags; a low riser before reveals. Build them once from Sonniss/CC0 sources and keep them in the brand kit.
- **Levels [judgment, common broadcast practice]:** VO is king. Music sits roughly 18–24 dB under the voice while talking and swells only in gaps; SFX peaks stay ≥ 6 dB under VO peaks. Sidechain‑duck the music bus to the VO. Silence is allowed: 1–2 s of near‑silence before a big reveal works better than a sting.
- **Final master:** **–14 LUFS integrated (±1), true peak ≤ –1 dBTP**, loudness range under ~10 LU. [judgment] YouTube turns down louder videos to about –14 LUFS, and quieter ones are not boosted, so mixing hotter gains nothing and quieter loses.

### 3.10 Thumbnail look (locked template; 3 variants per video for Test & Compare)
- **Canvas** 3840×2160 (16:9), Ink background with subtle paper grain.
- **One hero object**, filling 45–60% of the frame: the phone showing *the* scam message, or the document, or the fake dashboard. Slight tilt, a strong rim light in Trace Cyan.
- **One number**: the exact dollar amount in **Anton, Loss Red**, ≥ 25% of frame height, with a thin Ink outline.
- **Brand marker**: the amber **Red Flag pin**, always top‑left, small. It becomes the channel's visual signature in a feed [judgment].
- **Text**: 2–4 words max, adding to the title (never repeating it), in Paper.
- **No faces.** If a person is needed, use a Slate silhouette (anonymity and no AI faces).
- **Variant system:** A = "the message" (phone + one line of the scam text + amount); B = "the money" (amount huge + an object such as a house key or retirement statement); C = "the twist" (a split real vs fake, green vs red).
- **Test:** readable at **160 px wide** and in grayscale; must win a side‑by‑side against the top 10 rival thumbnails for the same query (post‑mortem rule 4).

### 3.11 Shorts look (trailers only)
- 1080×1920, same palette, type and sounds. The phone reconstruction fills the screen; the Loss Counter sits top‑centre.
- First frame = the most alarming message + the amount. Ends on an open question and a `FULL CASE ↑` card, spoken CTA and the Related video set (per `04` and `06`).

### 3.12 Brand kit (build once, before episode 1)
Logo/stamp, folder and Exhibit card, device frames (phone, laptop, mail client, bank app, call card), Loss Counter, Red Flag pin and stamp, Timeline Rail, map base layers (US, UK, Canada, Australia/NZ, world), blueprint icon set (phone, tower, SIM, server, router, wallet, exchange, bank), Court Outcome card, 3 Checks card, end screen, signature sounds, thumbnail template (3 variants), Shorts frame. Store it as a versioned component library; **every episode imports it and never forks it** (fixes RC5).

---

## 4. Narration: options compared (Dec 2026)

**YouTube's position:** an AI voice is not a monetisation problem by itself. The policy targets "AI‑generated content made with generic or unoriginal templates giving the impression of mass production", "image slideshows… or scrolling text with minimal or no narrative", and "AI personas… presented as a human expert providing advice" on health, legal, finance or politics (monetisation policy, read 11 Dec 2026). A YouTube liaison said in Feb 2026 that the policies are the same "whether you use AI" or a camera: "it's not the tool that's important, it's… the quality of the work" (Creator Insider interview). **Cloning your own voice for voice‑overs needs no disclosure** (YouTube Help 14328491, cited in `05`). **[judgment]** The finance‑persona rule matters for us: our narrator must be an *investigator telling a documented story*, and "The 3 Checks" must stay general safety guidance, never personal financial advice. A human voice removes any doubt.

| Option | Quality (Dec 2026) | Cost | Commercial licence | YouTube‑rule risk | Notes |
|---|---|---|---|---|---|
| **Owner's own voice** + free cleanup | Highest authenticity; quality depends on room and delivery. Australian accent is fine for US/UK viewers (`05` §1.4) | A$0 (phone/headset) or ≈A$100–180 for a USB dynamic mic (rough, check) | Yours | **Lowest.** Clearly human, original | ~30–45 min of his time per episode plus pickups. The voice alone doesn't reveal his name (his no‑public‑name rule holds) |
| **Google Cloud TTS — Chirp 3 HD** | Google's "latest TTS models… unparalleled realism" (its own claim); **not yet tested by us** | **Free for the first 1M characters/month**, then US$30 per 1M. Billing must be enabled (card on file; set a budget alert) | Commercial API | Low, if the script and visuals are original | 1M chars ≈ 75 episodes/month at ~13K chars each, so effectively free for us. Instant custom voice is paid (US$60/1M) |
| **ElevenLabs** (Eleven v4) | **Top of the Artificial Analysis blind‑vote arena** (Eleven v4 at 1,341 Elo, 19 Nov 2026) | Free plan: **non‑commercial + "elevenlabs.io" in the title, so unusable**. Starter US$6/mo = 30K credits (~2 episodes). **Creator US$22/mo = 121K credits (~8–9 episodes, little retake slack)** ⚠ | Paid plans include a commercial licence; output made while paid stays usable | Low | Creator also gives a Professional Voice Clone; cloning *his own* voice could cover pickups later (no disclosure needed) |
| **Kokoro‑82M** (local, what Terra Told used) | Good for its size: 1,064 on the same arena, well below Eleven v4 | Free; runs on CPU | Apache 2.0 | Low by licence, **but its flat delivery is the suspected RC9 drop trigger** | Keep for scratch narration to time animatics only |
| **Qwen3‑TTS** (0.6B/1.7B), **Zonos**, **Dia** | Promising; voice design and cloning | Free | Apache 2.0 (Qwen3 rests on the licence tag) | Low | Need a GPU for practical speed; **not feasible on our 2‑CPU sandbox** [judgment, not benchmarked] |
| **Chatterbox** | Good (1,023 arena) | Free | MIT, but **retired and unmaintained since Aug 2026**; inaudible watermark in every file | Low | Avoid for a long‑running channel |
| **Piper** | Fast, robotic for long narration | Free | **Depends on the voice** (GPL engine; per‑voice data licence) | — | Avoid |
| **F5‑TTS, Coqui XTTS‑v2, Fish Speech/OpenAudio, Spark‑TTS, ChatTTS** | Some excellent | Free | **Non‑commercial: not allowed** on a monetised channel | — | Exclude |
| **Microsoft VibeVoice** | Long‑form multi‑speaker | Free | MIT tag, but Microsoft says research only, plus an **audible AI disclaimer and watermark** in each file | — | Exclude |
| Azure AI Speech free tier | Same voice family as Clipchamp | 0.5M neural chars/month free | Commercial API | Low | A second free API option if Google's is refused |

**Recommendation**
1. **Ask the owner to record.** It is the single biggest quality and policy upgrade over Terra Told, it's free, and it's 30–45 minutes a week per episode. Delivery coaching: read standing, smile on the hook, slow down on numbers, one take per paragraph, pickups at the end.
2. **If he won't record:** use **Chirp 3 HD** (free tier). Before launch, run a **blind 10‑second hook test** of Chirp 3 HD vs ElevenLabs v4 vs Kokoro on the episode 1 cold open. If ElevenLabs clearly wins, it's worth US$22/month (⚠ cost, needs his OK).
3. **Never mix voices within the channel.** Whatever is chosen becomes part of the locked brand.

**Free cleanup chain for his voice**
1. Record WAV 48 kHz/24‑bit, mic 10–15 cm away, in a closet or with a duvet behind the mic (A$0).
2. Edit in **Audacity 4** (free): cut breaths and fluffs; Noise Reduction for steady hiss only.
3. **Adobe Podcast Enhance Speech (free)**: audio only, files up to 30 min/500 MB, **1 hour a day**, no strength control. A 15‑min VO fits. Because strength can't be set on the free tier, **blend about 70% enhanced + 30% original** in Audacity to keep it natural [judgment]. Note: it uploads the audio to Adobe.
4. No‑cap local alternative: **DeepFilterNet** (MIT/Apache, offline, CLI, 48 kHz WAV).
5. EQ (high‑pass at 80 Hz, gentle de‑ess), light compression, then the final loudness pass on the full mix (§7).

---

## 5. Music and SFX: free, licence‑safe sources

| Source | Use it for | Licence & credit | Content ID | Verdict |
|---|---|---|---|---|
| **YouTube Audio Library** (Studio) | All music beds; some SFX | Standard licence needs no credit; **Creative Commons tracks need a credit in the description**. Monetisable for YPP members. YouTube‑only | YouTube: Audio Library downloads "won't be claimed by a rights holder through Content ID" | ✓ **Primary music source.** Filter "Attribution not required" |
| **Sonniss GDC 2026 bundle** (7.47 GB, 347+ files) + archive | Impacts, paper, typing, UI, ambiences | Royalty‑free, commercial, **no attribution**, lifetime. Licence v2.0 **forbids reselling the files and using them for AI training** | — | ✓ **Primary SFX source** |
| **Freesound** | Specific foley (phone vibration, keyboard) | Per sound: **CC0** (anything), **CC BY** (credit required), **CC BY‑NC (not allowed for monetised video)** | — | ✓ CC0 only by default; CC BY only with a credit line |
| **Mixkit SFX** | Quick UI sounds | Free licence, commercial OK, no credit; no standalone redistribution | Forward claims to Mixkit | ✓ Secondary |
| **Pixabay music** | — | Free, no credit, commercial OK | **Some tracks are registered in Content ID** (Pixabay's own FAQ), so a claim can divert ad revenue | ✗ Avoid for music |
| **Incompetech / Bensound / Uppbeat free** | — | Free only **with credit**; Uppbeat free = 3 downloads/month | Varies | ◐ Not needed; avoid credit clutter |
| **BBC Sound Effects** | — | RemArc licence: personal/educational/research only | — | ✗ **Not allowed** commercially |
| **AI music generators (free plans)** | — | Most free plans bar commercial use (Moneylab check); AI music as a main focus needs disclosure | — | ✗ Avoid |

**Rights log (every episode):** track/sound name, source URL, licence type, download date, where it's used (timecode), and any credit text. This takes two minutes and makes any Content ID dispute trivial.

---

## 6. Production pipeline (idea → upload)

**Who:** "Agent" = Hark in the sandbox and browser; "Owner" = the owner. Times are **[judgment]** estimates per 14‑minute episode, calibrated to Terra Told's logs (one full episode ≈ 2–2.5 h of render/encode on this box).

| # | Stage | Output | Who | Time | Automate? |
|---|---|---|---|---|---|
| 0 | **Topic gate**: public record exists (court filing, DOJ/FBI/FTC/ACCC/AFP/FCA/Action Fraud release), exact amount known, private victim can be anonymised, rival demand proof (1M+ views on the premise or a news peg), fresh angle, not on the dedupe list | `topic.md` with a go/no‑go | Agent → Owner approves the monthly slate | 30–45 min | Mostly; owner approves |
| 1 | **Research dossier**: primary sources first; a claim log tagging each fact **Confirmed / Reported / Alleged**; timeline; money trail; the technical mechanism | `dossier.md` + `sources.csv` | Agent | 2–3 h | Search and extraction yes; **judgement on source quality is hand‑done** |
| 2 | **Packaging first**: 10+ titles, 3 thumbnail concepts, the 0:05 promise | `package.md` | Agent | 45 min | Drafts yes; final pick needs the side‑by‑side check |
| 3 | **Script**: beat sheet → draft (1,900–2,500 words) → **fact‑check pass** (every sentence traced to the claim log) → **legal pass** (alleged vs convicted wording, anonymity, no how‑to) → read‑aloud timing | `script.md` with inline source IDs | Agent; **Owner reads and approves** | 3–4 h + owner 20 min | Drafting yes; **fact and legal passes are line‑by‑line by hand** |
| 4 | **Hook check (script)**: the 0:05 line pays off the title; by 0:30 an open loop and a red flag are planted; reads in ≤ 30 s at 155 wpm | ✓ in QA log | Agent | 15 min | Checklist |
| 5 | **Shot list**: every sentence mapped to a scene from the component library (device, map, blueprint, document); each scene filled with *this case's* data | `shots.json` | Agent | 1.5 h | Partly; scene choices are hand‑designed |
| 6 | **Voice‑over** | `vo.wav` | **Owner records** 30–45 min + Agent cleanup 30 min (or TTS 20 min) | 1–1.25 h | Cleanup and alignment yes |
| 7 | **Animatic**: low‑res (480p, 10 fps) render with the real VO; check pacing and the hook | `animatic.mp4` | Agent | 45 min | Yes |
| 8 | **Scene build** from the brand kit | Scene code per chapter | Agent | 4–6 h | Engine reuse yes; **layout, emphasis and timing are craft** |
| 9 | **Render** 1080p30 in **chapter chunks** with a progress file and resumable workers | `ch01.mp4`… | Agent | 1.5–2.5 h compute | Fully |
| 10 | **Sound**: music edit, signature SFX, ducking, loudness | `mix.wav` | Agent | 1 h | Ducking and loudness yes; music edit points by ear |
| 11 | **QA gate** (§7) | `QA.md` signed off | Agent; **Owner final watch at 1.25× on a phone** | 1 h + owner 15 min | Measurements automated; judgement by hand |
| 12 | **Captions**: SRT from the script, force‑aligned to the VO (Whisper word timestamps), US spelling, numbers as on screen | `en-US.srt` | Agent | 20 min | Yes, then a spot check |
| 13 | **Thumbnails** ×3 from the template | `thumb_A/B/C.png` | Agent | 1–1.5 h | Template yes; the hero composition is hand‑tuned |
| 14 | **Shorts** ×2 cut from the strongest moments, re‑framed 9:16 | `short1/2.mp4` | Agent | 1 h | Mostly |
| 15 | **Upload**: title, description (hook lines, chapters, sources, credits, disclosure), tags, US‑English language, captions, Test & Compare (3 thumbnails), end screen, playlist, schedule; **check Studio for duplicates first** | Scheduled video | Agent (browser) | 45 min | Partly (browser) |
| 16 | **Review loop**: 48 h (CTR by source, 0:30 retention), 7 days (curve, Shorts → long‑form), 28 days (repackage if < 50% of median) | Tracker row | Agent; owner reads a weekly 5‑line summary | 20 min/week | Data pull yes; the lesson is written by hand |

**Totals:** about **20–26 h of agent time** (≈5–7 h of that is unattended render/encode) and **1.5–3 h of owner time** per episode. At 1–2 episodes a week, start production of each episode **≥ 7 days before its slot** and keep **2 finished episodes in the buffer** (post‑mortem rule 10). **Never start a render inside the final 24 h**; if QA fails, the slot moves, not the bar.

**What must stay hand‑done for quality [judgment]:** topic choice and angle; source‑quality judgement; the fact‑check and legal passes; the hook lines; which reconstruction moments carry the story; music edit points; the final watch. **What should be automated:** source gathering, claim‑log formatting, scene templating from data, rendering, loudness, caption alignment, contact sheets, frame/silence checks, metadata drafts, analytics pulls.

**Robustness rules (from Terra Told's failures):** one build directory per episode with a `PROGRESS.md`; renders resume per chapter; **any TTS/VO change forces a full re‑sync check** (the ep21 stale‑cache bug); hash the final file and record the YouTube ID in the tracker before scheduling Shorts; one upload owner, never two tools.

---

## 7. QA checklist (every long‑form; nothing ships with an open box)

**A. Facts and legal**
- [ ] Every factual sentence carries a source ID; every number matches the source exactly (amount, date, currency, time zone).
- [ ] People who are only charged are described as "charged with"/"alleged"; "convicted"/"sentenced" only with a court record.
- [ ] Private victims anonymised in script, visuals, thumbnails and description; no real phone numbers, emails, addresses or account numbers.
- [ ] No step‑by‑step instructions that would help someone commit the scam; the technical segment is framed as "why it works / where to catch it".
- [ ] "The 3 Checks" are general safety guidance, not personal financial or legal advice.
- [ ] Description has a **Sources** list with links.

**B. Hook (checked on the animatic and again on the final)**
- [ ] **0:00–0:05:** the first frame is the thumbnail's subject; the exact amount is on screen and spoken; no logo, no title card, no "in this video".
- [ ] **0:05–0:30:** the first red flag is shown; a clear open question; at least 8 visual events in the first 30 s.
- [ ] Re‑hooks land at about 3:00 and 6:00; no stretch longer than 90 s without a new question or a twist.
- [ ] After launch: **≥ 65% retained at 0:30** target. Under 50% means the opening is re‑cut before the next video is made (post‑mortem rule 6).

**C. Visuals**
- [ ] **Contact sheet** of 36 evenly spaced frames, reviewed critically: every frame is on‑palette, ≤ 6 floating words, no frame more than ~40% empty Ink, no off‑brand fonts.
- [ ] Every reconstruction has its `RECONSTRUCTION` / `ILLUSTRATIVE` tag and a source line; only fictional identifiers.
- [ ] No real logos or app UIs; no realistic AI imagery; stock ≤ 10% of runtime.
- [ ] Loss Counter totals are correct at every tick and end on the right final figure.
- [ ] No black frames or frozen frames (ffmpeg `blackdetect`, `freezedetect`).

**D. Sync**
- [ ] Visual events land within ±3 frames of their words; spot‑check 10 random points plus every Loss Counter tick.

**E. Audio**
- [ ] **–14 LUFS integrated (±1), true peak ≤ –1 dBTP** (ffmpeg `ebur128`, two‑pass `loudnorm`).
- [ ] VO always intelligible over music on phone speakers; no clipping, clicks, mouth noise or room echo.
- [ ] No unintended silence over 2 s (`silencedetect`); intentional pauses are listed in the QA notes.

**F. Captions**
- [ ] Accurate US‑English SRT uploaded (not auto‑captions); proper nouns, amounts and URLs checked; line length ≤ 42 characters, ≤ 2 lines.

**G. Rights and policy**
- [ ] Rights log complete (music, SFX, documents, any stock) with licence and credit lines; CC tracks credited in the description.
- [ ] "Altered or synthetic content" set correctly: **No** for our flat graphics and a human or standard TTS narrator; **Yes** if any realistic AI visual is used (it shouldn't be).
- [ ] Advertiser‑friendly check: no graphic violence or self‑harm details, no gratuitous profanity in quoted messages (bleep or blur them).
- [ ] Originality log filled in: unique angle, sources used, custom scenes built (protects against inauthentic‑content review).

**H. Packaging and upload**
- [ ] Title ≤ 60 characters, exact amount near the front, doesn't repeat the thumbnail words; 3 thumbnails pass the 160 px and grayscale tests.
- [ ] Chapters (first at 00:00, ≥ 3, each ≥ 10 s), end screen in the last 20 s, playlist, pinned comment.
- [ ] Studio checked for an existing upload of the same video (no duplicates); scheduled in **ET** (2 PM ET Sat/Sun, per `05`).

**Useful commands (for the agent)**
```bash
# loudness measurement (integrated, LRA, true peak)
ffmpeg -i final.mp4 -af ebur128=peak=true -f null - 2>&1 | tail -n 12
# two-pass normalisation target
ffmpeg -i mix.wav -af loudnorm=I=-14:TP=-1:LRA=11:print_format=json -f null -
# black / frozen / silent segments
ffmpeg -i final.mp4 -vf blackdetect=d=0.3:pix_th=0.05,freezedetect=n=0.003:d=2 -af silencedetect=n=-45dB:d=2 -f null -
# 36-frame contact sheet (6x6) for a ~14 min video (one frame every ~23 s)
ffmpeg -i final.mp4 -vf "fps=1/23,scale=480:-1,tile=6x6" -frames:v 1 contact.png
```

---

## 8. Equipment and software (free first; costs flagged)

| Need | Free choice | Licence / limit | Paid option (only if needed) |
|---|---|---|---|
| Motion graphics engine | **Motion Canvas** (TypeScript, built for "vector animations synchronized with voice‑overs") or HTML/CSS/Canvas + headless Chromium (what Terra Told used) | MIT (Motion Canvas) | **Remotion** is also free for individuals and companies of up to 3 people (becomes $25/seat/month at 4+ people) |
| Editing / finishing | **DaVinci Resolve 21 (free)** | Free, no watermark, up to UHD 60 fps; voice isolation and some AI tools are Studio‑only | Resolve Studio $295 one‑off: not needed |
| Vector design (device frames, icons, maps) | **Inkscape** | GPL; output is yours | — |
| Raster / textures / thumbnails | **Krita** or **GIMP**; or build thumbnails in the same code engine (keeps them on‑brand) | GPL | Canva free is fine too; avoid "Pro" elements |
| Maps | Natural Earth public‑domain country shapes rendered in our own style | Public domain | — |
| Audio editing | **Audacity 4** | GPL | — |
| Voice cleanup | **Adobe Podcast Enhance (free)**, **DeepFilterNet** | Free tier: 30‑min files, 1 h/day, audio only; DeepFilterNet MIT/Apache, no cap | Firefly Pro US$19.99/mo: not needed |
| Loudness / encode / QA | **ffmpeg** | LGPL/GPL | — |
| Caption alignment | **Whisper** (open source) word timestamps against our script | MIT | — |
| Scratch TTS | **Kokoro‑82M** | Apache 2.0 | — |
| Final TTS (only if no human voice) | **Google Cloud TTS Chirp 3 HD** | 1M chars/month free; billing must be enabled | ElevenLabs Creator **US$22/mo** ⚠ |
| Fonts | Inter, IBM Plex Mono, Anton | SIL OFL | — |
| Music / SFX | YouTube Audio Library, Sonniss GDC, Freesound CC0, Mixkit | See §5 | — |
| Research | Court/agency sites (PACER summaries via DOJ releases, FTC, FBI IC3, ACCC/Scamwatch, AFP, FCA, Action Fraud, CAFC), Google Trends, YouTube Research tab | Free | — |
| **Hardware (owner)** | Phone or existing headset + a quiet closet | A$0 | **USB dynamic mic** (USB/XLR hybrid class) ≈ **A$100–180** ⚠ *rough price, not checked; confirm before buying.* A pop filter (≈A$15) and closed headphones he may already own |
| Compute | Hark sandbox (2 CPU, 7 GB, no GPU) | Enough for this 2D style if renders are chunked | A local or cloud GPU is **not needed** for this style |

---

## 9. How this style passes YouTube's "inauthentic content" test

| YouTube says not allowed (policy text, Dec 2026) | How "Case File" avoids it |
|---|---|
| "Similar or repetitive content with low educational value… or minimal variation across videos" | Each episode is a different documented case with its own messages, amounts, routes and mechanism; an "Under the hood" segment teaches something specific |
| "Videos where characters are put in the same situation over and over again with the same outcome" | The story is the real case; outcomes vary (convicted, still at large, money recovered or not). Keep a dedupe list of scam types so no two consecutive episodes share one |
| "Image slideshows, templated storylines, or scrolling text with minimal or no narrative" | Continuous narrated story, original animated reconstructions, no slideshow of stock images |
| "AI‑generated content made with generic or unoriginal templates giving the impression of mass production" | Hand‑designed scenes per case; no one‑click "look"; cadence capped at 1–2 a week; an originality log per video |
| Reused content ("content uploaded many times by other creators", "readings of other materials") | No bodycam, news reels or stock compilations as content; the script is our own analysis of primary sources, not a read‑out of a press release |
| "Unsatisfying or off‑putting… designed to shock" | Calm investigator tone, a full narrative arc, and a practical payoff (The 3 Checks) |
| "AI personas… presented as a human expert providing advice… finances" | Human narrator recommended; the narrator never claims credentials; protection tips are general, not personal advice |

**What YouTube explicitly allows:** "Same intro and outro for your videos, but the bulk of your content is different" and "a series… in which each video has a distinct storyline". The locked desk, Loss Counter and 3 Checks are exactly that kind of series identity.

---

## 10. Open questions for the owner (only the ones that change the plan)
1. **Will you record the narration yourself?** (≈30–45 min per episode, any quiet room; free.) This is the biggest single decision in this file.
2. If not: **OK to set up a Google Cloud billing account** (card on file, budget alert at A$1) to use the free Chirp 3 HD voice tier? Or approve ElevenLabs Creator at **US$22/month** if it clearly wins the blind voice test?
3. Channel name, so the case‑stamp logo and folder label can be designed into the brand kit.

## Gaps and caveats
- Production costs and team sizes for channels are from creators' own statements, LinkedIn profiles and third‑party trackers; per‑video dollar costs are **not public** for any of them, so the "cost" column for most channels is effort‑based, not dollars.
- Chirp 3 HD's naturalness for long narration is **untested by us**; the arena scores cited are for Eleven v4, Kokoro and Chatterbox, not Chirp.
- Australian ACMA fiction‑use phone numbers were **not verified**; check the current ACMA list before first use.
- Mic price is a rough estimate, not checked against a store.
- The –14 LUFS figure reflects YouTube's widely observed playback normalisation; YouTube Help doesn't publish a mastering spec, so it's marked **[judgment]**.
- Render times are extrapolated from Terra Told's illustrated style; the flatter Case File style should be faster but needs a real benchmark on the pilot episode.

---

## 11. Sources (opened 11 Dec 2026 unless dated otherwise)

**YouTube policy and specs**
- YouTube channel monetisation policies (inauthentic, reused, unsatisfying content, AI personas): https://support.google.com/youtube/answer/1311392
- Audio Library licence and monetisation: https://support.google.com/youtube/answer/3376882
- Creator Insider interview with Rene Ritchie on AI tools and inauthentic content (16 Feb 2026): https://www.youtube.com/watch?v=JSYNPjcDakA
- Disclosure rules and own‑voice cloning: YouTube Help 14328491 (as cited in `05-launch-ops.md`)

**Reference channels**
- fern About page: https://www.watchfern.com/about
- fern, "How Fern Produces Large Scale Documentary Videos" (500–1,000 hours per video; ~100 people), summary: https://glasp.co/youtube/TlioXObelHU
- fern pacing teardown (15.3 cuts/min, 164 wpm): https://www.reelpantry.com/teardown/fern-tv-youtube-long
- Mustard Patreon about page: https://www.patreon.com/MustardChannel/about ; Unreal Engine move and Operation Bolo updates: https://pawchive.pw/patreon/user/8484799/post/116632597 , https://pawchive.pw/patreon/user/8484799/post/133765309 ; 2019 cadence: https://pawchive.pw/patreon/user/8484799/post/25823244 ; SketchUp/Lumion interview: https://wemakecivilengineeringlookgood.libsyn.com/website/from-urban-design-visualization-to-youtube-success-with-gabe-from-mustard ; stats: https://prepublish.ai/youtube-channel/mustardchannel
- Blackfiles stats (469K subs, "Not monetized"): https://vidiq.com/youtube-stats/channel/@blackfiles-hd/about/ ; 3D team and 3 videos/week: https://www.onlinejobs.ph/jobseekers/job/Content-Researcher-1578021 ; style description: https://www.linkedin.com/posts/usmannow_if-i-told-you-theres-a-faceless-channel-activity-7409231792462786560-7i2K
- Coffeezilla virtual production: https://www.vp-land.com/stories/coffeezilla , https://newsletter.vp-land.com/p/coffeezilla-interview ; team (one editor, one CGI artist): https://pawchive.pw/patreon/user/8643669/post/112581366 ; review iterations: https://pawchive.pw/patreon/user/8643669/post/95332714
- Barely Sociable stats: https://prepublish.ai/youtube-channel/barelysociable ; Wikitubia: https://youtube.fandom.com/wiki/Barely_Sociable ; podcast description: https://podtail.com/podcast/the-create-unknown/barely-sociable-on-dangerous-mysteries-taboo/
- ColdFusion format: https://faceless.my/youtube/channels-like-coldfusion ; shot analysis (4.33 cuts/min): https://zerostudio.app/studio/renders/coldfusion/reference-priors
- MagnatesMedia motion designer profile: https://linkedin.com/in/rijalnurjaman ; parallax method: https://theworldandaro.blogspot.com/2026/01/how-did-magnatesmedia-finaius-create.html ; B‑roll sourcing: https://faceless.my/youtube/channels-like-magnatesmedia
- Wendover credits: https://thepodatlas.com/wendover-productions/ ; editor CV (~30 mini‑docs/year): https://www.alexanderwilliard.com/pagecv
- Fraud Watch HQ and the "Screen Trail Look" template: https://cliptude.com/docs/youtube-niches/scams-and-fraud-exposed/ ; Social Blade: https://socialblade.com/youtube/handle/fraudwatchhq-u8m ; channel description: https://channeldb.com/c/@fraudwatchhq-u8m
- Evidence‑board genre conventions: https://faceless.directory/blog/dark-mysteries-channel-guide ; claim‑sorting on screen: https://umbrellacreators.com/blog/how-to-edit-mystery-and-unsolved-videos

**Voice**
- Open TTS licences (46 models, read 7 Dec 2026): https://money-lab.app/blog/open-source-text-to-speech-models-commercial-use-kokoro-chatterbox-xtts-f5-licence-2026
- Free voice generators and commercial use (re‑checked Nov 2026): https://money-lab.app/blog/free-ai-voice-generators-commercial-use-2026
- Google Cloud TTS pricing (Chirp 3 HD 1M free chars; US$30/1M): https://cloud.google.com/text-to-speech/pricing
- ElevenLabs pricing: https://elevenlabs.io/pricing ; plan table read 6 Dec 2026: https://dvnc.agency/blog/elevenlabs-pricing
- Arena scores (Eleven v4 1,341, 19 Nov 2026): https://aiwiki.ai/wiki/best_open_weight_tts_models ; Kokoro 1,064, Chatterbox 1,023: https://www.cartesia.ai/learn/open-source-tts
- Open TTS overview incl. Qwen3‑TTS, Zonos 3: https://vdf.ai/blog/best-local-tts-models
- Adobe Podcast free limits: https://podcast.adobe.com/en/features ; DeepFilterNet: https://freeaiswap.com/guides/adobe-podcast-enhance ; Auphonic/Audacity: https://freehush.com/blog/adobe-podcast-enhance-alternatives/

**Music and SFX**
- Free music licences compared: https://mubert.com/blog/free-music ; Pixabay Content ID: https://mubert.com/blog/pixabay-music-licence-content-id-claims
- Sonniss GDC 2026 bundle: https://gdc.sonniss.com/ ; licence: https://sonniss.com/gdc-bundle-license
- Freesound licences: https://freesound.org/help/faq/ ; BBC RemArc and SFX overview: https://mubert.com/blog/free-sound-effects-video-libraries-licences ; Mixkit: https://swarmify.com/blog/free-sound-effects-websites/

**Software**
- Remotion licence: https://www.remotion.dev/docs/license/pricing ; Motion Canvas (MIT): https://designerbox.ai/blog/remotion-alternatives/
- DaVinci Resolve free tier: as cited in `05-launch-ops.md` (https://www.blackmagicdesign.com/products/davinciresolve)

**Internal**
- `/workspace/projects/0d24d0f1-af4d-4253-bb2c-bb4c3a66b522/research/06-terra-told-postmortem.md`, `05-launch-ops.md`, `02-niche.md`, `04-packaging-retention.md`
- `/workspace/work/daily/RUNBOOK.md` (Terra Told render timings and failure lessons)
