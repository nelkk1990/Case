# dims: demand, gap(5=open), hook, legal(5=final), sourcing, fresh ; coverage label
W=dict(dem=.25,gap=.25,hook=.20,legal=.15,src=.10,fresh=.05)
R=[
("davis_lu","Davis Lu: the 'kill switch' coder at Eaton",3,5,5,5,4,2,"Open"),
("gotbit","Gotbit / Operation Token Mirrors: the FBI's own crypto token",3,5,5,4,5,3,"Open"),
("powerschool","Matthew Lane: the PowerSchool breach (62M students)",3,5,5,5,4,4,"Open"),
("sms_blaster","UK SMS blasters: fake phone masts in car boots",3,5,5,5,4,5,"Open"),
("nullbulge","NullBulge: the fake AI-art tool that breached Disney's Slack",2,5,5,5,4,3,"Open"),
("smith_ai_music","Michael Smith: AI songs + bot streams, $10M royalties",3,4,5,5,4,5,"Thin"),
("ayeni","Ayeni ring: $19.6M stolen from 231 homebuyers' closings",3,5,4,5,5,2,"Open"),
("wagenius","Cameron Wagenius: the soldier who hacked AT&T",2,5,4,5,4,4,"Open"),
("qian","Zhimin Qian: 61,000 bitcoin and Britain's biggest seizure",5,4,5,4,3,5,"Thin"),
("lockbit","LockBit / Operation Cronos: police hijack the gang's own site",4,4,5,3,5,3,"Thin"),
("baratov","Karim Baratov: the Hamilton kid hired by FSB officers (Yahoo)",2,4,5,5,5,2,"Thin (old news only)"),
("poulsen","Kevin Poulsen: hacking LA radio phone lines to win a Porsche",2,5,5,5,3,1,"Open"),
("amazon_iliad","Amazon 'Iliad': the Prime cancel maze and the $2.5B FTC deal",4,4,4,3,5,4,"Thin (news clips)"),
("kubient","Kubient: the AI fraud-detector CEO who faked revenue",1,5,4,5,5,2,"Open"),
("urban","Noah Urban 'King Bob': Scattered Spider SIM swaps, 10 years",2,5,4,4,4,2,"Open"),
("phantom_ohio","Ohio 'phantom hacker' laundering ring",3,4,4,5,5,2,"Thin (FBI PSA only)"),
("rinsch","Carl Rinsch: Netflix's $11M 'White Horse'",4,3,5,4,5,4,"Covered (1 x 100K)"),
("moucka","Connor Moucka: the Snowflake hacks (pleaded, sentencing Jan 2027)",3,4,4,3,4,5,"Thin"),
("labhost","LabHost: phishing-as-a-subscription, 1M victims",2,4,4,5,3,2,"Thin"),
("okeke","'Invictus Obi': Forbes cover star to $11M BEC",3,3,5,5,5,2,"Covered (1 x 158K, Nov 2026)"),
("gonzalez","Albert Gonzalez: Secret Service informant behind TJX",3,3,5,5,5,1,"Covered (non-English 1.9M; EN <60K)"),
("ky_grandparent","Kentucky grandparent ring via Canadian call centres",3,4,3,5,4,2,"Thin (news)"),
("ding","Linwei Ding: Google AI secrets (espionage counts acquitted)",2,3,4,3,5,4,"Covered (233K, Nov 2026)"),
("javice","Charlie Javice: Frank's 4 million fake customers",4,2,5,3,5,3,"Covered"),
("nate_ai","Nate: the 'AI' shopping app run by people (CHARGED ONLY)",3,5,5,1,4,4,"Open"),
("ozy","Ozy Media: the fake YouTube exec on the Goldman call",3,3,5,2,4,3,"Covered"),
("raccoon","Raccoon Infostealer: malware for $200/month",1,5,3,5,4,1,"Open"),
("athena","Crypto ATMs / Athena Bitcoin (DC AG suit, ALLEGED)",3,3,3,2,4,4,"Covered (TV segments)"),
("malone_lam","Malone Lam: $245M bitcoin social-engineering heist",5,1,5,3,5,4,"Saturated"),
("safemoon","SafeMoon: the 'locked' liquidity that wasn't",4,2,4,3,5,4,"Saturated (Coffeezilla 1.35M)"),
("ikebudu","Maxwell Ikebudu: Victoria's email-hijack invoice scam",1,5,3,4,3,2,"Open"),
]
out=[]
for k,t,*v,cov in R:
    s=sum(a*b for a,b in zip(v,W.values()))*20
    out.append((round(s,1),k,t,v,cov))
out.sort(key=lambda x:-x[0])
for i,(s,k,t,v,cov) in enumerate(out,1): print(f"| {i} | {t} | "+" | ".join(map(str,v))+f" | **{s}** | {cov} |")
