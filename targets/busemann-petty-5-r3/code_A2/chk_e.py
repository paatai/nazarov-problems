# Curated by Paata Ivanisvili
# test: E log(h/rho) <= E |grad log h|^2 and <= E|grad log rho|^2 for convex polytopes (Monte Carlo free: Fibonacci grid)
import numpy as np
from scipy.spatial import ConvexHull
M=200000;i=np.arange(M)+.5;z=1-2*i/M;ph=np.pi*(1+5**.5)*i;U=np.c_[np.sqrt(1-z*z)*np.cos(ph),np.sqrt(1-z*z)*np.sin(ph),z]
def test(name,P):
    P=np.vstack([P,-P]);H=ConvexHull(P);A=H.equations[:,:3]/(-H.equations[:,3:])      # facets <a,x><=1
    A=np.unique(np.round(A,9),axis=0)
    hU=np.empty(M);x2=np.empty(M);rh=np.empty(M);a2=np.empty(M)
    for s in range(0,M,20000):
        T=U[s:s+20000]@P.T;j=T.argmax(1);hU[s:s+20000]=T.max(1);x2[s:s+20000]=(P[j]**2).sum(1)
        T=U[s:s+20000]@A.T;j=T.argmax(1);rh[s:s+20000]=1/T.max(1);a2[s:s+20000]=(A[j]**2).sum(1)
    e=np.log(hU/rh).mean();Dpsi=(x2/hU**2-1).mean();Dphi=(a2*rh**2-1).mean()
    print('%-14s e=%.6f Dpsi=%.6f Dphi=%.6f  e/Dpsi=%.4f e/Dphi=%.4f'%(name,e,Dpsi,Dphi,e/Dpsi,e/Dphi))
g=(1+5**.5)/2
test('cube',np.array([[1,1,1],[1,1,-1],[1,-1,1],[-1,1,1.]]))
test('octahedron',np.eye(3))
test('icosahedron',np.array([(0,1,g),(0,-1,g),(1,g,0),(-1,g,0),(g,0,1),(g,0,-1)]))
rng=np.random.default_rng(0)
for k in range(4):
    Q=rng.normal(size=(6+6*k,3));Q/=np.linalg.norm(Q,axis=1)[:,None];test('random %d'%(6+6*k),Q)
r=np.linspace(0,2*np.pi,400,endpoint=False)
capz=.88;test('ball, 2 caps',np.vstack([np.c_[np.sqrt(1-zz**2)*np.cos(r),np.sqrt(1-zz**2)*np.sin(r),0*r+zz] for zz in np.linspace(0,capz,40)]))
test('long ellipsoid-like',U[:3000]*[3,1,1])
