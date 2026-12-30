# Curated by Paata Ivanisvili
# phi(r) = E exp(i r sum theta_j lambda_j), theta uniform on the simplex: is |phi| decreasing on [0,1] if all gaps are <= h ?
import numpy as np, sys
from mpmath import mp, mpf, exp, mpc
mp.dps=120
def dlog(L,r):   # Re (log phi)'(r) * r/m  via q0'/q0
    m=len(L)-1; L=[mpf(x) for x in L]; s0=mpc(0);s1=mpc(0)
    for j,a in enumerate(L):
        d=mpf(1)
        for k,b in enumerate(L):
            if k!=j: d*=(a-b)
        e=exp(1j*mpf(r)*a)/d; s0+=e; s1+=1j*a*e
    return float((s1/s0).real*mpf(r)/m-1)
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0); worst={}
for h in (1.39,2.19,3.0,4.0,6.0):
    w=-9
    for it in range(120):
        m=int(rng.integers(1,26)); kind=rng.integers(3)
        if kind==0: g=rng.random(m)*h
        elif kind==1: g=np.where(rng.random(m)<rng.random(),h,rng.random(m)*.1*h+1e-3)
        else: g=np.sort(rng.random(m))*h if rng.random()<.5 else np.where(np.arange(m)<rng.integers(m+1),h,.02*h)
        L=np.concatenate([[0],np.cumsum(g+1e-4)])
        for r in (.15,.4,.7,1.0): w=max(w,dlog(L,r))
    print("h",h,"max of r(log|phi|)'/m:",w,flush=True)
