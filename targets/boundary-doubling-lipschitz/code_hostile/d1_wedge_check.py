"""Numerical stress test of Lemma D.1 and Theorem B on exact planar wedges.

T = {y > -a|x|} (a > 0: opening pi + 2 arctan a; a < 0: opening pi - 2 arctan|a|).
Every boundary ball of T is Lip(|a|) (graph of -a|x + p1| - p2 about any boundary point p), so
Lemma D.1 predicts N(p, rho) <= (1 + 84|a|) N(p, 2 rho) at every boundary point p and every rho.
h = sum_k c_k r^{g_k} sin(k pi phi/theta), phi in (0, theta) measured from the ray through p.
H(p, R) = c^T M(R) c with exact angular integrals and composite Gauss-Legendre in r.
Usage: nice -n 10 python3 d1_wedge_check.py > d1_wedge_check.txt
"""
import numpy as np

K = 6
rng = np.random.default_rng(1)


def ang_int(k, l, u0, u1, theta):
    """int_{u0}^{u1} sin(k pi phi/theta) sin(l pi phi/theta) dphi."""
    w = np.pi / theta
    def F(u):
        out = np.zeros_like(u)
        if k != l:
            out += np.sin((k - l) * w * u) / (2 * (k - l) * w)
        else:
            out += u / 2
        out -= np.sin((k + l) * w * u) / (2 * (k + l) * w)
        return out
    return F(u1) - F(u0)


def gram(theta, s, R, nodes=4000):
    """M_kl = int_{B(p,R) cap T} h_k h_l, p on the ray phi = 0 at distance s from the vertex."""
    g = np.array([k * np.pi / theta for k in range(1, K + 1)])
    lo, hi = max(0.0, s - R), s + R
    brk = sorted({lo, hi, max(0.0, R - s)} | {x for x in [R - s] if lo < x < hi})
    xs, ws = np.polynomial.legendre.leggauss(40)
    rr, ww = [], []
    edges = np.linspace(0, 1, nodes // 40 + 1)
    for a0, a1 in zip(brk[:-1], brk[1:]):
        if a1 <= a0:
            continue
        for e0, e1 in zip(edges[:-1], edges[1:]):
            b0, b1 = a0 + (a1 - a0) * e0, a0 + (a1 - a0) * e1
            rr.append(0.5 * (b1 - b0) * xs + 0.5 * (b1 + b0))
            ww.append(0.5 * (b1 - b0) * ws)
    r = np.concatenate(rr)
    w = np.concatenate(ww)
    if s == 0.0:
        half = np.where(r < R, np.pi, 0.0)
        c = None
    else:
        c = (r ** 2 + s ** 2 - R ** 2) / (2 * r * s)
        half = np.arccos(np.clip(c, -1, 1))
    M = np.zeros((K, K))
    for k in range(1, K + 1):
        for l in range(k, K + 1):
            if s == 0.0:
                S = np.where(r < R, ang_int(k, l, np.zeros_like(r), np.full_like(r, theta), theta), 0.0)
            else:
                u1 = np.minimum(half, theta)
                S = ang_int(k, l, np.zeros_like(r), u1, theta)
                lo2 = 2 * np.pi - half
                S = S + np.where(lo2 < theta, ang_int(k, l, np.minimum(lo2, theta), np.full_like(r, theta), theta), 0.0)
            val = np.sum(w * r ** (g[k - 1] + g[l - 1] + 1) * S)
            M[k - 1, l - 1] = M[l - 1, k - 1] = val
    return M


def worst_ratio(theta, s, rho, trials=4000):
    M1, M2, M4 = gram(theta, s, rho), gram(theta, s, 2 * rho), gram(theta, s, 4 * rho)
    best = -np.inf
    C = rng.standard_normal((trials, K)) * np.array([1, 1, 1, 0.5, 0.3, 0.2])
    for c in C:
        H1, H2, H4 = c @ M1 @ c, c @ M2 @ c, c @ M4 @ c
        best = max(best, np.log(H2 / H1) / np.log(H4 / H2))
    c = C[0].copy()
    for _ in range(300):
        cand = c + 0.05 * rng.standard_normal(K)
        f = lambda v: np.log((v @ M2 @ v) / (v @ M1 @ v)) / np.log((v @ M4 @ v) / (v @ M2 @ v))
        if f(cand) > f(c):
            c = cand
    return max(best, np.log((c @ M2 @ c) / (c @ M1 @ c)) / np.log((c @ M4 @ c) / (c @ M2 @ c)))


print("check: half-plane, h = y, N(p, rho) should be 4 log 2 =", 4 * np.log(2))
M1, M2 = gram(np.pi, 1.0, 0.3), gram(np.pi, 1.0, 0.6)
e1 = np.eye(K)[0]
print("  computed", np.log((e1 @ M2 @ e1) / (e1 @ M1 @ e1)))
print("Theorem B at the vertex (s = 0): max N(0,rho)/N(0,2rho) over random h (must be <= 1)")
for a in [0.5, -0.5, 3.0]:
    theta = np.pi + 2 * np.arctan(a)
    print("  a = %5.2f  theta = %.4f  max ratio = %.6f" % (a, theta, worst_ratio(theta, 0.0, 1.0, trials=2000)))
print("Lemma D.1 at lateral points: max (ratio - 1)/|a| over h, rho/s (must be <= 84)")
for a in [0.002, 0.005, 0.01, 0.015, -0.005, -0.015]:
    theta = np.pi + 2 * np.arctan(a)
    worst = -np.inf
    for rho in [0.02, 0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0, 4.0]:
        worst = max(worst, worst_ratio(theta, 1.0, rho, trials=1500))
    print("  a = %7.4f  max ratio = %.6f  (ratio-1)/|a| = %8.3f" % (a, worst, (worst - 1) / abs(a)))
