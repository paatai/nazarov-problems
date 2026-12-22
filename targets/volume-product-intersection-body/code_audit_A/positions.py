# How much does Theorem B depend on the position?  Q(T)=S^3 (int A^3)^4/(144 pi^2|K|^2 (int A^4)^3) for TK, scale invariant; log Q>0 in isotropic position by Theorem B.
# For a solution of Problem 8 the measures S_K and A_K^4 du are proportional, so Q does not depend on T; for other bodies it does.  We minimise log Q over all positions T.
import numpy as np
from scipy.optimize import minimize
import bodies as B
B.U,B.WU=B.sphere(40,80); rng=np.random.default_rng(11)
def Q(V):
    P,H=B.hull(V); A=B.area(P,H.simplices,B.U); I=lambda p:4*np.pi*(B.WU@A**p); return H.area**3*I(3)**4/(144*np.pi**2*H.volume**2*I(4)**3)
def pos(p): S=np.array([[p[0],p[1],p[2]],[p[1],p[3],p[4]],[p[2],p[4],-p[0]-p[3]]]); w,q=np.linalg.eigh(S); return q@np.diag(np.exp(w))@q.T
from itertools import product
cube=np.array([v for v in product((-1,1),repeat=3) if v[0]>0],float)
bodies={'cube':cube,'octahedron':np.eye(3)}
for i in range(4): G=rng.normal(size=(int(rng.integers(4,12)),3)); bodies[f'random {i}']=G/np.linalg.norm(G,axis=1)[:,None]
for n,V in bodies.items():
    V=B.isotropic(V); q0=Q(V); best=min((minimize(lambda p:np.log(Q(V@pos(p))),rng.normal(size=5)*.5,method='Nelder-Mead',options={'maxiter':400,'xatol':1e-4,'fatol':1e-7}) for _ in range(2)),key=lambda r:r.fun)
    far=max(np.log(Q(V@pos(rng.normal(size=5)*1.0))) for _ in range(10)); print(f'{n:10s} log Q: isotropic position {np.log(q0):.5f}, minimum over positions {best.fun:.5f} at |log T| = {np.linalg.norm(best.x):.4f}, largest of 10 random positions {far:.4f}',flush=True)
