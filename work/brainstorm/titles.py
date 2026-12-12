P=[
("P01","90 Laptops, 309 Companies, One House in Arizona","Real FBI shelf photo (PD), notes blurred to blank yellow squares; tight crop, cold teal grade, one note glowing. Text: ONE HOUSE",2,2,2,2,3,"Matches cold open B; numbers do the work; title carries no NK claim"),
("P02","'I Can Go to Federal Prison': The $17M Laptop Farm","Black frame, one white chat bubble with FEDERAL PRISON in caps (her words, admitted), faint laptop-shelf glow behind. Text: none beyond bubble",3,2,2,2,2,"Quote titles are rare in the niche; admitted words = legally strongest"),
("P03","Hundreds of 'US Workers', One Arizona Address","Stack of HR record cards fanned out, every address field highlighted amber and identical (blurred), one house silhouette at the end. Text: SAME ADDRESS",3,1,1,2,2,"Mechanism-as-hook; 'hundreds' needs care: 309 companies, 68 identities"),
("P04","The Woman Who Was North Korea's 'US Face'","Silhouette of a woman's back at a desk lit by 6 screens; a cut-out mask shape. Text: US FACE",2,1,0,1,1,"Implies knowledge of NK; she disputes it"),
("P05","She Took a Job Offer on LinkedIn. It Was North Korea","Phone with abstract message bubble 'be the U.S. face'. Text: THE JOB",3,1,1,1,1,"Strong story but implies she knowingly worked for NK"),
("P06","The Laptop Farm That Made $17M for North Korea","Shelf + red $17M. Text: $17M",2,2,1,0,2,"Near-duplicate of existing small-channel titles"),
("P07","How North Korea Got Jobs at 309 US Companies","US map with 309 pins all funnelling to one house. Text: 309",2,2,2,1,2,"Topic-led; overlaps WSJ/Bloomberg framing"),
("P08","$952,109 in Wages. The Real Person Never Worked There","Generic wage form, name redacted to F.C., wages box huge in red. Text: NEVER WORKED",3,2,2,2,2,"Victim angle nobody owns; abstract for cold traffic"),
("P09","The Sticky Notes That Exposed North Korea's Fake Workers","Macro: one yellow sticky note on a laptop lid, blurred writing. Text: none",2,1,1,1,3,"'Exposed' slightly overclaims: tip-offs + records exposed it, not the notes"),
("P10","35 Boxes to the North Korean Border","Cardboard box, label blurred except DANDONG; dark map edge. Text: 35",3,1,2,2,2,"Short (35 chars, below 40-60 band), very curious, no person named"),
("P11","The Arizona House That Hid North Korean IT Workers","Suburban house at night, blue glow in every window. Text: none",2,1,1,0,2,"A small channel already uses almost this title"),
("P12","How One Woman Got North Koreans Hired at 309 US Firms","Woman silhouette + 309. Text: 309 FIRMS",2,2,1,1,1,"Implies knowledge; generic"),
("P13","309 US Companies Hired the Same House in Arizona","House at night, 309 tiny company badges orbiting it (no logos). Text: HIRED",3,2,2,2,2,"Absurd, true-in-substance, provable; 'hired a house' is the gap"),
("P14","North Korea's Fake Employees Needed One Thing: Her Address","Address label macro, house number blurred. Text: HER ADDRESS",3,1,1,2,2,"58 chars; strong mechanism paradox; 'fake employees' framing fine with prosecutors-say in film"),
("P15","She Kept 90 Laptops Running for Strangers. Then the FBI Came","Shelf photo with a red blinking LED on each laptop. Text: 90",2,1,2,1,2,"60 chars, story-shaped, a bit long for TV legibility"),
]
# scores: curiosity(0-3), specificity(0-2), legal/provable(0-2), distinct(0-2), thumb strength/buildable(0-3)
def tot(x): return sum(x[3:8])
rows=sorted(P,key=lambda x:-tot(x))
out=["| Rank | ID | Title (chars) | Thumbnail concept | Curiosity /3 | Specific /2 | Provable & legal /2 | Distinct /2 | Thumb strength & buildable /3 | **/12** | Note |","|---|---|---|---|---|---|---|---|---|---|---|"]
for n,x in enumerate(rows,1):
    out.append(f"| {n} | {x[0]} | {x[1]} ({len(x[1])}) | {x[2]} | "+" | ".join(str(v) for v in x[3:8])+f" | **{tot(x)}** | {x[8]} |")
open("titles_table.md","w").write("\n".join(out))
print("\n".join(f"{x[0]} {tot(x)} {x[1]}" for x in rows))
