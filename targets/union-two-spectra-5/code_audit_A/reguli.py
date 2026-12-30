# Curated by Paata Ivanisvili
# Explicit pairs that are covered neither by Theorem 9 nor by Corollary 3 with fixed constants. V = 2x2 matrices over F_p,
# U_a = a(x)F_p^2, W_b = F_p^2(x)b, a, b in P^1(F_p). Lambda_1 = {r_x+s_L : x in L}, L = cosets of the U_a; Lambda_2 = {r_x+t_M : x in M}, M = cosets of the W_b.
import itertools
from collections import Counter
def run(p):
    V=list(itertools.product(range(p),repeat=4)); P1=[(1,c) for c in range(p)]+[(0,1)]; F=list(itertools.product(range(p),repeat=2))
    ten=lambda a,b:(a[0]*b[0]%p,a[0]*b[1]%p,a[1]*b[0]%p,a[1]*b[1]%p); add=lambda u,w:tuple((x+y)%p for x,y in zip(u,w))
    cos=lambda S:{frozenset(add(v,w) for w in S) for v in V}
    L=[A for a in P1 for A in cos([ten(a,f) for f in F])]; M=[B for b in P1 for B in cos([ten(f,b) for f in F])]
    onL={v:[i for i,A in enumerate(L) if v in A] for v in V}; onM={v:[i for i,B in enumerate(M) if v in B] for v in V}
    mult=Counter((i,j) for v in V for i in onL[v] for j in onM[v]); c4=max(Counter((i,k) for v in V for i,k in itertools.combinations(onL[v],2)).values())
    part=Counter(sum(1 for j in onM[v] if mult[i,j]==p) for v in V for i in onL[v]); rich={}
    for (i,j),m in mult.items():
        if m==p: rich.setdefault(j,[]).append(i)
    cod=max(Counter((i,k) for l in rich.values() for i,k in itertools.combinations(sorted(l),2)).values())
    print('p=%d: #Lambda_1=#Lambda_2=%d, common points of two sets L: <=%d (no 4-cycle), values of M(s_L-t_M): %s, partners with M=p: %s, codegree of the rich graph (<= R(K_T), T<p): %d'%(p,len(V)*(p+1),c4,sorted(set(mult.values())),dict(part),cod))
for p in (2,3,5): run(p)
