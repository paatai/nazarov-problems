"""Triangle W_alpha (alpha = golden ratio, and sqrt 2): check Q1 numerically (evidence only).
Prints L_lambda, int|Dtilde|, int|R| (remainder of the column decomposition), I_lambda(alpha),
and the defect L - int|Dtilde| - I_lambda compared with log(lam) loglog(lam)."""
import sys, time
import numpy as np
from polykernel import ConvexPolygon, l1_norm_1d

alpha = float(eval(sys.argv[1])) if len(sys.argv) > 1 else (1 + 5 ** 0.5) / 2
lams = [int(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else [8, 16, 32, 64, 128, 256, 512]
tri = ConvexPolygon([(0, 0), (1, 0), (1, alpha)])
from polykernel import analyse

print(f"alpha = {alpha:.12f}")
print(" lam      L      intDt   intR   intR/log  I_lam   L-Dt-I   (L-Dt-I)/(log*loglog)  Dt-6/pi^3 log^2   ||beta_hyp||  grid")
for lam in lams:
    t0 = time.time()
    out = analyse(tri, lam, over=4)
    v = np.arange(0, lam + 1)
    I = l1_norm_1d(alpha * v - np.floor(alpha * v), v)
    lg = np.log(lam)
    defect = out["L"] - out["Dt"] - I
    ihyp = [i for i, a in enumerate(out["alphas"]) if abs(a) > 1e-12][0]
    print(f"{lam:5d} {out['L']:8.4f} {out['Dt']:8.4f} {out['R']:7.4f} {out['R']/lg:7.4f} {I:8.4f} {defect:8.4f} "
          f"{defect/(lg*np.log(lg)):10.4f} {out['Dt']-6/np.pi**3*lg**2:12.4f} {out['beta_l1'][ihyp]:10.4f} "
          f"{out['grid']} ({time.time()-t0:.0f}s)", flush=True)
