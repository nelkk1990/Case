import json,urllib.request,urllib.parse,concurrent.futures as cf,time
Q={"javice":('"Charlie Javice"',"charlie javice"),"ozy":('"Carlos Watson"',"carlos watson"),"smith_ai_music":('"Michael Smith" streaming fraud',"ai music fraud"),
"rinsch":('"Carl Rinsch"',"carl rinsch"),"ding":('"Linwei Ding"',"linwei ding"),"davis_lu":('"Davis Lu"',"davis lu"),"gotbit":('Gotbit OR "Token Mirrors"',"gotbit"),
"wagenius":('"Wagenius"',"cameron wagenius"),"urban":('"Noah Urban"',"noah urban"),"raccoon":('"Raccoon Infostealer" OR Sokolovsky',"raccoon stealer"),
"nullbulge":('NullBulge OR "Ryan Kramer" Disney',"nullbulge"),"powerschool":('PowerSchool hack OR breach',"powerschool hack"),"malone_lam":('"Malone Lam"',"malone lam"),
"labhost":('LabHost',"labhost"),"qian":('"Zhimin Qian" OR "Qian Zhimin"',"qian zhimin"),"sms_blaster":('"SMS blaster"',"sms blaster"),
"phantom_ohio":('"phantom hacker"',"phantom hacker scam"),"ky_grandparent":('"grandparent scam"',"grandparent scam"),"ayeni":('"real estate wire fraud" OR "closing scam"',"real estate wire fraud"),
"amazon_iliad":('Amazon Prime FTC settlement',"amazon prime settlement"),"athena":('"Athena Bitcoin"',"bitcoin atm scam"),"nate_ai":('"Albert Saniger" OR "Nate app"',"nate ai app"),
"moucka":('"Moucka"',"connor moucka"),"lockbit":('LockBit',"lockbit"),"baratov":('"Karim Baratov"',"karim baratov"),"okeke":('"Invictus Obi" OR "Obinwanne Okeke"',"invictus obi"),
"poulsen":('"Kevin Poulsen"',"kevin poulsen"),"gonzalez":('"Albert Gonzalez" hacker',"albert gonzalez"),"kubient":('Kubient',"kubient"),"safemoon":('SafeMoon',"safemoon"),
"ikebudu":('Ikebudu',"maxwell ikebudu"),"hushpuppi":('Hushpuppi',"hushpuppi")}
def gdelt(q):
    u="https://api.gdeltproject.org/api/v2/doc/doc?query="+urllib.parse.quote(q)+"&mode=timelinevolraw&timespan=12m&format=json"
    for i in range(4):
        try:
            d=json.loads(urllib.request.urlopen(u,timeout=40).read())
            s=d["timeline"][0]["data"]; tot=sum(x["value"] for x in s); last90=sum(x["value"] for x in s[-90:])
            return tot,last90
        except Exception as e: time.sleep(5)
    return None,None
def ac(q):
    u="https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&hl=en&gl=US&q="+urllib.parse.quote(q)
    try: return json.loads(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=15).read().decode("utf-8","ignore"))[1]
    except Exception as e: return ["ERR"]
import sys,os
out=json.load(open("demand.json")) if os.path.exists("demand.json") else {}
for k,(g,a) in Q.items():
    if k in out and out[k]["news_12m"] is not None: continue
    t,l=gdelt(g); out[k]={"gdelt_q":g,"news_12m":t,"news_90d":l,"ac_q":a,"ac":ac(a)}
    json.dump(out,open("demand.json","w"),indent=1); print(k,t,l,len(out[k]["ac"]),"|"," ; ".join(out[k]["ac"][:6]),flush=True); time.sleep(5.5)
json.dump(out,open("demand.json","w"),indent=1)
