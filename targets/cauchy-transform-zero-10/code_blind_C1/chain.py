# Curated by Paata Ivanisvili
# Chain root - child - grandchild: slits K_1 (world 1 at -rho in the root world), K_2 (world 2 at -rho in world 1).
# P in the coordinate of each world. Expected: open K_1: P_1 = +D*, P_0 = -D*; open K_1 and K_2: P_1 ~ 0, P_0 = -D* (error O(rho^(1/2))).
import numpy as np
from slit_tree import solve, ext
c1=0.5857864376; D=0.0428932188
def run(rho):
    d=c1*rho**1.5; x1=-rho; x2=x1-rho*d; d2=d*d
    slits=[(x1+1.5*d,.25*d),(x2+1.5*d2,.25*d2)]
    for lam in ((1,0),(0,1),(1,1)):
        c,err=solve(slits,lam,N=10)
        def P(z0,h,scale):
            t=np.exp(2j*np.pi*np.arange(32)/32); zz=z0+h*t
            v=np.array([sum(r*c[i,n]*ext(z,k,r)**(-(n+1)) for i,(k,r) in enumerate(slits) for n in range(c.shape[1])) for z in zz])
            a1=1+np.mean(v/t)/h; a2=np.mean(v/t**2)/h**2; return (2*a2/a1).real*scale
        print(f"rho={rho:7} open(K1,K2)={lam}: P_0={P(0,rho/20,1.0):+.5f}  P_1={P(x1,rho*d/20 if True else 0,d):+.5f}   (D*={D:.5f}, collocation {err:.0e})")
for rho in (1e-1,3e-2,1e-2,3e-3): run(rho)
