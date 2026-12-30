# Curated by Paata Ivanisvili
# search_E.py for the incidence graph of PG(2,3) (26 vertices, 52 edges) with smaller labels: R(L1), R(L2) and the non-special multiplicity at most 3. Evidence only.
import numpy as np, sys
from collections import Counter
src=open(__file__.replace('search_pg23','search_E')).read(); exec(src[:src.index("fam=[")])
def labels3(E,n,L):
    while True:
        r=[int(z) for z in rng.choice(np.arange(1,L),n,replace=False)]; A=[r[u]+r[v] for u,v in E]
        if len(set(A+r))<len(A)+n: continue
        s={(r[u]+r[v],r[w]) for u,v in E for w in (u,v)}
        if max(Counter(a-b for a in A for b in A if a!=b).values())<=3 and max(Counter(a-b for a in r for b in r if a!=b).values())<=3 and max(Counter(a-b for a in A for b in r if (a,b) not in s).values())<=3: return A+r
for q,L in ((2,2**13),(3,2**14)):
    E,n=plane(q); lam=labels3(E,n,L); print('PG(2,%d) #Lambda=%d '%(q,len(lam))+'  '.join('m=%.2f: %.4f'%(m,inf(lam,m,16*L,8,20)) for m in (.5,.25))); sys.stdout.flush()
