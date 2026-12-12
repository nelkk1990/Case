# 15 — Channel name: research, candidates, checks, recommendation

*Researched and written 11 Dec 2026 (AEDT). Builds on `07-competitors.md` (name warning: 100+ near-empty "Scam ___" channels) and `10-production-style.md` ("Case File" look: investigation desk, red Loss Counter, amber Red Flag pins, cyan money-flow maps). The owner's name appears nowhere. Anything marked **[judgment]** is my recommendation, not a sourced fact.*

**How the checks were run (11 Dec 2026):**
- **YouTube handle:** `curl https://www.youtube.com/@Handle`. A 404 means no channel currently answers to that handle. **It does not guarantee the handle can be claimed**, because YouTube can reserve handles from hidden or deleted channels ("YouTube reserves the right to change, reclaim, or remove a handle at any time", [YouTube Help 11585688](https://support.google.com/youtube/answer/11585688)). Confirm it while signed in at youtube.com/handle. Handles are 3–30 characters, are not case-sensitive, and must be unused (same page).
- **Same/similar channel names:** YouTube search with the Channels filter, parsed from `ytInitialData`.
- **.com:** Verisign RDAP (`https://rdap.verisign.com/com/v1/domain/NAME.com`). 404 means not registered. 200 means registered. Price and premium status were not checked.
- **US trademark:** USPTO's live search API (`tmsearch.uspto.gov`), word-mark phrase match, live and dead marks. **Class 41** (entertainment, video production) is the class that matters for us.
- **X:** `api.fxtwitter.com/<handle>` (returns the profile if it exists). **TikTok:** profile page `statusCode` (10221 = not found, 0 = exists).
- **Not checked:** **Instagram** (login wall, no reliable signal) and **IP Australia** (search page is JavaScript-only, so curl gets nothing). Both are listed as to-dos in §6.
- Raw outputs and scripts: `work/names/` (results.txt, names*.txt, yts.py, tm.py, social.sh).

---

## 1. How the top documentary channels name themselves

| Channel | Name pattern | What it does for them | Lesson for us |
|---|---|---|---|
| **fern** (5.76M, `07`) | One abstract word, no topic | Ownable and short, but it carries no search meaning. It only works once the videos have made it famous | Too risky for a launch. We need a name that hints at the subject on day one |
| **Coffeezilla** (4.79M) | Host persona plus pun | The brand is the presenter | Doesn't fit: we're faceless and the owner stays anonymous |
| **Blackfiles** (469K) | Mood word + format word ("Files") | Instantly signals dark documentary | "Files" is now the most overused suffix in our niche (Scam Files, Federal Files, Cold Brew Files, File X…) |
| **Cold Brew Files** (4.26K, breakout) | Quirky/cosy phrase + "Files" | The odd phrase sticks; one hit carried it | A distinctive two-word image beats a descriptive label |
| **Barely Sociable** (1.38M) | Ironic personality phrase | Memorable, conversational, not tied to a topic | A *phrase* with a twist is easier to remember than a keyword |
| **MagnatesMedia** | Topic word + alliteration | Says what it covers (business magnates) | Topic-plus-sound works, but "Magnates" stays broad enough to grow |
| **Wendover Productions** | Place-style proper noun | Neutral, TV-like, ages well | Sounds like a studio. Good credibility, weak curiosity |
| **Darknet Diaries** (podcast/YouTube) | Topic + format + alliteration | Very searchable, says exactly what it is, still feels like a show | Proof that a 2-word "subject + frame" name can become a premium brand |
| **ColdFusion / Crumb / Caser** | Coined or short single words | Short and brandable; give no topic signal | Works best with a strong visual identity, which we have ("Case File") |

**Naming rules we adopted [judgment, drawn from the table and `07`]:**
1. **Two words, one image, with a twist.** The pairing should create tension ("soft" + "heist"), not just describe.
2. **Don't use "Scam", "Files", "Exposed", "Explained", "Autopsy" or "Stories".** They are saturated and signal a low-effort channel (`07` §7, §265).
3. **Cover all tech deception**: scams, fraud, breaches, social-engineering hacks and insider theft. It should not be scam-only.
4. **Pass the say-aloud test:** "Tonight on ___" should sound like a TV or streaming series, with no spelling questions.
5. **Victim-dignity framing.** Our audience (50+ tier-1) shouldn't feel the name calls victims foolish ("Duped", "Gullible" and similar are out).
6. **Handle 15 characters or fewer, no hyphens or numbers.** The handle should match the .com and the X/TikTok handles.
7. **No live class-41 trademark on the dominant word**, and no existing media property in our space with the same name.

---

## 2. The 40 candidates (first-pass screen)

Handle = `@Name` on YouTube (404 = nobody answers). .com = RDAP status. "Taken" includes channels found by the handle probe.

| # | Name | YT handle | .com | First-pass verdict |
|---|---|---|---|---|
| 1 | **The Soft Heist** | @TheSoftHeist free, @SoftHeist free | free (both) | **Shortlist** |
| 2 | **Ruse Desk** | free | free | **Shortlist** |
| 3 | **Pretext Desk** | free | free | **Shortlist** |
| 4 | **Loss Forensics** | free | free | **Shortlist** |
| 5 | **Ghost Payee** | free | free | **Shortlist** |
| 6 | **The Last Transfer** | free (@LastTransfer taken, "funds") | free | **Shortlist** |
| 7 | **Exhibit Loss** | free | free | **Shortlist** |
| 8 | **Borrowed Trust** | free | taken | **Shortlist** |
| 9 | **Engineered Trust** | free | free | **Shortlist** |
| 10 | **Sent In Error** | free | free | **Shortlist** |
| 11 | **Spoofline** | free | free | **Shortlist** (to test) |
| 12 | **Confidence Ledger** | free | free | **Shortlist** (to test) |
| 13 | Pretext | free (likely reserved) | taken | Cut: live US class-41 mark "PRETEXT" (Reg. serial 85676750); a cyber-deception newsletter is also called "Pretext" |
| 14 | Exhibit Zero | free | taken | Cut: 2 YouTube channels already named Exhibit Zero (1.83K and 5.95K subs) |
| 15 | Under False Pretenses | free | free | Cut: "False Pretenses" channel @FalsePretensesTV (7.73K subs); too long |
| 16 | The Loss Counter | taken ("The Loss Counter") | free | Cut: a channel of that exact name exists. Keep it as our on-screen device only |
| 17 | Red Flag Desk | taken ("Red Flag Desk", 13 subs) | taken | Cut |
| 18 | The Deception Desk | taken (@TheDeceptionDesk and @DeceptionDesk) | free | Cut |
| 19 | Withdrawal Pending | taken | free | Cut |
| 20 | The Quiet Con | taken (@TheQuietCon, @QuietCon) | free | Cut |
| 21 | The Loss Ledger | taken | free | Cut |
| 22 | Cold Ledger | taken (12 subs) | taken | Cut |
| 23 | Dark Ledger | taken | taken | Cut |
| 24 | Case Ledger | taken | taken | Cut |
| 25 | False Front | taken (30 subs) | taken | Cut |
| 26 | Red Flag Room | taken (88 subs) | free | Cut |
| 27 | The Lure | taken | taken | Cut: also generic |
| 28 | Trust Fall | taken | taken | Cut |
| 29 | The Mark | taken (688 subs) | taken | Cut |
| 30 | Misdirect | taken | taken | Cut |
| 31 | Lookalike | taken | taken | Cut |
| 32 | Spoofed | taken | taken | Cut |
| 33 | The Tell | taken ("The Tell Podcast") | taken | Cut |
| 34 | Wire Recall | free | free | Cut: banking jargon, and "Recall Wire" channel exists |
| 35 | Payee Unknown | free | free | Cut: narrow, reads like an error message |
| 36 | Duped Desk | free | free | Cut: "duped" blames the victim (rule 5) |
| 37 | The Long Con Desk | free | free | Cut: clunky to say aloud |
| 38 | Phantom Caller | taken | taken | Cut |
| 39 | Breach of Trust | free | taken | Cut: common legal phrase, unsearchable |
| 40 | Sleight | free | taken | Cut: one-word magic term, weak topic signal |

(Also probed and rejected: Trust Exploit, Counterfeit Trust, Masked Caller, Decoy Files, Smoke Screen, Hook Line, Grift Ledger, Paper Trail Desk, Trustless, Second Factor, Bad Faith, Trustline, Chain of Custody, Proof of Loss, Fraudscape, Quiet Heist, Cold Read, Amber Flag, Red Pin, Hollow Trust and others. See `work/names/results.txt`.)

---

## 3. Shortlist of 12: full checks

Legend: ✅ clear · ⚠ caution · ❌ conflict · ? unverified

| Name | YT handle | Same/similar YT channels | .com | USPTO (word mark) | X | TikTok | Other web conflicts | Verdict |
|---|---|---|---|---|---|---|---|---|
| **The Soft Heist** | ✅ @TheSoftHeist and @SoftHeist both 404 | ✅ Only "Soft Heist – Topic" (an auto-generated music artist channel, 7 subs) | ✅ thesoftheist.com and softheist.com unregistered | ✅ 0 hits for "soft heist" ("HEIST" alone has 212 marks in other classes, no class-41 "soft heist") | ✅ @thesoftheist and @softheist free? | ✅ @thesoftheist free?; ⚠ @softheist taken | ⚠ Minor: a stock-music track titled "Soft Heist"; slot-game pages mention "PG Soft Heist Stakes" | **Top pick** |
| **Ruse Desk** | ✅ 404 | ✅ No channel of that name (only "Ruse", 217 subs) | ✅ rusedesk.com free | ✅ 0 for "ruse desk". ⚠ "RUSE" alone: many marks, incl. a dead class-41 "THE RUSE" and live "VIXEN RUSE" (cl. 41) | ✅ free? | ✅ free? | ⚠ "Ruse" is also a city in Bulgaria (some search noise); a "Ruse" desk mat product | **#2** |
| **Loss Forensics** | ✅ 404 | ✅ None of that name | ✅ lossforensics.com free | ✅ 0 hits | ✅ free? | ✅ free? | ⚠ Insurance "forensics & loss consulting" firms use similar wording (DCS Forensics & Loss Consulting, LossForensic Colombia). Different field, but it reads a bit corporate | **#3** |
| Pretext Desk | ✅ 404 | ✅ None ("Lab pretext", 62 subs) | ✅ free | ✅ 0 for the compound. ❌ "PRETEXT" is a **live registered class-41 mark** (Jack Roe USA, serial 85676750) | ✅ free? | ✅ free? | ❌ "Pretext" newsletter: "How cyber deception works…" ([pretext.beehiiv.com](https://pretext.beehiiv.com/)). Same niche | Runner-up, trademark risk |
| Ghost Payee | ✅ 404 | ✅ None | ✅ free | ✅ 0 | ✅ free? | ✅ free? | ✅ Only used as a payroll-fraud term | Good but **too narrow** (payment fraud only) |
| The Last Transfer | ✅ @TheLastTransfer 404 | ❌ Several "The Last Transfer" channels (@TheLastTransferTV etc.) plus football-transfer noise | ✅ free | ✅ 0 | ❌ @thelasttransfer taken (154 followers) | ✅ free? | ❌ Search is dominated by football transfers | Cut |
| Exhibit Loss | ✅ 404 | ✅ None | ✅ free | ✅ 0 | ✅ free? | ✅ free? | ⚠ "Exhibit A/C" true-crime podcasts (Wondery) are nearby | Clean but awkward to say |
| Borrowed Trust | ✅ 404 | ✅ No results | ❌ taken | ⚠ **Live mark "BORROWED TRUST"**, published for opposition, class 35 (Tech of Eden PBC, serial 99930582) | ? | ? | — | Cut (trademark plus .com) |
| Engineered Trust | ✅ 404 | ✅ None exact | ✅ free | ⚠ Composite "PARASON ENGINEERED TRUST…" (cl. 7/35) | ✅ free? | ✅ free? | ❌ Common B2B security/marketing phrase ("Engineering Trust" podcasts, Cognizant, FXT) | Cut: not distinctive |
| Sent In Error | ✅ 404 | ⚠ Results swamped by "error" gaming channels | ✅ free | ✅ 0 | ✅ free? | ❌ taken | ⚠ Reads like a system message | Cut |
| Spoofline | ✅ 404 | ✅ None | ✅ free | ✅ 0 | ❌ taken (15 followers) | ❌ taken | ❌ Used on criminal forums for a **caller-ID spoofing line** ("VoIP mit Spoofline"), and listed as a name idea for offensive-security firms. It sounds like a spoofing *service* | Cut |
| Confidence Ledger | ✅ 404 | ⚠ "The Confident Ledger™" (1 sub; female-founder finance brand) | ✅ free | ✅ 0 | ✅ free? | ✅ free? | ❌ **"The Confidence Ledger"**: an existing narrated documentary podcast on frauds (Witspeak, Jul 2026) | Cut: direct conflict |

"free?" = the lookup returned no account. Treat it as likely free until claimed.

---

## 4. Recommendation: top 3

### 🥇 1. The Soft Heist (`@TheSoftHeist` · thesoftheist.com)
**Why it wins [judgment]:**
- **It names every story we tell.** Phishing, romance and pig-butchering scams, BEC invoice redirects, SIM swaps, voice clones, insider fraud and social-engineered breaches are all heists where nobody breaks in: the victim is persuaded to open the door. It covers *tech deception*, not just "scams".
- **It treats the victim with dignity.** "Heist" says they were *robbed by professionals*, not that they were foolish. That matches telling the story from the victim's side, which matters for the 50+ audience.
- **TV-ready.** "Tonight on The Soft Heist…" sounds like a streaming docuseries. Three syllables, no spelling questions.
- **Built-in tension.** "Soft" + "heist" is a contradiction the viewer has to resolve, the same trick as *Barely Sociable* and *Cold Brew Files*.
- **Cleanest checks of all 40:** both YouTube handles, both .coms, X, the TikTok @thesoftheist and USPTO all came back clear.
- **Fits "Case File":** a heist calls for a case desk, the Loss Counter shows the haul, and the money-flow map shows the getaway route.

**Tagline options:** "No masks. No guns. Just a message that looked real." (primary) · "Real heists. No break-in required." (short, for banner/Shorts)

**Watch-outs:** @softheist on TikTok is taken, so use @thesoftheist everywhere for consistency. Run the Instagram and IP Australia checks before announcing (§6).

### 🥈 2. Ruse Desk (`@RuseDesk` · rusedesk.com)
**Why:** "Ruse" means the deception itself, so it covers scams, hacks and frauds alike. "Desk" is literally our locked visual (the investigation desk) and sounds like a newsroom ("the fraud desk"). It's short (8 characters), clear on every channel we checked, and nothing else in media uses the name.
**Tagline:** "How the lie was built, and where it could have been caught."
**Watch-outs:** "Ruse" alone is a crowded trademark word, though nothing live in class 41 uses "Ruse Desk". There is mild search noise from Ruse, Bulgaria. It's less emotional than #1.

### 🥉 3. Loss Forensics (`@LossForensics` · lossforensics.com)
**Why:** it says exactly what we do (a forensic rebuild of how someone lost money or data) and ties directly to the red **Loss Counter**. It sounds sober and credible, which suits sourced, court-documented cases. It's clear on every channel we checked.
**Tagline:** "Every loss leaves evidence. We follow it."
**Watch-outs:** it's a little clinical and close to wording used by insurance loss consultancies (different field, no trademark found). It carries less curiosity in a feed than #1.

**Runner-up held back:** *Pretext Desk* is the most technically precise name ("pretexting" is the social-engineering term). It is clear on handles and domains but **not recommended**, because "PRETEXT" is a live registered class-41 US trademark and a cyber-deception newsletter already trades as "Pretext".

---

## 5. Channel description draft (for #1, no personal name)

> **The Soft Heist** investigates real tech and cyber deceptions: the scams, frauds, breaches and hacks where nobody broke in, because someone was talked into opening the door.
>
> Every episode rebuilds one documented case from the victim's side, step by step: the first message, the moment trust was won, where the money went, and the red flags that were there all along. We work from court filings, indictments, regulator actions and victims' own public accounts, and every source is listed in the description.
>
> No fear-mongering and no mocking the people it happened to. These crimes are run by professionals, and they work on smart people. You'll come away knowing how the heist was built and the three checks that would have stopped it.
>
> New case files every week. Cases from the US, UK, Canada, Australia and New Zealand.
>
> ⚠ This channel tells stories for awareness and education. It is not financial or legal advice. If you've been targeted, contact your bank and report it: FBI IC3 (US), Action Fraud (UK), CAFC (Canada), ReportCyber/Scamwatch (Australia).

**Swaps for the other two:** replace the first line with "**Ruse Desk** takes apart real tech and cyber deceptions, one documented case at a time…" or "**Loss Forensics** reconstructs real tech and cyber deceptions: how the trust was won, how the money moved, and the evidence left behind…". The rest of the text works unchanged.

---

## 6. Before locking the name (to-dos)
1. **Claim the handle first**: create the channel under a Google **Brand Account** (so no personal name shows), then set `@TheSoftHeist` at youtube.com/handle. A 404 today doesn't guarantee it can be claimed.
2. **Register thesoftheist.com and softheist.com** (≈US$10–15/yr each at standard pricing; not checked for premium pricing, ⚠ cost, needs approval). Free fallback: no domain yet; use the YouTube URL.
3. **Reserve @thesoftheist** on X, TikTok and Instagram the same day. Instagram couldn't be checked from the sandbox.
4. **IP Australia trademark search** for "soft heist" (not checkable by curl; needs a browser): https://search.ipaustralia.gov.au/trademarks/search/quick?q=soft%20heist . Optionally re-run the USPTO check before any spend.
5. Keep "The Loss Counter" as an on-screen device only. A channel of that name exists, so don't use it as a series title in metadata.
