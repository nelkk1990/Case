# 26 — Why new long-form channels fail: the failure side, and a pre-launch failure checklist for The Soft Heist

*Written Sat 12 Dec 2026 (AEDT). Read first so nothing is repeated: `06` (Terra Told post-mortem), `18` (ops/launch plan), `20a` (retention), `22b` (packaging), `22c` (growth/launch), `22e` (policy), plus `01` (algorithm). This file covers only the **failure side**: why new long-form channels (especially faceless, AI-voiced) get near-zero impressions or stall at 100–1,000 views, how creators diagnosed and fixed it, and what our plan should change.*

**Evidence grades (same scale as 22c):**
- **Strong** = YouTube Help page / YouTube Blog / a YouTube staffer's on-record statement read today, or a large study with a stated method and a within-channel comparison.
- **Moderate** = a large observational dataset (vendor), or a staffer statement seen only via a secondary report.
- **Weak** = single creator case, Reddit post, small sample, or vendor claim without method.
- **[I]** = my inference.
- **(excerpt)** = seen only in a search excerpt, page not opened.

---

## 0. Read this first (the answer in 12 lines)

1. **A new channel's first videos are tested by topic match, not by a "subscriber pool".** With zero history, YouTube matches what it understands the video is *about* to viewers' topical preferences, shows it to some of them, and "if we don't [find interested viewers], then maybe that video just won't get more impressions" (Beaupré, Creator Insider, 1 Sep 2026, transcript 31:47–32:45). There is no fixed-size "test pool" that YouTube publishes; the "seed audience / waves" idea is creator folklore built on top of this (Strong for the mechanism; the folklore is Weak).
2. **Near-zero impressions (<100 in 48 h) and stalling at a few hundred views are two different failures.** The first is "the system doesn't know who this is for, or isn't allowed to show it"; the second is "it was shown and strangers didn't choose it / didn't stay". Diagnose which before touching anything (§2, §6).
3. **The commonest killer we found in real cases is audience mismatch in Suggested, not the thumbnail.** Terra Told: 71% of long-form impressions came from Suggested at 2.5% CTR, next to MrBeast build videos. A 2026 faceless Reddit case: 16,000 impressions at 0.5% CTR, placed next to MCU clips and trailers. Same signature: lots of impressions, wrong neighbours, CTR under 1–2.5%. (Weak individually; consistent with Strong official guidance that Suggested is "about the viewer, not the channel".)
4. **Low CTR is the gate; low AVD caps the ceiling.** YouTube's only published CTR range: half of channels/videos sit at **2–10%** (Help 7628154). It names the clickbait signature as "high CTR but low average view duration and lower than expected impressions". Good CTR + AVD can still plateau if the topic pool is small (Help 16767369). (Strong)
5. **Shorts don't algorithmically harm long-form (YouTube, Strong), but they rarely convert, and on a new channel they can teach the system the wrong viewer.** Terra Told: 25K Shorts views → 4 long-form views. Faceless Reddit case: 37K Shorts views → 14 long-form views (0.05%). Established-channel studies show no average penalty (OverseerOS 37 channels: 0.999–1.02×), but those are *established* long-form channels adding Shorts, not new channels starting Shorts-first. (Conflict noted, §4.)
6. **External traffic is neither poison nor rocket fuel.** Officially, each surface learns mostly from its own traffic: low-retention clicks from Reddit/social "won't really mess with your recs" (Ritchie, YouTube Blog Mar 2024; X Feb 2025). The benefit is indirect: logged-in viewers who watch add the video to their watch history; webview clicks (not logged in) don't (Ritchie, LinkedIn Sep 2025). (Strong)
7. **Deleting, privating or re-uploading flops hurts, not helps.** Deleting removes the channel's connection to everyone who watched (Beaupré, X, Mar 2024); re-uploading the same video "YouTube might consider... as spam" (Ritchie, YouTube Blog Apr 2024). (Strong)
8. **Repackaging is a weak rescue.** On average, a manual title change after upload ran 3.4% (day 1) to 10.8% (after day 3) *behind* untouched videos; 3+ retitles flopped 29.8% vs 13.8% (TubeAI, 4,680 measured changes, Moderate, correlational). Test & Compare outcomes are a coin flip (original kept 45%) and don't turn a weak premise into a breakout (TubeAI, 460 tests, Moderate). YouTube's own rule: change packaging only when CTR is low **and** impressions are lower than usual; "don't change what's working" (Help 16559651, Strong).
9. **The first 48 h are a signal, not a verdict.** Typical videos get 72% of their first week by 48 h; *breakouts* only ~56% by 48 h and 37% by 24 h; ~23% of breakouts started at or below their channel's normal day-1 pace (TubeAI, 321K uploads, Moderate). Beaupré: "we're not going to decide just based on the first hour or first 1,000 people" (Strong).
10. **A new account is not "sandboxed" (YouTube says), but it is feature-limited.** Without phone verification a channel can't upload anything over 15 minutes or set custom thumbnails; without advanced features there's no Test & Compare, chapters or Related video on Shorts (Help 171664, 9890437, Strong). Our whole format is 14–18 min, so phone verification is a hard launch gate, not a nice-to-have.
11. **YouTube says it actively reserves top-of-Home slots for new channels** (Ritchie on Threads, via KDCC, Aug 2026, Moderate) and has "special pathways for new videos" (Goodrow 2021, excerpt). So being *shown* is rarely the hard part for a well-labelled video; being *chosen* by strangers is.
12. **Plan changes:** 9 marked changes in §8. The biggest: add an eligibility check and an audience-match (Suggested-neighbourhood) check to the 72 h rules; tighten repackaging to Test & Compare + at most one manual change; hold Shorts until the long-form engine is proven; make phone verification a G2 hard gate; and resolve the variety-vs-coherence tension by varying structure, never the viewer.

---

## 1. First-party statements (YouTube Help, Creator Insider, Beaupré, Ritchie)

### 1.1 How a new channel gets its first impressions

| Statement | Source | Grade |
|---|---|---|
| "When a new channel publishes for the first time, there are zero viewers who have that channel in their history… we have parts of the system that don't depend on an individual viewer's history… we'll look at things like the user's topical preferences and what we understand about what this video is about… And if we don't [find interested viewers], then maybe that video just won't get more impressions." YouTube tracks "how many videos have a chance". | Beaupré, Creator Insider 1 Sep 2026, transcript 31:47–33:18 (`web/downloads/YouTube Algorithm 2026 - What Creators Need to Know transcript.md`); https://www.youtube.com/watch?v=rHLjxrbXmmY | Strong |
| 2023 version: "a team that is specifically focused on… identify[ing] audiences for creators that are just getting started… The title, the description… we'll show that video to those viewers and see which of them react." | Beaupré, Creator Insider 25 May 2023, https://www.youtube.com/watch?v=67TkpHKv9tE (excerpt) | Strong (excerpt) |
| The Discovery team prioritises "a slot or two at the top of home page recommendations" so new channels' videos can find an audience faster. | Rene Ritchie on Threads (https://www.threads.com/@reneritchie/post/DbXUP-glBwj), reported with screenshot by KDCC, 7 Aug 2026: https://blog.kdcc.social/youtube-home-page-recommendations-new-channels | Moderate (secondary) |
| "Special pathways" for new videos so they can get picked up. | Cristos Goodrow, Creator Insider Sep 2021, via Tubefilter https://www.tubefilter.com/2021/09/15/youtube-creator-insider-recommendation-algorithm-faqs/ (excerpt) | Moderate (old, excerpt) |
| New Gmail/brand-new account: "As long as your channel does not violate any community guidelines, then the reach should not be limited. However, your videos may not be recommended to as many people until you start to get viewers." | YouTube Help Community reply (Product Expert, not staff), 5 Oct 2026, https://support.google.com/youtube/thread/471008065 | Weak–Moderate |
| Critical mass: "When new viewers discover one of your videos, having a substantial library of other high-quality content allows them to delve deeper… signals to the algorithm that your content is valuable." | Help 16559651 https://support.google.com/youtube/answer/16559651 (read today) | Strong |

**What there is no first-party evidence for:** a fixed-size "test audience", a requirement to "warm up" a new account, or that subscribers are tested first. Beaupré 2026 explicitly says "even in the first hour, videos are reaching people who've never watched the channel before" (4:28). The Reddit belief that "new videos on channels with few subs don't get pushed for days… first portion of time is for subs only" (r/NewTubers, Nov 2026) **contradicts** this. Grade the folklore Weak.

### 1.2 What kills distribution, per YouTube

| Killer | What YouTube says | Source | Grade |
|---|---|---|---|
| **Low CTR** | Half of channels/videos are 2–10%. New videos/channels (<1 week) and videos with <100 views "can see an even wider range". Don't judge CTR "immediately after uploading"; don't act on small changes. | Help 7628154 https://support.google.com/youtube/answer/7628154 (read today) | Strong |
| **Clickbait (high CTR, low AVD)** | "You can tell if your thumbnail is clickbait if it's getting high CTR but low average view duration and lower than expected Impressions." | Help 7628154 | Strong |
| **Good CTR + AVD but low impressions** | Competition (ranked against all other videos the viewer could watch), small/obscure topic pools that run out, or highly contested topics; early CTR is inflated by loyal viewers and falls as reach widens. | Help 7628154; Help 16767369 https://support.google.com/youtube/answer/16767369 (read today); Help 16559651 "Factors affecting video impressions" | Strong |
| **Eligibility** | "Not all videos are eligible to be recommended." A video "not suitable for a broad audience according to our Community Guidelines… can limit the number of impressions". | Help 141805; Help 7628154 | Strong |
| **Viewers repeatedly declining** | "Long-term channel performance can be affected… if a particular viewer consistently stops watching videos from a channel when they are recommended." A single flop doesn't penalise the channel. | Help 16559651; Help 141805 | Strong |
| **Audience mismatch** | "You don't want your videos to be shown to the wrong viewers such that they won't engage and it'll hurt your performance; we don't want to be showing the wrong videos to the wrong viewers either." Suggested connects videos by *shared viewers*, not topic (2026, 30:21). | Beaupré, Creator Insider Feb 2024 (transcript https://pickscribe.com/v/wrIlifWnKDs/, read today); Beaupré 2026 | Strong |
| **Topic switch** | "When you do switch topics, they could have very different audiences and very different view potentials" (21:57). "Changes in topic, editing style, thumbnail design, on-screen talent, upload cadence… or video length can impact audience interest." | Beaupré 2026; Help 15086271 "Watchtime drop tips" https://support.google.com/youtube/answer/15086271 (excerpt) | Strong |
| **Off-topic videos** | Off-topic is not penalised, but "your current audience may not be into it so it might take longer to find audiences that are". Max growth = "make sure everyone who loved your last video gets another similar or follow-on video". | Ritchie, YouTube Blog 25 Jul 2024 https://blog.youtube/creator-and-artist-stories/renes-top-five-july-25-2024 (excerpt); Beaupré Feb 2024 (don't delete off-topic hits) | Strong |
| **Deleting / privating** | "Don't delete videos unless you have a very, very good reason. When you delete a video, you delete your channel's connection to the audience that watched that video… keep your videos public or unlist them if you must." Creator Insider 2025: deleting or privating "removes it from the watch history of the viewer, and watch history is a factor used in determining future recommendations." | Beaupré on X, 23 Mar 2024, via Search Engine Journal https://www.searchenginejournal.com/youtube-warns-channels-against-deleting-videos/512126; Creator Insider on X https://x.com/YouTubeInsider/status/1965206973185663248 (via Veri, excerpt) | Strong |
| **Re-uploading a flop** | "YouTube might consider that as spam, and your channel could get flagged for spamming… make a new video… an improved version or different concept." | Ritchie, YouTube Blog 18 Apr 2024 https://blog.youtube/culture-and-trends/renes-top-five-on-youtube-april-18-2024-edition/ (excerpt) | Strong |
| **Metadata changes** | Changing title/thumbnail shifts performance because viewers react differently; "recommended when a video has a lower CTR and is receiving fewer impressions than usual. If these adjustments do not improve performance, it may indicate that the video's topic appeals to a smaller audience." | Help 16559651 (read today) | Strong |
| **Shorts** | Separate systems; "Shorts performance doesn't negatively impact long form Video recommendations"; cross-format viewing "is not common behavior"; experimenting with formats "will not inherently confuse the algorithm". | Help 11914225; Help 16559651; YouTube Blog 6 May 2025 (via `01`) | Strong |
| **Unchecking notifications / embeds** | Beaupré "wouldn't advise" turning off subscriber notifications; Home weights Home-context behaviour, and embed/ad/link behaviour only "if predictive". | Beaupré 2026, 33:39–35:43 | Strong |

### 1.3 The one clean diagnostic YouTube recommends (and why we can't use it at launch)

Ritchie and Beaupré both recommend checking **CTR and AVD from the Subscriptions feed only** (Browse features → Subscriptions): "absolutely no algorithm there", so a drop there means content/packaging, not targeting (Ritchie, YouTube Blog 2 Nov 2023, excerpt; Beaupré 2026 35:45–36:45). **[I]** A brand-new channel has no subscribers, so this control doesn't exist until roughly 100+ subscribers. Until then, the nearest control is **CTR and 0:30 retention by traffic source** (Browse vs Suggested vs Search), plus the **"Content suggesting this video"** report (§2.3).

---

## 2. Documented cases: what the culprit was, and what fixed it

Grades: each is Weak alone (self-reported, survivorship, one channel). The value is the recurring *pattern*.

| # | Case | Symptom | Culprit metric | What they did / result | Source |
|---|---|---|---|---|---|
| C1 | **Terra Told (ours)**, Oct–Dec 2026, faceless AI-voiced science | 19,139 long-form impressions in 90 days, 1,391 views, 3 subs | **CTR 2.6%** overall, 2.5% on Suggested (71% of impressions), served next to MrBeast-style build videos; 0:30 retention 29–67% | Retitles came after the impression window; no recovery measured yet | `06` §1–2 |
| C2 | **Faceless "power-scaling" channel**, r/NewTubers, Nov 2026 | Long-forms: 3,900 → 26 → few dozen → 1,700 → 5,900 → 16,000 impressions; CTR 0.5–1.0% | **Audience mismatch in Suggested**: ~90% of impressions from Suggested, next to "MCU clips, trailers and reaction mashups"; 54% gone by 0:33 on the first video | Cut a 25 s "how scoring works" segment from 10 published videos (Studio editor); tried 4 thumbnail styles, all ~same CTR; moved toward head-to-head/ranking format. 37K Shorts views → 14 long-form views; subs from Shorts "barely watch the long ones". Unresolved at time of post. | https://www.reddit.com/r/NewTubers/comments/1xw3yho/ (read today) |
| C3 | **Anime commentary channel**, r/NewTubers, Nov 2026 | V1 2,000 views / 17,000 impressions; V2 550; V3 2 views; V4 7 impressions in 32 h, zero Browse/Suggested; whole channel flatlined | Not diagnosed in thread. **[I]** Pattern fits "first test was broad; follow-ups not matched to the same viewers" (topic/packaging drift) | No fix reported; commenters split between "lottery" and "no demand" | https://www.reddit.com/r/NewTubers/comments/1xrgktg/ (read today) |
| C4 | **Faceless channel**, X thread, Nov 2026 | Impressions 26,000/day (Oct) → 2,300/day (mid-Nov) | **Per-video CTR 1–3%** in week 1 on new uploads; one old viral video kept the *channel average* CTR looking fine | Lesson: read CTR per new video in its first 7 days, never the channel average | https://x.com/nightshift_al/status/2127077955222266255 (excerpt) |
| C5 | **AI horror narration**, r/aitubers, Dec 2026 | 11 videos, 1–10 views each; one with 4.7K impressions | CTR 3.8% (OK), **AVD 2 min on a 40-min video** (~5%) | Advice: fix the drop, shorten to 10–12 min so strangers can finish; stop pushing Shorts viewers to long-form | https://reddit.com/r/aitubers/comments/1y9shqw/ (excerpt) |
| C6 | **Generic creator**, r/youtubers, Nov 2026 | "Getting clicks, then dying" | **0:30 retention 32%** | Cut intro/logo; show the title's result in the first 5 s; move best example from minute 9 to minute 1; re-hook before each section. (Reported fix; no numbers after.) | https://www.reddit.com/r/youtubers/comments/1ygjmqy/ (excerpt) |
| C7 | **New business channel** (Cindy Bidar), Mar–Apr 2026 | Video 1: <100 views on day 1 | Seeded by an email list (44 subs; <200 clicks total). Then 87.8% (10,500) of views from YouTube recommendations; CTR 6.5%, AVD ~5 min | Video 2 had *better* CTR (6.6%) and AVD (6:54) but ~1,000 views: topic pool, not quality | https://cindybidar.com/how-to-get-youtube-to-recommend-your-videos (read today) |
| C8 | **Established channels, "good CTR + good retention, low impressions"** (r/PartneredYoutube Feb 2026: 9.7% CTR, 47% retention; r/SmallYoutubers Jul 2026: 9–10.5% CTR, ~43%) | Impressions stall | Neither CTR nor AVD; YouTube's "reaching a smaller audience" note. Matches Help 16767369: small/contested topic pool | No fix; consistent with "topic appeals to a smaller audience" | https://www.reddit.com/r/PartneredYoutube/comments/1raiwbp/ ; https://www.reddit.com/r/SmallYoutubers/comments/1v7wqk5/ (excerpts) |
| C9 | **Small aviation channel** (consultant case), Feb 2026 | ~1,000 views/video for 3 years | Packaging made the plane the subject; re-edit + repackage made it about the pilot | Next upload 27K in 24 h, 689K in 13 days (vendor-reported, survivorship) | https://www.jamiewhiffen.co.uk/start-getting-views/how-one-call-turned-1-000-views-into-689-000 (excerpt) |
| C10 | **Slow-burn hit**, r/PartneredYoutube, Nov 2026 | Video sat ~1,500 views for a month, then went viral | Nothing changed; recommendation found the audience late | "Packaging is 50% of the game" | https://www.reddit.com/r/PartneredYoutube/comments/1y8kv7t (excerpt) |

**Pattern across cases [I]:**
- **Impressions were never zero for long** on channels with a clear topic; the failures were mostly **shown-but-not-chosen** (C1, C2, C4) or **chosen-but-left** (C5, C6).
- The **worst signature** is C1/C2: a big Suggested test next to off-niche videos at ≤1–2.5% CTR. Thumbnail redesigns didn't move it (C2 tried four styles). What moves it is the *topic and entity match* that decides **which** videos YouTube places ours beside.
- **Channel averages hide per-video failure** (C4). Judge each new video by its own first-week CTR by source.
- **A better video can still get fewer views** (C7 video 2, C8): topic pool size is a real ceiling. Our topic gate (demand proof) is the counter.

### 2.1 Diagnosis flow these cases support
1. **Impressions <100 at 48 h?** → not tested. Check eligibility (§6 item F1–F3), then topic legibility (F4).
2. **Impressions ≥500, CTR <2%?** → open *Content suggesting this video*. Wrong neighbours → **audience mismatch** (F6). Right neighbours → **packaging** (F7).
3. **CTR fine, 0:30 <55%?** → promise/opening mismatch (F8).
4. **CTR and 0:30 fine, impressions plateau?** → topic pool/competition (F10). Don't repackage; make the next video on a bigger premise.

---

## 3. Benchmarks: is this video dying? (first 48 h → 7 d)

| Metric | Healthy | Borderline | Dying | Evidence (grade) |
|---|---|---|---|---|
| **Impressions at 48 h** (new channel) | ≥1,000 | 100–1,000 | <100 | No official number. Cases C2/C3 show first tests from 26 to 17,000. vidIQ: the median first long-form gets ~180 views in 30 days (`22c` §2.1). Thresholds are **[I]** (Weak) |
| **CTR, overall, judged after ≥1,000 impressions** | ≥4% | 2–4% | <2% | YouTube: half of videos 2–10% (Strong). Koch 13-channel review: median 4.8% overall, Suggested 3.5%, Home 5.8% (`06`, Weak–Moderate). Terra Told failed at 2.4–2.6% |
| **CTR on Suggested** | ≥3.5% | 2.5–3.5% | <2.5% | Koch (Weak–Moderate); our C1/C2 failures were 0.5–2.5% |
| **0:30 retention** | ≥65% (top third ≥80%) | 55–65% | <55% (and <50% = fix now) | VidCC median 69%, top third 84%, ρ=0.83 with average retention (`20a`, Moderate) |
| **Avg % viewed, 14–18 min** | ≥30% | 22–30% | <20% | `18` D6; C5 failed at ~5% (Weak) |
| **High CTR + low 0:30** | — | — | CTR ≥6% with 0:30 <50% | YouTube's own clickbait signature (Strong) |
| **Suggested neighbourhood** (top 10 "suggesting" videos in our topic world) | ≥6/10 | 3–5/10 | ≤2/10 | **[I]** from C1/C2 + Beaupré "shared viewers" (Weak) |
| **Share of first-week views by 48 h** | (low share is fine) | — | — | Typical videos 72–74% by 48 h; breakouts ~56% (TubeAI, Moderate). A slow start is not a verdict |
| **Day-1 views vs own median** (after ~10 videos) | ≥1.25× | 0.5–1.25× | <0.5× (72% flop rate) | TubeAI 217K uploads: <0.5× → 71.9% flopped, 2.1% broke out; ≥2× → 80.1% broke out (Moderate) |

**Conflict:** YouTube says don't decide from the first hour/day (Strong); TubeAI shows day-1 ratio is strongly predictive (Moderate). **Resolution [I]:** read at 24–72 h to *diagnose*, act only on clear mismatch/eligibility issues; verdicts at 7 d and 28 d (keeps `22c` CHANGE 9).

---

## 4. Do Shorts-first channels harm long-form reach? (both sides)

**Evidence that it doesn't (algorithmically):**
- YouTube: separate systems; no evidence of harm; formats don't "confuse" the algorithm (Strong; Help 11914225, 16559651).
- OverseerOS, 37 established channels, 5 long-forms before vs after first Short, age-adjusted: **1.021×**; 22 channels with 10/10: **0.999×** (11 up, 11 down). https://www.overseeros.com/blog/do-youtube-shorts-hurt-long-form-views (read today). Moderate, but **established channels** (median 290K views/long-form).
- OverseerOS same-day test (808 channels): Shorts on the same day as a long-form → 1.00× under strict matching (excerpt, Moderate).
- TubeAI (84,712 channels 10K–1M subs): heavy Shorts posters grew subs ~2× faster with no loss of long-form views vs own baseline (excerpt, Moderate, correlational).

**Evidence that it does (or doesn't help) in practice:**
- **Conversion near zero:** Terra Told 0.02% (4 of ~25K); faceless C2 0.05% (14 of 37K), and Shorts subs "barely watch the long ones". Kapwing's faceless channel: 58 Shorts + 2 long-forms to reach 1K subs (Weak).
- **Same OverseerOS study, against itself:** the high-coverage subset showed **0.754×**, and heavy adopters (6+ Shorts) did worse (0.913×, 42.9% improved) than light adopters (1–2 Shorts: 1.384×) (Moderate, small n).
- **AIR, 18K channels:** Shorts help subs in fitness/food/business/education; long-only channels lead in **science/tech** and entertainment; >55% Shorts thins long-form (`01`, Moderate, vendor).
- **arXiv 2402.18208** (250 creators >100K subs): mean long-form views fell after first Short (Wilcoxon p=0.011), effect largest for very big channels (excerpt, Moderate, pre-2025).
- **Mechanism (first-party, applied [I]):** YouTube learns *per viewer* which formats they want (Beaupré 26:15). A Shorts-acquired subscriber who keeps skipping our long-forms on Home is exactly the "viewer [who] consistently stops watching videos from a channel when they are recommended" (Help 16559651). That doesn't penalise the channel for others, but it dilutes our Subscriptions-feed control metric and our "returning viewer" signal.

**Verdict:** no evidence of an algorithmic penalty; strong evidence of **non-conversion** and of **audience-pool pollution on a new channel whose first signals come from Shorts**. The safe order for a long-form channel is long-form first, Shorts as trailers once the long-form engine works. (Overall: Moderate.)

---

## 5. Seeding tactics for new long-form channels (2025–26) and what external traffic does

### 5.1 What external traffic does to recommendations (official)
- **Ritchie, YouTube Blog, Mar 2024:** a flood of external clicks that bounce "won't really mess with your recs", because "traffic sources on YouTube tend to be informed by the data generated by that same source". https://blog.youtube/culture-and-trends/renes-top-five-on-youtube-march-7-2024-edition (excerpt). Strong.
- **Ritchie, X, 19 Feb 2025:** "Traffic sources primarily affect the same traffic source… Browse > Home Page… will look at watch time for the video when it's clicked on from the Home Page, not from external sources, Sub feed, etc." Via SEJ https://www.searchenginejournal.com/does-google-traffic-affect-youtube-recommendations-what-to-know/540280. Strong.
- **Ritchie, LinkedIn, Sep 2025:** but **watch history** matters: a click inside a social app's web view usually isn't logged in, so the video never enters that person's history, and "watch history is something that does influence recommendations". https://www.linkedin.com/posts/reneritchie_does-sharing-a-youtube-video-on-socialhurt-activity-7368458526827892736-7Tnb (read today). Strong.
- **Beaupré 2026:** embed/ad/link-from-a-friend behaviour is weighted for Home only if it predicts Home behaviour (34:03–34:43). Strong.
- **YouTube 2020 (Creator Insider via Social Media Today):** "if your video starts getting more external traffic, it can certainly kick-off the process of getting your video recommended… once your video is showing up in suggested or on the home page, our systems are going to learn from how viewers engage with it" there. Strong (older).

**Reconciled [I]:** External traffic can *start* a co-watch graph (logged-in, on-topic viewers who watch our video then other fraud docs give Suggested a connection), but it can't *carry* a video whose on-platform CTR/retention is weak, and off-topic external viewers add nothing. The quality of who comes matters, not the count.

### 5.2 What actually worked (2025–26 cases and studies)
| Tactic | Evidence | Grade | Use for us |
|---|---|---|---|
| **A clear, demanded premise + strong packaging** (the "seed" is YouTube's own new-channel slots) | C7: <200 email clicks, then 87.8% of 10.5K views from recommendations; Ritchie Home slots; 22c (best of first 10 = early, named case) | Moderate | Already the core of 18/22b/22c |
| **Email list / newsletter** | C7 (tiny effect on views, but logged-in desktop/app clicks enter watch history) | Weak | Keep Kit newsletter; link to the plain youtube.com/watch URL so mobile opens the app [I] |
| **Reddit post in a fitting community** | Primal Space 2018 (1M in a week); Rocketwheel 2025 (most views from Reddit, "banned countless times") | Weak, mostly pre-2025 | **Not for us:** r/Scams bans channel promotion and AI posts; Hark won't post (`18` §4.7) |
| **Telegram/meme pages sharing** | Zoomer Historian 2025 | Weak | No |
| **Playlists** | Metricool: playlists ~5% of views; a 500-sub channel saw playlist views at 0.1% | Weak–Moderate | Session tool, not a growth engine; keep for binge path |
| **End screens/cards** | Metricool: together "well under a tenth of a percent of all views"; vendor benchmark 2–8% element CTR, ~1.5–2× with a verbal CTA | Weak–Moderate | Keep spoken bridge; don't expect reach from it |
| **Community posts** | Posts tab available with no sub minimum; posts can show to non-subscribers who recently watched; polls get most interaction (vendors) | Strong (feature) / Weak (effect) | Keep, low expectation |
| **Collaborations feature** | YouTube aims to recommend to every participant's audience (Help 16554898, `22c`) | Strong (feature) / Weak (effect) | After video 10 (22c CHANGE 7) |
| **Paid promo on a new channel** | C2: "brought views but nothing lasting" | Weak | Not in plan (owner prefers free) |
| **Shorts as seeding** | §4: near-zero conversion | Moderate | Trailers only, later (§8 CHANGE 4) |

---

## 6. PRE-LAUNCH FAILURE CHECKLIST (mapped onto The Soft Heist plan)

Each item: **symptom → metric → threshold → fix**, then **where it sits in our plan** and its **status** (✅ covered / ⚠ partly / ❌ gap). Plan refs are `18` D-rules and sections, `22c` CHANGEs.

### A. Eligibility and setup (zero-impression killers)

| # | Failure | Symptom | Metric | Threshold | Fix | Our plan | Status |
|---|---|---|---|---|---|---|---|
| F1 | **Channel not phone-verified** | Can't upload >15 min; no custom thumbnail (auto-frame thumbnails crater CTR) | Feature eligibility in Studio | Any long-form >15:00 | Phone-verify before the first upload; our 14–18 min format is impossible without it | `18` §3.2 lists it, not as a gate | ⚠ → make it a **G2 hard gate** (CHANGE 6) |
| F2 | **No advanced features** | No Test & Compare, no chapters, no Related video on Shorts, no clickable links | Feature eligibility | Not granted by G2 | ID verification on day 0; if refused, launch anyway with the best single package and rely on manual repackaging rules | `18` R6 | ✅ |
| F3 | **Video not eligible for broad recommendation** (age-restricted, Community-Guidelines limited, copyright-blocked, made-for-kids, still processing HD) | Impressions <100 at 48 h with Browse/Suggested ≈ 0 | Studio checks + impressions by source | <100 impressions at 48 h | Run the eligibility checklist *before* any packaging change: restrictions panel, copyright, audience setting, HD processed, no "limited" CG notice; fix or appeal | `18` D15 covers claims/age restriction but not as the first step for low impressions | ❌ → **new D0** (CHANGE 1) |
| F4 | **Topic not legible to the cold-start matcher** | Impressions trickle (<500 at 72 h) on a video whose topic should have demand | Impressions; Search terms report | <500 at 72 h | Named case/brand and plain-words mechanism in first 40 title characters, first description line and first spoken sentence; chapters named as questions | `18` D5, §4.1; `22c` CHANGE 9 | ✅ |
| F5 | **Thin library at the moment of discovery** | A stranger who liked E1 has nothing to binge; returning-viewer share stays ~0 | Views per unique viewer; end-screen CTR | <1.1 views/viewer after week 2 [I] | 3-episode season in week 1, one series playlist, spoken bridges | `22c` CHANGE 1 | ✅ |

### B. Shown but not chosen (CTR failures)

| # | Failure | Symptom | Metric | Threshold | Fix | Our plan | Status |
|---|---|---|---|---|---|---|---|
| F6 | **Audience mismatch in Suggested** (Terra Told's and C2's killer) | Big impressions, tiny CTR; "suggesting" list full of off-niche videos | Suggested CTR + top-10 "Content suggesting this video" | Suggested CTR <2.5% at ≥1,000 impressions **and** ≤2/10 suggesting videos in our topic world | Don't redesign the thumbnail first. Re-anchor the entities: match title/description/spoken intro to the named case as the big existing videos phrase it; end screens to our on-topic videos; next episode picked from a case with a large on-topic neighbourhood (WSJ/fern/Coffeezilla-type coverage) | `18` §4.2 strategy exists, but no rule measures it | ❌ → **new D19** (CHANGE 2) |
| F7 | **Packaging loses the click with the right viewers** | Right neighbours, low CTR | CTR by source | <2% overall or <3% Browse at ≥1,000 impressions | Test & Compare from publish with 3 genuinely different premises (object / number / twist); never 3 colour variants | `18` D3; `22b` §4.4 | ✅ (threshold tightened, CHANGE 3) |
| F8 | **Premise too small** (the "good CTR, good AVD, no impressions" plateau) | CTR ≥5%, 0:30 ≥65%, impressions flat by day 3 | Impressions growth day 3→7 | <20% growth with healthy CTR/retention [I] | Leave packaging alone (YouTube: "don't change what's working"); log as small-pool topic; next slot goes to a bigger named case | `18` topic gate demand proof | ⚠ → add to D5 logic (CHANGE 1) |
| F9 | **Channel-average blindness** | One good video hides that each new video is failing | Per-video week-1 CTR by source | Any new video below thresholds while the channel average looks fine | KPI sheet reads per-video, per-source only | `18` §2.2 is per-video | ✅ |

### C. Chosen but left (retention failures)

| # | Failure | Symptom | Metric | Threshold | Fix | Our plan | Status |
|---|---|---|---|---|---|---|---|
| F10 | **Opening breaks the promise** | Drop at 0:05–0:30 | 0:30 retention; first-5-s drop | <55% (fix now if <50%); 5-s loss >13% | Pay off the title by 0:05; frame 1 = thumbnail object; trim with the Studio editor (keeps video ID) | `18` D1/D2; `20a` §6.1 | ✅ |
| F11 | **Clickbait signature** | High CTR, low hold, impressions fall | CTR vs 0:30 | CTR ≥6% and 0:30 <50% | Make packaging literal | `18` D4 | ✅ |
| F12 | **Mid-video sag / padding** | AVD low for length | Avg % viewed at 7 d | <25% ×3 videos | Re-hook cadence; shorten next episode | `18` D6; `20a` | ✅ |
| F13 | **AI-voice rejection** | Early drop with a clean hook; "AI voice/slop" comments | 0:30 + comments | ≥3 comments/week or ≥5% | Blind voice test; never hide AI | `18` D13; `13` | ✅ |
| F14 | **Unsatisfying ending** (survey-weighted "valued watch time") | Last-10% drop, low likes ratio | Last-tenth loss; likes/dislikes | >8 pts last tenth | Payoff delivered; no tease endings | `20a` §0 #4, Gate 5 | ✅ |

### D. Self-inflicted channel-level failures

| # | Failure | Symptom | Metric | Threshold | Fix | Our plan | Status |
|---|---|---|---|---|---|---|---|
| F15 | **Repackaging thrash** | Repeated retitles of a weak video | Count of manual packaging changes | >1 manual change per video, or any manual change after day 3 except the single 28-day bump | Test & Compare from publish; at most one manual change, made in the first 24–72 h; one 28-day repackage max | `18` D3/D8 allow more | ⚠ → CHANGE 3 |
| F16 | **Deleting, privating or re-uploading flops** | — | — | Any | Never. Unlist only for legal/factual reasons (D14) | `22c` bans re-uploads; deletion not addressed | ⚠ → CHANGE 5 |
| F17 | **Topic drift / viewer drift** | Each pillar pulls a different viewer; returning viewers stay ~0 | Returning-viewer share; Suggested neighbourhood by pillar | Pillar with ≤2/10 on-topic suggesting videos over 3 episodes | Vary structure, title frame and thumbnail layout (policy), keep the **viewer** constant (growth) | `18` R2 + `22c` D18 push variety; no coherence guard | ⚠ → CHANGE 7 |
| F18 | **Shorts teach the wrong viewer** | Shorts subs ≫ long-form subs; Shorts→long-form <0.3% | Subs by format; Shorts→long-form | Shorts-sourced subs > long-form-sourced subs after 4 weeks, or <0.3% conversion | Hold Shorts until the long-form engine is proven; trailer-only | `18` §4.3, D10/D11; `22c` CHANGE 8 | ⚠ → CHANGE 4 |
| F19 | **Low-quality external traffic in the averages** | AVD looks terrible because of bounce-y external/embedded views | AVD by traffic source | — | Judge Browse/Suggested/Search separately; external is diagnostic noise | `18` §2.2 lists source split | ✅ (made explicit in CHANGE 8) |
| F20 | **Self-traffic from our own browsers** [I] | Inflated views/odd AVD from repeated logged-in watch-page loads by Hark's browser tasks | — | Any | Read data in Studio and via APIs; don't open public watch pages repeatedly from the channel account; never "test" by watching | Not addressed | ❌ → CHANGE 8 (Weak, hygiene) |
| F21 | **Quitting at the normal small number** | First videos at 100–300 views read as failure | Views at 30 d vs vidIQ medians | First long-form median ~180 views at 30 d is normal | Judge rates (CTR, 0:30, neighbourhood), not totals, until video 20 | `18` §3.6; `22c` §2.1 | ✅ |
| F22 | **Over-publishing / stacking** | Earlier video starved | Same-day / <48 h gaps | <48 h | Already fixed | `22c` CHANGE 2–3 | ✅ |

---

## 7. Conflicts between sources (stated plainly)

1. **"First 48 hours decide everything" vs "don't judge early".** YouTube (Strong) vs TubeAI day-1 predictiveness (Moderate). Both true at different levels: day 1 predicts *most* outcomes, but about a quarter of breakouts start slow. → Diagnose early, judge at 7/28 d.
2. **"Repackage underperformers" vs data on repackaging.** YouTube recommends changing packaging when CTR *and* impressions are low (Strong); creator cases claim big rescues (C9, Weak); TubeAI's population data says the average manual change does nothing or slightly worse, and repeated changes mark losers (Moderate). → Allow one early change and Test & Compare; don't count on rescues.
3. **Shorts harmless vs Shorts harmful.** YouTube and established-channel studies: no penalty. New-channel cases and AIR (science/tech): no conversion, worse long-form. Both can be true because the samples differ (established vs new; general vs tech). → Long-form first.
4. **External traffic "kicks off" recs (YouTube 2020) vs "doesn't affect recs" (Ritchie 2024–25).** Consistent if read as: external clicks can create co-watch/history links but are not themselves a ranking signal for Home/Suggested.
5. **Variety for policy (22e, 22c D18) vs coherence for growth (Ritchie Jul 2024; Beaupré topic switches).** Resolved in CHANGE 7: vary structure and packaging; never vary the target viewer.
6. **Test pool folklore vs Beaupré.** Folklore says subscribers first then strangers in waves; Beaupré says strangers from the first hour and per-audience learning. We follow Beaupré.

---

## 8. Changes our plan needs (marked for `18`; nothing edited in `18` itself)

Format: **[CHANGE n]** what to change | why | grade.

**[CHANGE 1] Add D0 "eligibility first" and split D5.**
- **D0 (new):** if a long-form has <100 impressions at 48 h, before any packaging edit check: restrictions/age-restriction, copyright claim, Community-Guidelines "limited" status, audience setting (not made for kids), HD processing done, visibility public, ad-suitability icon. Fix or appeal first; log.
- **D5 (revise):** <500 impressions at 72 h → topic-legibility fix (as now). **New D5b:** CTR ≥5% and 0:30 ≥65% but impressions grow <20% from day 3 to day 7 → *don't touch packaging*; log a "small pool" topic and push the next slot to a bigger named case.
- Why: Help 7628154 and 141805 (eligibility limits impressions), Help 16559651 ("don't change what's working"; "topic appeals to a smaller audience"). **Strong.**

**[CHANGE 2] Add D19 "audience-match check" at 72 h and 7 d.**
- Pull the top 10 "Content suggesting this video" for every long-form. Count how many are in our topic world (scam, fraud, hacker, breach, true-crime-finance docs).
- **≤2/10 and Suggested CTR <2.5% at ≥1,000 Suggested impressions** → audience mismatch: re-anchor entities in title, description line 1 and spoken line 1 to how the big existing videos on that case name it; point end screens only at on-topic episodes; do **not** start a thumbnail redesign as the first response.
- Three consecutive mismatches → review the slate's case choice (cases with no large on-topic video neighbourhood get deprioritised).
- Log into `ops/kpi-videos.csv` as `suggest_ontopic_10`.
- Why: Terra Told (`06` RC1), C2, Beaupré "shared viewers" + "wrong viewers". **Moderate** (official mechanism, Weak cases, threshold [I]).

**[CHANGE 3] Tighten repackaging (D3, D8).**
- Test & Compare (3 genuinely different premises) runs from the moment of publish on every long-form, as `18` already says; let it finish.
- **At most one manual packaging change per video before day 28**, and only inside the first 72 h, only if CTR <2% at ≥1,000 impressions **and** 0:30 ≥55% (i.e., the video holds people but isn't chosen). A video failing both gets no repackage; its lesson goes into the next video.
- Keep D8's single 28-day "second bump" but label its expected value as low (Weak evidence).
- Never more than 2 packaging changes in a video's life.
- Why: TubeAI (retitles after day 3 −10.8%; 3+ retitles flop 29.8%); Test & Compare is a coin flip that picks the better option but doesn't rescue a premise; YouTube's own change rule. **Moderate.**

**[CHANGE 4] Hold Shorts until the long-form engine is proven.**
- `22c` slots the first trailer Short on Fri 22 Jan (day 6). **Change to:** no Shorts until **≥3 long-forms each have ≥1,000 impressions with median CTR ≥3% and median 0:30 ≥60%**, and never before E6 (earliest ~week 3).
- Then trailer-only, ≤30% cap, Related video set, as `18` §4.3.
- **Add D10c:** if subscribers gained from Shorts exceed those from long-form over 28 days **and** long-form returning-viewer share isn't rising, pause Shorts for 4 weeks.
- Why: Terra Told 0.02% and C2 0.05% conversion; Shorts subs don't watch long-form (C2); AIR (tech niche) and OverseerOS heavy-adopter softness; per-viewer learning means early Shorts subs can dilute our cleanest long-form signals. YouTube says no algorithmic harm, so this is about audience quality, not penalty. **Moderate.**

**[CHANGE 5] Never delete, private or re-upload a flop.**
- Add to `18` §1.1 principles: a published long-form stays public. The only exits are D14 legal/factual (unlist or edit with the Studio editor) and D15 policy.
- Why: Beaupré (deleting cuts the audience connection), Creator Insider (watch history), Ritchie (re-uploads can be treated as spam). **Strong.**

**[CHANGE 6] Make phone verification (and the ID-verification attempt) a G2 hard gate.**
- G2 (Wed 13 Jan) fails if the channel is not phone-verified: our episodes are 14–18 min, and unverified channels can't upload over 15 min or set custom thumbnails.
- Verify **during** channel setup (14–18 Dec), not at G2, so any problem surfaces with weeks to spare.
- Why: Help 171664, 9722880, 9890437. **Strong.**

**[CHANGE 7] Variety without viewer drift (amends `22c` D18).**
- D18's 6-axis variety audit stays, but **"pillar/scam mechanism" is a variety axis only within the same target viewer** (adults worried about fraud/hacks). Add a 7th check: **audience coherence**, the median `suggest_ontopic_10` per pillar over its last 3 episodes. A pillar at ≤3/10 is re-framed (case choice, title entities) before its next slot; if it fails twice more, its share drops to the `18` floor (1 per 8).
- Watch the **hacker-history pillar** in particular [I]: it may pull a younger, gaming-adjacent Suggested neighbourhood (cf. C2's MCU-clip neighbourhood).
- Why: Ritchie (Jul 2024: follow-on videos for the same viewers = fastest growth); Beaupré (topic switches = different audiences); 22e (sameness of substance is the policy risk, not sameness of viewer). **Moderate.**

**[CHANGE 8] Measurement hygiene.**
- (a) Judge every long-form on **per-source** CTR/AVD (Browse, Suggested, Search separately). Exclude External/Shorts-feed/Embedded from decision metrics (Ritchie: sources learn from their own traffic). **Strong.**
- (b) Once the channel has ≥100 subscribers, add YouTube's recommended control: **Subscriptions-feed CTR and AVD** per video. A video underperforming there too = content/packaging; fine there but weak elsewhere = targeting/neighbourhood. **Strong** (Ritchie/Beaupré).
- (c) **[I]** Hark's browser tasks read Studio and the APIs, never repeatedly load our public watch pages while signed in as the channel, and never "test" a video by watching it. **Weak/hygiene.**
- (d) Newsletter/off-site links use the standard `youtube.com/watch?v=` URL (opens the app, so viewers watch logged in and the video enters their watch history), not an embed (Ritchie, Sep 2025). **Moderate.**

**[CHANGE 9] An early-warning tripwire before video 20 (adds to `18` §3.6).**
- If **E1–E6 each get <500 impressions in their first 7 days** (after D0 eligibility passes), that's a topic-understanding/demand failure, not packaging. Pause the slate after E6, re-run the topic gate on the next 6 cases (bigger named cases, stronger on-topic neighbourhoods), and rewrite the About text and channel keywords for topic legibility.
- If impressions are healthy but **median CTR <2% across E1–E6 with ≤2/10 on-topic suggesting videos**, that's an audience-mismatch failure: apply D19 across the board before E7.
- Why: the two big failure modes in §2 are separable by E6 at ~2 videos/week. Waiting to video 20 (Terra Told waited two months) costs ~7 weeks. **Moderate** (the logic) / [I] (the thresholds).

**No change (evidence supports the current plan):**
- Topic gate with demand proof (`18`, `22b`, `22c` CHANGE 4): C7/C8 show topic pool is a ceiling. ✅
- 3-episode season and ≥48 h spacing (`22c`): consistent with "critical mass" (Help 16559651). ✅
- Reddit listen-only (`18` §4.7): Reddit seeding cases are mostly pre-2025 and our target subs ban it. ✅
- Judge at 7/28 d (`22c` CHANGE 9). ✅

---

## 9. Gaps and caveats

- **No first-party number exists** for a "healthy" impression count, CTR or retention for a *new* channel. Every threshold in §3/§6 is a practitioner number or my inference, calibrated to Terra Told and the cases. Revisit at video 20.
- **The Reddit/X cases are self-reported** (no Studio screenshots verified by me; C2 is the most detailed). None is in our exact niche.
- **TubeAI and OverseerOS** are vendor datasets of mostly *established* channels; their findings on repackaging and Shorts may not transfer to a channel with no baseline.
- **Ritchie's Home-slot statement** was read via a secondary site's screenshot; the Threads post itself wasn't opened.
- **Search-excerpt-only items:** Ritchie Jul 2024 and Apr 2024 blog Q&As; Creator Insider X post on deleting; Beaupré 2023; Goodrow 2021; arXiv 2402.18208; TubeAI 84K-channel Shorts study; Help 15086271; C4–C6, C8–C10.
- **No data on AI-voice suppression in recommendations.** YouTube says AI-made videos "can be recommended as broadly" (Help 16089387, via `01`). Reports of faceless channels losing reach (Hollywood Reporter Jun 2026; The Next Web Jun 2026; Real Engineering Aug 2026, excerpts) are anecdotal and mix monetisation with distribution. Treat AI voice as a **viewer-behaviour** risk (0:30, comments, surveys), which `18` D13 already watches.

## Sources (opened today unless marked excerpt)

**Official / first-party**
- Beaupré & Ritchie, Creator Insider, 1 Sep 2026: https://www.youtube.com/watch?v=rHLjxrbXmmY (transcript in `web/downloads/`)
- Beaupré & Ritchie, "Creator Myths Busted", Feb 2024: https://www.youtube.com/watch?v=wrIlifWnKDs (transcript https://pickscribe.com/v/wrIlifWnKDs/)
- Beaupré, Creator Insider May 2023: https://www.youtube.com/watch?v=67TkpHKv9tE (excerpt)
- YouTube Help 16559651 (recommendations good to know): https://support.google.com/youtube/answer/16559651
- YouTube Help 16767369 (decoding CTR & impressions): https://support.google.com/youtube/answer/16767369
- YouTube Help 7628154 (impressions & CTR FAQ): https://support.google.com/youtube/answer/7628154
- YouTube Help 141805 (performance FAQ): https://support.google.com/youtube/answer/141805 (excerpt today; read in `01`)
- YouTube Help 15086271 (watch-time drop tips): https://support.google.com/youtube/answer/15086271 (excerpt)
- YouTube Help 171664 / 9722880 / 9890437 / 9891124 (verification and feature access): https://support.google.com/youtube/answer/171664 ; https://support.google.com/youtube/answer/9722880 ; https://support.google.com/youtube/answer/9890437 (excerpts)
- Ritchie, YouTube Blog: Mar 2024 (external traffic) https://blog.youtube/culture-and-trends/renes-top-five-on-youtube-march-7-2024-edition ; Mar 2024 (algorithm never gives up) https://blog.youtube/creator-and-artist-stories/renes-top-five-on-youtube-march-7-2024-edition ; Apr 2024 (re-uploads as spam) https://blog.youtube/culture-and-trends/renes-top-five-on-youtube-april-18-2024-edition/ ; Jun 2024 https://blog.youtube/creator-and-artist-stories/renes-top-five-june-28-2024 ; Jul 2024 (off-topic) https://blog.youtube/creator-and-artist-stories/renes-top-five-july-25-2024 (all excerpts)
- Ritchie on X, 19 Feb 2025, via SEJ: https://www.searchenginejournal.com/does-google-traffic-affect-youtube-recommendations-what-to-know/540280 (excerpt)
- Ritchie on LinkedIn, Sep 2025: https://www.linkedin.com/posts/reneritchie_does-sharing-a-youtube-video-on-socialhurt-activity-7368458526827892736-7Tnb
- Ritchie on Threads (new-channel Home slots), via KDCC: https://blog.kdcc.social/youtube-home-page-recommendations-new-channels
- Beaupré on X (don't delete), via SEJ: https://www.searchenginejournal.com/youtube-warns-channels-against-deleting-videos/512126 (excerpt)
- YouTube 2020 Q&A via Social Media Today: https://www.socialmediatoday.com/news/youtube-answers-common-questions-on-video-discovery-and-distribution/588415/ (excerpt)
- Goodrow 2021 via Tubefilter: https://www.tubefilter.com/2021/09/15/youtube-creator-insider-recommendation-algorithm-faqs/ (excerpt)

**Studies (vendor / academic)**
- TubeAI, title changes (572K videos): https://tubeai.app/blog/youtube-thumbnails/change-youtube-title-after-uploading
- TubeAI, first-week view curve (321K uploads): https://tubeai.app/blog/youtube-algorithm/how-long-youtube-video-views
- TubeAI, 460 Test & Compare runs: https://tubeai.app/blog/youtube-thumbnails/youtube-thumbnail-ab-test
- TubeAI, thumbnail swaps (7,418): https://tubeai.app/blog/youtube-thumbnails/does-changing-thumbnail-increase-views (excerpt)
- TubeAI, Shorts and growth (84,712 channels): https://tubeai.app/blog/youtube-growth/do-youtube-shorts-help-grow-your-channel (excerpt)
- OverseerOS, Shorts vs long-form (37 channels): https://www.overseeros.com/blog/do-youtube-shorts-hurt-long-form-views
- OverseerOS, same-day Shorts (808 channels): https://www.overseeros.com/blog/post-youtube-shorts-and-long-videos-same-day (excerpt)
- arXiv 2402.18208, Shorts effect on long-form: https://arxiv.org/pdf/2402.18208 (excerpt)
- AIR Media-Tech, 18K channels: https://air.io/en/audience-growth/do-youtube-shorts-help-your-long-form-videos-grow-data-from-18000-channels (via `01`)
- Metricool 2026 (playlists, end screens): https://metricool.com/how-to-grow-on-youtube (excerpt)
- VidCC 30-second study: https://vidcc.com/research/first-30-seconds-decide-retention (via `20a`)

**Cases**
- C2: https://www.reddit.com/r/NewTubers/comments/1xw3yho/
- C3: https://www.reddit.com/r/NewTubers/comments/1xrgktg/
- C4: https://x.com/nightshift_al/status/2127077955222266255 (excerpt)
- C5: https://reddit.com/r/aitubers/comments/1y9shqw/ (excerpt)
- C6: https://www.reddit.com/r/youtubers/comments/1ygjmqy/ (excerpt)
- C7: https://cindybidar.com/how-to-get-youtube-to-recommend-your-videos
- C8: https://www.reddit.com/r/PartneredYoutube/comments/1raiwbp/ ; https://www.reddit.com/r/SmallYoutubers/comments/1v7wqk5/ (excerpts)
- C9: https://www.jamiewhiffen.co.uk/start-getting-views/how-one-call-turned-1-000-views-into-689-000 (excerpt)
- C10: https://www.reddit.com/r/PartneredYoutube/comments/1y8kv7t (excerpt)
- Primal Space (Reddit seed, 2018): https://www.netinfluencer.com/the-invisible-storyteller-how-primal-space-ewan-cunningham-makes-mesmerizing-animated-documentaries-on-youtube/ (excerpt)
- Terra Told: `research/06-terra-told-postmortem.md`
