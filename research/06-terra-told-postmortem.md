# Terra Told post-mortem: what went wrong, what worked, and the rules for the new channel

Written 11 Dec 2026 (AEDT). Channel: Terra Told ([redacted]), animated "What If" science, first upload 4 Oct 2026, Google account [owner-account].

**Sources (read-only, nothing modified):**
- `/workspace/work/audit-dec07/studio_90d.md`: YouTube Studio export, last 90 days = 7 Sep to 5 Dec 2026, long-form only, with per-video CTR, retention and traffic sources. This is the main data source.
- `/workspace/work/audit-dec07/AUDIT.md`: deep audit, 7 Dec 2026.
- `/workspace/work/audit-dec07/market.md`: rival and tactics research, 7 Dec 2026, with web sources.
- `/workspace/work/audit-dec07/repack/RESULTS.md` and `/workspace/work/refresh-dec03/RESULTS.md`: retitle and thumbnail refreshes.
- `/workspace/work/daily/RUNBOOK.md` and `/workspace/work/daily/queue.md`: the production pipeline, its rules and its history.
- `/workspace/projects/0bfaad82-3091-4889-b83b-7c44fa50c220/growth-plan.md`: growth plan, 27 Oct 2026.
- Memory: the Terra Told project notes, plus daily logs for 27 Oct, 2 Nov, 3 Nov, 3 Dec, 4 Dec and 10 Dec 2026.

**Caveat on the data:** the 90-day table lists each video under its **current** title. Eight long-forms were retitled on 3 Dec and five more on 7 Dec, so most of their impressions and CTR were earned under the **old** generic titles. The thumbnail A/B results for those retitles are not in yet (due about 10–21 Dec 2026). Several retention figures come from fewer than 20 views, so I treat them as signals, not proof.

---

## 1. Scorecard in numbers

| Metric | Value | Period / date | Source |
|---|---|---|---|
| Uploads in the first ~3 weeks | 81 (28 long, 53 Shorts) | 4–27 Oct 2026 | growth-plan.md |
| Views / watch hours / subs | 4.9K views, 24.7 watch-hrs, 14 subs | 28 days to 27 Oct | growth-plan.md |
| Share of views from Shorts | 95%; 99.5% of viewers new; long-form retention mostly 2–5%; CTR ~3%; 62% of Shorts swiped away | Studio, 4–31 Oct (diagnosis on 2 Nov) | memory, Terra Told project notes |
| Views, total vs Shorts | 9.7K total (8.7K from Shorts, ≈90%); 19 subs; ~50% Shorts swipe-away; search = 6% of long-form views | 28 days to 3 Dec | RUNBOOK "Growth fixes" |
| Long-form views | 1,391 views, 24.1 watch-hrs, **3 subscribers** | 90 days to 5 Dec | studio_90d.md |
| Long-form impressions / CTR | 19,139 impressions, **2.6% CTR** | 90 days to 5 Dec | studio_90d.md |
| Long-form average view duration / % viewed | 1:43 / 25.3% | 90 days to 5 Dec | studio_90d.md |
| Long-form traffic mix | Browse 38.9% of views, Suggested 34.3% (but 71% of impressions: 13,545 at 2.5% CTR), Search 11.7%, Channel pages 3.1%, **Related Shorts 0.3% (4 views)**, End screens 1 view | 90 days to 5 Dec | studio_90d.md |
| Shorts → long-form | ~25K Shorts views sent **4 views** to long-forms, even though 44 of 58 What If Shorts already had a Related video set | 90 days to 5 Dec; audit 7 Dec | AUDIT.md |
| Viewers who weren't subscribed | 97.4% of long-form views | 90 days to 5 Dec | studio_90d.md |
| Views from subscriber notifications | 0 on all of the top 5 long-forms | lifetime | studio_90d.md |
| Geography | Studio returned only one row: **United States 434 views (31.2%)**, AVD 1:36. The other ~69% isn't broken out. | 90 days to 5 Dec | studio_90d.md |
| Studio Research tab | No "your viewers' searches" data; the channel had no audience search signal | 7 Dec | studio_90d.md |
| Shorts count | 114 Shorts, 58 of them What If | 7 Dec | AUDIT.md |
| Best Short | "If the Oceans Dried Up, This Is What's Left": 1,288 views, a pure visual reveal | 28 days to 3 Dec | RUNBOOK |

### Retention at 0:30 (top long-forms by impressions, lifetime)

| Video | CTR | 0:30 | 1:00 | Avg % viewed |
|---|---|---|---|---|
| Oxygen "(The Internet Got It Wrong)" | 2.8% | **67%** (Studio: "70%, above typical") | 49% | 28.6% |
| Breathe underwater | 1.7% | 52% | 41% | 23.3% |
| Black hole | 3.1% | 50% | 29% | 25.6% |
| Earth had rings | **4.8%** | 35% | 21% | **12.8%** |
| Earth stopped spinning | 1.7% | 29% | 27% | 21.3% |

Benchmark (market.md, VidCC study of 123 videos): the median video keeps **69%** at 0:30. Only Oxygen reached it.

---

## 2. Root causes, ranked by how much they hurt

### RC1: Positioning. A crowded, generic format with no distinct angle (the biggest cause)
- "What If X?" animated science is owned by giants: What If (9M subs), Kurzgesagt (25.8M), Stargaze, xkcd What If and Zack D. Films (market.md). Several Terra Told topics copy their exact hits: "Oxygen vanished for 5 seconds" (What If did "Lost oxygen for 5 s", 15M views), Earth stopped spinning, a black hole entering the solar system (Stargaze, 4.9M), the Sun vanishing. A viewer offered both picks the version from the channel they already know.
- 71% of long-form impressions came from **Suggested**, served next to MrBeast/Mark Rober-style build videos ("I Built a Luxury Mousetrap", "I built a soda machine…") and low-grade what-if videos ("What If You and Your Crush Got Stuck in Hot Spring?"). CTR there was 2.5%, and 1.5% on the Underwater video (studio_90d.md). YouTube never worked out who the channel was for.
- The name "Terra Told" says nothing about the topic, and no host, character or point of view sets it apart from the big channels.
- **Inference:** the only edge left was execution, and it was not strong enough to beat channels with 10+ years of brand trust.

### RC2: Niche dilution in the first weeks, which gave the channel a confused topic signal
- Of the 81 uploads in 3 weeks, the topics were Bible stories (Jezebel, Lucifer, Samson, Moses, Babel, Esther, Noah, Jonah, Sodom), history (Pompeii, Black Death, Library of Alexandria, Route 66, Point Roberts), the brain and the body, AI jobs, and science. Studio lists about 30 off-niche long-forms (AUDIT.md item 6).
- **A second AI tool (Muse) was also uploading to the channel** without central control (2 Nov log), so no one owner or editorial line existed.
- The early audience, 99.5% new viewers by 31 Oct, never formed: 0 notification views and 19 subs in total by 3 Dec.
- Search terms are scattered ("noah's ark", "7 vs wild", "babylon 5", "saturn 3 ultra"). No keyword ranks, and search brings 6–12% of long-form views.
- Several off-niche videos were left public "to revisit later" (AUDIT.md). The signal was never cleaned up.
- The same Google account holds other channels (The Human Story, KikoPanda TV, Dead Unicorns). Studio kept landing on the wrong channel, and stray playlists from another channel had to be deleted (queue.md, 29 Nov and 7 Dec).

### RC3: Packaging. Generic titles and a thumbnail style that kept changing
- Most launch titles were bare "What If X?", the same words as a hundred rival videos. Long-form CTR sat at 2.4–2.6% from November to December. Market data puts the median at ~4.8% overall and 3.5% on Suggested (Koch study, market.md).
- The thumbnail style changed several times: code-drawn → robot-mascot "NO MORE SUN" → generated painterly scenes (style locked 28 Nov) → two refresh waves (3 Dec, 7 Dec). Thumbnail A/B testing wasn't available at first (Studio offered only title tests in early Nov). By the time it was, most videos had already burned their first-impression window.
- **Honest note on claim-style titles:** the evidence is about **retention, not CTR**. Oxygen's claim title has the best hold (67–70% at 0:30), but its CTR (2.8%) is average. "(Lungs Won't Cut It)" got only 1.7%. The best CTRs went to plain concrete hooks: Rings 4.8%, "Years Feel Shorter (2% Rule)" 5.5%, "Never Slept… (The Rats All Died)" 5.0%. The last two come from fewer than 100 impressions. The original plain "What If Oxygen Vanished for 5 Seconds?" (_sbddMxfFTU) had **5.3% viewed**, against 28.6% for the claim-style rebuild. Same topic, so what moved retention was the build and the promise.
- Packaging and opening didn't match: Rings had the best CTR and the worst hold (35% at 0:30, 12.8% viewed). The title promised something the first 30 s didn't deliver (AUDIT.md item 3). YouTube reads high CTR with low view duration as clickbait.

### RC4: Hooks and retention. Viewers left in the first 30 seconds
- Four of the five top videos were below the 69% median at 0:30; Earth stopped spinning kept 29%. Average % viewed was 25.3% channel-wide, and long-form retention was "mostly 2–5%" in October.
- Early videos opened with title cards and slow spoken intros. The RUNBOOK rules banning that (no title card, stakes in the first line, a pattern change every 2–3 s) were only added on **3 Dec**, after ~50 long-forms were already live.
- Shorts lost ~50–62% of viewers to swipe-away, also blamed on slow spoken intros (RUNBOOK rule 1).
- Studio flagged dips in the Underwater, Sun and Gravity videos.
- **Inference:** scripts were written as tours of consequences ("then this, then this") rather than a single question held open to the end. Off-niche narrative videos held better despite tiny samples: Moses 64% viewed, Babel 54%, Lucifer 45%, against 13–29% for most What-Ifs. That points to **story and mystery structure** beating a list of consequences.

### RC5: Production style. A different look every episode and no consistent brand
- The RUNBOOK required that each episode "must not look like the previous episode": Ember Topo, Neon Observatory, cut-paper, risograph, copperplate, ukiyo-e, claymation, stained glass, watercolour, cyanotype, pulp poster, and more. Each was impressive, but there was **no recognisable house style**. Kurzgesagt's fixed palette is a large part of its brand recall (market.md).
- Visuals were coded canvas/WebGL animation. The rivals that win this format use polished CGI (Stargaze "Simulation") or very strong illustration (Kurzgesagt). One episode (black hole, 4 Nov) had to be rebuilt because its frames were flat icons on empty space.
- Production was heavy and fragile: ~2–3 h of compute per episode, renders lost to sandbox resets (ep21 relaunched 4 times), a stale TTS cache that put narration out of sync with visuals (ep21, 9 Dec), duplicate uploads (1-n9X9nkVdQ, 2k79-wRT27c), and the Studio video picker breaking for days, which left Shorts unlinked.
- Most episodes ran 5–7 min, below the 8-minute mid-roll threshold the growth plan targeted for revenue.

### RC6: Cadence. Volume first, then too much and too uneven
- 81 uploads in 3 weeks flooded the channel before any format was proven. The 27 Oct growth plan recommended 1–2 long-forms a week; the owner chose **daily** on 3 Nov.
- The daily pipeline couldn't keep up: ep11 **stalled 6–24 Nov across ~20 runs with no output** (RUNBOOK lessons). Then came a burst of roughly daily episodes from 25 Nov to 4 Dec, then 3 a week from 3 Dec. The result was a gap of nearly 3 weeks followed by a flood. That is the worst of both.
- YouTube says growth "is not correlated with time between uploads" (market.md). Rivals win at 0.3 to 0.5 uploads a week: xkcd's median is 1.6M views, Stargaze's 582K. Cadence bought nothing.

### RC7: The Shorts strategy. Reach that never converted
- Shorts brought 90–95% of all views, but ~25K Shorts views in 90 days produced **4 long-form views and 3 long-form subscribers**. The Related-video link was set on most Shorts but nobody tapped it. Before 7 Dec there was no on-screen or spoken call to action, and Shorts weren't cut as trailers for a specific long-form moment.
- Shorts audiences are a different population (YouTube itself warns Shorts-only viewers may never click a 10-minute video). Shorts views don't count toward the 4,000 watch-hour bar, and their RPM is 3–14% of long-form (growth-plan.md).
- 114 Shorts, half of them off the What If topic, also blurred the channel's signal.

### RC8: Audience geography. Mostly unknown, possibly not tier-1
- The only geography Studio returned for long-form was United States 31.2%. The rest (~69%) wasn't broken out, so the tier-1 share is **unknown**. The suggested-from list includes non-English videos (e.g. an Indonesian "WABAH YANG…" source on the Earth spin video), which hints at mixed geography. **Inference only.**
- Shorts geography was never pulled. **Gap:** we never measured whether the 25K Shorts views came from high-RPM countries.

### RC9: Perception of AI content. A risk, with no direct evidence
- Narration was synthetic TTS (local Kokoro), and descriptions say "Narration is synthetic (text-to-speech)". Thumbnails use AI-generated backgrounds (from 28 Nov). Video visuals are code-drawn. "Altered content" was set to No.
- Early descriptions claimed "no AI-generated images" while the thumbnails were AI-generated. That was corrected on 4 Dec, but it was a trust risk.
- **No comment or sentiment data was collected**, so there is no evidence viewers rejected it. Still, a synthetic voice is a common drop-off trigger in the first seconds, and a high-volume faceless channel with a TTS voice fits the "mass-produced" pattern YouTube's inauthentic-content policy targets. **Inference:** a weak, generic TTS voice probably fed the 0:00–0:30 drop. It is untested.

### RC10: Process. Fixes came late and the feedback loop was slow
- Core packaging and hook rules (RUNBOOK growth fixes 1–11) were written 3–7 Dec, two months in. Retitles were applied to videos whose impression window had already closed. There was no weekly review of each video's 0:30 retention and CTR before making the next one.
- Each long-form was effectively one shot: YouTube tests a new video on a small Browse/Suggested audience, and 2.4% CTR plus an early drop ended each test at 4–190 views (RUNBOOK rule 6).

---

## 3. What worked (keep these)
1. **A claim or myth-busting title paid off in the first line.** Oxygen "(The Internet Got It Wrong)": 67–70% at 0:30, flagged by Studio as "above typical", the most views from Suggested, and now the channel trailer.
2. **One visual reveal per Short.** The oceans-dried-up Short (1,288 views) was a pure visual payoff.
3. **Concrete numbers and stakes in titles** got the best CTRs: Rings 4.8%, "2% Rule" 5.5%, "The Rats All Died" 5.0%, Superstorm 3.5%, Gravity doubled 3.7%, Sun "Minute by Minute" 3.8%. "Minute by minute" also matches the Infographics Show formula (market.md).
4. **Longer, structured episodes held more minutes.** Sun 9:44 had 2:43 AVD (28%); Oxygen 9:04 had 2:35. Both beat the 5-minute videos on absolute watch time.
5. **Story and mystery structure held viewers** (Moses 64%, Babel 54%, Wow! signal 44%, 3am demon 40%), though the samples are tiny.
6. **The tools are proven:** Test & Compare with 3 thumbnails (it picks the winner on watch-time share), series playlists, and a featured video or trailer for new visitors.
7. **Demand-proven topic research** (market.md section 2): pick topics that already have rival proof of 1M+ views, with a fresh angle, instead of guessing.
8. **A quality bar with a contact-sheet QA gate** caught weak visuals before publishing (the black hole rebuild).

---

## 4. Rules for the new channel (each one traced to a root cause)

| # | Rule | Fixes |
|---|---|---|
| 1 | **One narrow niche with a distinct angle we can own** that the 10M-sub channels don't already dominate. Write a one-line positioning statement ("X for Y, told as Z") before making any video. Avoid head-to-head clones of existing hits. | RC1 |
| 2 | **Zero off-niche uploads, ever.** One channel, one owner: no second tool or assistant posting. Give the new channel its own Brand Account and don't put it with the other channels on [owner-account]. | RC2 |
| 3 | **A channel name and banner that say the topic in 2 seconds.** | RC1 |
| 4 | **Validate before launch:** script and package 3 pilot episodes, and check each title and thumbnail against the top 10 rival thumbnails at 160 px. Publish only if it would plausibly win the click. | RC3, RC10 |
| 5 | **Titles:** a specific noun + a number or stake + a claim or curiosity gap, under 60 characters, with the searched phrase near the front. No bare "What If X?". Thumbnail text (2–4 words) adds to the title and never repeats it. | RC3 |
| 6 | **The title promise is paid off by 0:05.** The first frame is the thumbnail image. Narration starts at 0:00. No logo, title card or "in this video". A pattern change every 2–3 s for the first 30 s. **Target ≥65% retained at 0:30.** Any video under 50% gets its opening re-cut before the next video is made. | RC4 |
| 7 | **Structure scripts as one central question or mystery held open to the end** (story arc and open loops), not a list of consequences. | RC4 |
| 8 | **Lock one house visual style** (palette, character or mascot, typography, thumbnail template) for the whole channel. Change it only on A/B evidence. | RC5, RC3 |
| 9 | **Long-forms of 8–12 min** where the topic carries it (mid-roll eligible), never padded. | RC5 |
| 10 | **Cadence ceiling: 1–2 long-forms a week, held steady.** No bursts or gaps. Keep a buffer of 2 finished episodes before launch and always 2 in hand. | RC6 |
| 11 | **Shorts are trailers, not a separate channel.** At most 2–3 per long-form, each cut from that long-form's best moment, ending on an open question with an on-screen "FULL VIDEO ↑" card, a spoken call to action, and the Related video set on publish. Never upload a standalone off-topic Short. Track Shorts → long-form views weekly; if fewer than ~1% of Shorts viewers move to long-form after 4 weeks, cut Shorts back. | RC7 |
| 12 | **Write for tier-1 viewers** (US, UK, CA, AU): no region-only references, metric + imperial units. Check Studio Geography for **both** long-form and Shorts monthly. If tier-1 falls below ~60%, adjust topics and posting time. | RC8 |
| 13 | **AI transparency and voice quality:** use the highest-quality natural voice available (or a human voice), test the first 10 s for drop-off, set the "altered or synthetic content" disclosure correctly, never claim "no AI" if any asset is AI-made, and make every video clearly original work (research, sources, original script), never mass-produced. Read comments weekly for "AI voice / AI slop" mentions. | RC9 |
| 14 | **A 3-thumbnail Test & Compare on every long-form from day 1.** Don't retitle mid-test. Make every packaging decision within the first 48–72 h of a video, while its impression test is still live. | RC3, RC10 |
| 15 | **Weekly review loop (non-negotiable):** for each video, log CTR by traffic source, 0:30 retention, AVD, Shorts → long-form views, and geography in one tracker. The next script and package must apply what last week's numbers said. | RC10 |
| 16 | **Topics from demand proof:** each topic needs a rival video with 1M+ views on the premise (or a news peg) **and** a fresh angle. Keep a dedupe list. | RC1 |
| 17 | **Robust production:** finish renders before the slot, verify narration and visual sync in QA, one upload per video (check Studio for duplicates first), and contact-sheet every long-form and Short. | RC5 |
| 18 | **Monetisation clock:** YPP needs 4,000 long-form watch hours (Shorts don't count). The growth plan notes YouTube's 10 Aug 2026 announcement that the bar doubles to 8,000 hours from 1 Feb 2027; re-verify this on YouTube's own page before planning around it. Every long-form must be built to be the breakout. | RC6, RC7 |

---

## 5. Open gaps (not established from the files)
- The tier-1 vs other split for long-form (only the US 31.2% is known) and any geography for Shorts.
- Comment or sentiment data on AI voice and visuals: none collected.
- The A/B results of the 3 Dec and 7 Dec retitles, which are not in yet (due ~10–21 Dec 2026). I found no CTR review result in the workspace.
- Per-Short metrics beyond the single best Short. The 25K Shorts views over 90 days is the audit's rounded figure.
- Whether the early channel had any YPP-relevant watch hours outside the 90-day window (long-form was 24.1 h in 90 days).
