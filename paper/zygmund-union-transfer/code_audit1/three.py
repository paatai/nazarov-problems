# Curated by Paata Ivanisvili
# Paper audit 1 (zygmund-union-transfer): Section 8.3 for random linear 3-graphs; Lemma 6.1 for random data is not tested here.
import random, itertools
from collections import Counter
random.seed(5)
def test(nv,tries):
    S=[]; used=set()
    for _ in range(tries):
        t=tuple(sorted(random.sample(range(nv),3)))
        prs=set(itertools.combinations(t,2))
        if prs&used: continue
        used|=prs; S.append(t)
    nb={v:set() for v in range(nv)}
    for a,b in used: nb[a].add(b); nb[b].add(a)
    Rn=max([len(nb[a]&nb[b]) for a in range(nv) for b in range(a)]+[1])
    r=[3**i for i in range(nv)]
    num=lambda e: sum(r[v] for v in e)
    L1={num((v,)):(v,) for v in range(nv)}; L2={num(e):e for e in used if num(e) not in L1}; L3={num(e):e for e in S if num(e) not in L1 and num(e) not in L2}
    R=lambda X: max(list(Counter(a-b for a in X for b in X if a!=b).values())+[0])
    ok=R(L1)<=1 and R(L2)<=Rn and R(L3)<=1
    sp=0
    L=[L1,L2,L3]
    for i in range(3):
        for j in range(3):
            if i==j: continue
            c=Counter()
            for a,e in L[i].items():
                for b,f in L[j].items():
                    special=abs(i-j)==1 and (set(e)<=set(f) or set(f)<=set(e))
                    if not special: c[a-b]+=1
                    elif i>j: sp+=1
            ok&=max(c.values(),default=0)<=1
    return ok,len(S),Rn,sp<=3*sum(map(len,L))
res=[test(random.randint(6,16),random.randint(5,200)) for _ in range(60)]
print('all statements of Section 8.3 hold:',all(x[0] and x[3] for x in res),'; largest R',max(x[2] for x in res),'; most triples',max(x[1] for x in res))
