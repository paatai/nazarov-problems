# Curated by Paata Ivanisvili
# audit 1: proposed fixes for the sheets N189, N190 (applied to copies of the sheets before the merge)
# usage: python3 apply_fixes_sheets.py OUTPUT_FOLDER REPOSITORY
import sys
R=sys.argv[2]+'/problems/'
N189=R+'N189-is-a-b-absolutely-continuous-when-d-a-d-b-1-and/problem.tex'; N190=R+'N190-lebesgue-measure-of-c-a-c-b-peres-shmerkin-quest/problem.tex'
F={N189:[
 (r"The general theorem treats two multiplicatively independent integer bases with arbitrary digit sets and weights, if the sum",
  r"The general theorem treats two multiplicatively independent integer bases, arbitrary sets of at least two ordinary digits in each base and arbitrary positive weights, if the sum"),
 (r"for two integer bases and arbitrary digit sets; it has not been refereed.",
  r"for two integer bases and arbitrary sets of ordinary digits; it has not been refereed."),
 (r"it contains the reciprocals of all Pisot and Salem numbers, and",
  r"it contains the reciprocals of all integers $\ge3$, of all Pisot numbers and of all Salem numbers, and")],
 N190:[]}
for p,L in F.items():
    s=open(p).read()
    for a,b in L:
        n=s.count(a); print(p.split('/')[-2][:4],n,a[:70]); assert n==1
        s=s.replace(a,b)
    open(sys.argv[1]+'/'+p.split('/')[-2][:4]+'.tex','w').write(s)
s=open(N190).read(); i=s.find('there is a set $E\\subset(0,1)$ of Hausdorff dimension zero such that'); print(s[i:i+900])
