# Curated by Paata Ivanisvili
# The pairs of Proposition 8.1 satisfy the hypotheses of Theorem 1.7 with M = Z_1, K = 2:
# clusters C_x = {r_x+s_L : x in L} u {r_x+t_H : x in H}, x in V, inside translates of {s_L} u {t_H}.
import itertools
from collections import Counter, defaultdict
def test(p):
    F=range(p); V=list(itertools.product(F,repeat=4)); dirs=[(1,t) for t in F]+[(0,1)]
    def cosets(sub):
        seen=set(); out=[]
        for v in V:
            if v not in seen:
                c=frozenset(tuple((v[i]+s[i])%p for i in range(4)) for s in sub); seen|=c; out.append(c)
        return out
    Ls=[c for a in dirs for c in cosets([(a[0]*y%p,a[0]*z%p,a[1]*y%p,a[1]*z%p) for y in F for z in F])]
    Hs=[c for b in dirs for c in cosets([(y*b[0]%p,y*b[1]%p,z*b[0]%p,z*b[1]%p) for y in F for z in F])]
    num=iter(3**k for k in range(10**4)); r={v:next(num) for v in V}; t=[next(num) for _ in Hs]; s=[next(num) for _ in Ls]
    cl=defaultdict(list)
    for i,L in enumerate(Ls):
        for x in L: cl[x].append(r[x]+s[i])
    for j,H in enumerate(Hs):
        for x in H: cl[x].append(r[x]+t[j])
    G=s+t; RG=max(Counter(a-b for a in G for b in G if a!=b).values())
    inside=max(max(Counter(a-b for a in C for b in C if a!=b).values()) for C in cl.values())
    el=[(e,x) for x,C in cl.items() for e in C]
    across=Counter(a-b for a,x in el for b,y in el if x!=y)
    print('p=%d: #Lambda=%d, %d clusters of %d points, R({s_L}u{t_H})=%d, R(cluster)=%d, most representations across clusters=%d'%(p,len(el),len(cl),len(cl[V[0]]),RG,inside,max(across.values())))
test(2); test(3)
