# 22a — Case pipeline: 31 court-record cases, scored and ranked (The Soft Heist)

Research date: 12 Dec 2026 (AEDT). Builds on 08 (demand + 50-idea bank), 09 (legal rules) and 17 (launch dossiers: Arup, MGM, Chapman). No case here duplicates the 17 dossiers. Overlaps with the 08 bank are flagged per case.
Raw material: `work/caseb/` (DOJ release bodies `b_*.txt`, `doj1.txt`, `doj2.txt`), YouTube pulls `work/caseb/yt1.json`, `yt2.json` (script `work/caseb/yt2.py`), autocomplete `work/caseb/ac_cases.json`, scoring `work/caseb/score22a.py`.

---

## 1. Bottom line

- **31 cases** (23 from the earlier pass + 8 new: LockBit/Operation Cronos, Karim Baratov (Canada), Obinwanne Okeke (large BEC), Maxwell Ikebudu (Australia, concluded), Kevin Poulsen and Albert Gonzalez (hacker history), Kubient (AI-washing, concluded), SafeMoon).
- **Top 10 that YouTube has barely covered** (no explainer/doc on the case above ~50K views; most have nothing above 5K):
  1. UK SMS blasters (fake phone masts in car boots), 2. Zhimin Qian's 61,000 bitcoin, 3. PowerSchool / Matthew Lane, 4. Davis Lu's Eaton "kill switch", 5. Gotbit / Operation Token Mirrors (the FBI's own crypto token), 6. Michael Smith's AI-music streaming fraud, 7. Ayeni's $19.6M homebuyer closing scam, 8. LockBit / Operation Cronos, 9. NullBulge's fake AI-art tool that breached Disney's Slack, 10. Amazon "Iliad" Prime cancellation case.
- **Status corrections the earlier pass missed** (each changes how we may narrate):
  - **Linwei Ding:** the judge **acquitted him of all 7 economic-espionage counts** (20 Aug 2026); he stands convicted only of 7 trade-secret counts, sentenced to 12 months minus a day (1 Sep 2026). **Cross-appeals are live in the Ninth Circuit** (No. 26-6144; government's first brief due 14 Dec 2026). Never say "spy" or "espionage conviction".
  - **Carl Rinsch:** sentenced **30 months** (29 Jun 2026); surrender 1 Sep 2026; motion to delay surrender denied; **appeal pending in the Second Circuit** (appointed appellate counsel, Sep 2026).
  - **Malone Lam:** **pleaded guilty** (8 Sep 2026) to RICO conspiracy; status hearing 8 Dec 2026; **no sentencing date announced** as of 12 Dec 2026.
  - **Connor Moucka:** no longer "alleged": **pleaded guilty 5 Aug 2026** to 4 counts; **sentencing continued to 27 Jan 2027** (W.D. Wash. docket). Co-defendant John Binns not in US custody.
  - **Carlos Watson (Ozy):** convicted 2024, but **Trump commuted the entire sentence on 28 Mar 2025** (conviction stands); his **Second Circuit appeal is still pending**; SEC dropped its civil case (Sep 2025). Politically charged: deprioritised.
  - **Charlie Javice:** on bail pending **Second Circuit appeal**; reportedly sought a pardon (Jun 2026).
  - **Nate (Albert Saniger):** **pleaded not guilty**; criminal trial pending. Charge stage only, so rule 09-A1.3 says hold.
- **Demand ≠ supply mismatch is biggest for:** Qian (case-specific autocomplete: "bodycam", "documentary", "trial", "court"; English long-form tops out at 15K views), SMS blasters (Canadian news clip 142K; UK cases have no explainer above 200 views), PowerSchool (affected 62M students; only local-news clips).

---

## 2. Method and caveats

- **Competition:** YouTube search scraped 12 Dec 2026 (relevance + view-count sort, US/English), filtered to titles about the case; channel subscriber counts pulled from channel pages (some unavailable, shown "?"). Labels: **Open** = nothing on the case above ~5K views; **Thin** = only news clips or one small explainer (<50K); **Covered** = at least one explainer 50K–500K; **Saturated** = several videos above 500K.
- **Demand:** (a) top views on anything about the case/topic; (b) YouTube autocomplete for the case name in US/GB/AU (`ac_cases.json`; rich = 10 case-specific suggestions); (c) news peaks found while status-checking. **Google Trends was not run** for these cases (no browser session; name-level Trends for individual defendants would read near zero anyway). A GDELT news-volume pull was started but GDELT throttled after two queries (Javice 44 articles/12 months; Watson 11), so it is not used.
- **Score (0–100)** = Demand 25% + Coverage gap 25% + Hook 20% + Legal finality 15% + Sourcing/visual rights 10% + News freshness 5% (each 1–5; my judgement on the evidence below). Legal finality 5 = sentenced, no appeal found; 3 = convicted/pleaded but appeal or sentencing pending, or civil settlement without admission; 1–2 = charged/sued only.
- Views are public counts on 12 Dec 2026, not Studio data.

---

## 3. Master ranking (all 31)

Columns: Demand · Gap · Hook · Legal · Sourcing · Fresh · **Score** · YouTube coverage.

| # | Case | Dem | Gap | Hook | Legal | Src | Fresh | Score | Coverage |
|---|---|---|---|---|---|---|---|---|---|
| 1 | UK SMS blasters: fake phone masts in car boots | 3 | 5 | 5 | 5 | 4 | 5 | **88** | Open |
| 2 | Zhimin Qian: 61,000 bitcoin, Britain's biggest seizure | 5 | 4 | 5 | 4 | 3 | 5 | **88** | Thin |
| 3 | Matthew Lane: the PowerSchool breach | 3 | 5 | 5 | 5 | 4 | 4 | **87** | Open |
| 4 | Davis Lu: the Eaton "kill switch" | 3 | 5 | 5 | 5 | 4 | 2 | **85** | Open |
| 5 | Gotbit / Operation Token Mirrors | 3 | 5 | 5 | 4 | 5 | 3 | **85** | Open |
| 6 | Michael Smith: AI songs + bot streams | 3 | 4 | 5 | 5 | 4 | 5 | **83** | Thin |
| 7 | Ayeni ring: $19.6M from 231 homebuyers | 3 | 5 | 4 | 5 | 5 | 2 | **83** | Open |
| 8 | LockBit / Operation Cronos ★new | 4 | 4 | 5 | 3 | 5 | 3 | **82** | Thin |
| 9 | NullBulge: fake AI-art tool → Disney Slack | 2 | 5 | 5 | 5 | 4 | 3 | **81** | Open |
| 10 | Carl Rinsch: Netflix's $11M "White Horse" | 4 | 3 | 5 | 4 | 5 | 4 | **81** | Covered (one 100K) |
| 11 | Amazon "Iliad" / $2.5B FTC settlement | 4 | 4 | 4 | 3 | 5 | 4 | **79** | Thin (news clips) |
| 12 | Cameron Wagenius: the soldier who hacked AT&T | 2 | 5 | 4 | 5 | 4 | 4 | **78** | Open |
| 13 | Ohio "phantom hacker" laundering ring | 3 | 4 | 4 | 5 | 5 | 2 | **78** | Thin (FBI PSA) |
| 14 | Karim Baratov: Yahoo hack for FSB officers ★new (CA) | 2 | 4 | 5 | 5 | 5 | 2 | **77** | Thin (2017 news) |
| 15 | Kevin Poulsen: rigging radio phone lines for a Porsche ★new | 2 | 5 | 5 | 5 | 3 | 1 | **77** | Open |
| 16 | "Invictus Obi" Okeke: Forbes star to $11M BEC ★new | 3 | 3 | 5 | 5 | 5 | 2 | **77** | Covered (one 158K, Nov 2026) |
| 17 | Albert Gonzalez: informant behind TJX ★new | 3 | 3 | 5 | 5 | 5 | 1 | **76** | Covered (non-English 1.9M; English <60K) |
| 18 | Nate: "AI" app run by people (CHARGED ONLY) | 3 | 5 | 5 | 1 | 4 | 4 | **75** | Open |
| 19 | Kubient: AI fraud-detector CEO faked revenue ★new | 1 | 5 | 4 | 5 | 5 | 2 | **73** | Open |
| 20 | Noah Urban "King Bob": SIM swaps, 10 years | 2 | 5 | 4 | 4 | 4 | 2 | **73** | Open |
| 21 | Connor Moucka: Snowflake (sentencing 27 Jan 2027) | 3 | 4 | 4 | 3 | 4 | 5 | **73** | Thin |
| 22 | Malone Lam: $245M bitcoin heist | 5 | 1 | 5 | 3 | 5 | 4 | **73** | Saturated |
| 23 | Kentucky grandparent ring (Canadian call centres) | 3 | 4 | 3 | 5 | 4 | 2 | **72** | Thin (news) |
| 24 | Charlie Javice: Frank's fake customers | 4 | 2 | 5 | 3 | 5 | 3 | **72** | Covered |
| 25 | LabHost: phishing by subscription | 2 | 4 | 4 | 5 | 3 | 2 | **69** | Thin |
| 26 | SafeMoon: the "locked" liquidity ★new | 4 | 2 | 4 | 3 | 5 | 4 | **69** | Saturated (Coffeezilla 1.35M) |
| 27 | Ozy Media: fake YouTube exec on the Goldman call | 3 | 3 | 5 | 2 | 4 | 3 | **67** | Covered |
| 28 | Raccoon Infostealer | 1 | 5 | 3 | 5 | 4 | 1 | **66** | Open |
| 29 | Linwei Ding: Google AI secrets | 2 | 3 | 4 | 3 | 5 | 4 | **64** | Covered (233K, Nov 2026) |
| 30 | Maxwell Ikebudu: Victorian email-hijack scam ★new (AU) | 1 | 5 | 3 | 4 | 3 | 2 | **62** | Open |
| 31 | Crypto ATMs / Athena Bitcoin (ALLEGED) | 3 | 3 | 3 | 2 | 4 | 4 | **60** | Covered (TV segments) |

**Excluded (brand-unsafe):** Clapsis (evil-twin Wi-Fi; intimate-image theft incl. a minor), Pikesville, Schulte, and **Conor Fitzpatrick / BreachForums** (resentenced to 3 years in Sep 2025, but the conviction includes CSAM possession: https://www.justice.gov/opa/pr/founder-one-worlds-largest-hacker-forums-resentenced-three-years-prison). **Hushpuppi** was considered for the BEC slot and dropped: saturated (TheRichest 1.86M, BBC Africa 1.2M, several 1M+).

---

## 4. Top 10 uncovered by YouTube (production order suggestion in §6)

### 1. UK SMS blasters: the fake phone mast in the car boot — score 88, Open
- **Record:** City of London Police / DCPCU cases. Li: jury conviction 27 Mar 2026 at Inner London Crown Court, sentenced 3 Jun 2026 to 48 months (https://www.cityoflondon.police.uk/news/city-of-london/news/2026/june/man-jailed-for-role-in-sms-blaster-fraud-operation-following-city-of-london-police-investigation). Mohammed Faiyaz Iqbal, arrested in a van at Trafford Centre car park, sentenced to over 3.5 years, Sep 2026 (first UK seizure) (https://www.cityoflondon.police.uk/news/city-of-london/news/2026/september/man-sentenced-following-first-uk-seizure-of-sms-blaster-fraud-equipment-used-to------------------------spam-members-of-the-public). Theodotus Theodotou: blaster texted the officers who stopped him; 28 months suspended, 8 Dec 2026 (https://www.cityoflondon.police.uk/news/city-of-london/news/2026/december/man-sentenced-after-being-found-with-active-sms-blaster-in-his-car ; https://www.theregister.com/cyber-crime/2026/12/09/sms-blaster-operator-busted-after-phishing-texts-hit-the-cops-who-pulled-him-over/5315603). Xiong Feng Ng, Manchester, sentenced 3 Dec 2026, released on time served (https://hackread.com/uk-court-sentences-man-police-sms-blaster-car-boot).
- **Competition:** CP24 (2.44M subs) 142K views and Global News 24K, both 2025 **Toronto** arrests, news clips. Every UK-focused or explainer video is under 200 views (Hacker Lab 172; Jim Stickley 10; The Deviant Mind 53).
- **Demand:** "sms blaster" has 10 US autocomplete suggestions, but most are marketing tools (noise); the strong signal is the 142K Toronto clip plus four UK sentencings in 6 months.
- **Visuals:** City of London Police photos of seized kit (Crown copyright: check if released under OGL v3 before use; otherwise recreate). Our own motion graphics of "phone picks strongest tower".
- **Legal:** UK sentenced defendants only. Explain "fake base station" at red-flag level, with no hardware or config detail (09-A1.7). Blur any phishing URLs in texts. A Toronto/Canada angle needs a separate status check.

### 2. Zhimin Qian: 61,000 bitcoin and Britain's biggest seizure — score 88, Thin
- **Record:** Sentenced 11 Nov 2025 at Southwark Crown Court to 11 years 8 months after guilty pleas (CPS: https://www.cps.gov.uk/cps/news/two-people-imprisoned-their-key-roles-largescale-money-laundering-case). Accomplice Seng Hok Ling: 4y 11m; confiscation £5.6M (Jan 2026). **Live civil fight:** *DPP v Qian* [2026] EWHC 2509 (KB), 12 Oct 2026: Chinese law governs victims' ownership claims (https://caselaw.nationalarchives.gov.uk/ewhc/kb/2026/2509). About 16,000 victims got permission to appeal (reported Oct 2026). Costs ruling 7 Dec 2026.
- **Competition:** CNA 35K (2:40), Lume 14.9K (15:34), Hendy Halim 48K (Indonesian), Yashix 1K. **No English documentary above 15K.**
- **Demand:** strongest of the uncovered set: 10/10 autocomplete in US/GB/AU with case-specific intent ("qian zhimin bodycam", "zhimin qian documentary", "trial", "court", "arrested"). News peak Oct 2026 (the "UK could keep $5B" angle: Decrypt, The Block, Forbes).
- **Visuals:** the High Court judgment is under the National Archives' Open Justice Licence (quotable). Met Police raid/bodycam footage: Crown copyright, so check the release licence. CPS text.
- **Legal:** convicted (final). The civil recovery is ongoing, so **report it fairly; don't predict who gets the bitcoin.** Victims are Chinese investors: keep them anonymous. Don't call the 61,000 BTC "Britain's" money.
- **Overlap:** none in 08.

### 3. Matthew Lane: the PowerSchool breach — score 87, Open
- **Record:** Sentenced 14 Oct 2025: 4 years, $14.08M restitution, $25K fine; guilty pleas Jun 2025 (USAO-MA: https://www.justice.gov/usao-ma/pr/worcester-college-student-sentenced-four-years-prison-cyber-extortions ; Reuters https://www.reuters.com/legal/government/massachusetts-man-behind-powerschool-hacking-gets-4-years-prison-2025-10-14). He gave ABC News an interview before reporting to prison: "I'm so thankful I got caught" (Apr 2026, https://abcnews.com/US/addicted-hacking-young-hacker-historic-breach-speaks-1st/story?id=131855776).
- **Competition:** ABC10 13.8K, WMUR 7.8K/5.3K, WKBW 5K: **local-news clips only.** No explainer.
- **Demand:** broad affected base (DOJ: 60M students, 10M teachers); "powerschool hack" autocomplete is thin (1–3), so the episode needs a story title, not a keyword title.
- **Visuals:** DOJ text (PD). Plea/judgment documents (PD). ABC interview is ABC's copyright, so quote only, briefly, with attribution.
- **Legal:** sentenced, adult at the time (19). **Never show or describe any child's data.** PowerSchool paid a ransom (company's own statement); attribute.

### 4. Davis Lu: the Eaton "kill switch" — score 85, Open
- **Record:** Jury conviction 7 Mar 2025 (N.D. Ohio), sentenced 21 Aug 2025 to 4 years + 3 years supervised release (https://www.justice.gov/opa/pr/chinese-national-who-deployed-kill-switch-code-employers-network-sentenced-four-years-prison ; local copy `work/caseb/pr_chinese-national-who-deployed-kill-switch-code-employers-net.txt`). Code named `IsDLEnabledinAD` fired when his account was disabled on 9 Sep 2019. **No appeal found** in searches (re-check the 6th Cir docket before publishing).
- **Competition:** one 49-view video ("Cyber Crimes Untold"). YouTube search for "kill switch" is swamped by car kill-switch tutorials (ChrisFix 18.6M), so **title must carry the story** ("He Coded His Own Firing Into the System").
- **Demand:** insider-revenge is universally relatable; press pickup was very wide (PC Gamer, Ars, Register). Autocomplete for "davis lu" is noise.
- **Visuals:** DOJ text quotes; our own code-style motion graphics (show the *name* of the function only, never working code).
- **Legal:** final. DOJ calls him a "Chinese national"; nationality is irrelevant to the story, so don't lead with it.

### 5. Gotbit / Operation Token Mirrors: the FBI's own crypto token — score 85, Open
- **Record:** Gotbit founder Aleksei Andriunin pleaded guilty Mar 2025, sentenced Jun 2025 to 8 months; Gotbit forfeited ~$23M (https://www.justice.gov/usao-ma/pr/cryptocurrency-financial-services-firm-gotbit-and-founder-sentenced-market-manipulation). The sting: FBI created its own token (NexFundAI) to catch market makers offering wash trading (USAO-MA Oct 2024).
- **Competition:** max 2.7K views (yourfriendsommi, 9 days old, 22 min); "The FBI Created a Fake Crypto Token" videos at 301 / 19 / 13 views. **Wide open.**
- **Demand:** crypto + FBI sting; a fresh small-channel upload 9 days ago shows the topic is starting to move.
- **Visuals:** USAO-MA/FBI Boston press conference (federal work, PD; verify source video), indictment text (PD).
- **Legal:** 18 people/entities were charged across Token Mirrors. **Name only those convicted**; check every other name's status before scripting.

### 6. Michael Smith: AI songs + bot streams — score 83, Thin
- **Record:** Pleaded guilty 19 Mar 2026; sentenced Oct 2026 to 18 months (SDNY: https://www.justice.gov/usao-sdny/pr/north-carolina-man-sentenced-18-months-prison-super-intelligence-assisted-music ; local `work/caseb/b_North_Carolina_Man_Sentenced_To_18_Month.txt`).
- **Competition:** BBC World Service 236K is a *topic* piece on streaming fraud; case-specific: La Nouvelle École 22K (French), A24com 5.8K, AI Creatives Connect 4.3K. No English deep-dive.
- **Demand:** "ai music fraud" autocomplete empty (newsroom term); package around "the man who made AI songs and fake listeners".
- **Visuals:** SDNY indictment quotes (PD).
- **Legal:** final. The indictment's unnamed co-conspirators (AI music company executive, promoter) stay unnamed.

### 7. Ayeni ring: $19.6M stolen from 231 homebuyers — score 83, Open
- **Record:** Pleaded guilty Apr 2024; sentenced 7 Nov 2024 to 10 years (S.D. Ala.: https://www.justice.gov/usao-sdal/pr/nigerian-national-sentenced-ten-years-20-million-cyber-fraud-scheme); **sentence affirmed** by the 11th Circuit, 30 Sep 2025 (https://media.ca11.uscourts.gov/opinions/unpub/files/202413680.pdf). Restitution $19,599,969.
- **Competition:** only generic wire-fraud PSAs (ALTA 487K, 9 years old) and realtor tips videos. **No story video on the case.**
- **Demand:** "real estate wire fraud" autocomplete is thin (2–3), but the fear (losing a house deposit at closing) is huge; works as a BEC episode the 60+ and first-home audience both feel.
- **Visuals:** 11th Cir opinion and DOJ text (PD).
- **Legal:** final. Co-defendants Ogunsanwo and Lasisi are **charged, not in custody**: "charged", never "convicted".
- **Overlap:** 08 #11 (Rimasauskas invoices) is also BEC; different victim type.

### 8. LockBit / Operation Cronos ★new — score 82, Thin
- **Record (mixed, handle carefully):** NCA-led takeover Feb 2024. Astamirov and Vasiliev **pleaded guilty** (D.N.J., Jul 2024: https://www.justice.gov/archives/opa/pr/two-foreign-nationals-plead-guilty-participating-lockbit-ransomware-group ; `work/caseb/b_Two_Foreign_Nationals_Plead_Guilty_to_Pa.txt`). Vasiliev was separately sentenced in Ontario to ~4 years (Mar 2024). Alleged developer Rostislav Panev was extradited 13 Mar 2025 and is detained pending trial (https://www.justice.gov/usao-nj/pr/dual-russian-and-israeli-national-extradited-united-states-his-role-lockbit-ransomware). Alleged leader Dmitry Khoroshev was charged, sanctioned (US/UK/AU) and has a $10M reward on him; he is **still at large**. LockBit 5.0 resurfaced Sep 2025.
- **Competition:** Cybernews 56K (8 min, 2 years old), Sky News 4.7K, Recorded Future 5.3K, Black Hat 2026 talk 8.4K (2 weeks old). **No narrative doc above 60K.**
- **Demand:** "lockbit" autocomplete has case-specific entries in all 3 markets (some noise); ransomware is the most-searched hack type in 08.
- **Visuals:** State Department Rewards for Justice poster and FBI wanted poster for Khoroshev (US government works, PD). NCA "seized" splash page is Crown copyright, so check licence or recreate.
- **Legal:** Khoroshev and Panev = **alleged/charged** only. Story spine = the police operation (agency statements), not "the leader is guilty".

### 9. NullBulge: fake AI-art tool → Disney's Slack — score 81, Open
- **Record:** Ryan Mitchell Kramer pleaded guilty (plea filed May 2025; https://www.justice.gov/usao-cdca/pr/santa-clarita-man-agrees-plead-guilty-hacking-disney-employees-computer-downloading); **sentenced May 2026 to 15 months + 24 months supervised release** (reported by MyNewsLA 15 May 2026 and LA Mag; the CDCA sentencing release was not opened: fetch it before scripting).
- **Competition:** max 2.4K views (Island News, 23-sec Short); Tech Newsday 182; CipherFoxx 26 views (3 days ago: "the 'Russian group' was one guy").
- **Demand:** Disney + "AI tool was malware" is a strong hook; low search for "nullbulge" (1 suggestion).
- **Visuals:** plea agreement text (PD).
- **Legal:** final. **The Disney employee is a victim whose bank/medical data was leaked: never name or show.** No leaked Slack content on screen.

### 10. Amazon "Iliad": the Prime cancel maze — score 79, Thin
- **Record:** FTC v. Amazon (W.D. Wash.) settled Sep 2025 for $2.5B ($1B civil penalty + $1.5B refunds), **without admission of wrongdoing**. "Iliad" was Amazon's internal name for the cancellation flow, per the FTC complaint. Refund payouts ran into 2026 (ABC7 279K, 1 month ago).
- **Competition:** NBC 62K, ABC 36K, CNBC 7.7K: all 1–2 min news clips. One 30-min commentary (4.3K). **No explainer of the Iliad flow itself.**
- **Demand:** "amazon prime settlement automatic refunds" / "refund settlement" autocomplete; very broad audience.
- **Visuals:** FTC complaint and exhibits (PD text). Amazon UI screenshots are Amazon's copyright (AU has no fair use), so **recreate the flow as our own graphic**.
- **Legal:** settlement without admission: say "the FTC alleged… Amazon settled without admitting wrongdoing". Don't name individual executives as wrongdoers.

**Just outside the top 10:** Wagenius (78, Open), Ohio phantom hacker (78), Baratov (77), Poulsen (77). **Rinsch (81)** ranks higher on score but is Covered (Dr. Todd Grande 100K): worth making later, with a deeper angle.

---

## 5. The 8 new cases: notes

| Case | Record & status (12 Dec 2026) | Competition | Hook | Visuals (rights) | Flags |
|---|---|---|---|---|---|
| **LockBit / Cronos** | See §4.8 | Thin | Police seized the gang's own leak site and used it against them | RFJ/FBI posters PD | Mixed statuses |
| **Karim Baratov (Canada)** | Pleaded guilty Nov 2017; sentenced 29 May 2018 to 60 months + $250K fine (N.D. Cal., Judge Vince Chhabria, the same judge as in Ding) https://www.justice.gov/usao-ndca/pr/international-hacker-hire-who-conspired-and-aided-russian-fsb-officers-sentenced-five | Thin: Mob Reporter 24K, CBC 10.8K (2017) | A 22-year-old from Hamilton, Ontario with a Lamborghini and an Aston Martin, hacking webmail for two FSB officers | Indictment PD; FBI wanted posters for Dokuchaev/Sushchin/Belan PD | Co-defendants are **charged, at large** (Russia). Current whereabouts not checked |
| **Obinwanne "Invictus Obi" Okeke (large BEC)** | Pleaded guilty Jun 2020; sentenced 16 Feb 2021 to 10 years (E.D. Va.) https://www.justice.gov/usao-edva/pr/nigerian-national-sentenced-prison-11-million-global-fraud-scheme ; FBI story https://www.fbi.gov/news/stories/international-scammer-sentenced-for-phishing-bec-scheme-042621 | Covered: Forgotten Nigeria 158K (24 min, 3 weeks ago); GuardianTV 55K (2021) | Forbes Africa cover entrepreneur; Unatrac CFO typed credentials into a fake Office 365 page; 464 logins in two weeks | FBI affidavit/story PD | Release/custody status not checked. Avoid national framing |
| **Maxwell Ikebudu (Australia, concluded)** | Convicted by jury 24 Apr 2024 (County Court of Victoria, self-represented) of conspiracy to defraud + proceeds of crime; **leave to appeal refused**, *Ikebudu v The King* [2025] VSCA 309 (5 Dec 2025). >$6M from businesses via hacked email accounts and redirected invoices | Open (no videos) | Represented himself at trial; overseas hackers + local bank accounts | AustLII judgment (quotable for news reporting; Crown copyright) | AustLII page blocked our fetch (403), so details are from the search excerpt + Accounting Times (https://www.accountingtimes.com.au/profession/serial-fraudster-fails-to-overturn-sentence-after-stealing-over-6m-from-businesses). **Before scripting: read the VSCA judgment and sentencing remarks and confirm no suppression/non-publication order** (none mentioned in excerpts; the judgment is published under his name). Low demand, so it fits an AU short episode or segment |
| **Kevin Poulsen (hacker history)** | Pleaded guilty Jun 1994; sentenced Apr 1995 to 51 months (LA Times https://www.latimes.com/archives/la-xpm-1995-04-11-me-53388-story.html). Rigged KIIS-FM/KPWR/KRTH phone lines 1989–91: two Porsches, ≥$22K cash, Hawaii trips | Open in English: The Plaintext 425 views (11 min, 2 months ago); KwikTips 29; French Twister 6.4K | Make sure you're caller 102: seize the station's phone lines | No PD visuals; LA Times quotes, our own recreations | Living public figure (now a journalist). Stick to the record; Unsolved Mysteries footage is copyrighted |
| **Albert Gonzalez (hacker history)** | Sentenced 25–26 Mar 2010 to 20 years (+1 day) for TJX, Heartland, etc. https://www.justice.gov/opa/pr/leader-hacking-ring-sentenced-massive-identity-thefts-payment-processor-and-us-retail | Covered: Abulsadiq 1.9M (Arabic), Russian-language 581K; English: Trace Marshal 55K, True Crime Mysteries 16K, Decoding CyberSecurity 13K | Secret Service informant secretly running the biggest card heist of its time | DOJ releases + sentencing memo PD | Current custody status not checked. English gap is moderate, so make it later |
| **Kubient (AI-washing, concluded)** | CEO Paul Roberts pleaded guilty Sep 2024; sentenced 20 Mar 2025 to 1 year + 1 day (SDNY) https://www.justice.gov/usao-sdny/pr/former-ceo-kubient-inc-sentenced-prison-connection-accounting-fraud-scheme | Open (max 15 views on the case) | An AI fraud-detection company faked its own revenue and faked the AI's test | SDNY information PD | Low demand alone. **Pair with Nate** (once Nate has a verdict) as "Fake AI" double |
| **SafeMoon** | Karony convicted May 2025; sentenced 10 Feb 2026 to 100 months; restitution $3.35M (May 2026); **2nd Cir argument set 27 Jan 2027** (No. 26-1335) https://www.justice.gov/usao-edny/pr/ceo-digital-asset-company-safemoon-sentenced-100-months-prison-multi-million-dollar | Saturated: Coffeezilla 1.35M, voidzilla 598K | "Locked" liquidity pool the CEO could open | DOJ PD | Appeal pending; Nagy fugitive (alleged only). Low priority |

## 5b. The other 23: status line and competition (short)

| Case | Status (verified 11–12 Dec 2026 unless noted) | Top YouTube on the case |
|---|---|---|
| Javice / Frank | 85 months (29 Sep 2025); on bail, 2nd Cir appeal pending | ABC 841K (1:43); Dr Todd Grande 273K; Mary Betsy docs 120K/106K |
| Ozy / Watson | 116 months **commuted 28 Mar 2025**; conviction stands; 2nd Cir appeal pending | Megyn Kelly 171K; Roland Martin 115K |
| Michael Smith | §4.6 | §4.6 |
| Rinsch | 30 months (29 Jun 2026); appeal pending | Dr Todd Grande 100K; AP 15K; critter8 5.9K |
| Ding | Espionage counts **acquitted**; 12 months minus a day for trade secrets; cross-appeals (9th Cir) | W-Chinese Technology 234K; BBC 71K |
| Davis Lu | §4.4 | §4.4 |
| Gotbit | §4.5 | §4.5 |
| Wagenius | 70 months + $294,978 restitution (25 Sep 2026) | Crime Stats Daily 1.2K; CrimeEXE 740 |
| Noah Urban | 10 years, $13M restitution (Aug 2025); appeal not checked | News4JAX 87K (2-min news) |
| Raccoon / Sokolovsky | 60 months (Dec 2024) | PC Security Channel 30K (malware demo, 6 yrs) |
| NullBulge / Kramer | §4.9 | §4.9 |
| PowerSchool / Lane | §4.3 | §4.3 |
| Malone Lam | Pleaded guilty 8 Sep 2026; sentencing not set; co-defendant Tangeman 70 months | Ray William Johnson 3.2M; CNA 2.3M; Pushkar 1.0M |
| LabHost / Coyne | 8.5 years (14 Apr 2025, Manchester) https://www.cps.gov.uk/cps/news/man-who-created-one-stop-shop-phishing-jailed | TrendAI 31K; Newshub 24K |
| Qian | §4.2 | §4.2 |
| UK SMS blasters | §4.1 | §4.1 |
| Ohio phantom hacker ring | All 8 sentenced (last 11 Sep 2025) | FBI's own video 22K; CBS 8.5K |
| Kentucky grandparent ring | 6th/final defendant sentenced (13 Jun 2025) | CTV doorbell clip 465K; CBC 143K (Canadian network arrest) |
| Ayeni | §4.7 | §4.7 |
| Amazon Iliad | §4.10 | §4.10 |
| Athena Bitcoin | DC AG lawsuit, allegations (not re-checked today) | Inside Edition 144K; CBS Texas 46K |
| Nate / Saniger | Pleaded not guilty; criminal trial pending; SEC case stayed (Jun 2026) | Pivot to AI 1.2K; Brand Backstories 629 |
| Moucka | Pleaded guilty 5 Aug 2026; sentencing 27 Jan 2027 | Mental Outlaw 85K (on the Snowflake leak, 2 yrs) |

**Overlaps with the 08 bank:** Kentucky grandparent ring ≈ 08 #12 (Montreal call centres: consider one "Canadian call-centre" episode using both cases). Ohio phantom hacker ≈ 08 #15 (gold courier: same scam family; pick one). Ayeni/Okeke ≈ 08 #11 (BEC: different angles). Noah Urban/Malone Lam relate to the 08/17 MGM and M&S help-desk stories (Scattered Spider/"Com" ecosystem): series potential.

---

## 6. Suggested order for the uncovered top 10

1. Qian (biggest demand, live legal news hook), 2. SMS blasters (UK; four Dec-fresh sentences), 3. PowerSchool (parents/teachers; strong human arc), 4. Davis Lu (short, clean, universal), 5. Token Mirrors (FBI sting twist), 6. Amazon Iliad (mass-audience consumer angle), 7. Michael Smith AI music, 8. LockBit/Cronos, 9. Ayeni homebuyers, 10. NullBulge.
Mix: UK 2, US 7, global 1. AU/CA coverage comes from Baratov (CA, #14), Moucka (CA, sentencing Jan 2027) and Ikebudu (AU) further down.

---

## 7. Public-domain and usable visuals (pipeline-wide)

- **US federal works (PD, 17 U.S.C. §105):** DOJ/USAO press releases, indictments, plea agreements, sentencing memos, court opinions (11th Cir Ayeni; 9th Cir Ding docket), FBI stories and IC3 PSAs, FBI "Inside the FBI" phantom-hacker video/podcast, FBI and State Dept Rewards for Justice wanted posters (Khoroshev; Dokuchaev/Sushchin/Belan for Baratov), FTC complaint and exhibits text (Amazon), SEC complaints (Nate, Kubient). **Not PD:** DOJ/FBI seals and logos (09 rule 9), third-party photos inside filings, and RCMP surveillance images in US affidavits (Canadian Crown copyright, e.g. the Moucka photo).
- **UK:** CPS, Met Police, City of London Police and NCA material is Crown copyright. Use it only where the page says OGL v3, with attribution. High Court judgments on caselaw.nationalarchives.gov.uk: Open Justice Licence.
- **Australia:** AFP media packs (Hightail) are for news media, not a licence for us. AustLII judgments are quotable for fair dealing for reporting news; no fair use for footage.
- **Default:** own motion-graphic recreations (phone-tower diagram, cancel-flow maze, kill-switch timeline, wallet-flow maps), per 09 rule 9.

---

## 8. Checks before scripting any of these (adds to 08 §7 / 09 A3)

1. Re-check status within 48 h of publish: Moucka (27 Jan 2027 sentencing), SafeMoon (27 Jan 2027 argument), Lam (sentencing date), Ding (9th Cir briefs), Rinsch/Javice/Watson (2nd Cir), Qian (civil-recovery appeal), Token Mirrors co-defendants.
2. Open the primary record the summary rests on: CDCA Kramer sentencing release; Ikebudu VSCA judgment + sentencing remarks + suppression check; USAO-MA Token Mirrors releases; FTC Amazon complaint.
3. Name only convicted people as offenders; keep victims anonymous (Disney employee, homebuyers, Chinese investors, PowerSchool students).

## 9. Gaps (plainly)

- Google Trends not run per case; GDELT news-volume pull throttled (2 of 32 results). Demand rests on YouTube view counts, autocomplete and news peaks.
- Not re-verified today: Athena DC AG suit status, Noah Urban appeal, Okeke/Baratov/Gonzalez present custody, Davis Lu appeal (none found, docket not opened), Gotbit co-defendant statuses.
- Ikebudu facts are from a search excerpt of [2025] VSCA 309 and Accounting Times; the judgment page refused our fetch.
- Subscriber counts missing for some channels ("?") where the channel page did not return the count.
- Scores are judgement calls on the evidence above; weights are in `work/caseb/score22a.py`.
