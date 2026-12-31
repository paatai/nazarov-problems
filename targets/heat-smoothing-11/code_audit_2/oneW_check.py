# Curated by Paata Ivanisvili
# FINITE_LEVELS, Remark (b): best single functional W for two levels 1, r (p = 4): maximise over W = al f + be phi the minimum over real t = phi/f of 1+t-2|W|^2 Re(e^{i pi/3} W conj(W(Lambda z)))
import numpy as np
from scipy.optimize import minimize
w3=np.exp(1j*np.pi/3)
def val(v,r):
    al,be=v[0],v[1]+1j*v[2]; P=np.polynomial.polynomial; W=np.array([al,be]); V=np.array([al,al+r*be]); a2=P.polymul(W,W.conj()).real; b=(w3*P.polymul(W,V.conj())).real; q=-2*P.polymul(a2,b); q[0]+=1; q[1]+=1
    if q[4]<=1e-12: return -9+q[4]
    c=P.polyroots(P.polyder(q)); c=c[abs(c.imag)<1e-9].real; return P.polyval(c,q).min()
for r in (1,1.05,1.2,1.5,2,3,10,1e4):
    best=-9; rng=np.random.default_rng(0)
    for s in range(60):
        x0=np.array([.8,0,.6/r])*(1+.5*rng.normal(size=3))+[0,.2*rng.normal()/r,0]; o=minimize(lambda v:-val(v*[1,1/r,1/r],r),x0*[1,r,r],method="Nelder-Mead",options=dict(xatol=1e-10,fatol=1e-13,maxiter=6000,maxfev=6000)); best=max(best,-o.fun)
    print("r",r,"best value %.6f"%best,flush=True)
