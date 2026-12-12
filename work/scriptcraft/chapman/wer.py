import json,re,jiwer
R=json.load(open('kokoro_render/roundtrip.json'))
lex=json.load(open('../kokoro_lexicon.json')); inv={v:k for k,v in lex['respell'].items()}
ONES="zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS="_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()
def w(n):
    if n<20: return ONES[n]
    if n<100: return TENS[n//10]+('' if n%10==0 else ' '+ONES[n%10])
    if n<1000: return ONES[n//100]+' hundred'+('' if n%100==0 else ' '+w(n%100))
    if n<1000000: return w(n//1000)+' thousand'+('' if n%1000==0 else ' '+w(n%1000))
    return w(n//1000000)+' million'+('' if n%1000000==0 else ' '+w(n%1000000))
def year(n): return w(n//100)+' '+w(n%100) if 1900<n<2100 and n%100 else w(n)
ORD={'1st':'first','2nd':'second','3rd':'third','7th':'seventh','8th':'eighth','22nd':'twenty second','24th':'twenty fourth','25th':'twenty fifth','28th':'twenty eighth'}
def numw(m):
    s=m.group(0).replace(',','')
    if s in ORD: return ORD[s]
    if '.' in s: a,b=s.split('.'); return w(int(a))+' point '+' '.join(ONES[int(c)] for c in b)
    n=int(re.sub(r'\D','',s)); return year(n) if 1900<n<2100 else w(n)
def norm(t):
    t=t.replace('$','')
    t=re.sub(r'\d[\d,]*(\.\d+)?(st|nd|rd|th)?',numw,t)
    t=t.lower().replace('-',' '); t=re.sub(r"\band\b",' ',t)
    t=re.sub(r"[^a-z' ]",' ',t); return re.sub(r'\s+',' ',t).strip()
E=N=0; out=[]
for k in sorted(R,key=int):
    ref=R[k]['ref']
    for v,o in inv.items(): ref=ref.replace(v,o)
    r,h=norm(ref),norm(R[k]['hyp']); o=jiwer.process_words(r,h)
    e=o.substitutions+o.deletions+o.insertions; n=len(r.split()); E+=e; N+=n
    out.append(f"| {R[k]['chapter']} | {n} | {100*e/n:.1f}% |")
    if '-v' in __import__('sys').argv:
        for a in o.alignments[0]:
            if a.type!='equal': print(k,a.type,' '.join(r.split()[a.ref_start_idx:a.ref_end_idx]),'->',' '.join(h.split()[a.hyp_start_idx:a.hyp_end_idx]))
print('\n'.join(out)); print(f'overall WER {100*E/N:.1f}% ({E}/{N})')
allh=' '.join(R[k]['hyp'] for k in R)
for x in ['Dandong','Busan','Seychelles','Chapman','Litchfield','Didenko','Oleksandr','Shenyang','Yanji','Abuja','Karachi','Surrey','LinkedIn','Exhibit A']:
    print(x, len(re.findall(x,allh,re.I)))
