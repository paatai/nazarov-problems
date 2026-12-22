# Curated by Paata Ivanisvili
# (1) floating-point scan of h_K(u)A_K(u)/|K| and of rho_K(t)|K|t^perp|/|K| over random directions for K0 (illustration, not a proof);
# (2) exact Busemann area of the boundary, sum_F |F| pi / A_K(v_F), for cube, octahedron, rhombic dodecahedron, K0;
# (3) exact check that h_K A_K is constant on the facet normals of the cube, the octahedron and the rhombic dodecahedron ("weak" solutions of (1)).
import numpy as np, contextlib, io
from fractions import Fraction as F
src=open('polytope_exact.py').read().split('# ---- cross-check of Lemma 5')[0]
def data(points):
    g={'VV':sorted(points)}
    s=src.split('\n'); s=[("V=VV" if l.startswith('V=sorted') else l) for l in s]
    s='\n'.join(s).replace("assert len(V)==38 and all(","assert all(").replace(" and vol==vol2==965680"," and vol==vol2").replace("assert m==F(2191455,2921182)>F(3,4)","")
    with contextlib.redirect_stdout(io.StringIO()): exec(s,g)
    return g
from itertools import permutations, product
def orbit(p): return {tuple(s*c for s,c in zip(sg,q)) for q in permutations(p) for sg in product((1,-1),repeat=3)}
B={'cube':orbit((1,1,1)),'octahedron':orbit((1,0,0)),'rhombic dodecahedron':orbit((1,1,1))|orbit((2,0,0)),'K0':orbit((40,40,40))|orbit((70,0,0))|orbit((53,27,27))}
for name,P in B.items():
    g=data(P); tot=F(0); vals=set()
    for n,Q in g['fac'].items():
        i=max(range(3),key=lambda i:abs(n[i])); j,k=[q for q in range(3) if q!=i]
        tot+=g['area2']([(p[j],p[k]) for p in Q])/2/abs(n[i])/g['A_over_norm'](n); vals.add(g['q'](n))
    print('%-22s area/pi = %s = %.9f (Euclidean value 4);  h_K A_K/|K| on the facet normals: %s'%(name,tot,float(tot),sorted(map(str,vals))))
g=data(B['K0']); N=np.array([[float(c) for c in n] for n in g['fac']]); V=np.array(sorted(B['K0']),float); vol=float(g['vol'])
S=[]                                                        # facet normals (unit) times areas, for h_{Pi K}(x)=1/2 sum |<x,S>|
for n,Q in g['fac'].items():
    i=max(range(3),key=lambda i:abs(n[i])); j,k=[q for q in range(3) if q!=i]
    a=float(g['area2']([(p[j],p[k]) for p in Q]))/2/abs(float(n[i])); S.append([a*float(c) for c in n])
S=np.array(S); rng=np.random.default_rng(1); M=2048; th=2*np.pi*np.arange(M)/M
def A(u):
    b=np.cross(u,np.eye(3)[np.argmin(abs(u))]); b/=np.linalg.norm(b); c=np.cross(u,b)
    r=1/np.max(N@(np.outer(b,np.cos(th))+np.outer(c,np.sin(th))),axis=0); return np.sum(r*r)*np.pi/M
U=rng.normal(size=(6000,3)); near=N[rng.integers(len(N),size=3000)]; near=near/np.linalg.norm(near,axis=1)[:,None]+.02*rng.normal(size=(3000,3))
U=np.vstack([U,near]); U/=np.linalg.norm(U,axis=1)[:,None]
q=np.array([np.max(V@u)*A(u)/vol for u in U]); cyl=np.array([.5*np.sum(abs(S@u))/np.max(N@u)/vol for u in U])
print('random directions %d: min h_K A_K/|K| = %.6f (exact minimum 2191455/2921182 = %.6f), max = %.4f'%(len(U),q.min(),2191455/2921182,q.max()))
print('min over directions t of rho_K(t)|K|t^perp|/|K| = %.6f (no direction has a value below 3/4, compare Problem 2 of Martini-Mustafaev 2012)'%cyl.min())
