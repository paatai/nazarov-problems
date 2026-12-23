# Curated by Paata Ivanisvili
# Exact (rational) test of the identities behind Theorem D of constructor_A2.md on polytopes K=-K in R^3, written independently of code_A/check_D.py.
# p=||.||_K, facets {<n_i,x>=1}, S_i = |F_i| v_i.  On the cone over the edge e=F_i cap F_j:  D^2 p = (n_i-n_j) x (n_i-n_j)/|n_i-n_j| * H^2.
# I1(g), I2(g): images of g Delta_M p and g |grad p|_M^2 dx under p are I1 r^2 dr and I2 r^3 dr (n=3).  Claim (all K):
#   3 I2(g) - I1(g) = int |v|_M^2 A_K(v) dS_K(v) for g=h_{Pi K},   = int |v|_M^2 / h_K(v) dS_K(v) for g=p.
# So for g=psi=h_{Pi K}-C p the difference is 0 as soon as h_K A_K = C on the facet normals: this is (D1).
import contextlib, io, itertools
from fractions import Fraction as F
from itertools import permutations, product
src=open('polytope_exact.py').read().split('# ---- cross-check of Lemma 5')[0].split('\n')
src='\n'.join("V=VV" if l.startswith('V=sorted') else l for l in src)
src=src.replace("assert len(V)==38 and all(","assert all(").replace(" and vol==vol2==965680"," and vol==vol2").replace("assert m==F(2191455,2921182)>F(3,4)","")
orbit=lambda p:{tuple(s*c for s,c in zip(sg,q)) for q in permutations(p) for sg in product((1,-1),repeat=3)}
B={'cube':orbit((1,1,1)),'octahedron':orbit((1,0,0)),'rhombic dodecahedron':orbit((1,1,1))|orbit((2,0,0)),'K0':orbit((40,40,40))|orbit((70,0,0))|orbit((53,27,27))}
Ms=[((1,0,0),(0,1,0),(0,0,1)),((2,1,0),(1,3,-1),(0,-1,5)),((7,-2,3),(-2,4,1),(3,1,6))]
dot=lambda a,b:sum(x*y for x,y in zip(a,b)); cr=lambda a,b:(a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
sub=lambda a,b:tuple(x-y for x,y in zip(a,b))
for name,P in B.items():
    g={'VV':sorted(P)}
    with contextlib.redirect_stdout(io.StringIO()): exec(src,g)
    fac=g['fac']; vol=g['vol']; S={}; cone={}
    for n,Q in fac.items():
        i=max(range(3),key=lambda i:abs(n[i])); j,k=[q for q in range(3) if q!=i]
        a=g['area2']([(q[j],q[k]) for q in Q])/2/abs(n[i]); S[n]=tuple(a*c for c in n); cone[n]=a/3
    h=lambda x:sum(abs(dot(x,s)) for s in S.values())/2
    def seg(a,b):                                              # int_0^1 h_{Pi K}((1-t)a+tb) dt, exact
        r=F(0)
        for s in S.values():
            x,y=dot(a,s),dot(b,s)
            r+=(abs(x)+abs(y))/2 if x*y>=0 else (x*x+y*y)/(2*(abs(x)+abs(y)))
        return r/2
    def order(n,Q):                                            # cyclic order of the vertices of a facet
        e={v:[w for w in Q if w!=v and sum(1 for m in fac if dot(m,v)==1 and dot(m,w)==1)==2] for v in Q}
        c=[Q[0]]; prev=None
        while len(c)<len(Q):
            nx=[w for w in e[c[-1]] if w!=prev][0]; prev=c[-1]; c.append(nx)
        return c
    def clip(poly,s):                                          # part of the polygon with <y,s> >= 0
        out=[]
        for a,b in zip(poly,poly[1:]+poly[:1]):
            x,y=dot(a,s),dot(b,s)
            if x>=0: out.append(a)
            if x*y<0: t=x/(x-y); out.append(tuple(p+t*(q-p) for p,q in zip(a,b)))
        return out
    def moment(poly,n,s):                                      # int_{poly} <y,s> d(cone volume*3), by the triangulation from a vertex: 3 vol(0,a,b,c)*mean
        r=F(0)
        for b,c in zip(poly[1:],poly[2:]): r+=abs(dot(poly[0],cr(b,c)))/2*(dot(poly[0],s)+dot(b,s)+dot(c,s))/3
        return r
    facets={n:[tuple(map(F,v)) for v in order(n,Q)] for n,Q in fac.items()}
    edges=set()
    for n,c in facets.items():
        for a,b in zip(c,c[1:]+c[:1]): edges.add(frozenset((a,b)))
    mh={n:sum(moment(clip(c,s),n,s)-moment(clip(c,tuple(-t for t in s)),n,s) for s in S.values())/2 for n,c in facets.items()}   # int h_{Pi K}
    es=[]
    for e in edges:
        a,b=tuple(e); ns=[n for n in fac if dot(n,a)==1 and dot(n,b)==1]; assert len(ns)==2
        d=sub(ns[0],ns[1]); w=cr(a,b); i=max(range(3),key=lambda i:abs(d[i])); es.append((d,abs(w[i]/d[i]),seg(a,b)))
    ok=True; out=[]
    for M in Ms:
        q=lambda x:sum(M[i][j]*x[i]*x[j] for i in range(3) for j in range(3))
        I1h=sum(q(d)*r*s for d,r,s in es); I1p=sum(q(d)*r for d,r,s in es)
        I2h=sum(q(n)*mh[n] for n in fac);  I2p=sum(q(n)*3*cone[n] for n in fac)
        R1=sum(3*cone[n]*g['A_over_norm'](n)*q(n) for n in fac); R2=sum(3*cone[n]*q(n) for n in fac)
        ok&=(3*I2h-I1h==R1 and 3*I2p-I1p==R2)
        cs={g['q'](n)*vol for n in fac}
        if len(cs)==1: C=cs.pop(); out.append((3*(I2h-C*I2p)-(I1h-C*I1p),I2h-C*I2p))
    print('%-22s identities for h_PiK and for ||.||_K exact for 3 matrices M: %s;  psi: [3 I2 - I1, I2] = %s'%(name,ok,[[str(t) for t in o] for o in out] or 'h_K A_K not constant on the facet normals'))
    assert ok
