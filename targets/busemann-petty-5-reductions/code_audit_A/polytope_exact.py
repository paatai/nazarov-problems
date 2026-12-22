# Curated by Paata Ivanisvili
# Independent exact check of Theorem C (rational arithmetic only, no convex hull library, no floating point in any decision).
# Route: H-description by brute force over all triples of the 38 points; volume by integration of exact slice areas (Simpson's rule is exact for
# piecewise quadratic slice areas) and by the divergence theorem; min over u of h_K(u) A_K(u) by Lemma 5 (facet normals) and, as a cross-check of Lemma 5,
# on a rational grid of directions.
from fractions import Fraction as F
from itertools import permutations, product, combinations
def orbit(p): return {tuple(s*c for s,c in zip(sg,q)) for q in permutations(p) for sg in product((1,-1),repeat=3)}
V=sorted(orbit((40,40,40))|orbit((70,0,0))|orbit((53,27,27)))
assert len(V)==38 and all(tuple(-c for c in v) in set(V) for v in V)
dot=lambda a,b:sum(x*y for x,y in zip(a,b)); sub=lambda a,b:tuple(x-y for x,y in zip(a,b))
cr=lambda a,b:(a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
# ---- facets: all planes through three points that support K
fac={}
for a,b,c in combinations(V,3):
    n=cr(sub(b,a),sub(c,a))
    if n==(0,0,0): continue
    d=dot(n,a)
    if d==0: continue
    n=tuple(F(x,d) for x in n)                                   # plane <n,x>=1
    if n in fac: continue
    vals=[dot(n,v) for v in V]
    if max(vals)==1: fac[n]=[v for v,t in zip(V,vals) if t==1]
N=list(fac)
assert all(tuple(-c for c in n) in fac for n in N)
print('facets',len(N),'vertices per facet',sorted({len(v) for v in fac.values()}))
assert all(sum(1 for n in N if dot(n,v)==1)>=3 for v in V)       # every one of the 38 points is a vertex (three independent facets, next line)
def rank3(L):
    return any(dot(a,cr(b,c))!=0 for a,b,c in combinations(L,3))
assert all(rank3([n for n in N if dot(n,v)==1]) for v in V)
# conv V = {x: <n,x> <= 1 for n in N}: enumerate the vertices of the H-polytope exactly and compare with V
W=set()
for a,b,c in combinations(N,3):
    D=dot(a,cr(b,c))
    if D==0: continue
    bc,ca,ab=cr(b,c),cr(c,a),cr(a,b); x=tuple((p+q+r)/D for p,q,r in zip(bc,ca,ab))
    if all(dot(n,x)<=1 for n in N): W.add(x)
assert W=={tuple(map(F,v)) for v in V}; print('V- and H-description agree:',len(W),'vertices')
def area2(P):                                                     # twice the area of the convex hull of rational points of the plane (monotone chain)
    P=sorted(set(P))
    if len(P)<3: return F(0)
    def half(P):
        h=[]
        for p in P:
            while len(h)>1 and (h[-1][0]-h[-2][0])*(p[1]-h[-2][1])-(h[-1][1]-h[-2][1])*(p[0]-h[-2][0])<=0: h.pop()
            h.append(p)
        return h[:-1]
    H=half(P)+half(P[::-1]); return abs(sum(F(1)*(H[i][0]*H[(i+1)%len(H)][1]-H[i][1]*H[(i+1)%len(H)][0]) for i in range(len(H))))
def section(w,c=F(0)):                                            # points of conv V on <w,x>=c : vertices and all chords v v' (chords of K suffice, the hull is taken)
    val=[dot(w,v) for v in V]; S=[tuple(map(F,v)) for v,t in zip(V,val) if t==c]
    for (v,s),(u,t) in combinations(list(zip(V,val)),2):
        if (s-c)*(t-c)<0: l=(c-s)/F(t-s); S.append(tuple(a+l*(b-a) for a,b in zip(v,u)))
    return S
def A_over_norm(w):                                               # A_K(w/|w|)/|w| = area of the projection of K cap w^perp along coordinate i, divided by |w_i|
    i=max(range(3),key=lambda i:abs(w[i])); j,k=[q for q in range(3) if q!=i]
    return area2([(p[j],p[k]) for p in section(w)])/2/abs(w[i])
# ---- volume, two ways
vol=F(0)
for n,P in fac.items():                                           # cone over the facet: (1/3)*(area of projection)/|n_i| * h with <n,x>=1
    i=max(range(3),key=lambda i:abs(n[i])); j,k=[q for q in range(3) if q!=i]
    vol+=area2([(p[j],p[k]) for p in P])/2/abs(n[i])/3
lev=sorted({F(v[0]) for v in V}); vol2=F(0)
def slice_(c): return area2([(p[1],p[2]) for p in section((1,0,0),c)])/2
for a,b in zip(lev,lev[1:]):
    vol2+=(b-a)*(slice_(a)+4*slice_((a+b)/2)+slice_(b))/6         # slice area is quadratic between consecutive vertex levels
print('volume',vol,'(cones)',vol2,'(slices)'); assert isinstance(vol,F) and isinstance(vol2,F) and vol==vol2==965680
hK=lambda w:max(dot(w,v) for v in V)
q=lambda w:hK(w)*A_over_norm(w)/vol                               # h_K(u) A_K(u)/|K| for u=w/|w|
res={}
for n in N: res.setdefault(q(n),[]).append(n)
for r in sorted(res): print('facet normals:',r,float(r),'minus 3/4 =',r-F(3,4),'number',len(res[r]))
m=min(res); assert m==F(2191455,2921182)>F(3,4)
# ---- cross-check of Lemma 5 on all primitive integer directions with entries <= 12 (fundamental domain only: K is invariant under the cube group)
from math import gcd
cnt=0; best=None
for a in range(1,13):
    for b in range(0,a+1):
        for c in range(0,b+1):
            if gcd(gcd(a,b),c)!=1: continue
            t=q((a,b,c)); cnt+=1; assert t>=m,(a,b,c,t)
            if best is None or t<best[0]: best=(t,(a,b,c))
print('integer directions tested',cnt,'smallest value',best[0],float(best[0]),'at',best[1])
# ---- control: ellipsoid value 3/4, cube and octahedron
print('ellipsoid: pi/(4 pi/3) = 3/4')
