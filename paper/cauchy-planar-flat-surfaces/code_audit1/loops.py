# Curated by Paata Ivanisvili
# Loops at an end (Definition 2.5, Proposition 10.2) for C nu=e^{i th}(z+1)/(z((z-1)(z-2))^{1/2}): integrate psi from x until it crosses the phi-orbit of x
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import fsolve
h=lambda z: 1/(np.sqrt(z-1+0j)*np.sqrt(z-2+0j)); m0=h(0)
for th in (0.7,2.0,3.6,5.1):
    c=np.exp(1j*th); F=lambda z: c*(z+1)*h(z)/z; m=c*m0; t0=2*np.pi*abs(m.real); fwd=m.real<0; a0=-2*np.pi*m.imag if fwd else 2*np.pi*m.imag
    x=0.02*np.exp(0.4j); R=lambda s,y,k: (lambda w:[w.real,w.imag])(k/F(y[0]+1j*y[1]))
    A=abs(a0)+1; opt=dict(rtol=1e-11,atol=1e-14,dense_output=True)
    ph={s:solve_ivp(R,[0,s*A],[x.real,x.imag],args=(1.,),**opt) for s in (1,-1)}; ps=solve_ivp(R,[0,t0+1],[x.real,x.imag],args=(1j,),**opt)
    P=lambda a: (lambda y:y[0]+1j*y[1])(ph[1 if a>=0 else -1].sol(a)); K=lambda t:(lambda y:y[0]+1j*y[1])(ps.sol(t))
    aa=np.linspace(-A,A,40001); pa=np.array([P(a) for a in aa]); best=None
    for t in np.linspace(.05,t0+1,1500):
        d=abs(pa-K(t))/abs(x); i=d.argmin()
        if best is None or d[i]<best[0]: best=(d[i],t,aa[i])
    s=fsolve(lambda u:[(K(u[0])-P(u[1])).real,(K(u[0])-P(u[1])).imag],[best[1],best[2]],xtol=1e-13)
    print("theta=%.1f %s end: t'=%.6f (t_0=%.6f), a'=%.6f (a_0=%.6f)"%(th,"forward" if fwd else "backward",s[0],t0,s[1],a0))
