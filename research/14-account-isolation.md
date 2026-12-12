# 14 — Account isolation: keeping the new channel safe from Terra Told (and the other channels)

Research date: 11 Dec 2026 (AEDT). Research only: no account was opened, signed in to or changed. YouTube Help pages were fetched live on 11 Dec 2026. Not legal or tax advice.

Inputs read first: 01-algorithm.md, 05-launch-ops.md, 12-stress-test.md, plus 06-terra-told-postmortem.md (Terra Told profile) and the memory note that the owner wants the new channel run autonomously like Terra Told, with an AI voice and a separate Google account.

---

## 0. Bottom line (read this if nothing else)

1. **"Zero spillover risk" can't be bought with a new Google account.** YouTube enforces against the **person**, not the login. If any channel he owns is **terminated**, he is "prohibited from using, possessing, or creating any other YouTube channels", and that covers "all of your existing channels, any new channels you create or acquire" ([2802168](https://support.google.com/youtube/answer/2802168?hl=en)). YouTube says related channels are found "using both automation and humans" (TeamYouTube FAQ, see §1.4). A separate account removes the **mechanical** links. It does not change who owns the channels.
2. **What a separate account does buy, and it's worth having:** no shared Brand Account owners or managers, no wrong-channel uploads (this has already happened on [owner-account], per 06), and a clean security perimeter. It also keeps the new channel off any AdSense account Terra Told might ever be linked to, and gives fewer accidental "related" signals for automated systems to trip on.
3. **The real lever is the risk level of the channels he already owns.** Terra Told is not in YPP and has no AdSense, so it can't be *demonetised*. That removes the most common spillover path (a YPP suspension on a linked channel or AdSense). The remaining risk is a **Community Guidelines spam strike or termination** for "automated or synthetic mass-production". Terra Told's profile (114 Shorts plus a daily long-form, TTS voice, AI imagery, ~81 uploads in 3 weeks) is close to YouTube's own example. My judgement: low to moderate odds of termination, high odds of rejection if it ever applied to YPP. The other three channels on [owner-account] (The Human Story, KikoPanda TV, Dead Unicorns) have an **unknown status**, and they count too. "KikoPanda TV" sounds like kids' content, which is the highest-scrutiny area. Unverified.
4. **Recommended structure:** a new Google account in his **real name**, owning a **Brand Account channel**. Set the country to **Australia**. 2-Step Verification uses a passkey or authenticator. The new channel is the **only channel he ever puts into YPP**. Terra Told stays non-monetised and never shares an owner, manager, AdSense account or cross-promotion with it. Later, one **AdSense for YouTube account in his own name**, created inside Studio for the new channel, with a **W-8BEN** (5% treaty rate on US-viewer earnings for Australia).
5. **Decisions only he can make** (§3.4): what happens to Terra Told's daily volume, the status of the other three channels, and whether he already has any AdSense account (for [owner's site] or anything else). Under the one-per-payee rule he must reuse an existing one rather than open a second.

---

## 1. How YouTube links channels and owners (official text first)

### 1.1 Termination and circumvention (the hard rule)
- **Terminations:** "If your YouTube channel is terminated, you are prohibited from using, possessing, or creating any other YouTube channels… This applies to all of your existing channels, any new channels you create or acquire, and any channels in which you are repeatedly or prominently featured." Channels can be terminated for "a single case of severe abuse (such as… spam…)" ([Channel or account terminations, 2802168](https://support.google.com/youtube/answer/2802168?hl=en)).
- That page also has an appeal route for a channel "terminated due to being linked to another terminated channel". So linked-channel terminations happen and are a standard category ([2802168](https://support.google.com/youtube/answer/2802168?hl=en)).
- **Restrictions short of termination:** if YouTube restricts a channel, "you're prohibited from using, creating, or acquiring another channel to get around these restrictions… Violation… is considered circumvention… and may result in termination of all your existing YouTube channels, any new channels that you create or acquire" ([Strike basics, 2802032](https://support.google.com/youtube/answer/2802032?hl=en)).
- **Strikes:** 3 Community Guidelines strikes in 90 days can mean termination. Spam warnings expire after 90 days if you take the policy training ([Spam policy, 2801973](https://support.google.com/youtube/answer/2801973?hl=en)).
- **Copyright:** "If a channel linked to yours has 3 active copyright strikes, your channel is also subject to termination", and the reverse also applies ([Understand copyright strikes, 2814000](https://support.google.com/youtube/answer/2814000?hl=en)).
- **Second Chances pilot:** some terminated creators can ask for a new channel, but only one year after termination. It excludes copyright and Creator Responsibility terminations ([Help 16369459](https://support.google.com/youtube/answer/16369459?hl=en); [YouTube Blog, 9 Oct 2025](https://blog.youtube/inside-youtube/second-chances-on-youtube)). This is a last resort, not a plan.

### 1.2 Monetisation (YPP) spillover
- **Monetisation policies, Creator responsibility:** "If any of your channels have been demonetized or terminated, you should not create new (or use existing) channels to get around these restrictions, or apply to YPP with related channels during your suspension period. Doing so could lead to termination of all channels." Egregious-behaviour enforcement "may apply to all of your existing channels, any new channels you create, and channels that you appear on regularly" ([1311392](https://support.google.com/youtube/answer/1311392?hl=en)). TeamYouTube repeated this on X on 14 Apr 2026 ([post](https://x.com/TeamYouTube/status/2043970213557788822)) and 22 Aug 2026 ([post](https://x.com/TeamYouTube/status/2091081690059878730)).
- **Suspension scope:** "Violation of our YouTube channel monetization policies may result in monetization being suspended or permanently disabled on all or any of your accounts" ([1311392](https://support.google.com/youtube/answer/1311392?hl=en)). Community Guidelines strikes, copyright strikes and visuals matching third-party content "may contribute to monetization suspension on all your related accounts" ([Monetization is disabled, 1727191](https://support.google.com/youtube/answer/1727191?hl=en)).
- **In practice:** a YouTube "related channel" suspension blocks a channel until the original channel is back in YPP. YouTube upheld one such suspension because of "the channel's connection to another channel with an unresolved suspension" ([Community thread, Jul 2026](https://support.google.com/youtube/thread/449154674?hl=en), search excerpt; the thread doesn't render statically). A Diamond Product Expert wrote: "If you have monetization disabled on one channel, you are not allowed to monetize any other channels" ([thread 445188068](https://support.google.com/youtube/thread/445188068?hl=en), search excerpt). TeamYouTube lists the options for a related-channel suspension: appeal within 21 days, restore the original channel, or have the original channel reapply after 90 days ([X, 16 Dec 2025](https://x.com/TeamYouTube/status/2000900119168757859)).
- **Timings:** appeal a YPP suspension within 21 days, or reapply 90 days after it ([1727191](https://support.google.com/youtube/answer/1727191?hl=en)). After a first rejection you can reapply after 30 days, and after later rejections, after 90 days ([YPP overview, 72851](https://support.google.com/youtube/answer/72851?hl=en)).
- **A YPP suspension doesn't take a channel down.** You "can keep uploading original content and building your audience" ([1727191](https://support.google.com/youtube/answer/1727191?hl=en)). Termination is what removes channels.

### 1.3 AdSense: one per person (payee)
- "You can only have one AdSense or AdSense for YouTube account under the same payee name… Duplicate accounts will not be approved and monetization will be turned off for the associated YouTube channel." If one is found, "you'll be asked to close other related accounts" ([Set up AdSense for YouTube, 72866](https://support.google.com/youtube/answer/72866?hl=en)).
- "You can also monetize more than one YouTube channel using the same AdSense for YouTube account." You can change the linked AdSense only once every 32 days. Create a new AdSense for YouTube account **only inside YouTube Studio**, not on the AdSense homepage ([72866](https://support.google.com/youtube/answer/72866?hl=en)).
- **Using a third party's AdSense, even with permission, breaks the AdSense terms.** The page says this for MCN affiliates ([72866](https://support.google.com/youtube/answer/72866?hl=en)). So putting a channel under a relative's or friend's AdSense is not an option.
- There are two account types, **Individual** (paid to the account holder) and **Organization** (paid to the company name, with company registration documents or an Australian ABN, plus the representative's photo ID). The type can't be changed after activation ([Check your AdSense account type, 10163](https://support.google.com/youtube/answer/10163?hl=en); [Verify your identity – AU, 7568896](https://support.google.com/youtube/answer/7568896?co=GENIE.CountryCode%3DAU&hl=en_1)).
- **Shared AdSense is the most common real-world spillover path.** Forum cases of "suspended due to related channel" usually trace back to another channel on the same AdSense ([thread 426926399, Apr 2026](https://support.google.com/youtube/thread/426926399?hl=en); [thread 437618307, May 2026](https://support.google.com/youtube/thread/437618307?hl=en), both search excerpts).

### 1.4 Brand Accounts, owners, managers, and what links channels
- With a Brand Account, several people can manage a channel from their own Google accounts. The account "must have one primary owner", and "if you delete the primary owner account linked to your channel, the channel will also be deleted". A new owner can become primary owner after 7 days ([Brand Account owners & managers, 4628007](https://support.google.com/youtube/answer/4628007?hl=en)). YouTube now recommends **channel permissions** in Studio over Brand Account roles ([9367690](https://support.google.com/youtube/answer/9367690?hl=en)).
- Giving someone access counts. In one case YouTube upheld a suspension caused by a *former manager's* suspended channel. The Product Expert's reading: "because you voluntarily gave the manager access to your channel, their account is now associated with yours" ([thread 449154674](https://support.google.com/youtube/thread/449154674?hl=en), search excerpt).
- **Phone:** a phone number "can only be associated with 2 channels per year" for verification ([Verify your YouTube account, 171664](https://support.google.com/youtube/answer/171664?hl=en)).
- **Feature access:** advanced features can be held back for "maintaining channels that are related to another policy-violating channel (for example, a repeat spammer or scammer who owns multiple channels)", and for "posting the same content repeatedly across one or more channels" ([Feature access, 9891124](https://support.google.com/youtube/answer/9891124?hl=en)). Advanced features are needed to "apply for monetization" and to "add additional channels to your account" ([9890437](https://support.google.com/youtube/answer/9890437?hl=en)). Third-party write-ups say the rule about additional channels has applied since Dec 2024 ([channelterminated.com](https://channelterminated.com/guides/multiple-channels)).
- **Detection signals are not published.** TeamYouTube: "We use both automation and humans to detect and terminate related channels" (Top FAQs thread, Nov 2025, quoted in search; [thread 387431861](https://support.google.com/youtube/thread/387431861?hl=en-GB)). Agencies list the likely signals as a shared Google account or Brand Account access, phone, recovery email, AdSense or tax payee, devices, IPs and upload method ([AIR Media-Tech, Nov 2026](https://air.io/en/channel-protection/suspended-due-to-a-related-channel-why-one-youtube-suspension-takes-down-your-other-channels); [channel-guard](https://channel-guard.com/docs/linked-channels-effect-on-monetization)). **Treat this as informed inference, not policy.** KeepMonetized's working rule is sensible: "if you or your team operate it, appear in it, or earn from it, treat it as related" ([keepmonetized.com, 13 Nov 2026](https://keepmonetized.com/guides/ypp-suspension-other-channels/)).

### 1.5 What happens to other channels: summary

| Event on channel A (e.g. Terra Told) | Effect on the new channel B | Source |
|---|---|---|
| Rejected from YPP | No published spillover. A rejection isn't a "suspension" or "demonetisation". Unverified at the edges. | 72851 |
| Suspended from YPP (inauthentic, reused etc.) | B must not apply to YPP or be used to keep earning while A is suspended. B can get a "related channel" suspension, especially via shared AdSense. Breaking this "could lead to termination of all channels". | 1311392, 1727191, TeamYouTube X |
| CG or copyright strikes on A | "May contribute to monetization suspension on all your related accounts". With 3 copyright strikes, linked channels can be terminated. | 1727191, 2814000 |
| A restricted | Using B to get around it is circumvention, and can terminate all channels. | 2802032 |
| A terminated | The owner may not use, possess or create **any** channel, so B is exposed whatever Google account it sits on. | 2802168 |

---

## 2. Is a separate Google account enough? What isolation is achievable, and what is legitimate

**What is achievable (and legitimate):**
- **Operational isolation:** a separate login, separate Brand Account, separate managers, separate browser session for automation, and separate recovery details where he legitimately has them. This ends wrong-channel uploads, stray playlists and accidental cross-permissions, and limits the blast radius of a hacked account.
- **Monetisation isolation:** only the new channel enters YPP and is linked to his AdSense. If Terra Told never joins YPP, it can never become the "channel with an unresolved suspension" that blocks his AdSense.
- **Content-fingerprint isolation:** a different voice, music, visual style, title formula and cadence. This matters because "posting the same content repeatedly across one or more channels" restricts feature access, and a network of look-alike AI channels from one owner is what the mass-production policy targets.

**What is not achievable:** hiding that one person owns both. AdSense, tax forms and ID verification are all in his real name and date of birth. ID verification requires that "the birthdate on your ID matches the birthdate" on the Google account ([9891124](https://support.google.com/youtube/answer/9891124?hl=en)). Expect YouTube to be able to connect them.

**Legitimate vs evasion:**
- Legitimate: separate accounts for brands, security and organisation; choosing which channel monetises; running a channel non-monetised; a real company (Pty Ltd) as the AdSense Organization payee if he trades through one. That still doesn't separate him from person-level enforcement, because he'd be its representative and owner.
- Evasion (don't do): fake names or dates of birth; someone else's AdSense or ID; a burner number bought to dodge the 2-per-year phone limit; VPNs or device spoofing to hide linkage; using the new channel to keep earning after another channel is suspended or terminated. Each of these turns a recoverable situation into a "terminate all channels" one.

**Operating note (Hark runs both channels):** if the same automation uploads to Terra Told and the new channel, they will share device and network patterns. That is a likely linkage signal, but **linkage alone breaks no rule**. The rules bite only when a linked channel has a violation. So the protection is to keep every channel he owns clean, not to hide the link.

---

## 3. Terra Told risk assessment (from its known profile; nothing on it was opened today)

### 3.1 Profile (from 06-terra-told-postmortem.md)
Animated "What If" science. First upload 4 Oct 2026. ~81 uploads in 3 weeks (28 long-form, 53 Shorts). By 7 Dec: 114 Shorts (58 What If) plus a daily long-form and 3 Shorts a day, all from an automated pipeline. Synthetic TTS voice and AI imagery. 9.7K views in 28 days, ~90% from Shorts. Not in YPP, no AdSense. Three other channels share [owner-account].

### 3.2 Against each policy

| Policy | What the text says | Terra Told fit | Risk (judgement) |
|---|---|---|---|
| **Spam: "Automated or synthetic mass-production"** (Community Guidelines, so strikes and termination) | "Using automated tools or AI to churn out high volumes of similar content with minimal changes… Example: Channels that use the exact same background music and repetitive AI generated imagery across many videos, with each video reading out an AI-generated script" ([2801973](https://support.google.com/youtube/answer/2801973?hl=en)) | High volume, one AI pipeline, TTS reading AI-assisted scripts, one house style. Mitigating: each episode is a distinct scenario with science content, and they are not "minimal changes" of each other. | **Low–moderate.** This is the only path that reaches the new channel directly, via termination. |
| **Inauthentic: Generic or repetitive** (YPP only) | "AI-generated content made with generic or unoriginal templates giving the impression of mass production"; "content that looks like it's made with a template" ([1311392](https://support.google.com/youtube/answer/1311392?hl=en)) | Fixed "What If" title formula, one look, the same voice. The Nov 2026 wave hit channels for "one title formula, same voice, music and pacing on every upload" (12, Cliptude tally). | **High** if it ever applied to YPP (rejection or suspension). Irrelevant while it stays out of YPP. |
| **Inauthentic: Unsatisfying / off-putting** | Shock-only or interchangeable formats | "What if X disappeared" can drift into shock framing; 62% of Shorts swiped away | Moderate (YPP only) |
| **AI personas on sensitive topics** | AI "experts" giving health, legal, financial or political advice | Science explainers, not advice | Low |
| **Altered/synthetic disclosure** | Disclose realistic synthetic content | Clearly animated or fictional | Low (check that photoreal clips are labelled) |
| **Misleading metadata / clickbait** | Titles that misrepresent | Retitles like "(The Internet Got It Wrong)" are fine if the video delivers | Low |

**Net:** Terra Told is a **YPP-eligibility liability**, not currently a termination time bomb. But it grows ~4 videos a day at high volume with a single template, and that is the direction the spam policy targets. The longer the daily automated pipeline runs unchanged, the more the low–moderate risk compounds (judgement; YouTube publishes no thresholds).

### 3.3 Ways to lower risk to the new channel without touching Terra Told
1. **Never link them:** no shared Brand Account, owner or manager in either direction; no cross-promotion (end screens, links, community posts, "from the makers of"); no shared AdSense.
2. **Choose the YPP channel now:** the new channel is the only one that applies. Terra Told stays non-monetised for good unless he decides otherwise, and if it ever applies it would share his single AdSense and could drag the new channel.
3. **Don't apply to YPP from any channel he owns while another is under a warning, strike, restriction or suspension.** Check the status of all channels before the new channel's application (see questions).
4. **Different fingerprint:** a different TTS voice and vendor preset, music library, visual system, title formulas and posting cadence. The new channel plan already calls for long-form-first at a modest cadence (05, 12).
5. **Keep Hark's operation tidy:** a separate browser session name and saved login for the new account; never switch channels inside one session; never sign the new account into [owner-account]'s Studio.

### 3.4 Questions to put to him (only he can approve anything touching Terra Told)
1. **Terra Told's future:** (a) keep the daily pipeline as is (he said on 10 Dec "don't touch… keep generating video"); (b) with his approval, slow it, e.g. to 3 long-forms a week and fewer Shorts with more variation, which lowers the spam exposure that is the only path to the new channel; or (c) pause it. My recommendation is (b). Ask, don't act.
2. **The other three channels on [owner-account]** (The Human Story, KikoPanda TV, Dead Unicorns): are any active, monetised, or carrying warnings or strikes? Is KikoPanda TV set as made-for-kids? A read-only status check in Studio needs his OK.
3. **Existing AdSense:** does he already have any AdSense or AdSense for YouTube account in his name (for [owner's site] or anything else)? If so, the new channel must link to **that** one, never a second. Searching his inbox for "adsense-noreply@google.com" answers it ([72866](https://support.google.com/youtube/answer/72866?hl=en)). That's a quick read he can approve.
4. **ABN:** does he already hold one (e.g. from the retail business)? (Also open in 05 §8.)
5. **Phone:** has his mobile already verified 2 channels in the last 12 months? If so, the new channel's phone verification will fail until the year rolls over. Use another number only if it is genuinely his.

---

## 4. Step-by-step clean setup plan for the new channel

**Step 1: New Google account (not a Brand Account under [owner-account]).**
- Create a fresh Gmail. Use his **real name and real date of birth**, because ID verification and AdSense must match. Don't put his real name on the channel's public face; the Brand Account carries the brand.
- Recovery phone: his own mobile. Recovery email: one of his own addresses that **doesn't host the other channels**, e.g. the Hotmail address, rather than [owner-account]. This is for tidy separation, not concealment.
- Save the login in Hark's vault under a dedicated browser session name, e.g. "yt-newchannel". Never use the session for Terra Told.

**Step 2: Security.**
- Turn on **2-Step Verification** (required for YPP, [72851](https://support.google.com/youtube/answer/72851?hl=en)). Use a passkey or authenticator app as the main factor, SMS as backup, and print backup codes for him to keep offline.
- Optional: Google Advanced Protection or a hardware key. Channel hijacks via cookie theft are common among creators.
- Plan an operator setup: Hark's automation signs in as the owner account. If a human editor is added later, use **Studio channel permissions** (Editor/Manager), never shared passwords and never [owner-account].

**Step 3: Create the channel as a Brand Account channel.**
- From the new account: Settings → Add or manage channels → Create a new channel. This gives a Brand Account with the channel name, separate from his personal name ([1646861](https://support.google.com/youtube/answer/1646861?hl=en)).
- Why a Brand Account: a business name, transferable ownership, and a second owner can be added later. Add a second **owner** only if it's his own other account and not one tied to the other channels. Don't delete the primary owner account, because that deletes the channel ([4628007](https://support.google.com/youtube/answer/4628007?hl=en)).

**Step 4: Verification and feature access.**
- **Phone verification** unlocks intermediate features: videos over 15 min and custom thumbnails ([9890437](https://support.google.com/youtube/answer/9890437?hl=en)). This is needed on day 1 for long-form.
- **Advanced features** (needed to apply for monetisation, clickable links, chapters, A/B testing, Shorts related video) come from **channel history**, or faster from **ID verification** (Australian passport or driver licence, usually ~24 h review, only the primary owner can do it) or **video verification**. The ID is usually deleted a few months later ([9891124](https://support.google.com/youtube/answer/9891124?hl=en)). Recommendation: do the ID verification at launch so A/B thumbnail testing and chapters are on from video 1.

**Step 5: Channel settings.**
- **Country: Australia.** That's truthful, and YPP eligibility "is based on the country/region setting you choose here" ([2976814](https://support.google.com/youtube/answer/2976814?hl=en)). There's no documented reach benefit to choosing the US (05 §1.7). Choosing the US would clash with his AU AdSense address and tax form (a W-9 is for US persons). Australia is on the **Creator Partnerships** (ex-BrandConnect) country list ([9385307 – AU](https://support.google.com/youtube/answer/9385307?co=GENIE.CountryCode%3DAU&hl=en)), and YouTube Shopping affiliate is live in AU (05 §6).
- Audience: "No, not made for kids". Default upload settings: altered-content disclosure where relevant, and auto-dubbing set to Publish manually (05 §1.8).
- About section: state how videos are made (researched, sourced, original scripts) and give a business email on a domain or the new Gmail. Reviewers read the About section ([1311392](https://support.google.com/youtube/answer/1311392?hl=en)).

**Step 6: Monetisation, when the thresholds are near (not before).**
- In Studio → Earn, accept the YPP terms and **create AdSense for YouTube from inside Studio**, or **link his existing AdSense** if Q3 finds one. Choose **Individual** unless he trades through a company (the type can't be changed later; [10163](https://support.google.com/youtube/answer/10163?hl=en)). Payee name: his legal name. Address: his Australian address.
- The AdSense can be owned by the new Google account. Studio lets you pick which Google account continues to AdSense ([72866](https://support.google.com/youtube/answer/72866?hl=en)). Keeping it on the new account keeps [owner-account] out of the chain.
- **Address PIN** letter arrives once the balance reaches $10, and can take 3+ weeks ([72866](https://support.google.com/youtube/answer/72866?hl=en)). Payment threshold A$100 ([AdSense thresholds](https://support.google.com/adsense/answer/1709871?hl=en)).
- **US tax: W-8BEN** (individual, Australia, treaty claim). Without it, 24% of **worldwide** earnings is withheld. With it, only US-viewer earnings are withheld, at the treaty rate. For Australia that's **5%** (Art. 12 royalties, per 05 §7.4 sources). Resubmit by **10 Dec** when circumstances change. Forms expire at the end of the third full calendar year after signing ([10391362](https://support.google.com/youtube/answer/10391362?hl=en)).
- **Australian tax:** declare the gross amount in AUD, claim the US withholding as a foreign income tax offset, and keep records for 5 years. Payments come from a Google overseas entity and are generally GST-free, but they count towards the A$75k GST threshold (05 §7.4; [creatortax.au](https://creatortax.au/content-creator-hub/youtube-adsense-tax-australia); [National Accounts](https://www.nationalaccounts.com.au/blog/how-gst-works-for-australian-youtubers-monetising-their-content)).
- **ABN:** a sole-trader ABN is free and fits a channel run as a business (ATO criteria in 05 §7.4). It works with an Individual AdSense account. It's needed for AU sponsors invoicing him and for the GST threshold. Confirm with a registered tax agent.
- **Creator Partnerships** turns on automatically once in YPP, for creators 18+ in a listed country with no active strikes ([9385307](https://support.google.com/youtube/answer/9385307?co=GENIE.CountryCode%3DAU&hl=en)).

**Step 7: Ongoing hygiene (standing rules).**
- One channel per session. Never add [owner-account] or any other channel's account to the new Brand Account or channel permissions.
- Before applying to YPP, check **every** channel he owns for warnings, strikes and suspensions (read-only, with his OK).
- No sub-for-sub, no bought views and no engagement pods. Fake engagement is a separate termination and withholding risk ([1311392](https://support.google.com/youtube/answer/1311392?hl=en)).
- Clear any copyright claims quickly, because copyright strikes propagate to linked channels ([2814000](https://support.google.com/youtube/answer/2814000?hl=en)).

---

## 5. Gaps and caveats
- YouTube doesn't publish its linkage signals. The device, IP and recovery-detail lists are agency or forum inference.
- The YouTube Community threads cited are rendered by JavaScript. I relied on search excerpts for their quotes and couldn't fetch the full threads.
- I didn't verify whether a YPP **rejection**, as opposed to a suspension, on one channel has ever affected another. No source says it does.
- The status of Terra Told's three sibling channels and any existing AdSense account is unknown. Both need his permission to check.
- The 5% W-8BEN rate for Australia comes from secondary sources (05 §7.4). Confirm the rate shown in the AdSense tax tool with a tax agent.
