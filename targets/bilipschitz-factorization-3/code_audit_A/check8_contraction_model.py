# Curated by Paata Ivanisvili
# Audit of N082 (constructor A): property (b) at every w in two models where it is most delicate.
# Model 1: F=1, domain = half plane {Im w > -4}, x=0, s(w)=dist/4, s(0)=1. T={s>r0}={Im w>-4+4r0}; exit law = Poisson kernel,
#          exits have s_i=r0, strengths = harmonic measure (total strength is NOT reduced). Y(w)=int (r0/(r0+|w-xi|))^k dP(xi).
# Model 2: a tiny hole: T = D(0,R)\D(p,rho), |p|=0.6, all other exits ignored; the hole has harmonic measure
#          log(R/0.6)/log(R/rho) (up to 1+o(1)), s=rho there; Y/Phi_0 at the hole is this number * 1.6^k (worst point).
import numpy as np
k=1/8
def Y(w,r0):
    a=4-4*r0; y0=-a                      # boundary line Im = -a, start point 0
    v=np.concatenate([-np.geomspace(1e-14,1e10,40001)[::-1],[0],np.geomspace(1e-14,1e10,40001)])
    xi=np.unique(np.concatenate([v,w.real+v]))   # refined at xi=0 (Poisson kernel) and at xi=Re w (singularity of Phi)
    u=xi-w.real; P=a/np.pi/(a*a+xi*xi); d=np.hypot(u,w.imag-y0); g=(r0/(r0+d))**k*P
    return np.sum((g[1:]+g[:-1])/2*np.diff(xi))
for r0 in (1e-2,1e-4,1e-6,1e-8,1e-10,1e-12):
    a=4-4*r0; best=(0,None)
    for h in (0,r0,1e-3,1,4,30,1e3):
        for x in np.concatenate([[0],np.geomspace(1e-2,1e6,60)]):
            w=x+1j*(-a+h); q=Y(w,r0)*(1+abs(w))**k
            if q>best[0]: best=(q,w)
    print('model 1: r0=%.0e  sup_w Y/Phi_0 = %.3f at w=%s ; ratio to r0^k: %.2f'%(r0,best[0],np.round(best[1],3),best[0]/r0**k))
R=2.0
for rho in (1e-4,1e-8,1e-16,1e-32,1e-64): print('model 2: rho=%.0e  value at the hole: %.3f'%(rho,np.log(R/0.6)/np.log(R/rho)*1.6**k))
