w={'rpm':.20,'dem':.15,'comp':.10,'brk':.15,'feas':.15,'edge':.15,'beyond':.10}
rows=[
("Scam & cyber-fraud case investigations",4,5,4,4,4,5,5),
("Hacker & cybercrime history documentaries",2.5,5,3,4,4,5,4),
("Tech & AI company rise-and-fall documentaries",3.5,4,3,4,4,4,4),
("AI tools / workflow tutorials for one profession",4.5,5,2,3,3,4,5),
("Online privacy & personal security how-to",4,3.5,3,2,4,5,5),
("AI news explainers",3.5,5,1,2.5,2.5,5,4),
("Software / productivity tutorials (Excel, Notion etc.)",4,4,2.5,2.5,3.5,3,4),
("True crime case documentaries (violent crime)",3.5,5,2.5,5,3.5,1,2.5),
("Personal finance explainers (animated)",5,4,1,2.5,3,1.5,4.5),
("WWII & military history documentaries",3,5,2.5,4.5,4,1,2),
("Aviation disaster breakdowns",2.5,4,3,4,4,2,2),
("Engineering / how-tech-works explainers",2,4,3,4,4,3.5,3),
("Philosophy, stoicism & psychology essays",3,4,2,4,3,1,2),
("Sleep documentaries",5,3.5,3,3.5,2,1,1.5),
("Video game lore & history",2,4.5,3,5,3.5,1,2.5),
]
out=[]
for r in rows:
    s=sum(v*w[k] for v,k in zip(r[1:],w))*20
    out.append((round(s,1),)+r)
out.sort(reverse=True)
for i,o in enumerate(out,1):
    print(f"| {i} | {o[1]} | "+" | ".join(str(x) for x in o[2:])+f" | **{o[0]}** |")
