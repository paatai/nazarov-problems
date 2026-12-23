# Curated by Paata Ivanisvili
"""Theorem 2 and Corollary 1.2 for bodies of revolution with a common axis, also for k_i that do not divide n and k_i > n/2.

L_i = I_{k_i}K_i is computed exactly from the definition (kbody in check_revolution.py; no Fourier analysis).
Reported: max over random bodies of   int prod rho_{L_i}^{k_i} / int prod rho_{I_{k_i}B_{K_i}}^{k_i}   (must be <= 1),
and the value for dilates of one ellipsoid and for the pair (K, dilate of the polar of E) (must be 1).
"""
import numpy as np
from check_revolution import kap, kbody, quad
rng = np.random.default_rng(2)
P = np.polynomial.polynomial.polyval


def ratio(fs, ks, n, t, w):
    num, den = 1.0, 1.0
    for f, k in zip(fs, ks):
        h = P(t * t, kbody(f, n, k)); F = P(t * t, f)
        if F.min() < 1e-9 or h.min() < 1e-9:
            return None
        num = num * h; den *= kap(n - k) / kap(k) * np.sum(w * F ** (n / (n - k))) ** ((n - k) / n)
    return np.sum(w * num) / den


def body(deg):
    f = np.zeros(deg + 1); f[0] = 1
    f[1:] = rng.normal(size=deg) * 10 ** rng.uniform(-1.5, 1.2) / (1 + np.arange(deg))
    return f


def ell(n, k, a, m=60):
    """(1+a t^2)^{-(n-k)/2}"""
    f, c = [], 1.0
    for i in range(m):
        f.append(c); c *= -a * ((n - k) / 2 + i) / (i + 1)
    return np.array(f)


for n, ks in [(5, (2, 2, 1)), (7, (3, 3, 1)), (7, (3, 2, 2)), (7, (2, 2, 2, 1)), (8, (3, 3, 2)), (9, (4, 4, 1)), (9, (5, 2, 2)), (11, (4, 4, 3)), (6, (4, 1, 1))]:
    t, w = quad(n, 120); best, cnt = 0, 0
    for _ in range(20000):
        same = rng.random() < 0.5                                # half of the trials: equal exponents get equal bodies
        d = {}
        fs = [d.setdefault(k, body(4)) if same else body(4) for k in ks]
        r = ratio(fs, ks, n, t, w)
        if r is not None:
            cnt += 1; best = max(best, r)
    e = ratio([ell(n, k, 0.3) for k in ks], ks, n, t, w)
    print(f"Theorem 2, n={n}, k={ks}: {cnt:6d} triples, max ratio {best:.9f};  common ellipsoid: {e:.12f}")
# Corollary 1.2: E given by rho_E^{n-jk}; r = n-jk, E = I_rE'
for n, k, j in [(5, 2, 2), (7, 3, 2), (8, 3, 2), (7, 2, 3), (10, 3, 3), (11, 5, 2)]:
    t, w = quad(n, 120); r = n - j * k; best = 0; cnt = 0
    for _ in range(20000):
        f = body(4); a = rng.uniform(-0.5, 0.5)
        h = P(t * t, kbody(f, n, k)); F = P(t * t, f)
        if F.min() < 1e-9 or h.min() < 1e-9: continue
        E = (1 + a * t * t) ** (-r / 2.0)
        lhs = np.sum(w * h ** j * E)
        rhs = (kap(n - k) / kap(k) * np.sum(w * F ** (n / (n - k))) ** ((n - k) / n)) ** j * np.sum(w * E ** (n / r)) ** (r / n)
        best = max(best, lhs / rhs); cnt += 1
    print(f"Corollary 1.2, (n,k,j)=({n},{k},{j}): {cnt} pairs, max ratio {best:.9f}")
