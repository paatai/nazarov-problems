# Curated by Paata Ivanisvili
# Two disjoint spreads of planes in F_p^4: Lambda_1 = {r_x+s_L}, Lambda_2 = {r_x+t_M} (x a point of the line L, M of the two affine planes).
# Checks: no 4-cycles (R=1 for dissociate labels), multiplicity of s_L-t_M is |L n M| in {0,1,p}, and every element has p+1 partners with multiplicity p.
import itertools, random
from collections import Counter
def run(p,seed=1):
    V=list(itertools.product(range(p),repeat=4)); idx={v:i for i,v in enumerate(V)}; nz=[v for v in V if any(v)]
    span=lambda a,b: frozenset(tuple((x*a[i]+y*b[i])%p for i in range(4)) for x in range(p) for y in range(p))
    planes=set()
    for a in nz:
        for b in nz:
            s=span(a,b)
            if len(s)==p*p: planes.add(s)
    planes=list(planes); rnd=random.Random(seed)
    def spread(avail):
        by={v:[P for P in avail if v in P] for v in nz}
        def rec(ch,cov):
            if len(cov)==len(nz): return ch
            v=min((w for w in nz if w not in cov),key=lambda w:sum(1 for P in by[w] if not (P-{(0,)*4})&cov))
            c=[P for P in by[v] if not (P-{(0,)*4})&cov]; rnd.shuffle(c)
            for P in c:
                r=rec(ch+[P],cov|(P-{(0,)*4}))
                if r: return r
            return None
        return rec([],frozenset())
    S1=spread(planes); S2=spread([P for P in planes if P not in S1])
    add=lambda u,P: frozenset(tuple((u[i]+w[i])%p for i in range(4)) for w in P)
    L1={add(u,P) for P in S1 for u in V}; L2={add(u,P) for P in S2 for u in V}
    assert len(L1)==len(L2)==p*p*(p*p+1)
    assert all(len(A&B)<=1 for A,B in itertools.combinations(L1,2)) and all(len(A&B)<=1 for A,B in itertools.combinations(L2,2))
    mult=Counter(len(A&B) for A in L1 for B in L2)
    part=Counter(sum(1 for B in L2 if x in B and len(A&B)==p) for A in L1 for x in A)
    n=sum(len(A) for A in L1)+sum(len(B) for B in L2); sp=sum(len(A&B) for A in L1 for B in L2 if len(A&B)==p)
    print('p=%d: #Lambda=%d, intersection sizes %s, partners of multiplicity p per element of Lambda_1: %s, special pairs/#Lambda = %.2f'%(p,n,dict(mult),dict(part),sp/n))
run(2); run(3)
