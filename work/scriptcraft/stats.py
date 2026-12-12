import re,glob,statistics as st,json,pathlib
files={
 'ColdBrew_Crundwell':'City Treasurer Stole*','Fortune&Fall_Labubu':'WTF Happened*','Caser_230M':'The Kid Who Stole*',
 'Coffeezilla_Deepfakes':'Investigating AI Deepfakes*','Magnates_Ponzi':'Ponzi The Financial*','fern_ChinaScammer':"The Insane Hunt*",
 'fern_Minecraft':'How a Minecraft*','LEMMiNO_Cicada':'Cicada 3301*','LEMMiNO_MH370':'The Vanishing of Flight 370*',
 'BarelySociable_MPD':"Solving The Internet*",'Hadalogy_Challenger':'Challenger Disaster*','Blackfiles_BancoRio':'The Most Genius Bank*'}
hed=r"\b(reportedly|allegedly|according to|it'?s unclear|unclear|we don'?t know|no one knows|nobody knows|may have|might have|likely|perhaps|possibly|appears to|seems|apparently|claimed|claims|suggests?|probably|it is believed|believed to|unknown|speculat\w*|theory|theories|unconfirmed|disputed?)\b"
out={}
for k,g in files.items():
    m=glob.glob('web/downloads/'+g+' transcript.md')
    if not m: print('MISSING',k);continue
    t=pathlib.Path(m[0]).read_text()
    t=t.split('---',2)[2]
    lines=[re.sub(r'^\d+:\d+(:\d+)?\s*','',l).strip() for l in t.splitlines()]
    text=' '.join(l for l in lines if l)
    text=re.sub(r'\[(music|Music|applause|laughter)\]','',text)
    sents=[s for s in re.split(r'(?<=[.!?])\s+',text) if len(s.split())>0]
    L=[len(s.split()) for s in sents]
    words=sum(L)
    first150=' '.join(text.split()[:150])
    q=sum(1 for s in sents if s.endswith('?'))
    nums=len(re.findall(r'\$?\d[\d,.]*\s*(million|billion|%|percent)?',text))
    buts=len(re.findall(r'\b(but|however|yet)\b',text,re.I)); sos=len(re.findall(r'\b(so|therefore|which meant|as a result)\b',text,re.I))
    andthen=len(re.findall(r'\band then\b',text,re.I))
    h=len(re.findall(hed,text,re.I))
    out[k]=dict(words=words,sentences=len(L),mean=round(st.mean(L),1),median=st.median(L),sd=round(st.pstdev(L),1),
      pct_le6=round(100*sum(x<=6 for x in L)/len(L)),pct_ge25=round(100*sum(x>=25 for x in L)/len(L)),
      questions=q,q_per_1k=round(1000*q/words,1),but_per_1k=round(1000*buts/words,1),so_per_1k=round(1000*sos/words,1),
      andthen=andthen,nums_per_1k=round(1000*nums/words,1),hedges_per_1k=round(1000*h/words,1),punct=round(len(re.findall(r'[.!?]',text))/words*100,1))
    pathlib.Path(f'work/scriptcraft/first150_{k}.txt').write_text(first150)
print(json.dumps(out,indent=0))
json.dump(out,open('work/scriptcraft/stats.json','w'),indent=1)
