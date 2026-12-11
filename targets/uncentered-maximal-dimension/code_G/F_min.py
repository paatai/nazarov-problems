"""inf over r in [0,1) of F(r) = int_0^alpha [(r + (1-r)(alpha-h)/L)^p - r^p] dh / (1 - r^p)  (Theorem G12; evidence only)."""
import numpy as np
for lam in [1/3, 0.5, 0.8]:
    sig = 1/(2+lam); al = (1+lam)*sig; L = 2*sig
    h = np.linspace(0, al, 4001); x = (al - h)/L
    for p in [1.5, 2, 4, 8, 16, 32]:
        rs = np.concatenate([np.linspace(0, 0.999, 2000), 1 - np.logspace(-3, -6, 50)])
        F = [np.trapezoid((r + (1-r)*x)**p - r**p, h)/(1 - r**p) for r in rs]
        i = int(np.argmin(F))
        print(f"lam={lam:.3f} p={p}: F(0)={F[0]:.4g}  inf F={F[i]:.4g} at r={rs[i]:.3f}  infF/F(0)={F[i]/F[0]:.3f}  "
              f"p*infF/((1+lam)/2)^p={p*F[i]/((1+lam)/2)**p:.3f}")
