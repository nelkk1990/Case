# 20b — Visual craft teardown: how the best faceless documentaries *look* (and why ours read as "PowerPoint")

*Written 11 Dec 2026 (AEDT) for the faceless "tech & cyber deception investigations" channel. Builds on `10-production-style.md` (the "Case File" flat style the owner rejected as template-like) and `16-viral-teardowns.md` (structure and hooks). This file is only about **pictures, motion, colour, type and sound**: what is on screen, second by second, and how it was made.*

---

## How this was done, and what I actually saw (read first)

| Evidence | What it is | Who looked |
|---|---|---|
| **Frame logs, first 60 s, 17 videos** | Six browser sessions played each video at **0.25× speed, 1080p, muted**, captured a frame every ~1–3 s of video time, read the player timestamp each time, then added 3 mid-video frames. Logs: `/workspace/web/notes/0d24d0f1-…/yt-teardown-{1..6}-*/` (findings.md and per-video files) | Browser agents saw the frames; **I read their logs, not the frames**. Their shot counts are floors (cuts shorter than the sample step are missed) and cut points are ±1–2 s |
| **Storyboard sprite sheets, whole video, 16 videos** | YouTube's own seek-preview thumbnails (160×90 px, one frame every **10 s**; Caser every 5 s), downloaded with signed URLs. Contact sheets (first 2 min + 24 frames across the rest): `work/teardown/sb/sheet_<videoId>.jpg`; fern's $10M scam video at 320×180: `work/teardown/sb/fern_A–D.png` | **I looked at every sheet myself.** Good for *what kinds* of visuals and in what mix across the whole video; too coarse to time cuts |
| **Colour statistics** | Mean/median luminance, % of frames that are dark (luma < 50/255), mean saturation, and % of 10-s samples that look different from the previous one, computed over every storyboard frame (98–1,198 frames per video). Script `work/teardown/colour.py`, output `work/teardown/colour_stats.txt` | Measured |
| **Tools and workflow** | Creator statements, job ads, crew LinkedIn posts, credits in video descriptions, a rival studio's dossier | Web, cited in §8; each claim marked by source quality |

**What did not work:** `yt-dlp` and direct YouTube fetches are blocked from the sandbox (HTTP 429/403, "confirm you're not a bot"), so **no full-resolution frame grabs and no ffmpeg cut detection**. **Sound was not heard by anyone:** all playback was muted. Sound notes come from music credit lists, crew credits and creator statements only.

**Changes from the brief:** "Neo" and "Bloomberg Originals" handles resolved to unrelated tiny channels, so I skipped them (neo is named by fern as an influence; see §3.1). Business Casual (last upload years ago), Kento Bento (5+ years old), Sideprojects (list compilations) and Half as Interesting were not torn down; their visual languages are covered by Magnates (parallax business doc) and Wendover. I added the 2025–26 breakouts **Cold Brew Files, Hadalogy, Fortune & Fall and Caser**, plus a second Blackfiles video and two extra fern videos, because they are closest to our niche.

---

## 0. The 14 things to take from this

1. **Nobody at the top makes "slides".** Every one of the 17 videos builds a *world* the camera moves through (a dark room, a desk, a 3D city, a black void with depth), then puts evidence *inside* that world. Our rejected test put evidence *on top of a background*. That is the single biggest difference.
2. **They are dark.** All 16 measured videos have a median frame darker than mid-grey, and in 9 of them the median is below 65/255; LEMMiNO's median luminance is 31/255 and 84% of its frames are near-black. The bright exceptions (Fortune & Fall, Wendover, Coffeezilla) are bright because they are editorial or archive-led, not because they are flat (§1 table).
3. **One accent colour, everything else desaturated.** Cold Brew = signal red. Hadalogy = amber. Blackfiles = phosphor green. Nexpo/Moon = red. ColdFusion = orange. Magnates = mint/cyan. fern = per-episode key (red for the dark-web film, orange/purple for the Pokémon scam). LEMMiNO's mean saturation is 11%: almost monochrome.
4. **Nothing is ever still.** Every still image gets a virtual camera: slow push-in, drift, orbit, parallax between cut-out layers, or a rack focus. The motion is slow (Ken Burns speed), eased, and continuous, so hard cuts on top of it feel punchy.
5. **Real lens behaviour is the "cinema" signal.** Shallow depth of field, focus pulls, bokeh, vignette, bloom, chromatic aberration at the edges, grain/scanlines. Even screenshots get it: fern and Barely Sociable show web pages and code **as if filmed on a monitor at an angle**, with the far edge falling out of focus.
6. **Texture welds mixed sources into one film.** Archive, news clips, screenshots, renders and stock all go through the same grade + grain + vignette (+ scanlines for anything "screen"). Mismatched sources then read as one look.
7. **Mixed media, not one technique.** Even fern (the "3D channel") is roughly 35–45% 3D in its dark-web film and far less in its Pokémon-scam film. The rest is archive, interviews, documents, screens and 2D diagrams on black. The mix *is* the style.
8. **Cadence: 10–20 visual changes in the first minute, then slower.** Measured floors in the first 60 s: fern 18–32, Wendover 15–17, Moon 14–16, LEMMiNO ~14, ColdFusion 12–14, Cold Brew ~12, Magnates ~12, Hadalogy 12–14, Blackfiles 10–15, Barely Sociable 11–12, Nexpo ~11, Coffeezilla 10–12, Kurzgesagt ~10. Average shot ≈ 4–5 s for most; fern ≈ 2–3 s.
9. **Text is a system, not decoration.** Each channel has 3–5 text styles and never more: a location/date chip (monospace, bottom-left), a source/credit strip, a quote card, a lower-third, a full-screen number. They type on, slide on or scale-pop; they never bounce, spin or fly in from off-screen.
10. **Big-number title cards are the hook device.** Cold Brew's giant red "$785,000 WENT IN"; Caser's "$230 MILLION"; Hadalogy's flip-clock "T+73 SEC"; ColdFusion's "-$500 Billion"; Blackfiles' glowing "JANUARY 13, 2006". A number set huge on black, between two pieces of footage, is the most repeated beat in the niche.
11. **Sourcing is shown on screen as design.** Hadalogy's permanent "NASA · PUBLIC DOMAIN" bug, Cold Brew's "U.S. ATTORNEY'S OFFICE, N.D. ILL. · APRIL 17, 2012" bars, Blackfiles' "SOURCE: CNN · NOV 12, 2002" strips, fern's "Abstract visualization" and "Our animations are made by humans" chips. It looks investigative and it answers the "is this AI slop?" question before the viewer asks.
12. **Sound is heavy and licensed per scene.** fern lists **20–35 library tracks per video** (Artlist, Epidemic Sound, Lens Distortions, Audiio, composer Tom Fox) plus a dedicated sound designer and an outside mix studio (Studio Soma). LEMMiNO composes his own; Kurzgesagt uses Epic Mountain for every score. Music changes with every scene: it is a cutting tool, not a bed.
13. **The AI line is now visible to viewers.** fern opens every video with "Our animations are made by humans" and made a film attacking AI copycats; Blackfiles is made by an "AI-native" studio, carries YouTube's **"Made with AI" label**, and its main channel showed "Not monetized" on vidIQ (Dec 2026, from 10). The cheap route to "cinematic" (AI mannequins) is now a recognised, copied and stigmatised look.
14. **Within our constraints (CPU-only, no GPU, free tools), the achievable cinematic recipe is the Cold Brew / LEMMiNO / Hadalogy / Barely Sociable family, not fern:** real public-record material + photographed-screen reconstructions + 2.5D parallax depth + macro inserts + one accent + heavy texture + big-number cards + licensed archive in small doses. §6 turns this into a spec.

---

## 1. At-a-glance comparison

Colour columns are measured over every storyboard frame. "Changed" = share of 10-s samples that differ clearly from the previous sample (a rough proxy for how much the picture varies; low = long held scenes). Visual mix = **my estimate** from the ~36-frame contact sheet plus the browser's 60-s log; treat it as ±10 points.

| # | Video (views · length) | Shots in 1st 60 s (floor) | Median luma /255 · % dark frames · mean sat. · changed | Visual mix, whole video (est.) | Accent | How made (sourced) |
|---|---|---|---|---|---|---|
| 1 | **fern** — *The Hunt for the Dark Web's Worst Criminals* (4.9M · 25:28) | 18–20 | 36 · 54% · 32% · 63% | 3D recreation ~40% · 2D node diagrams/"abstract visualisation" on black ~25% · archive/news/CCTV ~15% · recreated web UI & code shot on screen ~15% · other 5% | Saturated red, then cold blue | Blender 3D team, 2D motion team, editor, sound designer; ~100 people; 500–1,000 h per video |
| 2 | **fern** — *How the Internet Exposed a $10,000,000 Scam* (7M · 48:10) | 22–24 | (L3 sheets only) | Filmed interviews ~25% · forum/listing screenshots (dark UI, highlights) ~25% · stylised 3D (posterised, halftone) ~20% · product/card photography & 3D "card clouds" ~20% · sponsor ~5% | Orange key + purple rim | as above |
| 3 | **fern** — *The Insane Hunt for China's Biggest Scammer* (3.4M · 30:00) | 28–32 | 53 · 47% · 33% · 79% | 3D recreation ~45% · archive/bodycam/CCTV ~20% · 2D diagrams/maps ~20% · documents/web ~10% · interview ~5% | Gold costume accent, green network lines | as above |
| 4 | **Blackfiles** — *The Hacker Who Saw UFOs* (1M · 28:24) | 12–14 (+4 re-frames) | 42 · 61% · 51% · 80% | AI-generated "3D" scenes (faceless mannequins) ~60% · archive interviews (B&W) ~10% · dot-matrix maps/data viz ~15% · recreated articles/quote cards ~15% | Phosphor green | AI-native studio (Sentris), ~25 staff, own generative tools; YouTube "Made with AI" label |
| 5 | **Blackfiles** — *The Most Genius Bank Heist EVER* (2.4M · 26:43) | 8–10 setups / 10–12 changes | 67 · 25% · 39% · 91% | AI mannequin scenes ~90% · type/notes ~10% | Yellow type, teal-orange grade | as above |
| 6 | **Caser** — *The Kid Who Stole $230,000,000* (5.1M · 14:19) | 9–10 shots / 15–17 changes | 59 · 40% · 24% · 69% | Found footage (club POV, leaked clips, CCTV) ~40% · crypto/wallet screen recordings ~20% · 3D-space "suspect cards" & titles ~25% · photos ~15% | Red underline bar + BTC yellow | Not stated |
| 7 | **Hadalogy** — *Challenger: What the Crew Did After Their Last Recorded Words* (733K on 5.9K subs · 15:17) | ~10 shots / 12–14 changes | 84 · 33% · 29% · 93% | NASA archive photos ~45% · archive footage ~30% · title cards/flip-clocks ~10% · animated data-viz ~15% | Amber/orange | Not stated |
| 8 | **Cold Brew Files** — *City Treasurer Stole $53.7 Million* (1.2M in 5 days on ~4.5K subs · 20:19) | ~12 | 64 · 35% · 23% · 89% | Archive talks/interviews ~35% · shallow-focus desk/paper B-roll (stock or shot) ~25% · court documents tilted in 3D ~20% · red/black number cards ~10% · stills ~10% | Signal red | Not stated |
| 9 | **Coffeezilla** — *UFC Fighter Accidentally Exposes a Huge Scam* (9.1M · 15:31) | 10–12 | 87 · 11% · 31% · 80% | Presenter in CGI set ~45% · phone/FaceTime footage ~20% · news & sports archive ~15% · website/doc screens ~15% · CRT render ~5% | Teal/cyan | Green screen + real-time CG set (Aximmetry, Blender), editor + CGI artist (from 10) |
| 10 | **MagnatesMedia** — *The INSANE Truth About OpenAI* (1.2M · 39:38) | ~12 | 52 · 44% · 34% · 85% | Glowing CG/"AI-looking" renders ~45% · 2.5D parallax photo cut-outs ~25% · archive interviews ~15% · UI/screens ~10% · faceless figures ~5% | Mint green + cyan | Freelance After Effects motion designers animate whole chapters; intro used 2.5D planes 26,000 px deep |
| 11 | **LEMMiNO** — *The Unbreakable Kryptos Code* (9.4M · 47:01) | ~14 | 31 · 84% · 11% · 26% | 3D satellite/site models & map falls ~30% · photo cut-outs with glow ~30% · documents/newspapers ~25% · archive photos ~15% | Near-monochrome + faint amber | Solo: Premiere, After Effects, Cinema 4D, Photoshop, Audition; composes own music (FL Studio) |
| 12 | **Barely Sociable** — *The Informant's Gambit* (1M · 3:17:56) | 8–9 shots / 11–12 changes | 57 · 45% · 43% · 60% | Moody live-action-style desk/room plates ~35% · screen recordings (forums, chats) ~35% · documents (blurred/defaced) ~15% · glitch title graphics ~15% | Cyan | Solo; After Effects + Premiere |
| 13 | **Nexpo** — *The Internet's Deepest Rabbit Hole* (11M · 51:34) | ~11 | 41 · 57% · 30% · 67% | Screenshots/forum/text cards ~45% · dark footage plates ~30% · documents ~15% · disclaimer/title cards ~10% | Red | Co-produced with an editor (description credit); AE 3D-layer PNG tilts (Reddit editors) |
| 14 | **ColdFusion** — *The NVIDIA Scandal Goes Deeper* (2.9M · 26:23) | 12–14 | 73 · 28% · 29% · 88% | News footage & press photos ~40% · article/website screen recordings ~25% · animated charts on black ~20% · title cards in soft insets ~10% · stock ~5% | Orange | Not re-checked here (see 10) |
| 15 | **Moon** — *Why Dying Civilisations Always Turn To Degeneracy* (3.4M · 18:29) | 14–16 | 77 · 32% · 24% · 92% | Archive/stock footage ~35% · article screenshots with yellow highlights ~20% · 2D line-graph title cards ~15% · photo collage/timelines ~20% · paintings/sculpture ~10% | Red | Not stated |
| 16 | **Wendover** — *How the Channel Tunnel Works* (2.3M · 23:27) | 15–17 | 101 · 8% · 31% · 90% | Archive news footage ~60% · satellite maps with route lines ~25% · modern stock ~10% · cartoons/data ~5% | Orange route line | Team: writer, editor, 3 animators, designer, 2 sound (from 10); map designers use After Effects + GEOlayers / Google Earth Studio |
| 17 | **Fortune & Fall** — *WTF Happened to Labubu?* (2.4M · 16:29) | ~18 changes in 65 s | 101 · 20% · 19% · 88% | News footage ~35% · editorial cards/charts on charcoal ~35% · tilted photo cut-outs ~20% · 3D objects ~10% | Mint | AI voice (disclosed, from 16); human research/illustration |
| 18 | **Kurzgesagt** — *This AI Company Has No Shame* (9.1M · 6:26) | ~6 setups / ~10 changes | not measured | 2D vector animation 100% | Violet + mint | ~1,200 h/video, Illustrator → After Effects, Epic Mountain sound |

---

## 2. Per-channel visual recipes

Each recipe: **first 60 s** (condensed from the frame logs; times ±1–2 s), **what the rest looks like** (from the storyboards I viewed), **motion / colour / type / transitions**, **sound (known)**, **how it's made**, and **what we can steal**.

### 2.1 fern (5.77M) — three videos

**A. *The Hunt for the Dark Web's Worst Criminals* (vAis3lOIwf8)**
- **0:00–0:09** 3D-rendered man at a laptop in a bright grey office, typewriter name chip "Matthew Falder" bottom-left; slow push-ins, over-the-shoulder, a warm lens flare in the foreground.
- **0:10–0:17** *Same room, flooded saturated red* (a mood flip inside one set), tighter, slow orbit; chip "Our animations are made by humans."
- **0:18–0:26** Archive news (blurred faces, scanlines) → abstract orange macro texture → courtroom/police escort footage with a small source chip → mugshot on near-black inside a thin blue frame with a nameplate.
- **0:27–0:41** Extreme close-up of the rendered face on red (rack-focus feel) → **"Abstract visualization"**: white chat bubbles with real threatening messages popping on black → the red-lit desk with papers.
- **0:42–1:00** 2D node diagram: mugshot linked to thin-line icons (disguise, wallet, globe) drawing on → blurred red-boxed ".onion" URL with a drawn cursor → recreated dark-web site UI ("Welcome to video") → green CCTV/CRT footage with timestamp overlay. **~18–20 changes.**
- **Body (storyboards):** realistic 3D people at desks in dark rooms; recreated forums and HTML source code **shot as a monitor close-up with shallow focus**; network diagrams of thin icons on black; a Tor world map; real interview subjects; a red bar chart; glitchy dark end card.

**B. *How the Internet Exposed a $10,000,000 Scam* (oc8G53Tbsvs)**
- **0:00–0:12** Posterised 3D boy at a CRT in an orange-lit room → macro keyboard with halftone dots → stylised hand hitting RETURN → card art on halftone paper → Japanese document scan.
- **0:13–0:24** 3D character whose monitor shows an auction listing ("$34,160") → zoom into the listing UI → torn-paper card collage with a gold dollar counter ("$3,239,767" → "$9,394,606") → starburst shatter of card fragments.
- **0:27–1:00** A real person filmed on a stool between two backlit shelves of graded cards (interview set); duotone eye close-up; 3D despair pose; overhead 3D desk with two monitors; "DECODING…" dot-matrix panel; ten cards in an arc around a portrait labelled "TAKUMI AKABANE"; a "REDACTED" chip; a deliberately pixelated forum thread. **~22–24 changes.**
- **Body:** forum posts shown in their dark UI with one sentence highlighted orange; a 3D wall of floating cards with counters "153 / 245 / 1000+"; product shots for the sponsor; a real eBay/Goldin listing; a circular loupe on artwork with a caveat chip ("Dots are exaggerated here.").

**C. *The Insane Hunt for China's Biggest Scammer* (a4EcjsnM6ro)**
- **0:00–0:16** 3D blue-grey interior → handheld CCTV doorway with chip "April 22, 2024 / York, England" → pillarboxed archive photo → top-down 3D figures on a patterned floor → 3D UBS office → woman in gold dress on a mobility scooter → bundles of £20 notes → BTC price line drawing on with "$12,045".
- **0:18–0:48** 3D "stage" scenes (figures with a bed, tent, suitcase on a reflective black floor) intercut with blurred archive, photo cut-outs linked by white lines, an article with "ghost city" highlighted, a black world map with glowing China and flight lines, a Valentino product page, a hand-drawn "Liberland" collage, glitch-scrambled title text.
- **0:49–0:56** Title card "How This Woman Became China's Biggest Scammer" with a floor reflection → **fern bumper** (navy, green network nodes) → ghost-city landscape with date chip. **~28–32 changes.**

**fern grammar:** a different key colour per film; **3D "stage" sets on infinite black or patterned floors** (theatre, not realism); 2D diagrams of thin white line icons on black; monospace date/place chips with typewriter reveals; caveat chips ("Abstract visualization", "we couldn't independently verify…") as part of the design; hard cuts, glitch/scramble only on titles.
**Sound:** description credits list music by library and composer, e.g. *Hansa* (Jul 2026): ~35 tracks from Artlist, Epidemic Sound, Lens Distortions, Audiio; *The Family That Broke News*: Tom Fox + Lens Distortions + Artlist; credits name a sound designer (Leo Wang) and Studio Soma for music and sound mix.
**How it's made (sourced):** Blender 3D, growing out of Hoog's Blender city reconstructions; ~100 people across fern and Simplicissimus; 500–1,000 hours per video; job ads for 3D generalists ("model, texture, light… animate camera movements… composite"), 2D motion designers and an art director who "provides clear direction for editing, 2D motion design, 3D animation, and sound". fern says on air that "in rare cases, we use generated imagery as a basis for compositions in Photoshop if no comparable stock images are available" (quoted by Lume Studio from fern's *The Death of Educational Content on YouTube*; not checked against the video itself). fern credits LEMMiNO and neo as the people who pioneered 3D in this genre.
**Steal:** the *mood flip inside one set* (same room, new light = new chapter); chat messages as abstract bubbles on black; code and web pages shot like a filmed monitor; caveat chips; one key colour per episode inside a fixed system. **Don't copy:** the 3D-people look (GPU-heavy, 3D teams, and now the most-copied look on YouTube).

### 2.2 Blackfiles (469K) — *The Hacker Who Saw UFOs* and *The Most Genius Bank Heist EVER*
- **UFO hacker, 0:00–1:00:** "Dramatized reconstruction" tag bottom-right throughout. Rendered box-room at night, man at a CRT showing a cigar-shaped craft; monospace chip "2001 / WOOD GREEN, NORTH LONDON" → close-up of mouse, ashtray, Windows-98 dialog → B&W BBC interview of Gary McKinnon with name card and "Source: BBC News, May 2006" → CRT full-screen image with a quote card and **green-highlighted keywords**, then the same image re-framed at a Dutch angle → macro of CRT scanlines → over-the-shoulder at the CRT → **white dot-matrix US map** with pings, green banners "97 MILITARY AND NASA COMPUTERS", "2 INSIDE THE PENTAGON" → recreated CNN article with one line highlighted green and a source strip → dot-matrix people icons turning green with a Gallup source strip.
- **Bank heist, 0:00–1:02:** foggy aerial of Buenos Aires with giant glowing yellow "JANUARY 13, 2006" → orbiting top-down of a bank corner with police cars → lobby with a hooded gunman and faceless mannequin hostages (slow push-in, ~11 s) → macro of a handwritten note with a rack focus → basement of six mannequins under a hanging bulb, "HOW DID SIX MEN…" building word by word.
- **Look:** dark teal-black with one green accent (UFO) or muted teal-orange (heist); bloom, vignette, CRT texture; slow orbits and push-ins; serif or condensed display type with glow.
- **Honest note:** a mid-video "embassy letter" prop carries garbled pseudo-text (browser log), a classic AI-image tell.
- **How it's made (sourced):** Blackfiles belongs to **Sentris Media Group**, which calls itself an "AI-native" documentary studio of ~25 people using in-house tools ("Vertex for generative video and imagery"); it sells "The Blackfiles Method" including a "faceless porcelain mannequin system" and prompt library; a 2026 Blackfiles upload shows YouTube's "Made with AI — sounds or visuals were altered or fully generated" label. Commenters note a recent switch away from mannequins to a new art style. 10 recorded vidIQ showing the main channel "Not monetized" (cause unknown).
- **Steal:** dot-matrix maps and data viz; keyword highlighting inside quote cards; source strips. **Don't copy:** AI mannequin scenes (a now-saturated look with AI-label and monetisation exposure, and a "could be on a hundred other channels" risk under 12).

### 2.3 Caser (38K at upload) — *The Kid Who Stole $230,000,000*
- **0:00–0:23:** leaked crypto-wallet screen recording with meme captions ("OH MY GOD!") → vertical club POV clips, pillarboxed with blurred side fill, TikTok captions, tilted polaroid cut-outs on top → night street with police lights.
- **0:24–1:00:** cut to a **black 3D void with fog and a wireframe floor**; "August 19," types in with a red underline wipe; **suspect "trading cards"** (photo + Name/Age) fly in one by one; the camera dollies along the row with depth of field; Bitcoin coin + "$230 MILLION" bar slides in.
- **Body:** wallet swap screens, club photos with red arrow annotations, degraded CCTV captioned "Unrecorded footage of Malone's driveway an hour before the raid".
- **Steal:** the **3D void as a stage for flat evidence** (photo cards floating at different depths with focus falloff): cinematic with zero 3D modelling.

### 2.4 Hadalogy (5.9K subs, channel 6 weeks old) — *Challenger: What the Crew Did After Their Last Recorded Words*
- **0:00–0:25:** NASA portrait of the pilot with a caption block "FLIGHT DECK · FRONT RIGHT SEAT / MIKE SMITH / PILOT · FIRST FLIGHT TO SPACE" and a permanent **"NASA · PUBLIC DOMAIN"** bug → launch footage → dark degraded launch footage under a **flip-clock**: "JANUARY 28, 1986 · 11:39 AM · T+73 SEC" → crew portrait push-in.
- **0:32–1:00:** dimmed cabin photos with small amber call-outs ("VALVE OPEN · AIR USED", "SWITCH ON THE BACK OF HIS SEAT") → breakup footage → title card "THE LONGEST 2 MINUTES".
- **Body:** more portraits with seat captions; an animated chart "CREW CABIN ALTITUDE AFTER BREAKUP… 63,200 FT".
- **Look:** dark blue-black grade, single amber accent, wide-tracked uppercase labels, slow pushes, fades to dark between segments. The calmest edit here and the one most like what we can make.
- **Steal:** **public-domain archive + call-out labels on the evidence itself + flip-clock date/time card + one real chart.** This proves a brand-new faceless channel can get 733K–2.2M views on archive + typography alone.

### 2.5 Cold Brew Files (~4.5K subs) — *City Treasurer Stole $53.7 Million* (closest live proof of our format, from 16)
- **0:03–0:21:** archive conference footage of the clerk at a lectern, burned-in captions of her own words, left lower-third with a red rule ("Kathe Swanson / Dixon city clerk who found the account / ACFE GLOBAL FRAUD CONFERENCE · JUNE 2018"), audience cutaways, a beat with no text.
- **0:25–0:43:** Wikimedia-credited town photo (push-in) → low-res horse-show footage with a credit → **shallow-focus macro of a hand, pen and paperwork** → **court complaint page tilted in 3D** with a highlighted sentence and a mono label bar "■ U.S. ATTORNEY'S OFFICE, NORTHERN DISTRICT OF ILLINOIS · APRIL 17, 2012" → desk with a Canon calculator and ledgers.
- **0:47–0:59:** black card: "AN ACCOUNT SHE HAD NEVER HEARD OF" + giant red condensed **"$785,000 WENT IN,"** (scale-pop) → complaint page again with a red box round "84 checks totaling $360,493.13…" → archive interview of the treasurer with a name card.
- **Look:** low-key, desaturated, one red accent, heavy vignette, shallow focus; ~5 s average shot; hard cuts and butt cuts to black.
- **Steal:** almost all of it. It is built from **public records + archive + desk macro B-roll + typographic number cards**, with no 3D. This is the template for our first episodes.

### 2.6 Coffeezilla (4.79M) — *UFC Fighter Accidentally Exposes a Huge Scam*
- Presenter-led, so only partly relevant. First minute: UFC archive with cyan outlined captions → FaceTime/phone footage of the subject (big yellow captions) → luxury-car shots → **host at a desk in a CGI "trading floor" set** with a white-bordered picture-in-picture → a scam "TESTIMONIALS" page → 3D CRT wall.
- **Body:** host ~45% of frames; the rest are phone calls, Reuters headlines, profit tables "that we pulled", a CRT render of a spreadsheet.
- **Steal:** the **PiP evidence window** and the way documents are "pulled" into a dark set. Its bright, host-led look is not ours.

### 2.7 MagnatesMedia (1.86M) — *The INSANE Truth About OpenAI*
- **0:00–0:13:** Bloomberg interview pushed to near-B&W with CRT/scanline overlay, quote caption "You have an incredible amount of power, why should we trust you?" / "Um, you shouldn't."
- **0:14–0:49:** glowing green ChatGPT knot in smoke → logo held by dark sculpted hands → mirrored four-profile collage with green lightning → green-tinted Altman portrait → metallic "NON-PROFIT ORGANIZATION" card in bokeh → title "THE INSANE HISTORY OF OPENAI" with HUD brackets → holographic brain in a sphere with silhouettes.
- **0:52–1:00:** real fade to black → ChatGPT "Ask anything" UI with particles → silhouette facing a giant sunset over a Stanford-like colonnade.
- **Body:** a map with a connected "loopt" node; Altman's photo in a frame on a wall; "2015" calendar; teal parallax rooms; a satirical 3D figure at a desk; real news clip at the end.
- **How it's made (sourced):** freelance motion designers "turn script chapters into shot-by-shot visual direction, then animate full chapters in After Effects: story scenes, character cutouts, maps, and money and data visuals" (senior motion designer's LinkedIn). For *The INSANE Truth About YouTube* intro: "32 eye rigs, two 3D cameras and 11,000 px of Z depth"; one shot is "**17 flat 2.5D planes and one camera, spaced 26,000 px deep. Most of the parallax you feel comes from that spacing and a slow push, not from 3D models.**" Recurring symbols per chapter (creator, megaphone, eye) instead of new stock on every sentence; final chapter mostly **callbacks** to intro imagery. A 3D generalist was on contract Jan–Oct 2025. Third parties say much of its imagery looks AI-generated; the channel has not said so (unverified).
- **Steal:** **2.5D depth with flat planes** (the cheapest real-feeling depth there is), recurring symbols that carry an argument, intro gets custom work and chapters get a system, ending calls back to the opening.

### 2.8 LEMMiNO (5.93M) — *The Unbreakable Kryptos Code*
- **0:00–0:27:** fade up on a monochrome satellite map of North America with a small source credit → blurred zoom resolving onto Washington with a boxed monospace label → **satellite "fall" onto Langley** with stacked labels ("George Bush Center for Intelligence / CIA Headquarters / Langley, Virginia") → greyscale 3D site model, slow push.
- **0:27–1:02:** B&W photo cut-out of the sculptor with a torn-edge glow and scanlines → photocopied *Washington Post* pages, masthead scaling → parallax push on a cut-out newspaper photo → a black Patreon card → colour 3D satellite orbit onto the courtyard (chromatic aberration, motion blur) → dusk archive photo of CIA HQ.
- **Body:** stays near-black and monochrome; long held scenes (only 26% of 10-s samples change, the lowest here).
- **How it's made (sourced):** one person; Premiere Pro, After Effects, Cinema 4D for 3D, Photoshop, Audition, FL Studio; composes much of his own music (free to reuse with credit); months per video, mostly research.
- **Steal:** **satellite/map "falls" with boxed monospace labels**, torn-edge glowing photo cut-outs, near-monochrome restraint. The proof that a slow cut rate (≈4.7 cuts/min per ReelPantry) works when every shot moves and the texture is rich.

### 2.9 Barely Sociable (1.38M) — *The Informant's Gambit*
- **0:04–0:43:** near-black interior fade-up → dark equipment close-up with bokeh and a **rack focus**, small letter-spaced "BARELY SOCIABLE PRESENTS" bottom-left → **a monitor on a dark desk showing a real news article**, slow push, thin plexus lines at the edges → silhouetted figure at a desk lit by the screen, "A SHORT DOCUMENTARY" → server racks with dust motes → figure walking → keyboard in the dark.
- **0:48–0:58:** title "SILK ROAD: THE…" in glowing cyan glitch monospace over a dithered camel-and-rider illustration, a corrupted filename strip ("…E_COUNTER_INTEL.tx") → cut to black.
- **Body:** dark blurred forum/chat captures, near-black rooms, a defaced document with registration marks and rack focus; letterbox bars.
- **How it's made:** solo, After Effects + Premiere ("I mostly just figure out what I want on screen and google everything along the way").
- **Steal:** **"evidence is always photographed, never pasted"**: articles live on a monitor in a dark room; low-key screen-motivated light; letterbox; dithered/glitch title art. Directly matches a dark-web/cyber niche.

### 2.10 Nexpo (4.01M) — *The Internet's Deepest Rabbit Hole*
- **0:00–1:00:** black → dim vignetted room with monitor glow and dust → **red-and-black title card** with condensed type, grain, scanlines → chat/terminal text blocks on black → aged printed page and screenshots with a push-in and **red highlighted words** → dark footage with one warm/red light → monospace text card over noise.
- **Body:** screenshots and red/white monospace "DISCLAIMER" cards; very dark live-action plates.
- **How it's made:** produced with a collaborator (Noah Martyckus, per description credits); editors describe the tilts as PNGs on 3D layers in After Effects with dip-to-black transitions.
- **Steal:** **text as a designed full-frame card** (monospace body, one word recoloured), patience: slow holds and a drone that never resolves.

### 2.11 ColdFusion (5.27M) — *The NVIDIA Scandal Goes Deeper*
- **0:00–0:30:** Nvidia stock chart crashing across a **black perspective-grid floor**, orange "-$500 Billion" growing, grey date label → Jensen Huang press photo with the chart as a translucent double exposure → WSJ headline card over a darkened photo → Huang + Trump news photo push-in → split screen: orange pie animating open beside a photo → logo stack dissolving into Nvidia HQ footage.
- **0:32–0:58:** dark fab footage with huge orange "5–6% of the S&P 500" → Bloomberg article screen recording (bright page as a deliberate contrast pop) → CBS clip → low-angle glowing NVIDIA sign, slow tilt → channel title card "THE COMPANY BEHIND THE COMPANIES" in a soft-edged inset → 1990s archive interview.
- **Steal:** **charts that live on a 3D grid floor**, double-exposure transitions from data into footage, the bright article page used as a rhythm break.

### 2.12 Moon (1.82M) — *Why Dying Civilisations Always Turn To Degeneracy*
- First minute: "THE CYCLE OF CIVILIZATION" line graph drawn on a black grid → grids of classical paintings vs "TODAY" photos → UFC and Roman recreation live action → a marble sculpture with red labels → modern interview → red curve falling, "THE AGE OF DECADENCE" in red.
- **Body:** article screenshots with yellow highlights, timelines with photo cut-outs (1980–1982, 2009–2011), stock; strict black/white/red; grain, light leaks.
- **Steal:** **one recurring graph as the spine of the episode** (it returns every few minutes, getting redder). Note: Moon's look is stock- and clip-heavy, a reuse risk for a new channel.

### 2.13 Wendover Productions (4.92M) — *How the Channel Tunnel Works*
- First minute: black → archive Eurostar at Waterloo → **3D satellite map**, a glowing orange route drawing from "Waterloo, UK" to "The Channel Tunnel" → archive trains, tunnel cab ride, night tunnel. 15–17 shots, nearly all real 1980s–90s footage.
- **Body:** satellite maps with route lines and labels; archive; a speedometer clock on a Europe map ("00:56:17"); historical cartoons; one bar chart on a map.
- **How it's made:** team-produced (from 10); map designers in this genre use After Effects + GEOlayers and Google Earth Studio (Johnny Harris and Wendover/RealLifeLore animators' own write-ups).
- **Steal:** **route-on-satellite maps** for money and data flows. Wendover proves archive footage can carry a film when it is chosen shot by shot to the sentence.

### 2.14 Fortune & Fall (7.4K at upload; AI voice) — *WTF Happened to Labubu?*
- **0:00–0:36:** auction-hall news footage with big white "BEIJING / AUCTION HALL", credit "Footage: The Independent" → date "JUNE 10.2025" → museum shot with a white measuring bracket "4 FT" → mint "¥865,625" → the frame shrinks into a **tilted white-bordered photo** on charcoal with "$150,000" → animated bar chart (Pop Mart vs Mattel/Hasbro/Sanrio logo chips) → polaroid cut-outs of Barbie/Transformers/Hello Kitty → a "HELLO MY NAME IS" card.
- **0:36–1:05:** Reuters keychain close-up → unboxing inset + cream **"RESALE LISTING" card** whose price updates "¥4,522 → ¥540", red "-88%" → HK stock exchange footage with a red highlight strip → CEO interview with a quote strip → serif title "The Toy That Was Worth More Than Barbie" with a mint caret → Berlin crowd footage becoming a tilted photo beside a 3D book.
- **Look:** brighter, "magazine" design: charcoal canvas, mint accent, serif display type, black-pill subtitles; every number has a card.
- **Steal:** **the updating data card** (a listing whose price is struck through and replaced) and footage that shrinks into a photo object on the canvas, which is a transition and a source move at once.

### 2.15 Kurzgesagt (25.9M) — *This AI Company Has No Shame* (the flat-2D reference)
- First minute: about 6 setups, one every 8–12 s. A flat 2D office with creatures crossing the windows; a dark room where a girl watches a wall screen with a brain diagram; a scrolling wall of fake YouTube thumbnails with **rack focus**; a hand writing "THE PAIN of CREATIVITY"; push-in with motion blur.
- **Why flat works here and failed for us:** every frame is an *illustrated scene with its own light source*, characters move inside the shot, depth is faked with blur, and the art takes ~200 sketches and 8–12 weeks of two or three illustrators (~1,200 h per video, Illustrator → After Effects, Epic Mountain for music and sound). Flat vector *diagrams* on a background, without the illustrated world and light, are what reads as PowerPoint.

---

## 3. The common "cinematic faceless" visual grammar

### 3.1 The world
- **A dark, lit space, never a flat background.** Options seen: a 3D room (fern, Blackfiles), a black void with a floor and fog (Caser, ColdFusion's grid floor, fern's reflective stage), a dark desk with a monitor (Barely Sociable, Cold Brew's paperwork), satellite earth (LEMMiNO, Wendover), or a charcoal "page" for editorial cards (Fortune & Fall). Evidence lives **inside** that space at a depth, under that light.
- **Light is motivated:** screen glow, a desk lamp, a hanging bulb, a window, a spotlight cone. Even Kurzgesagt's flat art has a single in-scene source.
- **Dark-dominant:** all 16 measured videos have a median frame darker than mid-grey (9 below 65/255); dark frames (luma < 50) make up 25–84% of runtime in the dark-genre videos.

### 3.2 The palette
- One neutral world (desaturated teal-grey, charcoal or monochrome) + **one accent** for the thing that matters (money, warnings, the key name). Mean saturation sits at **19–34%** for most (LEMMiNO 11%); only the AI-rendered Blackfiles films and Barely Sociable run higher (39–51%).
- A second colour only to mark a change of chapter or place (Magnates' single amber scene, fern's red room).

### 3.3 The camera
- Every shot moves: push-in 2–8% over the shot, lateral drift, slow orbit around a 3D or 2.5D scene, "satellite fall" for maps.
- Real-lens artefacts: depth-of-field falloff, **rack focus as a reveal** (Blackfiles' note, Kurzgesagt's thumbnail wall, Barely Sociable's equipment), bokeh, motion blur on fast moves, chromatic aberration at the edges.
- Scale contrast in a cut: aerial straight to macro (Blackfiles), map to hand (fern).

### 3.4 Evidence handling (the heart of our niche)
- **Screens are filmed, not pasted:** a monitor in a room, or a UI shot at an angle with the far edge soft (fern code, Barely Sociable article, Coffeezilla CRT).
- **Documents are physical:** tilted in 3D, drifting, a highlighter or red box sweeping a single line, a mono label bar naming the source and date (Cold Brew, Blackfiles, Moon, LEMMiNO's photocopies).
- **Photos are objects:** cut-outs with a white border or a torn, glowing edge, separated into depth layers (Magnates' 2.5D planes, LEMMiNO, Fortune & Fall).
- **Chats and messages become abstract graphics** (fern's bubbles on black) rather than fake phone screenshots.
- **People are photographs or archive, not illustrated faces**, except in the 3D channels.
- **Annotation on the evidence itself:** call-outs on a cabin photo (Hadalogy), a measuring bracket (Fortune & Fall), red arrows (Caser).

### 3.5 Type
- 3–5 styles, locked: date/place chip (mono, bottom-left, typewriter), source strip (small caps, bottom or bottom-right), lower-third with a coloured rule, quote card with highlighted keywords, giant number card. Wide letter-spacing for labels, condensed bold for numbers.
- Text animates by typing, wiping a rule, scale-pop or a highlight sweep. No bouncing, spinning or flying text.

### 3.6 Cutting
- 10–20 visual changes in the first minute (fern up to ~30), then an average shot of ~4–7 s in the body; 26–93% of 10-s samples differ from the last one. LEMMiNO proves slow can work if every shot moves.
- Mostly **hard cuts on narration beats**, dips/butt cuts to black between blocks, glitch only on titles or "corrupted data" moments, the odd double-exposure into data.
- **Beats of no text** and held silence before reveals.

### 3.7 Sound (from credits and statements; nobody listened)
- Many short cues per film, each tied to a scene (fern 20–35 library tracks); a dedicated sound designer plus a mix pass; signature stings for titles. LEMMiNO and Kurzgesagt own their music. Nexpo-type horror uses an unresolved ambient drone.

### 3.8 Trust markers built into the picture
- Source bugs and strips, "Dramatized reconstruction" / "Abstract visualization" tags, caveat chips, fern's "Our animations are made by humans" disclaimer. These double as investigative texture.

---

## 4. Why our test read as "PowerPoint", and the fix for each cause

The owner's verdict on the flat "Case File" motion-graphics test was "PowerPoint template-like". Comparing it with the grammar above, these are the likely causes **[judgment, from the teardown; I did not re-watch the test for this file]**:

| Slideshow signal | What the top channels do instead |
|---|---|
| Elements placed on a flat background in a centred, grid-aligned layout | Elements sit **in a lit space at different depths**, off-centre, partly cropped by the frame, with focus falloff |
| Clean vector shapes, flat fills, no texture | Grain, vignette, bloom, scanlines on screens, paper texture on documents, chromatic aberration at the edges |
| Each "slide" builds, holds, then transitions to the next with a wipe or slide | Continuous camera motion through a world; hard cuts on the beat; scale-contrast cuts |
| Generic house UI mock-ups of phones and emails | Real artefacts (court filings, press photos, archive clips, actual public posts) photographed or tilted in 3D, with a source strip |
| Everything at the same visual weight; bright, even light | Low-key, one motivated light, one accent colour that only appears on what matters |
| Text explains the picture | The picture carries it; text is reserved for numbers, names, dates and sources |
| Same few motifs on screen most of the time (counter, pins, map) | 5–8 visual types rotated: archive, document, map fall, macro B-roll, 2.5D photo scene, abstract data, number card, screen-in-room |
| A soft music bed under everything | Music changes per scene, stings on reveals, silence before big beats |

---

## 5. Tools and workflows the creators have stated

| Channel | Stated stack / process | Source quality |
|---|---|---|
| fern | Blender 3D (Hoog's 3D-city origin; job ads for 3D generalists who model, light, animate cameras and composite); 2D motion designers; art director; editor; dedicated fact-check team; ~100 people; 500–1,000 h per video; licensed music libraries; Studio Soma for mix; "rare" generative imagery as a Photoshop base | Own About page and video; job ads; Telly Awards credits; description credits; Lume Studio quoting fern |
| Blackfiles | Sentris Media Group, "AI-native", ~25 people, in-house generative video/imagery tool, "faceless porcelain mannequin system", weekly or more uploads; YouTube "Made with AI" label | Own site, Gumroad listing, YouTube label (via search excerpt) |
| MagnatesMedia | Freelance motion designers animate whole chapters in After Effects with Photoshop/Illustrator asset prep; 2.5D planes with deep Z spacing; recurring icon sets; Storyblocks B-roll | Motion designers' LinkedIn posts and Contra portfolios |
| LEMMiNO | Solo; Premiere Pro, After Effects, Cinema 4D, Photoshop, Audition, FL Studio; own music | Creator Q&As and FAQ |
| Barely Sociable | Solo; After Effects + Premiere | Creator quote (Creator Handbook) |
| Nexpo | Produced with Noah Martyckus; AE 3D-layer tilts | Description credit; editor forum (weak) |
| Coffeezilla | Green screen, real-time CG set (Aximmetry, Blender sets), editor + CGI artist | From 10 (VP Land, Patreon) |
| Wendover | Team incl. 3 animators and 2 sound people; map work in the genre uses After Effects + GEOlayers / Google Earth Studio | From 10; animators' portfolios; Johnny Harris's GEOlayers write-up |
| Kurzgesagt | ~1,200 h; ~200 sketches; Illustrator then After Effects; Epic Mountain music and sound design | Own video, site and Patreon |
| Cold Brew Files, Hadalogy, Fortune & Fall, Caser, Moon | Not stated publicly (found nothing). Fortune & Fall discloses an AI voice | — |

---

## 6. What this means for our channel (recommendation)

**[judgment]** The owner wants cinematic, creative, hooking visuals. The sandbox has 2 CPU cores, 7 GB RAM and no GPU (10), so a fern-style 3D pipeline is out. Generative "3D mannequin" video is the cheap way to look like fern, and it now carries an AI label, a copycat stigma and monetisation questions (Blackfiles, fern's campaign, 12's "could be on a hundred other channels" test). The look that fits all three constraints already exists and works for brand-new channels: **Cold Brew Files × Hadalogy × Barely Sociable, with LEMMiNO's map falls and Magnates' 2.5D depth.** Working name: **"Evidence Room"**.

1. **World:** one dark investigation room/desk plate and one black "evidence void" with floor and fog. Every shot happens in one of the two. Screens and papers are *placed in* them, lit by a lamp or screen glow.
2. **Evidence first:** court filings, DOJ press releases, FBI/IC3 charts, public-domain agency photos, the scammer's real public posts or sites (archived), news clips ≤ 5 s with a credit. Each one gets: 3D tilt + drift, a single highlight sweep, and a mono source strip.
3. **2.5D depth instead of 3D:** photos split into planes (Photoshop-style cut-outs, or the depth-based parallax the `work/cinematic-test/` prototype is already testing), widely spaced on Z, slow push. Magnates shows this alone delivers "most of the parallax you feel".
4. **Screens as filmed objects:** recreated chats, emails and bank screens rendered, then composited onto a monitor or phone in the room at an angle with depth-of-field falloff, glow and scanlines. Not pasted full-frame.
5. **Map falls:** satellite or stylised dark maps with a route line for money and people flows (LEMMiNO/Wendover). Check the Google Earth Studio licence before use: secondary sources describe it as non-commercial, which I could not verify here.
6. **Macro inserts:** stock or self-shot macro of keyboards, cash, cards, a phone buzzing, a pen on paper, with rack focus. Graded to the palette. This is what makes Cold Brew feel filmed.
7. **Big-number cards:** black frame, giant condensed number in the accent colour, one small line of context above (Cold Brew "$785,000 WENT IN"). Use 3–6 per episode, at the hook and each escalation.
8. **Palette and texture:** desaturated teal-charcoal world, one accent (signal red for money lost), grain + vignette on everything, scanlines only on screens, letterbox optional. Target a median frame luma around 40–70/255.
9. **Cadence:** 15–20 visual changes in the first 60 s, then a 4–6 s average shot. Camera motion on 100% of shots.
10. **Type system:** exactly 5 styles (date/place chip, source strip, lower-third, quote card with highlighted keyword, number card). Mono for labels, condensed bold for numbers.
11. **Trust chips as design:** "Reconstruction: based on court exhibit 14", "Abstract visualisation", "Names changed". This also covers YouTube's altered-content disclosure where relevant.
12. **Sound:** a new cue every 1–3 minutes from YouTube Audio Library (standard licence, from 10), stings on number cards, a sub-bass hit and 1 s of silence before reveals. Mix to –14 LUFS.

**Next step I'd suggest [judgment]:** rebuild the same 60-second cold open as a test in this "Evidence Room" style. Use one real case (court documents + one archive clip + 2.5D photo + filmed-screen chat + number card + map route). Put it side by side with Cold Brew Files' first minute before asking the owner again. Do not show it as finished until it has been reviewed frame by frame against §3.

---

## 7. Gaps and caveats

- **Nobody heard the audio.** Sound notes come from credits and statements.
- **I did not see the browser agents' 1080p frames**; I saw 160×90 storyboards (320×180 for one fern video) at 10-s spacing. First-minute shot lists and counts are the browser agents' readings and are floors.
- **Visual-mix percentages are estimates** from ~36 frames per video, ±10 points.
- **"AI-looking" calls** (Magnates renders, Blackfiles props) are visual judgments, except Blackfiles, whose studio and YouTube label confirm AI. Magnates has not said it uses AI.
- **fern's "generated imagery as a basis" quote** comes via Lume Studio, a party in a dispute with fern; I did not verify it in fern's video.
- **Google Earth Studio's commercial terms** were not checked; secondary sources say non-commercial.
- Views and subscriber counts are as fetched from channel pages on 11 Dec 2026 (rounded by YouTube) or from 16.
- Several videos are long (fern 48 min, Barely Sociable 3 h 18 min); the 60-s logs describe only openings.

---

## 8. Files

- This report: `research/20b-visual-teardown.md`
- Contact sheets I viewed: `work/teardown/sb/sheet_<videoId>.jpg` (16 videos), `work/teardown/sb/fern_A.png … fern_D.png` (fern $10M scam at 320×180)
- Raw storyboard sprites: `work/teardown/sb/<videoId>/M*.jpg` (+ `meta.txt`: tile size, sheet count, interval ms); fern oc8G53Tbsvs L3 sprites in `work/teardown/sb/fern/`
- Colour stats: `work/teardown/colour_stats.txt` (script `colour.py`); contact-sheet script `sheet.py`; sprite downloader `sbdl.py`
- Channel listings fetched today: `work/teardown/ch/_<handle>.json`
- Browser frame logs (first 60 s + mid-video, A–H per video): `/workspace/web/notes/0d24d0f1-af4d-4253-bb2c-bb4c3a66b522/yt-teardown-1-…/fern_v1/v2/v3_visual_log.md`, `yt-teardown-2-…/findings.md` (Blackfiles UFO, Caser, Hadalogy), `yt-teardown-3-…/findings.md` (Coffeezilla, Magnates, Cold Brew), `yt-teardown-4-…/findings.md` (LEMMiNO, Barely Sociable, Nexpo), `yt-teardown-5-…/` (ColdFusion, Moon, Wendover), `yt-teardown-6-…/findings.md` (Fortune & Fall, Kurzgesagt, Blackfiles heist); signed storyboard URLs: `yt-teardown-1-tu_22eik5n6oiozkajasyam72rm6v/storyboards.md`

---

## 9. Sources

**Videos torn down (watch pages, frame logs and storyboards, 11 Dec 2026):**
fern https://www.youtube.com/watch?v=vAis3lOIwf8 · https://www.youtube.com/watch?v=oc8G53Tbsvs · https://www.youtube.com/watch?v=a4EcjsnM6ro — Blackfiles https://www.youtube.com/watch?v=WyLRb7KI1Bk · https://www.youtube.com/watch?v=w7Feo2f-O98 — Caser https://www.youtube.com/watch?v=dXx1RnZ2Nlo — Hadalogy https://www.youtube.com/watch?v=F-dcFpbgZKY — Cold Brew Files https://www.youtube.com/watch?v=q0tC0w3h4qo — Coffeezilla https://www.youtube.com/watch?v=OBJZw3bF0dg — MagnatesMedia https://www.youtube.com/watch?v=dsDcQmJHwQc — LEMMiNO https://www.youtube.com/watch?v=jVpsLMCIB0Y — Barely Sociable https://www.youtube.com/watch?v=YEEpwhTlPj8 — Nexpo https://www.youtube.com/watch?v=6zLCZ_Ic1hI — ColdFusion https://www.youtube.com/watch?v=PptRrzYY61w — Moon https://www.youtube.com/watch?v=0fC1uf1vYuA — Wendover https://www.youtube.com/watch?v=gLkbK8h_9fc — Fortune & Fall https://www.youtube.com/watch?v=V6-3wqQoxT0 — Kurzgesagt https://www.youtube.com/watch?v=_Jm620Z6wyo
Storyboard specs via Invidious API https://yt.chocolatemoo53.com/api/v1/storyboards/<id> (used by the browser agent).

**Workflow and tools:**
- fern About page: https://www.watchfern.com/about
- fern "The Truth About fern" summary (500–1,000 h, ~100 people, Electrify): https://glasp.co/youtube/TlioXObelHU ; https://philsvideoreviews.com/fern-opens-the-door-on-the-expensive-machinery-behind-its-documentaries/
- fern built in Blender (secondary): https://sigmastory.in/fern-proves-high-end-3d-animation-and-documentaries-are-the-future-of-youtube/
- fern/Electrify 3D generalist job ad: https://remoteotter.com/company/electrify-video-partners/jobs/remote-3d-generalist-for-visual-storytelling_bf1fa632-22de-4711-98d6-f47a0ce6f9ef ; art director ad: https://www.mncjobs.co.uk/jobs/youtube-channel-art-director-fern-and-simplicissimus-london-4026310
- "Our animations are made by humans" (Electrify co-CEO): https://www.linkedin.com/posts/ishepherd_every-video-we-make-on-the-fern-channel-now-activity-7447908972755521536-bDT6 ; fern's anti-AI film: https://www.youtube.com/watch?v=-Gnrp_caPvo
- Lume Studio dossier quoting fern on generated imagery and crediting LEMMiNO/neo: https://lume-studio.ai/how-much-does-fern-cost/article-en.md
- fern music/sound credits: https://www.youtube.com/watch?v=V6d8Yy7Ji68 (Hansa) ; https://gridvids.com/fern/the-family-that-broke-news ; Telly Awards credits https://www.tellyawards.com/winners/2026/film-shorts/general-social-impact/the-taliban-highway-from-the-last-nomads-to-the-new-silk-road/357729/
- Blackfiles / Sentris: https://sentrismg.com/ (site; the blog URL now redirects to the homepage) ; search excerpts of https://sentrismg.com/blog/how-to-make-ai-documentaries and https://sentrismg.com/blog/faceless-youtube-channels-2026 ; https://sentrismg.gumroad.com/l/method ; "Made with AI" label excerpt https://www.youtube.com/watch?v=Q8A5aUx0QnA ; style-change comments https://vidpaper.com/video/HNcbWsoT__Q
- MagnatesMedia motion breakdowns: https://www.linkedin.com/posts/rijalnurjaman_documentaryanimation-youtubedocumentary-activity-7526894572162035713-VPpN (opened) ; https://linkedin.com/in/rijalnurjaman (excerpt) ; https://contra.com/p/Wlog3mo3-the-dark-truth-about-pay-pal-motion-graphic-documentary
- LEMMiNO software: https://youtube.fandom.com/wiki/Wikitubia:Interviews/LEMMiNO ; https://rosetta.to/u/lemmino/3-000-000-q-a ; music https://www.lemmi.no/p/background-music
- Barely Sociable tools: https://www.creatorhandbook.net/what-editing-software-do-youtubers-use/
- Nexpo credits: https://www.youtube.com/watch?v=NoLIWRnUgxA ; editors' view https://www.reddit.com/r/editing/comments/zu0jdq/how_to_edit_like_nexpo
- Kurzgesagt process: https://www.youtube.com/watch?v=uFk0mgljtns ; https://gigazine.net/gsc_news/en/20200217-science-animation-making ; https://www.epic-mountain.com/
- Map workflows: https://www.premiumbeat.com/blog/making-maps-for-johnny-harris ; https://aescripts.com/learn/how-johnny-harris-makes-maps/ ; https://nofilmschool.com/create-maps-adobe-after-effects ; Wendover animator https://linkedin.com/in/mayankinmotion
- Cut-rate benchmarks: fern https://www.reelpantry.com/teardown/fern-tv-youtube-long ; LEMMiNO https://www.reelpantry.com/teardown/lemmino-youtube-long
- Earlier project files relied on: `research/10-production-style.md` (Coffeezilla, Wendover team, ColdFusion, Blackfiles monetisation, sandbox limits), `research/16-viral-teardowns.md` (views, AI voice on Fortune & Fall), `research/12-stress-test.md` (inauthentic-content test)
