# Curated by Paata Ivanisvili
# Test for constructor_A2.md, Section 3: N = segments near the plane e3^perp (base directions phi_i) and near e3, deviations of size F.
# W/F and (derivative of W under scaling of all deviations)/W; the proof uses that W is homogeneous of degree 1 up to O(F^2).
import numpy as np, itertools
rng=np.random.default_rng(5)
det=lambda a,b,c: np.einsum('ki,ki->k',np.cross(a,b),c)
def W(g):
    n=len(g); I=np.array(list(itertools.product(range(n),repeat=6))); v=[g[I[:,i]] for i in range(6)]
    q=np.stack([det(v[1],v[2],v[3])*det(v[0],v[4],v[5]),-det(v[0],v[2],v[3])*det(v[1],v[4],v[5]),det(v[0],v[1],v[3])*det(v[2],v[4],v[5]),-det(v[0],v[1],v[2])*det(v[3],v[4],v[5])],-1)
    return .5*(np.abs(q).sum()-sum(np.abs(q[:,0]+q[:,i]).sum() for i in (1,2,3)))
for name,phi in (('hexagon',[0,0,np.pi/3,np.pi/3,2*np.pi/3]),('parallelogram',[0,0,0,np.pi/2,np.pi/2])):
    for F in (1e-2,1e-3,1e-4):
        t=rng.normal(size=5); s=rng.normal(size=(2,2)); k=.5*np.ones(5)
        def body(F): return np.array([[k[i]*np.cos(p),k[i]*np.sin(p),F*t[i]] for i,p in enumerate(phi)]+[[F*s[0,0],F*s[0,1],.6],[F*s[1,0],F*s[1,1],.4]])
        h=1e-4; w=W(body(F)); d=(W(body(F*(1+h)))-W(body(F*(1-h))))/(2*h)
        print(f'{name:14s} F={F:g}  W/F={w/F:.5f}  derivative/W={d/w:.5f}')
