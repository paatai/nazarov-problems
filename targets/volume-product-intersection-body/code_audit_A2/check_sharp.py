"""(1) D(IK_t)/D(K_t) for phi = t P_4 in dimensions 3..6: limit (3/(n+1))^2 and the order of the correction.
(2) Is c = (3/(n+1))^2 itself admissible near the ball?  Fourth order in t, with the best second order correction t^2 W."""
import numpy as np
from zonal import Zonal
from scipy.optimize import minimize
for n in (3, 4, 5, 6, 8):
    Z = Zonal(n)
    m2 = (3 / (n + 1)) ** 2
    print(f"n={n}  (3/(n+1))^2={m2:.8f}")
    for t in (0.04, 0.02, 0.01, 0.005):
        r = []
        for sg in (1, -1):
            a, b = Z.both({4: sg * t})
            r.append((b / a - m2) / t ** 2)
        print(f"   t={t:6.3f}  D(K)={a:.3e}  (ratio-(3/(n+1))^2)/t^2: +t {r[0]:+.5f}   -t {r[1]:+.5f}")
    # best W = w2 P2 + w6 P6 + w8 P8 for small t
    for sg in (1, -1):
        t = 0.01
        def g(w):
            a, b = Z.both({4: sg * t, 2: t * t * w[0], 6: t * t * w[1], 8: t * t * w[2]})
            return -(b / a - m2) / t ** 2
        o = minimize(g, np.zeros(3), method="Nelder-Mead", options=dict(xatol=1e-4, fatol=1e-7, maxiter=2000))
        print(f"   sign {sg:+d}: best second order correction w2,w6,w8 = {np.round(o.x,3)}, coefficient of t^2 = {-o.fun:+.5f}, convexity {Z.convex({4: sg*t}):.3f}")
