"""Cross-check of the two programs (zonal.py: smooth meridians; check_nonsmooth.py: polygonal meridians with many facets) on bodies of revolution in R^3 far from the ball."""
import numpy as np
from zonal import Zonal, legendre_n
import check_nonsmooth as cn
for c in (dict(zip([2, 4, 6, 8, 10, 12, 14], [0.0033, 0.1292, -0.0338, 0.0194, -0.0104, 0.0028, -0.0033])), {2: 0.02, 4: 0.1, 6: -0.02}, {2: 0.0, 4: -0.06, 6: 0.01}):
    Z = Zonal(3, 200); a, b = Z.both(c)
    print(f"smooth program: D(K) = {a:.5f}, D(IK) = {b:.5f}, quotient {b/a:.4f}, convexity margin {Z.convex(c):.3f}")
    f, df, d2f = Z.functions(Z.poly(c)); P2 = legendre_n(3, 8)[2]
    for M in (60, 120, 240):
        beta = (np.arange(M) + .5) / M * np.pi / 2
        lo, hi = np.maximum(beta - .9, -.2), np.minimum(beta + .9, 1.8)          # contact point: phi'(t) = tan(t - beta), one zero
        for _ in range(60):
            m = (lo + hi) / 2; up = df(m) > np.tan(m - beta); lo = np.where(up, m, lo); hi = np.where(up, hi, m)
        lh = f(lo) + np.log(np.cos(lo - beta))
        q = cn.quantities(3, beta, lh, P2, 3000, 2000, .7)
        print(f"polygon program, {M} tangents: D(K) = {q['DK']:.5f}, D(IK) = {q['DI']:.5f}, quotient {q['DI']/q['DK']:.4f}")
