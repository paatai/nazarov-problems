# Curated by Paata Ivanisvili
# step 1 of the merge: replacements of paper audit 1 (issues 1-15), except those that are replaced or combined in merge2.py
import re
EX="/cursor/stores/bc-1e1b46d6-99db-5083-8790-16a4527f3ca5/exchange/"
s=open(EX+"integration/n213W/paper/heat-smoothing-gauss-space/main.tex").read()
a=open(EX+"n213_AUDIT_paper_1.md").read(); a=a[a.index("## Issues"):a.index("**New entries of the bibliography**")]
parts=re.split(r"\n\*\*(\d+) \(",a)[1:]
P=[]
for k in range(0,len(parts),2):
    for o,n in re.findall(r"Replace\n```\n(.*?)\n```\nby\n```\n(.*?)\n```",parts[k+1],re.S): P.append((int(parts[k]),o,n))
print(len(P),[p[0] for p in P])
skip={15}                       # combined with audit 2, issue 12, in merge2.py
for i,o,n in P:
    if i in skip: continue
    assert s.count(o)==1,(i,s.count(o),o[:60]); s=s.replace(o,n)
b=open(EX+"n213_AUDIT_paper_1.md").read(); b=b[b.index("**New entries of the bibliography**"):]; b=re.search(r"```\n(.*?)\n```",b,re.S).group(1)
E={re.search(r"\\bibitem\[[^\]]*\]\{(\w+)\}",l).group(1):l for l in b.split("\n") if l.startswith("\\bibitem")}
print(sorted(E))
def before(key,new):
    global s
    m=re.search(r"\\bibitem\[[^\]]*\]\{"+key+r"\}",s); assert m,key; s=s[:m.start()]+new+"\n\n"+s[m.start():]
before("CGR10",E["CCLZ26"]); before("EI23",E["EI20"]); before("HI26",E["EM90"]); 
i=s.index(r"\bibitem[HMO17]"); s=s[:i]+E["HI26a"]+"\n\n"+s[i:]
before("Jan97",E["Hu16"]+"\n\n"+E["IN22"]+"\n\n"+E["Iva26"]); before("Mey84",E["Lie90"]+"\n\n"+E["LS23"])
open("/tmp/n213w/v1/m1.tex","w").write(s); print("ok",len(s))
