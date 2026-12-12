# 22c — Growth and launch: what the first 10 videos of rival channels teach us, and the changes to the 18 plan

*Written Sat 12 Dec 2026 (AEDT) from data an earlier agent gathered on 11 Dec 2026 and left unwritten, plus a short gap-fill today. Inputs:*
- *`work/growth22c/first10_table.txt`: the first 10 uploads of 16 niche channels, with dates, views and length. Built by `first10.py` from `rss.json` and channel pages, 11 Dec 2026.*
- *`work/growth22c/pl_blackfiles-hd.json` and `pl_lume-channel.json`: the full upload lists of Blackfiles (164 videos) and Lume (132).*
- *`work/growth22c/big_first.json`: an attempt to get exact dates that hit HTTP 429.*
- *`research/18-ops-launch-plan.md` (the plan being changed) and `research/22e-policy-2026.md` (policy).*

*Evidence grades: **Strong** = official YouTube documentation or a large study with a control. **Moderate** = a large observational study, or a YouTube staffer's advice. **Weak** = our small sample, anecdotes or vendor claims. **[I]** = my inference.*

---

## 0. Read this first

- **Breakouts come early and come from one big named case.**
  - In 11 of the 16 rival channels, the best of the first 10 uploads was **video #1, #2 or #3**. It was #1 for Hadalogy, Gloam, Caser, Falsum and Roche.
  - Almost every one is a famous named event or object: Challenger, Binance, a $230M crypto theft, the Boston bombers, Crundwell.
  - Caveat: the sample was picked *because* those channels broke out.
- **Posting more often didn't lift the typical video.**
  - Hadalogy posted daily (median gap 1 day). After its 2.2M hit, videos 5–10 got **336 to 1,053 views**.
  - Fortune & Fall (2-day gap) has a first-10 median of about 1.1K.
  - The Empty Chair (1-day gap, 17 videos in 4 weeks) has one 627K hit and mostly under 10K.
- **Nine marked changes to `18`** (§3):
  1. Launch as a **3-episode season** over 5 days (Sat/Mon/Wed).
  2. **Never 2 long-forms on the same day** (≥48 h apart).
  3. **Never daily.** Week 2 drops to 2 a week, not 3.
  4. **Front-load the strongest named cases** (E1 Arup, E2 Chapman with the 22b angle, E3 MGM).
  5. A **variety audit every 5th video**.
  6. **Community posts from day 1.**
  7. **Collaborations (the built-in feature) after video 10.**
  8. Reset the Shorts expectations: **0.3–2%** click-through to long-form.
  9. Judge videos at 7/28 days, not the first hour.
- Each change carries an evidence grade. Most are **Moderate**. Only the feature facts (Community posts, Collaborations) are **Strong**.

---

## 1. First-10 data from the niche (`first10_table.txt`, views as of 11 Dec 2026)

| Channel (subs) | Median gap (days) | Same-day long-forms | Best of first 10 (position, views) | First-10 long-form median | Best ÷ median |
|---|---|---|---|---|---|
| Hadalogy (5.89K) | **1** | 0 | **#1** Challenger crew cabin, 2.23M | 937 | 2,378× |
| Folio (1.49K) | 4 | 1 (#1/#2) | **#2** heist fooled FBI, 446K | 629 | 708× |
| Cold Brew Files (4.52K) | 4 | 1 (#7/#8) | **#10** Crundwell, 1.29M | 2,454 | 527× |
| Proxy (3.83K) | 19 | 0 | #4 horror game, 786K | 1,676 | 469× |
| Gloam (8.64K) | 4 | 0 | **#1** Binance $6.3B, 2.60M | 6,759 | 384× |
| Roche (6.9K) | 7 | 0 | **#1** worst scam, 831K | 3,020 | 275× |
| Fortune & Fall (7.4K) | **2** | 0 | **#3** Stanley, 177K | 1,082 | 163× |
| File X (9.33K) | 7 | 0 | #4 Karl Koch, 1.91M | 48,597 | 39× |
| The Empty Chair (2.12K) | **1** | 2 (re-uploads) | **#3** Chapman 90 laptops, 627K | 16,822 | 37× |
| FAULT LINES (8.1K) | 6 | 0 | **#2** Saudi Arabia, 23K | 1,200 | 19× |
| Pandemonium (29.7K) | 38 | 0 | **#3** hackers trolled FBI, 176K | 10,648 | 17× |
| Cybernews Kernel (25.6K) | 14 | 0 | **#2** ILOVEYOU, 891K | 87,148 | 10× |
| VANTAGE (4.36K) | 5.5 | 0 | #7 Boston bombers, 989K | 130,755 | 8× |
| Fireball (8.78K) | 4 | 1 (long + Short) | #8 fake NASCAR empire, 315K | 85,388 | 4× |
| Caser (38.2K) | 121 | 0 | **#1** kid stole $230M, 5.10M | 2.21M | 2× |
| Falsum (4.09K) | 46 | 0 | **#1** psychology's biggest fraud, 958K | 525K | 2× |

*(Median gap counts all uploads, Shorts included. The long-form median excludes rows with no duration, i.e. Shorts.)*

**What it shows:**

1. **The hit comes early.** The best of the first 10 sits in the top three uploads for 11/16 channels.
   - **Weak:** this is survivorship (each channel was sampled for having a breakout) and a small n.
   - It matches vidIQ's large study (§2.1): the *best* of the first 10 is what matters, not a steady climb.
2. **The hits are big named cases or one absurd fact.** Challenger, Binance, ILOVEYOU, the Boston bombers, Crundwell, $230M. The exceptions (Stanley, the horror game) are famous consumer objects. This matches 22b §2.1.
3. **Daily or near-daily posting didn't lift the median.**
   - **Hadalogy:** after hits #1–#2 (2.2M and 734K), the daily follow-ups decayed: 67K → 11.6K → 774 → 1,053 → 821 → 641 → 336 → 571. The topic matched and the template was identical. This is the clearest case that volume doesn't carry a channel; the next premise does.
   - **Fortune & Fall:** 23 videos in 2 months; 7 of the first 10 got under 2K.
   - **The Empty Chair:** 17 videos in 4 weeks, plus same-topic re-uploads (Chapman again on 22 Nov: **253 views**; the $5B bitcoin story twice on 21 Nov: 1,828; the "deal for no prison" re-cut: **20**).
   - **Moderate** when combined with §2.2.
4. **Same-day pairs in this sample are mixed.**
   - Cold Brew's #7/#8 went up the same day and both did well: 128K and 33K.
   - Folio's #1/#2 same day: 394 and 446K.
   - The Empty Chair's same-day duplicates flopped, but they were re-uploads.
   - **Weak** on its own. The large studies in §2.2 are the basis for the rule.
5. **Long gaps don't kill a channel that has one strong premise.**
   - Caser has 4 videos in 14 months and two of them have 4–5M views.
   - Falsum's second video came 46 days after the first and got 91K.
   - Cadence is not the lever (YouTube: breaks aren't penalised, `01` §1.4).

**Blackfiles and Lume (the big faceless references; gap-fill attempted today):**
- **Order:** the upload lists read oldest-first. This assumes the uploads playlist reversed, which is how `oldest.py` builds it.
- **Exact dates:** only Blackfiles' first upload was confirmed: **"The Most Feared Hacker Group EVER", 11 Mar 2025** (152K views), read from its watch page today. Other exact dates hit HTTP 429 (`big_first.json`); YouTube shows them only as "1 year ago".
- **Blackfiles' first 14:** a median of roughly 100K. The breakout is **#12, "The Hacker Who Took Down North Korea" (2M)**, with #13 (405K) and #6 "The Hacker Who Leaked GTA VI" (352K) close behind.
- **Lume's first 14:** **#7 "How a Kid Hacked NASA & Pentagon" (1.3M)** and #5 "The Biggest Diamond Heist in History" (625K). The rest range from 14K to 368K.
- **Both** channels found their hit within the first ~12 uploads, with a **famous target in the title** (North Korea, NASA & Pentagon, "biggest diamond heist").
- **Gap still open:** the exact dates and spacing of the first 10 for both channels. Run `oldest.py`-style date pulls after the rate limit clears, spaced ≥30 s apart.

---

## 2. Outside evidence (what each source supports)

### 2.1 vidIQ "First 10 Videos" study
- **Sample:** 448,413 new channels created Jan–Jun 2025, each with ≥10 same-format uploads in its first 90 days. Views at 30 days.
- **Long-form median views at 30 days:** first upload **180**, fifth 211, tenth **272**. That's barely a climb.
- **But the best of each channel's first 10 has a median of 1,948 (~11×).** 57.8% had one long-form above 1K and **30.8% above 10K**.
- **Caveats:** it is observational, and it excludes channels that quit before 10.
- **Use:** set the video-20 expectations (the typical video is small, so look for the outlier). Don't read a quiet E1 as failure.
- **Grade:** Moderate.
- **Sources:**
  - https://vidiq.com/research/youtube-first-10-videos-study
  - https://www.threads.com/@vidiq/post/DdWUPzVIALI (Threads post, search excerpt)
  - The 10K figure via the prodectra.com summary of the same study (search excerpt)

### 2.2 Same-day uploads and upload frequency
- **Harloop:** the prior agent recorded **0.48×** views for same-day uploads, from Harloop's research. **I could not re-confirm the 0.48× figure today.** Harloop's 9 Nov 2026 consistency study (1,772 B2B channels) is about steady posting holding views. Treat 0.48× as unverified. https://harloop.com/research/youtube-consistency
- **TubeAI** (1.12M long-form uploads, 15 Sep–31 Oct 2026; search excerpt):
  - When the next upload came **within 6 h**, **21.6%** of the earlier videos got under half their usual views, against **11.4%** when the next came 7+ days later.
  - Quick follow-ups reached 2× less often (16.6% vs 20.3%).
  - https://tubeai.app/blog/youtube-algorithm/does-uploading-too-much-hurt-your-youtube-channel
- **Virev** (173,516 videos; search excerpt): an upload less than 1 h after the previous one got **12% fewer views**. https://virev.ai/blog/best-time-to-post-on-youtube
- **TubeAI frequency** (search excerpt): views per video hold up to **~2 long-forms a week**, then fall in every size band. https://tubeai.app/blog/youtube-growth/how-often-to-upload-youtube
- **The counterweight:** vidIQ (10.2M channels) found more uploads track with faster *channel* growth, and Hitfactor found total views scale with output. More attempts means more total views, while each video gets fewer.
  - https://vidiq.com/research/youtube-upload-frequency-study
  - `01` §1.4
- **Grade:** Moderate for "don't stack same-day", Moderate for "~2 a week is the per-video sweet spot".

### 2.3 Launch with a small connected batch (Rene Ritchie, YouTube Creator Liaison)
- On the Think Media Podcast #517 (21–22 May 2026), Ritchie said he would make the first 10 videos with "a very clear viewer journey". He would "upload three to four of those videos right away when I launched a channel", so that someone landing on the first could binge, and "watch history is really important for recommendations".
- **Tension with §2.2:** Ritchie's "right away" was asked as "the same day?". The same-day data says space them.
- **[I] Resolution:** all 3 public within 5 days on separate days. A binge path exists within the first week, and no two long-forms share a day.
- **Grade:** Moderate (staff advice, not data).
- **Sources:**
  - https://pod.wave.co/podcast/the-think-media-podcast/517-youtube-employee-explains-what-is-working-on-youtube-in-2026-algorithm-ai-rules-new-features (transcript notes, search excerpt)
  - https://share.snipd.com/chapter/ab1426a4-63af-4061-a0da-209fadf6e583

### 2.4 Todd Beaupré, Creator Insider, 1 Sep 2026 (transcript saved, see `01` §sources)
- New channels are tested by **topic matching**: content understanding, not channel history.
- **Don't judge the first hour or day.** Early impressions already include non-subscribers, and many videos gain most of their views a month or more later.
- **Series and playlists** help viewers continue.
- https://www.youtube.com/watch?v=rHLjxrbXmmY
- **Grade:** Strong (official).

### 2.5 Nov 2026 demonetisation patterns
- **The prior agent's list of triggers:**
  - One formula across videos
  - The same voice, music and pacing every time
  - Daily long videos from day one
- **22e §8 refines this.** The decisive test is **channel-level sameness of substance** (skeleton, title formula, thumbnail layout with nouns swapped). An AI voice by itself didn't decide cases: channels with AI or cloned voices were reinstated. So vary the substance and the packaging first, and pacing and music second. The voice stays locked for brand (13).
- **Grade:** Moderate. These are reported cases and vendor samples; YouTube doesn't publish its triggers.

### 2.6 Shorts
- **AIR Media-Tech (18K channels):** a 25–40% Shorts share by upload count is the sweet spot in some niches. Shorts *hurt* in science/tech, and channels that shifted >30 points toward Shorts underperformed (`01` §B, https://air.io/en/audience-growth/do-youtube-shorts-help-your-long-form-videos-grow-data-from-18000-channels).
- **Shorts → long-form click-through of 0.3–2%:** this range is the prior agent's finding and the source wasn't re-opened today.
- **Our own record:** Terra Told's 25K Shorts views sent 4 long-form views, about 0.02% (`06` RC7).
- **Grade:** Moderate (AIR); Weak (the 0.3–2% range).

### 2.7 Community posts and Collaborations
- **Posts tab:** a standard feature with **no subscriber minimum** (YouTube feature-access table, per several 2026 guides).
  - https://frameos.studio/blog/youtube-community-posts
  - https://www.ytdetective.com/blog/youtube-community-posts-explained
  - Not available on made-for-kids channels.
- **Collaborations:** invite **up to 10 creators** on a long-form or Short. Each collaborator's name and subscribe button show, YouTube aims to recommend the video to **all the participating audiences**, and revenue goes to the uploader.
  - YouTube Help: https://support.google.com/youtube/answer/16554898
  - YouTube Creators Roundup, 31 Jul 2026
- **Grade:** Strong for the features; Weak for their growth effect (no data).

### 2.8 Reddit
- r/Scams bans channel self-promotion and AI-generated posts. Reddit's spam policy covers AI-assisted spam (`18` §4.7, read 11 Dec 2026).
- **Grade:** Strong. No change: we listen, we don't post.

---

## 3. Marked changes to `18-ops-launch-plan.md`

Format: **[CHANGE n]** what 18 says → what it should say | why | evidence grade. Nothing has been edited in 18 itself; apply these when the plan is next revised.

**[CHANGE 1] Launch as a 3-episode season over 5 days.**
- **18 §3.3:** E1 Sat 16 Jan, E2 Tue 19 Jan, E3 Thu 21 Jan, then E4–E6 the next Sat/Tue/Thu.
- **Change to:** E1–E3 as *Season 1: Who's Really There?* (21b §0 item 6). Publish **Sat 16 Jan, Mon 18 Jan, Wed 20 Jan, all 2 PM ET** (Sun 17, Tue 19 and Thu 21 Jan, 06:00 AEDT).
  - One season playlist from day 0.
  - Each end screen points to the next episode, with a spoken bridge.
  - The channel trailer slot holds E1.
- **Why:** a binge path in the first week (Ritchie); series and topic continuity (Beaupré); no same-day stacking (§2.2).
- **Grade:** Moderate.

**[CHANGE 2] Never 2 long-forms on the same day.**
- **18:** silent on long-form spacing; Shorts must be ≥4 h from a long-form.
- **Add a rule:** long-forms are **≥48 h apart**. Shorts stay ≥4 h from any long-form, and preferably on a different day.
- **Why:** the earlier video is the one that suffers (TubeAI 21.6% vs 11.4%; Virev −12% within 1 h; Harloop 0.48× unverified).
- **Grade:** Moderate.

**[CHANGE 3] Never daily, and week 2 drops to 2.**
- **18 §0/§3.5:** 3 a week for weeks 1–2, then 2 a week; "never jump to daily".
- **Change to:** 3 in week 1 (the season), then **2 a week (Sat + Tue) from week 2**.
- **Day-90 effect:** 27 long-forms instead of 28 by day 90. The audited bank is kept 1 deeper as a buffer.
- **Keep:** "never daily" and the 3rd-slot-only-on-bull-path rule.
- **Why:** Hadalogy, Fortune & Fall and The Empty Chair show near-daily posting didn't lift medians. Views per video hold up to ~2 a week (TubeAI). Daily long-forms from day one are on the reported demonetisation pattern list (§2.5). Terra Told's volume-first failure (06).
- **Grade:** Moderate.

**[CHANGE 4] Front-load the strongest named cases.**
- **18 §3.1:** E1 Arup, E2 Bank CEO $47M, E3 MGM, … E7 Chapman.
- **Change to:** **E1 Arup** (the deepfake video call: one absurd fact, a famous case, no named private perpetrator), **E2 Chapman**, **E3 MGM Resorts** (famous brand, "one phone call").
  - **E2 Chapman** uses 22b's webcam / prison-quote / restitution arms. It moves up from E7 because demand has been proven again (The Empty Chair: 627K on 2K subs), and we now hold unused angles.
  - The Bank CEO moves to E4.
- **Guards:**
  - Don't ship Chapman as E1 (let a non-overlapping case set the look; 22b §6).
  - If The Empty Chair publishes our angle first, swap E2 for the next named case.
  - All three must pass the 22b §5 premise gate and distinctness check.
- **Why:** 11/16 rival channels' best video sat in uploads 1–3, almost all big named cases (Weak alone). The vidIQ "best of 10" logic (Moderate). 22b's same-channel finding (premise beats template).
- **Grade:** Moderate. **[I]** The order is a judgement call.

**[CHANGE 5] Variety audit every 5th video.**
- **18 R2:** ≥4 structures, ≥3 title patterns in rotation; no audit cadence.
- **Add rule D18:** before publishing E5, E10, E15… audit the last 5 videos on 6 axes:
  1. Story skeleton
  2. Title frame (22b §5 rotation; no frame 3× in a row)
  3. Thumbnail layout (≥2 layouts in rotation; never the same dollar-number layout 3× in a row, per 22e)
  4. Music bed and cue set
  5. Pacing: intro length, chapter count, reveal position
  6. Pillar / scam mechanism
- Any axis with 4 or 5 identical values out of 5 → change it in the next video.
- Log the audit in `ops/decisions-log.md`.
- **Keep:** the house marks (docket stamp, amber, file tab) and the locked voice. Brand consistency isn't the risk; sameness of substance is (22e §8).
- **Grade:** Moderate.

**[CHANGE 6] Community posts from day 1.**
- **18 §4.5:** "[availability on a new channel to be checked in Studio at setup]".
- **Change to:** confirmed available, no subscriber minimum.
  - **Day 0 (with E1):** a real document card from the case (an exhibit excerpt with the source line) plus a **poll** with the two next real slate options.
  - **Then 1–2 a week** as 18 lists.
- Image posts can also surface in feeds. Never promotional filler.
- **Grade:** Strong (feature); Weak (effect).

**[CHANGE 7] Collaborations after video 10, using the built-in feature.**
- **18 §4.6:** peer swaps and cross-mentions after 10+ videos.
- **Change to:** keep "after video 10". Make the vehicle **YouTube Collaborations** (up to 10 creators per video; recommended to every participant's audience; revenue to the uploader).
- **Target:** small adjacent channels (Cold Brew Files-type fraud docs, hacker-history channels) on a **shared case** where both bring something: e.g. their expert angle with our documents.
- **Not The Empty Chair [I]:** a direct lane rival, and it re-uploads.
- **Approval:** every new outreach needs the owner's OK (his approval rules). Outreach goes out under the channel brand, never his name.
- **Grade:** Strong (feature); Weak (effect).

**[CHANGE 8] Shorts expectations reset.**
- **18 D10:** trailer Shorts must send ≥1% of engaged viewers to the long-form after 4 weeks, or be cut to 1 a fortnight.
- **Change to:** an expected band of **0.3–2%**.
  - **D10a:** <0.3% after 4 weeks → cut to 1 a fortnight and change the cut type.
  - **D10b:** ≥1% → keep at cap.
- Keep the **≤30% Shorts cap**: AIR's 25–40% sweet spot doesn't apply to science/tech, where Shorts hurt.
- **Grade:** Moderate (AIR) / Weak (the band).

**[CHANGE 9] Judging windows.**
- **18 §2.2:** T+24h/72h/7d/28d checkpoints, with D3–D5 decisions at 72 h.
- **Change to:** keep the checkpoints, but **make no packaging change before 72 h** except a factual or obvious error. **Main verdicts at 7 d and 28 d.**
- Write the topic in plain words in the title or description and in the first 30 s ("North Korean IT workers", "deepfake video call") so topic matching works for a new channel.
- **Grade:** Strong (Beaupré).

**No change:**
- Reddit stays listen-only (Strong).
- No re-uploading the same topic as a new video. That's an explicit addition to 18 §4.4: The Empty Chair's re-uploads got 20–253 views, and the practice is on the repetitive-content risk list (22e). (Moderate)

### Revised launch window (ET; Canberra = +16 h until 13 Mar 2027)

| ET | Canberra | Action |
|---|---|---|
| Wed 13 Jan | Thu 14 Jan | Go/no-go: ≥8 audited; E1–E3 scheduled; 22b distinctness re-check on Chapman (has The Empty Chair used our angle?) |
| **Sat 16 Jan 2 PM** | Sun 17 Jan 06:00 | **S1E1 Arup.** Day-0 Community post: document card + slate poll |
| **Mon 18 Jan 2 PM** | Tue 19 Jan 06:00 | **S1E2 Chapman** (Test & Compare arms A/B/C, 22b §4.4) |
| **Wed 20 Jan 2 PM** | Thu 21 Jan 06:00 | **S1E3 MGM.** Season playlist complete |
| Fri 22 Jan 5 PM | Sat 23 Jan 09:00 | First trailer Short (from the strongest 72 h retention spike) |
| Sat 23 / Tue 26 Jan 2 PM | Sun 24 / Wed 27 Jan 06:00 | E4, E5 (steady Sat + Tue from here). **D18 variety audit before E5** |
| After E10 (~mid-Feb) | — | First Collaboration outreach (with owner OK) |

---

## 4. Gaps

- The Harloop 0.48× same-day figure, and the 0.3–2% Shorts click-through band: both from the prior agent, not re-opened today.
- Exact first-10 dates for Blackfiles and Lume (HTTP 429). Only Blackfiles #1 (11 Mar 2025) is confirmed.
- The niche first-10 sample is 16 channels chosen for having a hit. It shows *where* hits land among early uploads, not how often new channels get one. vidIQ's study covers that.
- The TubeAI, Virev and Ritchie quotes come from search excerpts and transcript notes, not fully opened pages.

## Sources

- **Data:** `work/growth22c/first10_table.txt`, `rss.json`, `pl_blackfiles-hd.json`, `pl_lume-channel.json`, `big_first.json`.
- **Blackfiles #1 date:** https://www.youtube.com/watch?v=VLHkxmlj_QU (watch page, read 12 Dec 2026: "Mar 11, 2025", 152,242 views).
- **vidIQ:**
  - First 10: https://vidiq.com/research/youtube-first-10-videos-study
  - Upload frequency: https://vidiq.com/research/youtube-upload-frequency-study
- **Harloop:** https://harloop.com/research/youtube-consistency
- **TubeAI:**
  - https://tubeai.app/blog/youtube-algorithm/does-uploading-too-much-hurt-your-youtube-channel
  - https://tubeai.app/blog/youtube-growth/how-often-to-upload-youtube
- **Virev:** https://virev.ai/blog/best-time-to-post-on-youtube
- **Rene Ritchie (Think Media #517):** https://pod.wave.co/podcast/the-think-media-podcast/517-youtube-employee-explains-what-is-working-on-youtube-in-2026-algorithm-ai-rules-new-features
- **Todd Beaupré, 1 Sep 2026:** https://www.youtube.com/watch?v=rHLjxrbXmmY (transcript in `web/downloads/`, per `01`)
- **AIR Media-Tech Shorts:** https://air.io/en/audience-growth/do-youtube-shorts-help-your-long-form-videos-grow-data-from-18000-channels
- **Collaborations:** https://support.google.com/youtube/answer/16554898
- **Community posts:**
  - https://frameos.studio/blog/youtube-community-posts
  - https://www.ytdetective.com/blog/youtube-community-posts-explained
- **Policy patterns:** `research/22e-policy-2026.md` §8
- **Cross-reference:** `research/22b-packaging-lab.md` (premise gate, Chapman arms, The Empty Chair differentiation)
