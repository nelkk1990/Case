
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
