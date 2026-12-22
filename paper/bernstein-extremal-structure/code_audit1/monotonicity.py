# Curated by Paata Ivanisvili
# Numerical check of u' > 0, v' > 0 and W >= p, see (6.2)-(6.4), for the solution with v -> pi.  Evidence only.
import sys; sys.dont_write_bytecode=True
import numpy as np
from solve_eq import Solver
h=0.06
for p in (0.3,0.5,1.0,1.5,1.9,2.2,2.5,3.0):
    s=abs(np.sin(np.pi*p/2)); q=p/2 if p<2 else p-1
    S=Solver(p,h,10**(-7.0/q),22.0); x=S.x
    ok=False
    for c in (2.0,4.0,8.0,1.0,0.5,16.0,30.0):
        v0=lambda t: 2*np.arctan(t**q*np.exp(np.minimum(t,600.))/(c*(1+t)**(p+q)))
        g=(v0(np.exp(S.s+1e-4))-v0(np.exp(S.s-1e-4)))/2e-4; g*=np.pi/(S.h*g.sum())
        g,l,nr=S.solve(g,np.log(0.4/s),-1)
        if np.isfinite(nr) and nr<1e-7: ok=True; break
    if not ok: print(p,'no convergence',nr); continue
    u,V,T=S.fields(g)
    w=(x>1e-3)&(x<18)
    du=np.gradient(u,S.s)/x; dv=g/x
    # check W>=p via (6.2): W = p cosh psi - x psi' sinh psi real
    psi=u+1j*V; dpsi=(np.gradient(u,S.s)+1j*g)
    W=p*np.cosh(psi)-dpsi*np.sinh(psi)
    k=(x>1e-2)&(x<8)
    print('p=%.1f mu=%.8f c1=%.5f min u\'=%.4f at x=%.3f  min v\'=%.2e  min W/p=%.4f max|ImW|/|W|=%.1e'%(p,np.exp(l)*s,2/np.pi*h*np.sum(T*x),du[w].min(),x[w][du[w].argmin()],dv[w].min(),(W.real[k]/p).min(),np.abs(W.imag[k]/W.real[k]).max()))
