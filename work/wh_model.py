import numpy as np
rng=np.random.default_rng(7)
# Monte Carlo of a new channel posting 2 long-forms/week (~8.7/month), 24 months.
# Per-video 30-day views ~ lognormal. Calibration anchor (vidIQ, 137k new long-form channels, 2025):
# median video ~180-272 views at 30d; median best-of-first-10 = 1,948 -> sigma ~1.4.
# A video's views within 12 months = 30d views * tail multiplier (evergreen docs keep earning).
SC={
 'bear':dict(q=0.6, ramp=0.03, cap=2,  sigma=1.3, tail=1.5, avd=2.5, subs_per_1k=6),
 'base':dict(q=1.5, ramp=0.08, cap=4,  sigma=1.5, tail=1.8, avd=4.0, subs_per_1k=7),
 'bull':dict(q=3.0, ramp=0.12, cap=8,  sigma=1.6, tail=2.0, avd=5.5, subs_per_1k=9),
}
MED=220  # median 30d views for a typical new long-form channel's video
N=4000; months=24; vpm=104/12
def run(p):
    hit_h=np.full(N,np.nan); hit_s=np.full(N,np.nan); hit_both=np.full(N,np.nan)
    hrs12=np.zeros(N)
    for i in range(N):
        mon_views=np.zeros(months+12)
        for m in range(months):
            k=rng.poisson(vpm)
            mult=p['q']*min(1+p['ramp']*m, p['cap'])  # library/audience effect, capped
            v30=MED*mult*np.exp(rng.normal(0,p['sigma'],k))
            tot=v30*p['tail']
            # 1/tail of lifetime-in-12mo arrives in month 0, rest spread over months 1-11
            mon_views[m]+=v30.sum()
            rest=(tot-v30).sum()/11
            mon_views[m+1:m+12]+=rest
        hours=mon_views*p['avd']/60
        subs=np.cumsum(mon_views)*p['subs_per_1k']/1000
        roll=np.array([hours[max(0,m-11):m+1].sum() for m in range(months)])
        hrs12[i]=roll[11]
        h=np.where(roll>=8000)[0]; s=np.where(subs[:months]>=1000)[0]
        b=np.where((roll>=8000)&(subs[:months]>=1000))[0]
        if len(h): hit_h[i]=h[0]+1
        if len(s): hit_s[i]=s[0]+1
        if len(b): hit_both[i]=b[0]+1
    return hit_h,hit_s,hit_both,hrs12
out=[]
for name,p in SC.items():
    h,s,b,h12=run(p)
    def pct(x,mm): return 100*np.mean(x<=mm)
    out.append((name, pct(b,6),pct(b,9),pct(b,12),pct(b,18),pct(b,24), np.nanmedian(b), np.percentile(h12,[10,50,90]), pct(s,12)))
for o in out:
    print(f"{o[0]}: P(YPP-eligible by m6/9/12/18/24) = {o[1]:.0f}% / {o[2]:.0f}% / {o[3]:.0f}% / {o[4]:.0f}% / {o[5]:.0f}%; median month (of those that hit) = {o[6]}; rolling-12m hours at month 12 P10/P50/P90 = {o[7].round(0)}; P(1k subs by m12)={o[8]:.0f}%")
