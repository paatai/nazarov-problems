"""Blind reconstruction A, sanity checks (evidence only) for T1, T2 (Turan), A4 constants, A1.

Run: python3 check_turan_A4_A1.py
"""
import numpy as np
from math import comb, e, log, ceil, pi
from scipy.optimize import brentq, minimize_scalar

rng = np.random.default_rng(12345)


def check_T1(trials=3000):
    """|S_0| <= (4e(m+n-1)/n)^{n-1} max_{m<k<=m+n}|S_k|, |z_j|>=1."""
    worst = 0.0
    worst2 = 0.0
    for _ in range(trials):
        n = int(rng.integers(1, 7))
        m = int(rng.integers(0, 6))
        rad = 1.0 + rng.exponential(0.3, n) * (rng.random(n) < 0.7)
        z = rad * np.exp(2j * pi * rng.random(n))
        # put some near-coincident nodes to stress the lemma
        if n >= 2 and rng.random() < 0.3:
            z[1] = z[0] * (1 + 1e-3 * rng.standard_normal())
            if abs(z[1]) < 1:
                z[1] /= abs(z[1])
        b = rng.standard_normal(n) + 1j * rng.standard_normal(n)
        S = lambda k: np.sum(b * z ** k)
        mx = max(abs(S(k)) for k in range(m + 1, m + n + 1))
        bound = (4 * e * (m + n - 1) / n) ** (n - 1) if n > 1 else 1.0
        # constant from the first inequality, n(2e(m+n-1)/n)^{n-1}
        bound1 = n * (2 * e * (m + n - 1) / n) ** (n - 1) if n > 1 else 1.0
        ratio = abs(S(0)) / (bound1 * mx)
        worst = max(worst, ratio)
        if n >= 2:
            worst2 = max(worst2, ratio)
        assert bound1 <= bound * (1 + 1e-12)
    print(f"T1: max |S_0| / (n(2e(m+n-1)/n)^(n-1) max|S_k|) over {trials} random cases = {worst:.4f} (must be <= 1;"
          f" =1 only for n=1, |z|=1); over n>=2: {worst2:.4f}")


def check_T2(trials=400):
    """sup_I|p| <= e^{sigma|I|}(4e|I|/|J|)^{n-1} sup_J|p| for complex exponents."""
    worst = 0.0
    worst2 = 0.0
    tI = np.linspace(0.0, 1.0, 4001)
    for _ in range(trials):
        n = int(rng.integers(1, 6))
        a = (rng.standard_normal(n) + 1j * rng.standard_normal(n)) * rng.uniform(0.5, 6)
        c = rng.standard_normal(n) + 1j * rng.standard_normal(n)
        lo = rng.uniform(0, 0.9)
        hi = rng.uniform(lo + 0.02, 1.0)
        tJ = np.linspace(lo, hi, 2001)
        p = lambda t: np.exp(np.outer(t, a)) @ c
        supI = np.max(np.abs(p(tI)))
        supJ = np.max(np.abs(p(tJ)))
        sigma = np.max(np.abs(a.real))
        bound = np.exp(sigma * 1.0) * (4 * e * 1.0 / (hi - lo)) ** (n - 1)
        worst = max(worst, supI / (bound * supJ))
        if n >= 2:
            worst2 = max(worst2, supI / (bound * supJ))
    print(f"T2: max sup_I|p| / (bound * sup_J|p|) over {trials} random cases = {worst:.4f} (must be <= 1;"
          f" near 1 only for n=1); over n>=2: {worst2:.2e}")


def g(K):
    s = log(K)
    return (log(2 * e) + s + np.log1p(np.exp(-s))) / (s - log(2) + np.log1p(np.exp(-2 * s)))


def CK(K):
    return (K + 1) / log((K * K + 1) / (2 * K))


def A4_table():
    print("A4: g(K) = log(2e(K+1))/log((K^2+1)/(2K)), C_K = (K+1)/log((K^2+1)/(2K))")
    Ks = np.exp(np.linspace(log(1.01), log(1e9), 4000))
    gs = np.array([g(K) for K in Ks])
    print(f"   g decreasing on [1.01,1e9]: {bool(np.all(np.diff(gs) < 0))}; min over grid of g-1 = {gs.min()-1:.4f} (>0)")
    Kmin = minimize_scalar(CK, bounds=(1.01, 100), method="bounded").x
    print(f"   C_K minimised at K = {Kmin:.4f}, C = {CK(Kmin):.4f}, g there = {g(Kmin):.4f}")
    # Lemma 4.2's choice R = 6r
    print(f"   K = 6 (Nazarov's choice): g = {g(6):.4f}, C = {CK(6):.4f}  [compare 4(n-1)+7r after rounding up]")
    def K_of(eps):
        return np.exp(brentq(lambda s: g(np.exp(s)) - (1 + eps), log(1.0000001), 600.0))

    for eps in [2.0, 1.0, 0.5, 0.25, 0.1, 0.05]:
        # smallest K with g(K) <= 1+eps (g is decreasing), then best C among admissible K
        Keps = K_of(eps)
        Kbest = max(Keps, Kmin)
        Kexp = 2 * np.exp(2.8 / eps)
        print(f"   eps={eps:5}: K_eps={Keps:.4g}, C(eps)={CK(Kbest):.4g}; explicit K=2e^(2.8/eps)={Kexp:.4g} has g-1={g(Kexp)-1:.4g}")
    for eps in [1.0, 0.5, 0.25, 0.1]:
        e2 = eps / 2
        Keps = K_of(e2)
        C = CK(max(Keps, Kmin))
        print(f"   Problem 1 for l >= {eps} n: delta(eps) = 1/(2C(eps/2)) = {1/(2*C):.3g}")


def check_A1(trials=2000):
    """n=2: number of zeros of c1 e^{i l1 z}+c2 e^{i l2 z} in random discs vs ceil(2r/pi)."""
    worst_excess = -10
    attained = 0
    for _ in range(trials):
        l1, l2 = [np.sqrt(rng.random()) * np.exp(2j * pi * rng.random()) for _ in range(2)]
        if rng.random() < 0.3:
            l1, l2 = 1.0, -1.0
        c1, c2 = rng.standard_normal(2) + 1j * rng.standard_normal(2)
        mu = l1 - l2
        zstar = np.log(-c2 / c1 + 0j) / (1j * mu)
        z0 = (rng.standard_normal() + 1j * rng.standard_normal()) * 3
        r = rng.uniform(0.1, 12)
        ks = np.arange(-200, 201)
        zs = zstar + 2 * pi * ks / mu
        near = zs[np.abs(zs - z0) < r + 1]
        if near.size:
            t1, t2 = c1 * np.exp(1j * l1 * near), c2 * np.exp(1j * l2 * near)
            assert np.max(np.abs(t1 + t2) / (np.abs(t1) + np.abs(t2))) < 1e-10
        N = int(np.sum(np.abs(zs - z0) < r))
        worst_excess = max(worst_excess, N - ceil(2 * r / pi))
        attained += N == ceil(2 * r / pi)
    print(f"A1: max (N - ceil(2r/pi)) over {trials} random discs = {worst_excess} (must be <= 0); equality in {attained} cases")


if __name__ == "__main__":
    check_T1()
    check_T2()
    A4_table()
    check_A1()
