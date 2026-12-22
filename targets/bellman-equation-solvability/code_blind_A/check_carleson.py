# Curated by Paata Ivanisvili
"""Evidence only: the exact dyadic Bellman function of the Carleson embedding theorem, as printed in
Vasyunin-Volberg, arXiv:0803.2247v1, Theorem 2, formulas (1.6)-(1.7), satisfies the interpreted equation
    max{ (1/2) lambda_max(D^2 B), f^2 - B_M } = 0       (Claim 3(c) of the brief),
whereas the supersolution 4(F - f^2/(1+M)) of the source does not.

Run:  nice -n 10 python3 check_carleson.py
"""
import random

import mpmath as mp

mp.mp.dps = 60
random.seed(2)


def B_exact(f, F, M):
    t = f * f / F

    def eq(a):
        return ((1 - 2 * a * (1 - M)) / (1 - 2 * a)) ** 2 * (1 - 4 * a) / (1 - 4 * a * (1 - M)) - t

    lo, hi = mp.mpf(0), mp.mpf(1) / 4
    for _ in range(40):
        mid = (lo + hi) / 2
        if eq(mid) > 0:
            lo = mid
        else:
            hi = mid
    a = mp.findroot(eq, (lo + hi) / 2)
    return M * F / ((1 - 2 * a) ** 2 * (1 - 4 * a * (1 - M)))


def B_super(f, F, M):
    return 4 * (F - f * f / (1 + M))


def residuals(B, x, h=mp.mpf("1e-14")):
    n = 3
    e = [[h if i == j else mp.mpf(0) for j in range(n)] for i in range(n)]
    ev = lambda *d: B(*[x[i] + sum(v[i] for v in d) for i in range(n)])
    neg = lambda v: [-t for t in v]
    b0 = ev()
    H = mp.matrix(n, n)
    for i in range(n):
        H[i, i] = (ev(e[i]) - 2 * b0 + ev(neg(e[i]))) / h**2
        for j in range(i):
            H[i, j] = H[j, i] = (ev(e[i], e[j]) - ev(e[i], neg(e[j])) - ev(neg(e[i]), e[j]) + ev(neg(e[i]), neg(e[j]))) / (4 * h**2)
    lam = mp.eigsy(H, eigvals_only=True)
    drift = x[0] ** 2 - (ev(e[2]) - ev(neg(e[2]))) / (2 * h)
    return max(lam) / 2, min(lam) / 2, drift


for name, B in (("exact", B_exact), ("4(F-f^2/(1+M))", B_super)):
    print(name)
    for _ in range(6):
        F = mp.mpf(1)
        f = mp.mpf(random.uniform(0.05, 0.97))
        M = mp.mpf(random.uniform(0.05, 0.95))
        lmax, lmin, dr = residuals(B, [f, F, M])
        print(f"   f={float(f):.3f} M={float(M):.3f}: half lambda_max={mp.nstr(lmax,3):>10}  half lambda_min={mp.nstr(lmin,3):>8}  f^2-B_M={mp.nstr(dr,4):>10}  max={mp.nstr(max(lmax,dr),3)}")
