# Curated by Paata Ivanisvili
# NOTE_A5.md, Section 2: the real range of B/(2 pi) at rho_0=1, slope 0, among bodies of revolution T in R^3 with surface area 4 pi (floating point, examples only).
# T: meridian polygon (z_i,s_i) from (0,1) to (z_k,0), convex; axis = the direction of A_0.  b/(2 pi) = 2 int_0^{pi/2} (phi(rho)-phi(1)) dr/sin r
import numpy as np
from scipy.optimize import minimize
g,w=np.polynomial.legendre.leggauss(400); r=(g+1)*np.pi/4; w=w*np.pi/4
def rho(P):                                        # radial function of the polygon with vertices P (angles increasing from 0 to pi/2)
    an=np.arctan2(P[:,0],P[:,1]); k=np.clip(np.searchsorted(an,r)-1,0,len(P)-2); A,B=P[k],P[k+1]; den=(B[:,0]-A[:,0])*np.cos(r)-(B[:,1]-A[:,1])*np.sin(r); return (B[:,0]*A[:,1]-B[:,1]*A[:,0])/den
def area(P): l=np.hypot(*(P[1:]-P[:-1]).T); return 2*np.pi*((P[1:,0]+P[:-1,0])*l).sum()          # both halves
PH={'rho-1':lambda x:x-1,'(rho^2-1)/2':lambda x:(x*x-1)/2,'(rho^3-1)/3':lambda x:(x**3-1)/3,'log rho':np.log,'1-1/rho':lambda x:1-1/x}
def b(P,ph): return 2*(w*ph(rho(P))/np.sin(r)).sum()
def poly(x): return np.r_[[[0,1.]],np.c_[np.cumsum(np.exp(x[0::2])),1-np.cumsum(np.exp(x[1::2]))/np.exp(x[1::2]).sum()]]
def run(sign,ph,k,seed):
    rng=np.random.default_rng(seed)
    cons=[{'type':'eq','fun':lambda x:area(poly(x))/(4*np.pi)-1},{'type':'ineq','fun':lambda x:np.diff(-np.arctan2(np.diff(poly(x)[:,1]),np.diff(poly(x)[:,0])))}]
    best=None
    for _ in range(6):
        d=np.sort(rng.uniform(0,1,k)); x0=np.empty(2*k); x0[0::2]=np.log(np.full(k,1.2/k)); x0[1::2]=np.log(np.arange(1,k+1)**(1+2*rng.random()))
        s=minimize(lambda x:sign*b(poly(x),ph),x0,constraints=cons,method='SLSQP',options=dict(maxiter=200,ftol=1e-9))
        if abs(area(poly(s.x))/(4*np.pi)-1)<1e-5 and min(cons[1]['fun'](s.x),default=0)>-1e-6 and (best is None or s.fun<best): best=s.fun
    return None if best is None else sign*best
R=np.sqrt((np.sqrt(17)-1)/2); cone=np.array([[0,1.],[R,0]])
for nm,ph in PH.items(): print('phi = %-12s double cone %.4f   largest value found among bodies of revolution %.4f'%(nm,b(cone,ph),run(-1,ph,6,1)))
print('area of the double cone / 4 pi: %.6f'%(area(cone)/(4*np.pi)))
