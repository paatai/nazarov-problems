"""Adversarial test of the refined R2 bound: low mode + high mode with K*beta0 ~ pi/2 (where the
f''(tau)-f''(tau_0) terms at tau+ and tau- add up), plus a random search over 3-mode bodies."""
import numpy as np, sys
from geomE import Body, N3_exact

K1, K2, K3, K4 = 1.0986, 3.2540, 1.2752, 2.0620

def ratio(B, lam):
    a, d = B.dnorms()
    kmax = int(np.max(B.ks)); M = max(4096, 24 * kmax)
    th = np.arange(M) * np.pi / M
    n3 = np.max(np.abs(N3_exact(B, th, lam)))
    mine = (K1 * d[1] * d[3] + K2 * d[2] ** 2) / lam + K3 * d[1] * d[3] + K4 * d[2] ** 2
    rhs = (d[3] + d[2] / lam) * (d[2] + d[1] / lam)
    return n3 / mine, n3 / rhs, d

out = sys.stdout
best = 0.0
for lam in (0.4, 0.1, 0.025, 0.00625):
    b0 = np.arcsin(lam)
    K = 2 * int(round(np.pi / (4 * b0)))
    for lowk in (4, 8):
        for A in (1e-5, 3e-5, 1e-4):
            Bc = 0.009 / K ** 3
            B = Body([lowk, K], [A, Bc])
            r, r2, d = ratio(B, lam)
            best = max(best, r)
            print("lam=%.5f low=%d A=%.0e K=%d (K b0=%.3f): /mybound=%.4f /RHS=%.4f  d1=%.2e d2=%.2e d3=%.2e"
                  % (lam, lowk, A, K, K * b0, r, r2, d[1], d[2], d[3]), file=out, flush=True)
rng = np.random.default_rng(11)
for lam in (0.1, 0.025):
    b0 = np.arcsin(lam)
    loc = 0.0
    for it in range(60):
        ks = np.sort(rng.choice(np.arange(4, int(4 / b0), 2), 3, replace=False))
        cs = rng.normal(size=3) * 10.0 ** rng.uniform(-2, 0, 3) / ks ** 3
        B0 = Body(ks, cs)
        a, d = B0.dnorms()
        B = Body(ks, cs * 0.01 / d[3])
        r, r2, dd = ratio(B, lam)
        if r > loc:
            loc = r
            print("lam=%.3f search it=%d ks=%s: /mybound=%.4f /RHS=%.4f" % (lam, it, ks, r, r2), file=out, flush=True)
    best = max(best, loc)
print("max ratio to my refined bound over adversarial tests: %.4f" % best, file=out)
