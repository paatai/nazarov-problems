# Curated by Paata Ivanisvili
# Corollary 5, hypothesis (S3)(ii), on S^2, where every point has a conjugate point (the antipode) at which all geodesics focus.
# K_T(p,y) = T^{-2} sum_{l<=L} (2l+1)/(4 pi) P_l(cos theta), T = L+1.  Table of b * int_{T theta >= b} K_T^2 dV_T (claim: bounded, uniformly in T, b)
# and of the part of the integral over the hemisphere of the antipode, times T.
import numpy as np
print("   L " + "".join(f"  b={b:<6d}" for b in (4,8,16,32,64)) + "   T*int_{theta>=pi/2}")
for L in (20,40,80,160,320,640):
    T=L+1; n=200*T; th=(np.arange(n)+0.5)*np.pi/n; x=np.cos(th); p0=np.ones(n); p1=x.copy(); K=(p0+3*p1)/(4*np.pi)
    for l in range(2,L+1):
        p0,p1=p1,((2*l-1)*x*p1-(l-1)*p0)/l; K+=(2*l+1)/(4*np.pi)*p1
    w=(K/T**2)**2*2*np.pi*np.sin(th)*np.pi/n*T**2
    print(f"{L:4d} "+"".join(f"  {b*w[T*th>=b].sum():.5f}" if b<=T*np.pi/2 else "    --   " for b in (4,8,16,32,64))+f"      {T*w[th>=np.pi/2].sum():.5f}   total {w.sum():.5f} (K_T(p,p) = {K[0]/T**2:.5f})")
