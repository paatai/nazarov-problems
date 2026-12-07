"""Numerical sanity checks for Example E1 (evidence only, not proof).

1. Lemma 3.1: I_j(t) = gamma(2^{j+1} eta) * sin(2^j beta t) for j >= j0.
2. Lemma 3.2: int_0^1 F^4 = (12k^2 - 6k - 24 max(k-2,0))/16 and int_0^1 |F| >= sqrt(k/6).
"""
import numpy as np
from scipy.integrate import quad

def chi(r):
    r = np.asarray(r, dtype=float)
    out = np.zeros_like(r)
    m = (r > 0.5) & (r < 2.0)
    out[m] = np.exp(-1.0 / ((r[m] - 0.5) * (2.0 - r[m])))
    return out

def Psi(z1, z2):
    return z1 * chi(np.hypot(z1, z2))

m_int = 3
beta = 2 * np.pi * 2.0 ** (-m_int)

def gamma(rho):
    f = lambda s: s * np.sin(beta * s) * chi(np.sqrt(s * s + rho * rho))
    return quad(f, -2.0, 2.0, limit=400, points=[-0.5, 0.5])[0]

def I_j_numeric(j, t, eta, a):
    """Integral over u in [-a/2,a/2] of the j-th piece of K((t,-eta),(u,eta))."""
    def f(u):
        z1 = 2.0 ** j * (t - u)
        z2 = 2.0 ** j * (-2 * eta)
        return 2.0 ** j * (np.cos(2 ** j * beta * t) + np.cos(2 ** j * beta * u)) * Psi(np.array([z1]), np.array([z2]))[0]
    lo, hi = max(-a / 2, t - 2.0 ** (1 - j)), min(a / 2, t + 2.0 ** (1 - j))
    if lo >= hi:
        return 0.0
    return quad(f, lo, hi, limit=400)[0]

def check_lemma31():
    a = 1.5
    j0 = next(j for j in range(m_int, 60) if 2.0 ** (1 - j) <= (a - 1) / 2)
    eta = 2.0 ** (-12)
    worst = 0.0
    rng = np.random.default_rng(0)
    for j in range(j0, j0 + 6):
        for t in rng.uniform(-0.5, 0.5, 5):
            num = I_j_numeric(j, t, eta, a)
            exact = gamma(2.0 ** (j + 1) * eta) * np.sin(2 ** j * beta * t)
            worst = max(worst, abs(num - exact))
    print(f"Lemma 3.1: j0={j0}, max |numeric - exact| over 30 samples = {worst:.2e}")
    print(f"gamma(0) = {gamma(0.0):.6f} (must be > 0)")

def F4_exact(k, i0=0):
    """Exact int_0^1 F^4 by brute-force enumeration of solutions."""
    idx = range(i0, i0 + k)
    total = 0
    import itertools
    for ii in itertools.product(idx, repeat=4):
        for ee in itertools.product((1, -1), repeat=4):
            if sum(e * 2 ** i for e, i in zip(ee, ii)) == 0:
                total += ee[0] * ee[1] * ee[2] * ee[3]
    return total / 16.0

def check_lemma32():
    for k in range(1, 9):
        exact = F4_exact(k, i0=1)
        formula = (12 * k * k - 6 * k - 24 * max(k - 2, 0)) / 16.0
        M = 2 ** 16
        t = (np.arange(M) + 0.5) / M
        F = sum(np.sin(2 * np.pi * 2 ** i * t) for i in range(1, k + 1))
        L1 = np.mean(np.abs(F))
        print(f"k={k}: int F^4 enum={exact:.4f} formula={formula:.4f} <= 0.75k^2={0.75*k*k:.2f};"
              f" int|F|={L1:.4f} >= sqrt(k/6)={np.sqrt(k/6):.4f}")
    for k in (16, 32, 64):
        M = 2 ** 20
        t = (np.arange(M) + 0.5) / M
        F = np.zeros(M)
        for i in range(k):
            F += np.sin(2 * np.pi * ((2 ** i * t) % 1.0))
        print(f"k={k}: int|F| = {np.mean(np.abs(F)):.4f}, sqrt(k/6) = {np.sqrt(k/6):.4f},"
              f" sqrt(2k/pi)/sqrt(2)... Gaussian guess sqrt(k/pi) = {np.sqrt(k/np.pi):.4f}")

if __name__ == "__main__":
    check_lemma31()
    check_lemma32()
