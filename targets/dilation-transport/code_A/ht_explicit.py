"""Explicit obstruction for the Bourgain-Bobkov (BB) segment information (H_T).

Example E0 (kappa=0): mu = e^x dx on K=(-inf,0), x0 = log m, C=[x0,0), J=(-inf,x0).
B = [x0-l, x0) ∪ B2, B2 a periodic set of density delta (blocks of length delta*h at the right end of each period)
on (-inf, x0 - l - D), D = l(1-delta)/delta + (1-delta)h.
(H_T): for every y<x0, |B∩(y,x0)| <= delta (X(y)-y), X(y) = log(m + (1-m) e^y)  (X = T^{-1}, T: mu_C -> mu monotone).
Check (H_T) exactly on a fine grid of y and compare mu(B) with the sharp bound chi(m) = 1-(1-m)^delta.

Part 2: LP version for mirrored model densities with kappa=1/2, 1/3 (marginals of cones = uniform measure on convex bodies).
"""
import numpy as np
from lp_gaps import Config, s1_HT, s1_true, chi


def example_E0(m, d, h=1e-3, frac=0.999):
    x0 = np.log(m)
    # l_max: root of  t = d*log(e^t + 1 - m)
    lo, hi = 0.0, 50.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if mid <= d * np.log(np.exp(mid) + 1 - m):
            lo = mid
        else:
            hi = mid
    l = frac * lo
    D = l * (1 - d) / d + (1 - d) * h
    y0 = x0 - l - D
    # B2 blocks: [y0 - j h - d h, y0 - j h), j = 0..M
    M = int(40 / h)
    right = y0 - h * np.arange(M)
    left = right - d * h
    muB = m * (1 - np.exp(-l)) + np.sum(np.exp(right) - np.exp(left))

    def countB(y):
        c = max(0.0, min(x0, x0) - max(y, x0 - l)) if y < x0 else 0.0
        c += np.sum(np.clip(np.minimum(right, x0) - np.maximum(left, y), 0, None))
        return c

    ys = np.concatenate([x0 - np.geomspace(1e-9, 39, 4000), x0 - l - D - np.linspace(0, 30, 3000)])
    worst = -np.inf
    for y in ys:
        X = np.log(m + (1 - m) * np.exp(y))
        worst = max(worst, countB(y) - d * (X - y))
    return muB, chi(m, 0.0, d), l, worst


if __name__ == "__main__":
    print("Example E0 (kappa=0, density e^x on (-inf,0)):")
    for m in [0.001, 0.01, 0.05, 0.2]:
        for d in [0.2, 0.5, 0.8]:
            muB, c, l, worst = example_E0(m, d)
            print(f"  m={m:<6} delta={d}: mu(B)={muB:.6e} chi(m)={c:.6e} ratio={muB/c:.4f}  l={l:.4f}  "
                  f"max(H_T violation)={worst:.2e} (<=0 means H_T holds)")
    print("\nMirrored model densities (kappa=1/n: marginal of a cone in R^n), LP with dense H_T constraints:")
    N = 2000
    for k in [0.5, 1 / 3, 0.25]:
        Lk = 1 / k
        xc = np.linspace(Lk / (2 * N), Lk - Lk / (2 * N), N)
        p = np.clip(1 - k * (Lk - xc), 1e-300, None) ** (1 / k - 1)  # increasing density on (0, 1/k)
        cfg = Config(p, Lk)
        for d in [0.2, 0.5, 0.8]:
            best = (0, None)
            for frac in [0.05, 0.1, 0.2, 0.3, 0.5, 0.7]:
                i0 = int(frac * N)
                vh, t, _ = s1_HT(cfg, i0, k, d, nx=3 * N)
                vt, _, _ = s1_true(cfg, i0, k, d) if N <= 2000 else (np.nan, 0, 0)
                if vh / t > best[0]:
                    best = (vh / t, frac, vt / t)
            print(f"  kappa={k:.3f} delta={d}: max HT-LP/chi = {best[0]:.4f} (gap fraction {best[1]}), true-LP/chi = {best[2]:.4f}")
