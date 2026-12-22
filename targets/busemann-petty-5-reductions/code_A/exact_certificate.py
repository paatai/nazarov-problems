# Curated by Paata Ivanisvili
# exact verification: K = conv{(+-40,+-40,+-40), perms (+-70,0,0), perms (+-53,+-27,+-27)}
from fractions import Fraction as F
import itertools, numpy as np
from scipy.spatial import ConvexHull
V=set()
for base in((40,40,40),(70,0,0),(53,27,27)):
    for p in itertools.permutations(base):
        for s in itertools.product((-1,1),repeat=3): V.add(tuple(a*b for a,b in zip(p,s)))
V=sorted(V); print('vertices',len(V))
def cross(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def dot(a,b): return sum(x*y for x,y in zip(a,b))
sub=lambda a,b:tuple(x-y for x,y in zip(a,b))
H=ConvexHull(np.array(V,float)); fac={}
for s in H.simplices:
    a,b,c=[V[i] for i in s]; n=cross(sub(b,a),sub(c,a)); d=dot(n,a)
    if d<0: n=tuple(-x for x in n); d=-d
    n=tuple(F(x,d) for x in n)                     # facet plane <n,x>=1, exact
    vals=[dot(n,v) for v in V]; assert max(vals)==1 # exact supporting plane
    fac.setdefault(n,[v for v,t in zip(V,vals) if t==1])
print('facets',len(fac),sorted({len(f) for f in fac.values()}))
def order(P,n):
    c=tuple(F(sum(p[i] for p in P),len(P)) for i in range(3)); e=sub(P[0],c); f=cross(n,e)
    import math
    return sorted(P,key=lambda p:math.atan2(float(dot(sub(p,c),f))/float(dot(f,f))**.5,float(dot(sub(p,c),e))/float(dot(e,e))**.5))
vol=F(0)
for n,P in fac.items():
    Q=order(P,n)
    for i in range(1,len(Q)-1): vol+=abs(F(dot(Q[0],cross(Q[i],Q[i+1])),6))
print('volume',vol,float(vol))
# every edge used by exactly two facets -> closed surface, volume is right
from collections import Counter
E=Counter()
for n,P in fac.items():
    Q=order(P,n)
    for i in range(len(Q)): E[frozenset((Q[i],Q[(i+1)%len(Q)]))]+=1
assert set(E.values())=={2}; print('edges',len(E),'Euler',len(V)-len(E)+len(fac))
res={}
for n in fac:
    # central section n^perp: vertices of K in the plane and crossing points of edges
    S=set()
    for e in E:
        a,b=tuple(e); da,db=dot(n,a),dot(n,b)
        if da==0: S.add(tuple(map(F,a)))
        if db==0: S.add(tuple(map(F,b)))
        if da*db<0: t=da/(da-db); S.add(tuple(F(x)+t*(y-x) for x,y in zip(a,b)))
    i=max(range(3),key=lambda i:abs(n[i])); j,k=[q for q in range(3) if q!=i]
    import math
    S=sorted(S,key=lambda p:math.atan2(float(p[k]),float(p[j]))); proj=abs(sum(S[q][j]*S[(q+1)%len(S)][k]-S[q][k]*S[(q+1)%len(S)][j] for q in range(len(S)))/2)
    r=proj/abs(n[i])/vol                           # h_K(u)A_K(u)/|K| with h(n)=1, A/|n|=proj/|n_i|
    res.setdefault(r,[]).append(n)
for r,L in sorted(res.items()): print('h*A/|K| =',r,'= %.8f'%float(r),'  minus 3/4 =',r-F(3,4),'>0' if r>F(3,4) else '<=0','  at',len(L),'facets, e.g. normal',tuple(str(x) for x in L[0]))
p,q=F(27,40),F(1,4); m=1-q/p; Y=min((2-q)/(1+m*m),2/(1+m)); print('hand formulas',(3-p*q)/(4-2*p*p*q),(2-q)*(4*Y-Y*Y-p*q)/(8-4*p*p*q))
