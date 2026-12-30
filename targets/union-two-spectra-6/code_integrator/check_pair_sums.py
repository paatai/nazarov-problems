# Curated by Paata Ivanisvili
"""Exact check of the statements on common pair sums in constructor_B4_v2.md, Section 5 (additions of the hostile auditor).
S(A,B) = share of the pairs of different elements of A whose sum is a sum of two different elements of B.  Evidence for the limits, exact for each example."""
from itertools import combinations
def b2(A):                       # every sum a+a' (a=a' allowed) has one unordered representation
    s=set(); L=list(A)
    for i,x in enumerate(L):
        for y in L[i:]:
            t=tuple(u+v for u,v in zip(x,y))
            if t in s: return False
            s.add(t)
    return True
def share(A,B):
    f=lambda M:{tuple(u+v for u,v in zip(x,y)) for x,y in combinations(M,2)}
    a,b=f(A),f(B); return len(a&b),len(a)
def modp(M,p): return [(x%p,y%p,z%p,l) for x,y,z,l in M]
def b2p(A,p):
    s=set(); L=list(A)
    for i,x in enumerate(L):
        for y in L[i:]:
            t=((x[0]+y[0])%p,(x[1]+y[1])%p,(x[2]+y[2])%p,x[3]+y[3])
            if t in s: return False
            s.add(t)
    return True
def sharep(A,B,p):
    f=lambda M:{((x[0]+y[0])%p,(x[1]+y[1])%p,(x[2]+y[2])%p,x[3]+y[3]) for x,y in combinations(M,2)}
    a,b=f(A),f(B); return len(a&b),len(a)
for p in (11,23,31,61,101):
    c=1; P=[(x,x*x,x**3) for x in range(p)]; Q=[(y,y*y+c,y**3+3*c*y) for y in range(p)]
    A=modp([q+(0,) for q in P]+[q+(1,) for q in Q],p); B=modp([q+(0,) for q in Q]+[q+(1,) for q in P],p)
    assert not set(A)&set(B) and b2p(A,p) and b2p(B,p) and b2(A) and b2(B)
    u,v=sharep(A,B,p); w,z=share(A,B)          # in F_p^3 x Z; in Z^4 with digits 0..p-1, i.e. in Z with the base 2p (sums of two digits are < 2p)
    print('p=%3d n=%3d: B_2, disjoint; S in F_p^3 x Z = %.4f, S in Z = %.4f'%(p,2*p,u/v,w/z))
print('limits 3/4 = 0.75 and 31/54 = %.4f'%(31/54))
for A,B in (({0,2,10,25,36,37,54,57},{1,11,24,26,35,38,55,56}),({3,4,13,18,34,40,42,83,90,94},{0,7,10,21,37,39,45,86,87,91})):
    A=[(a,) for a in A]; B=[(b,) for b in B]; assert b2(A) and b2(B) and not set(A)&set(B); u,v=share(A,B); print('n=%d: S=%d/%d=%.3f'%(len(A),u,v,u/v))
