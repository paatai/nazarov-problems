# Curated by Paata Ivanisvili
# Remark 6.13(b): the convex hull K of the points (+-1,0,0), (+-3/5,4/5,0), (+-2/15,14/15,+-1/3). Facets with rational numbers; surface area, centroid of the boundary and mean width in ball arithmetic (python-flint).
# K contains (+-1,0,0) and lies in the unit ball, so o(K) = 0 and R(K) = 1. Mean width = (1/(4 pi)) * sum over the edges of length * exterior angle.
from fractions import Fraction as F
from itertools import combinations
from flint import arb, fmpq, ctx
ctx.prec=100
P=[(F(s),F(0),F(0)) for s in (1,-1)]+[(F(3*s,5),F(4,5),F(0)) for s in (1,-1)]+[(F(2*s,15),F(14,15),F(t,3)) for s in (1,-1) for t in (1,-1)]
assert all(sum(x*x for x in p)==1 for p in P)
sub=lambda a,b:tuple(x-y for x,y in zip(a,b)); dot=lambda a,b:sum(x*y for x,y in zip(a,b)); cross=lambda a,b:(a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
A=lambda q:arb(fmpq(q.numerator,q.denominator))
faces={}
for t in combinations(range(8),3):
    n=cross(sub(P[t[1]],P[t[0]]),sub(P[t[2]],P[t[0]])); c=dot(n,P[t[0]]); v=[dot(n,p)-c for p in P]
    if max(v)>0 and min(v)<0: continue
    if max(v)>0: n=tuple(-x for x in n)
    faces.setdefault(frozenset(i for i in range(8) if v[i]==0),n)
S=arb(0); b=[arb(0)]*3
for f,n in faces.items():
    # sum over the triangles of a fan; order the vertices around their mean by exact orientation tests
    I=list(f); o=I[0]; rest=I[1:]; import functools
    rest.sort(key=functools.cmp_to_key(lambda i,j:-1 if dot(n,cross(sub(P[i],P[o]),sub(P[j],P[o])))>0 else 1))
    for i,j in zip(rest,rest[1:]):
        w=cross(sub(P[i],P[o]),sub(P[j],P[o])); assert dot(n,w)>0; ar=A(dot(w,w)).sqrt()/2; S+=ar
        for k in range(3): b[k]+=ar*A((P[o][k]+P[i][k]+P[j][k])/3)
edges=[(e,[n for f,n in faces.items() if set(e)<=f]) for e in combinations(range(8),2)]; edges=[(e,n) for e,n in edges if len(n)==2]
W=arb(0)
for (i,j),(n,m) in edges:
    L=sub(P[i],P[j]); W+=A(dot(L,L)).sqrt()*(A(dot(n,m))/(A(dot(n,n))*A(dot(m,m))).sqrt()).acos()
W/=4*arb.pi(); b=[x/S for x in b]; q=(b[0]**2+b[1]**2+b[2]**2).sqrt()/W
print('vertices 8, edges %d, facets %d, Euler %d; facets by number of vertices: %s'%(len(edges),len(faces),8-len(edges)+len(faces),sorted(map(len,faces))))
print('b =',[x.str(12) for x in b]); print('mean width =',W.str(12),'  |b-o|/w =',q.str(12)); assert q>arb('0.3596') and q<arb('0.3597'); print('0.3596 < |b-o|/w < 0.3597: PROVED')
