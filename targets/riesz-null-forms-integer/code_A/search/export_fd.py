# Curated by Paata Ivanisvili
import json,sys
from fractions import Fraction as Fr
recs=[]; want={}
for fn in ("certs48.json","certs56.json","certs53.json"):
    try: o=json.load(open(fn))
    except Exception: continue
    for c in o:
        if c["d"]<53: continue
        if c["s"] in want and want[c["s"]]["k"]<=c["k"]: continue
        want[c["s"]]=c
for s in sorted(want):
    c=want[s]; b={k:Fr(v) for k,v in c["beta"].items()}; b["1,0"]=b.get("1,0",Fr(0))-1
    recs.append({"s":s,"d":c["d"],"H":c["H"],"l0":c["l0"],"k":c["k"],"c":c["c"],"beta":{k:str(v) for k,v in sorted(b.items(),key=lambda t:tuple(map(int,t[0].split(',')))) if v!=0}})
json.dump(recs,open("/agent/repos/nazarov-problems/targets/riesz-null-forms-integer/code_A/certificates_fd.json","w"),indent=0)
print([(r["s"],r["d"],r["k"]) for r in recs])
