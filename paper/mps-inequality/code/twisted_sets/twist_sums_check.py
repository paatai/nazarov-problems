"""Numerical check of the twist-leakage lemma (Lemma TL of blind_reconstruction_C.md).

For a target rank y (dyadic block J = floor(log2 y)) and cutoff parameter eps, the proof bounds
y * (relative twist error)/kappa by

  S_true(y) = y * [ sum_{x < 2^J} log(y/x)/x * Phi(y-x, eps^2 2^{-j(x)})          (lower blocks, contour)
                  + sum_{2^J <= x < y} log(y/x)/(x(y-x))                            (same block, sinc)
                  + sum_{x > y} log(x/y)/(x(x-y)) ]                                  (higher, sinc)

with Phi(s,d) = int_0^1 r^(s-1) (1-r)/(1-r+d) dr, and then by the analytic
  S(eps) = 2 + 3 log 2 + pi^2/12 + (1+eps^2)(1+L) + L^2/2,  L = log(1+eps^-2).
Intermediate: S_min(y) uses Phi(s,d) <= min(1/s, 1/(d s(s+1))) with d = eps^2/x (the proof's chain).
We check S_true(y) <= S_min(y) <= S(eps) on the tested y.  Numerics are evidence only.
"""
import math
import os

import mpmath as mp
import numpy as np

# composite Gauss-Legendre in w = log u, u = 1 - r in [1e-16, 1]
_nodes, _weights = np.polynomial.legendre.leggauss(10)
_W0, _NP = math.log(1e-16), 700
_edges = np.linspace(_W0, 0.0, _NP + 1)
_mid = 0.5 * (_edges[1:] + _edges[:-1])
_half = 0.5 * (_edges[1:] - _edges[:-1])
W = (_mid[:, None] + _half[:, None] * _nodes[None, :]).ravel()
WW = (_half[:, None] * _weights[None, :]).ravel()
U = np.exp(W)
LOG1MU = np.log1p(-np.minimum(U, 1 - 1e-300))


def Phi(s, d, chunk=1024):
    """Phi(s,d) for arrays s >= 1, d > 0 (same shape), via u = 1-r, du = u dw."""
    s = np.asarray(s, float).ravel()
    d = np.asarray(d, float).ravel()
    res = np.empty_like(s)
    for i in range(0, s.size, chunk):
        si = s[i:i + chunk, None]
        di = d[i:i + chunk, None]
        integrand = np.exp((si - 1.0) * LOG1MU[None, :]) * U[None, :] ** 2 / (U[None, :] + di)
        res[i:i + chunk] = integrand @ WW
    return res


def Phi_mp(s, d):
    f = lambda r: r ** (s - 1) * (1 - r) / (1 - r + d)
    return mp.quad(f, [0, 1 - 10 / s if s > 20 else 0.5, 1 - min(d, 1 / s), 1])


def upper_sinc(y, D=None):
    # sum_{d>=1} log(1+d/y)/((y+d) d), exact up to d <= D, tail bounded by int_D^inf log(1+v/y)/v^2 dv
    if D is None:
        D = 200 * y + 2000
    d = np.arange(1, D + 1, dtype=float)
    head = np.sum(np.log1p(d / y) / ((y + d) * d))
    tail = float(mp.quad(lambda v: mp.log(1 + v / y) / v ** 2, [D, mp.inf]))
    return head, tail


def S_true(y, eps):
    J = int(math.floor(math.log2(y)))
    tot = 0.0
    if 2 ** J > 1:
        x = np.arange(1, 2 ** J, dtype=float)
        jx = np.floor(np.log2(x))
        d = eps ** 2 * 2.0 ** (-jx)
        tot += np.sum(np.log(y / x) / x * Phi(y - x, d))
    if y > 2 ** J:
        x = np.arange(2 ** J, y, dtype=float)
        tot += np.sum(np.log(y / x) / (x * (y - x)))
    h, t = upper_sinc(y)
    return y * (tot + h + t)


def S_min(y, eps):
    tot = 0.0
    if y > 1:
        x = np.arange(1, y, dtype=float)
        s = y - x
        d = eps ** 2 / x
        phi = np.minimum(1 / s, 1 / (d * s * (s + 1)))
        low = x <= y / 2
        tot += np.sum((np.log(y / x) / x * phi)[low])
        tot += np.sum(1.0 / x[~low] ** 2)   # Part A bound log(y/x)/(x(y-x)) <= 1/x^2
    h, t = upper_sinc(y)
    return y * (tot + h + t)


def S_analytic(eps):
    L = math.log(1 + eps ** -2)
    return 2 + 3 * math.log(2) + math.pi ** 2 / 12 + (1 + eps ** 2) * (1 + L) + L ** 2 / 2


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out = open(os.path.join(here, "twist_sums_check.txt"), "w")

    def pr(s=""):
        print(s, flush=True)
        out.write(s + "\n")

    pr("Check of the quadrature for Phi against mpmath.quad:")
    mp.mp.dps = 30
    worst = 0.0
    for s in [1, 2, 3, 10, 57.3, 1000, 12345, 99999]:
        for d in [1e-9, 1e-6, 1e-3, 0.05, 0.7]:
            a = float(Phi(np.array([s]), np.array([d]))[0])
            b = float(Phi_mp(mp.mpf(s), mp.mpf(d)))
            worst = max(worst, abs(a - b) / b)
    pr(f"  max relative deviation over 40 (s,d) pairs: {worst:.2e}")
    pr("")
    ys = sorted(set(list(range(1, 130)) + [int(round(2 ** (k / 4))) for k in range(28, 4 * 15 + 1)]
                + [2 ** k - 1 for k in range(7, 16)] + [2 ** k for k in range(7, 16)] + [3 * 2 ** k for k in range(6, 14)]))
    for eps in [0.0076, 0.0285, 0.1166, 0.1194, 0.25]:
        Sa = S_analytic(eps)
        mt, mm, at_t, at_m = 0.0, 0.0, None, None
        rows = []
        for y in ys:
            st = S_true(y, eps)
            sm = S_min(y, eps)
            if st > mt:
                mt, at_t = st, y
            if sm > mm:
                mm, at_m = sm, y
            if y in (1, 2, 3, 4, 8, 16, 64, 256, 1024, 4096, 16384, 32768, 2 ** 15 - 1, 3 * 2 ** 13):
                rows.append((y, st, sm))
        pr(f"eps = {eps}:  analytic S(eps) = {Sa:.4f}")
        for y, st, sm in rows:
            pr(f"   y={y:6d}  S_true={st:8.4f}  S_min={sm:8.4f}")
        pr(f"   max over {len(ys)} tested y (1..{max(ys)}): S_true = {mt:.4f} (y={at_t}),  S_min = {mm:.4f} (y={at_m})")
        pr(f"   ordering S_true <= S_min <= S(eps): {mt <= mm + 1e-9 and mm <= Sa}")
        pr("")
    out.close()


if __name__ == "__main__":
    main()
