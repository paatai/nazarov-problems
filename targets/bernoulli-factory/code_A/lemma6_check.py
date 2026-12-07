"""Sanity check of Lemma 6 (log-free local approximation) on g = f^(r) = W, W(y) = sum_j 2^-j cos(2^j pi y).

Prints max over sampled (x, Delta, y) of |R_x(y)| / ((8M/r!) Delta^(r+1) (1+|y-x|/Delta)^(r+2)), with M the sampled
Zygmund constant of W (a lower bound for the true M, so the test is at least as strict as the lemma).
Usage: python3 lemma6_check.py
"""
import math
import numpy as np

J = 45
js = np.arange(J)
amp = 2.0 ** (-js)
freq = (2.0 ** js) * np.pi


def deriv(y, i, r):
    """i-th derivative of the r-fold antiderivative of W (any choice; differences are in Pi_{r-1})."""
    k = i - r
    y = np.asarray(y, dtype=float)[..., None]
    ph = freq * y + k * np.pi / 2
    return np.sum(amp * freq ** k * np.cos(ph), axis=-1)


def zygmund_M(samples=20000, seed=1):
    rng = np.random.default_rng(seed)
    best = 0.0
    for t in np.geomspace(1e-7, 0.5, 60):
        u = rng.uniform(t, 1 - t, size=samples // 60)
        d2 = deriv(u + t, 0, 0) - 2 * deriv(u, 0, 0) + deriv(u - t, 0, 0)
        best = max(best, float(np.max(np.abs(d2)) / t))
    return best


def check(r, M, seed=2):
    rng = np.random.default_rng(seed)
    worst = 0.0
    dmin = {0: 1e-7, 1: 1e-5, 2: 1e-3}[r]
    for Delta in np.geomspace(dmin, 0.5, 25):
        xs = np.concatenate([rng.uniform(0, 1, 40), [0.0, 1.0, 0.5, Delta / 3, 1 - Delta / 3]])
        for x in xs:
            c, d = (x, x + Delta) if x + Delta <= 1 else (x - Delta, x)
            s = (deriv(d, r, r) - deriv(c, r, r)) / Delta
            off = np.concatenate([np.geomspace(Delta * 1e-3, 1.0, 120), -np.geomspace(Delta * 1e-3, 1.0, 120)])
            ys = x + off
            ys = ys[(ys >= 0) & (ys <= 1)]
            P = sum(deriv(x, i, r) * (ys - x) ** i / math.factorial(i) for i in range(r + 1))
            P = P + s * (ys - x) ** (r + 1) / math.factorial(r + 1)
            R = deriv(ys, 0, r) - P
            bound = 8 * M / math.factorial(r) * Delta ** (r + 1) * (1 + np.abs(ys - x) / Delta) ** (r + 2)
            worst = max(worst, float(np.max(np.abs(R) / bound)))
    return worst


if __name__ == "__main__":
    M = zygmund_M()
    print(f"sampled Zygmund constant of W: M >= {M:.3f} (analytic upper bound 2*pi^2+8 = {2*np.pi**2+8:.2f})")
    for r in (0, 1, 2):
        print(f"r={r}: max |R|/bound(2.1) = {check(r, M):.4f}  (Lemma 6 claims <= 1)")
