import json,sys,urllib.request
def q(term):
    body={"query":{"bool":{"must":[{"bool":{"should":[{"match_phrase":{"WM":{"query":term}}}]}}]}},"size":15,"_source":["wordmark","alive","statusDescription","internationalClass","ownerName","registrationNumber","serialNumber"]}
    r=urllib.request.Request("https://tmsearch.uspto.gov/prod-stage-v1-0-0/tmsearch",data=json.dumps(body).encode(),headers={"Content-Type":"application/json","User-Agent":"Mozilla/5.0","Origin":"https://tmsearch.uspto.gov"})
    d=json.load(urllib.request.urlopen(r,timeout=30))
    hits=d["hits"]["hits"]
    print(f"## {term}: {d['hits']['totalValue']} hits")
    for h in hits:
        s=h["source"]; print("  ",s.get("wordmark"),"| live" if s.get("alive") else "| dead",s.get("statusDescription"),s.get("internationalClass"),s.get("ownerName"), h["id"])
for t in sys.argv[1:]:
    try: q(t)
    except Exception as e: print(t,"ERR",e)
