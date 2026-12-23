"""Adversarial search for C6: maximise ||T_k h||_{n/k}/||h||_{n/(n-k)} over all positive h on S^{2N-1} that depend only on
|y|, |z|, y.z (functions on the disc), h = exp(polynomial of degree <= 3 on the disc), no positivity of T_k h required.
Reported: best ratio - 1 and the distance of ||x||_K^2 = h^{-2/(n-k)} from the quadratic forms (affine functions on the disc).
Curated by Paata Ivanisvili.  Evidence only."""
import sys
import types
import numpy as np
from scipy.optimize import minimize

src = open("several_bodies_and_symmetric.py").read()
mod = types.ModuleType("disc")
exec(compile(src[:src.index('print("(i)')] + src[src.index("class Disc"):src.index('print("(iii)')], "disc", "exec"), mod.__dict__)
Disc = mod.Disc
rng = np.random.default_rng(11)
for N, k in ((3, 2), (4, 3), (5, 3), (5, 4), (6, 5)):
    D = Disc(N, k, I=16, Mr=30, Mp=48)
    n = 2 * N
    idx = np.where((D.deg > 0) & (D.deg <= 3))[0]
    B = D.B[idx]

    def obj(c):
        e = c @ B
        h = np.exp(e - e.max())
        return -np.log(D.lp(D.T(h), n / k) / D.lp(h, n / (n - k)))
    out = []
    for start in range(4):
        res = minimize(obj, rng.normal(size=len(idx)) * 0.5, method="BFGS", options={"maxiter": 400})
        u = np.exp(-2 * (res.x @ B) / (n - k))
        M = np.vstack([np.ones_like(D.s), D.s, D.t]).T
        w = np.sqrt(D.W)
        sol = np.linalg.lstsq(M * w[:, None], u * w, rcond=None)[0]
        out.append((-res.fun, np.sqrt(D.W @ (u - M @ sol) ** 2 / (D.W @ u ** 2)), np.hypot(sol[1], sol[2]) / sol[0]))
    print((n, k), "best ratio-1 %.2e" % max(o[0] for o in out), " per start (ratio-1, distance to quadratic forms, eccentricity):",
          " ".join("(%.1e, %.1e, %.2f)" % o for o in out))
    sys.stdout.flush()
