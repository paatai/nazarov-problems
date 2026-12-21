"""Ratio (|I_kK|/|I_kB_K|)^{k/n} for ellipsoids and for non-ellipsoidal bodies of revolution whose I_k exists.
Also: maximisation of the ratio over all zonal h (no positivity of T_k h required).
Curated by Paata Ivanisvili.  Evidence only."""
import sys
import numpy as np
from scipy.optimize import minimize
from zonal import Zonal

rng = np.random.default_rng(1)
cases = [(3, 1), (4, 1), (5, 1), (5, 2), (6, 2), (7, 2), (7, 3), (8, 2), (8, 3), (9, 2), (9, 3), (9, 4), (12, 3), (12, 4), (12, 5), (20, 7)]
print("n k | ellipsoid ratio-1 | #positive random bodies, max ratio-1, min ratio-1 | maximisation: best ratio-1, distance to ellipsoids")
for n, k in cases:
    Z = Zonal(n, k, J=60)
    x = Z.x
    # ellipsoid of revolution
    ell = []
    for a in (0.5, 0.8, 1.5, 2.0):
        h = (1 + (a * a - 1) * x ** 2) ** (-(n - k) / 2)
        ell.append(Z.ratio(h)[0] - 1)
    # random bodies: h = 1 + sum c_j G_j, c scaled to the edge of positivity for h and T_k h
    best, worst, cnt = -9, 9, 0
    for trial in range(400):
        m = rng.integers(2, 8)
        c = np.zeros(len(Z.js))
        c[1:m] = rng.normal(size=m - 1) / (1 + np.arange(1, m)) ** rng.uniform(0, 2)
        # rescale coefficients so that T_k h and h are both near the edge
        c[1:m] /= np.sqrt(np.abs(Z.t[1:m]))
        p = c @ Z.G
        q = (Z.t * c) @ Z.G
        s = 1.0 / max(-p.min(), -q.min(), 1e-12)
        s *= rng.uniform(0.5, 0.999)
        h = 1 + s * p
        r, gmin, hmin = Z.ratio(h)
        if gmin > 0 and hmin > 0:
            cnt += 1
            best, worst = max(best, r - 1), min(worst, r - 1)
    # maximisation of ||T h||_{n/k}/||h||_{n/(n-k)} over h = exp(polynomial)
    def obj(c):
        e = np.tensordot(c, Z.G[1:1 + len(c)], axes=1)
        h = np.exp(e - e.max())
        return -np.log(Z.ratio(h)[0])
    top = -9
    dist = None
    for start in range(3):
        c0 = rng.normal(size=6) * 0.7
        res = minimize(obj, c0, method="BFGS", options={"maxiter": 300})
        if -res.fun > top:
            top = -res.fun
            e = np.tensordot(res.x, Z.G[1:7], axes=1)
            u = np.exp(-2 * (e) / (n - k))     # ||x||_K^2 on the sphere
            A = np.vstack([np.ones_like(x), x ** 2]).T
            W = np.sqrt(Z.w)[:, None]
            sol = np.linalg.lstsq(A * W, u * W[:, 0], rcond=None)[0]
            dist = np.sqrt(Z.w @ (u - A @ sol) ** 2) / np.sqrt(Z.w @ u ** 2)
    print(n, k, "|", " ".join("%.1e" % e for e in ell), "|", cnt, "%.3e" % best, "%.3e" % worst, "| %.2e" % top, "%.1e" % dist)
    sys.stdout.flush()
