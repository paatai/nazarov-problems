"""Section 9.3 of the paper (evidence only, because ||H_U|| is known only numerically): the block family, m = n = 3.

Psi_r = diag(V_{-r} conj(z), eps U) with U = BNP weird function (a, b) = (0.3, 0.38).  Proposition 9.2:
  ||H_{Psi_r}|| <= T := (1 + eps^p ||H_U||^p)^{1/p}   for every r,
  dist(Psi_r, H^p) >= LB(r) := max_{x,y >= 0} (x eps + y) / || x + y P_r^{1/p'} ||_{L^{p'}}   (Lambda(r) in the paper),
so Psi_r is weird as soon as LB(r) > T; LB(r) -> (1 + eps^p)^{1/p} > T as r -> 1.  LB(r) is computed from the
one-dimensional integrals int_T (x + y P_r^{1/p'})^{p'} dm (Poisson kernel P_r), by adaptive quadrature and a
maximization over the direction of (x, y); ||H_U|| is replaced by the numerical lower bound h_asc of weird_U.py
(recomputed here), so the crossing radius r0 printed below is evidence, not a proof.
Run:  python3 block_family.py > block_family.txt      (single core, under a minute)
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize_scalar, brentq

from bnp_weird import BNPWeird, hankel_norm_ascent


def poisson(t, d):
    """P_r(e^{it}) = (1-r^2)/|1 - r e^{it}|^2 with r = 1 - d, written without cancellation."""
    return d * (2 - d) / (d * d + 4 * (1 - d) * np.sin(t / 2) ** 2)


def integral(F, d):
    """int_T F(P_r) dm by adaptive quadrature on [0, pi] with breakpoints d 2^k."""
    pts = sorted(set([0.0] + [d * 2.0 ** k for k in range(-2, 80) if d * 2.0 ** k < np.pi] + [np.pi]))
    total = 0.0
    for lo, hi in zip(pts[:-1], pts[1:]):
        v, _ = quad(lambda t: F(poisson(t, d)), lo, hi, limit=400, epsabs=0.0, epsrel=1e-12)
        total += v
    return total / np.pi


def LB(d, eps, p):
    pp = p / (p - 1)

    def neg(th):
        x, y = np.cos(th), np.sin(th)
        return -(x * eps + y) / integral(lambda P: (x + y * P ** (1 / pp)) ** pp, d) ** (1 / pp)
    res = minimize_scalar(neg, bounds=(1e-6, np.pi / 2 - 1e-6), method="bounded", options={"xatol": 1e-12})
    return -res.fun


rng = np.random.default_rng(2)
M, K = 1024, 192
z = np.exp(2j * np.pi * np.arange(M) / M)
U = BNPWeird(0.3, 0.38, N=400).U_at(z)
for p in (3.0, 4.0):
    q = 2 * p / (p - 2)
    starts = [(rng.standard_normal((K, 2)) + 1j * rng.standard_normal((K, 2))) * np.exp(-np.arange(K) / s)[:, None]
              for s in (2, 4, 8, 16)]
    hU = hankel_norm_ascent(U, q, K, starts)[0]
    for eps in (1.0, 0.5):
        T = (1 + eps ** p * hU ** p) ** (1 / p)
        lim = (1 + eps ** p) ** (1 / p)
        print(f"p = {p:g}, eps = {eps:g}:  h_asc(U) = {hU:.6f},  T = {T:.6f} (all r),  lim_(r->1) LB(r) = {lim:.6f}")
        for k in (1, 2, 3, 3.5, 4, 5, 6):
            d = 10.0 ** (-k)
            v = LB(d, eps, p)
            print(f"    1 - r = 1e-{k:<4g}  LB(r) = {v:.6f}   {'LB > T: weird' if v > T else 'LB <= T: undecided'}")
        kstar = brentq(lambda k: LB(10.0 ** (-k), eps, p) - T, 0.3, 10, xtol=1e-6)
        print(f"    LB(r0) = T at 1 - r0 = {10.0 ** (-kstar):.2e}", flush=True)
