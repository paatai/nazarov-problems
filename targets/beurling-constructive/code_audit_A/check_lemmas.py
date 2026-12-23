# Curated by Paata Ivanisvili
"""Hostile audit A of N148: attempts to break Lemma 1, Lemma 2, the growth rules (G1)-(G3), the counting 3.4 and Theorem 1 itself.
Floating point (mpmath where underflow matters). Evidence only; the proofs were checked by hand.
1. Lemma 2 for products of sines with zeros in E (the extremal type), exact logarithms.
2. Lemma 1 for the polynomials with the deepest zeros, sin^{2n}((x-a)/2) and products with zeros spread over I, for the largest admissible |I|.
3. The counting 3.4 as a pure statement about sequences: adversarial choice of qb_k against (G1)-(G3).
4. Theorem 1 for explicit functions: level sets of f = sum of blocks, with E_n(f) replaced by an upper bound and by its exact order."""
import numpy as np
from math import log, pi, e, floor, sqrt, exp

rng = np.random.default_rng(20261221)

# 1. Lemma 2 -------------------------------------------------------------------------------------------------------
worst = -9e9
for t in range(4000):
    n = int(rng.integers(1, 25))
    b = float(rng.uniform(0.05, pi / 2))
    x = np.linspace(-b, b, 1501)
    w = float(10 ** rng.uniform(-3, 0)) * b
    c = float(rng.uniform(-b + w, b - w)) if w < b else 0.0
    kind = t % 3
    if kind == 0:
        z = c + w * np.cos((2 * np.arange(1, 2 * n + 1) - 1) * pi / (4 * n))      # Chebyshev nodes on the arc E
    elif kind == 1:
        z = np.full(2 * n, c)
    else:
        z = c + rng.uniform(-w, w, 2 * n)
    f = lambda y: np.sum(np.log(np.abs(np.sin((y[:, None] - z[None, :]) / 2)) + 1e-300), axis=1)
    E = np.linspace(c - w, c + w, 1501)
    lhs = max(f(x).max(), f(E).max()) - f(E).max()
    rhs = 2 * n * log(8 * 2 * b / (2 * w)) if w < b else 2 * n * log(8)
    worst = max(worst, lhs - rhs)
print("1. Lemma 2: max of log(LHS)-log(RHS) =", round(worst, 3), "(must be <= 0)")

# 2. Lemma 1 -------------------------------------------------------------------------------------------------------
worst = -9e9
for t in range(4000):
    n = int(rng.integers(1, 400))
    k = int(rng.integers(1, 2 * n + 1))                       # order of the zero; P = 2 sin^k(x/2)-type, degree k/2 <= n
    Rr = float(3 * 10 ** rng.uniform(0, 1.5))
    kap = float(10 ** rng.uniform(-3, 0))
    # the largest arc I=[-h,h] with sup_E|P| = e^{-mu}, E=[-kap h, kap h] (|E|=kap|I|), such that |I| <= (mu/n) kap^2/(16 e R^3 log(4R/kap))
    A = log(4 * Rr / kap)
    lo, hi = 1e-300, pi
    g = lambda h: 2 * h - (-(log(2) + k * log(min(1.0, abs(np.sin(kap * h / 2)) + 1e-300)))) / n * kap**2 / (16 * e * Rr**3 * A)
    for _ in range(200):
        mid = sqrt(lo * hi)
        if g(mid) <= 0:
            lo = mid
        else:
            hi = mid
    h = lo
    mu = -(log(2) + k * log(np.sin(kap * h / 2)))
    if mu <= 0:
        continue
    y = min(Rr * h, pi)
    val = log(2) + k * log(np.sin(y / 2))
    worst = max(worst, val - (log(5) - mu / 2))
print("2. Lemma 1: max of log|P| on RI - log(5e^{-mu/2}) =", round(worst, 3), "(must be <= 0)")


# 3. The counting --------------------------------------------------------------------------------------------------
def total(q, kappa):
    """q = [qb_0,...,qb_K]; returns the largest partial sum (from the top) that is possible before G reaches 2 pi"""
    c1, c2 = 1 / 5400, kappa**2 / (400 * log(12 / kappa))
    G, s = 0.0, 0.0
    for x in reversed(q):
        if G > 0:
            G = (x / 66) ** 0.25 * G ** 0.75 if G <= c1 * x else G + 2 * c1 * x
        G = max(G, c2 * x)
        s += x
        if G >= 2 * pi:
            return s, True
    return s, False


mx = 0
for kappa in (1.0, 1e-2, 1e-8, 1e-40):
    bound = 17000 + 7 * log(log(12 / kappa))
    for pattern in ("const1", "const.3", "alternate", "decay4", "random", "sawtooth"):
        K = 200000
        if pattern == "const1":
            q = np.ones(K)
        elif pattern == "const.3":
            q = np.full(K, .3)
        elif pattern == "alternate":
            q = np.where(np.arange(K) % 2, 1.0, 1e-3)
        elif pattern == "decay4":
            q = 4.0 ** (-(np.arange(K) % 12))
        elif pattern == "random":
            q = 10 ** rng.uniform(-6, 0, K)
        else:
            q = 2.0 ** (-((np.arange(K) // 50) % 10))
        s, full = total(list(q), kappa)
        if full:
            mx = max(mx, s / bound)
print("3. counting 3.4: max of (sum qb_k until the arc covers the circle)/(17000+7 loglog) =", round(mx, 4), "(must be <= 1)")

# 4. Theorem 1 on explicit functions -------------------------------------------------------------------------------
# f = cos^{2j}(x/2): E_n(f)=0 for n>=j; for n<j the tail of the Fourier series gives log E_n(f) up to O(log j).
# lambda_n := max(5, -log(tail)), n_0 := first n with tail <= e^{-5}; the level set {|f|<=e^{-Lambda}} has half-length 2 arcsin(e^{-Lambda/(2j)}).
from scipy.special import gammaln
res = []
for j in (10, 100, 1000, 10000):
    k = np.arange(0, j + 1)
    logc = gammaln(2 * j + 1) - gammaln(j - k + 1) - gammaln(j + k + 1) - 2 * j * log(2)          # log of the k-th Fourier coefficient
    tail = np.full(j + 1, -np.inf)
    acc = -np.inf
    for i in range(j, 0, -1):
        acc = np.logaddexp(acc, log(2) + logc[i])
        tail[i - 1] = acc
    lam = -tail                                                                                    # lam[n] <= log 1/E_n
    n0 = int(np.argmax(lam >= 5))
    for Lam in (5, 50, 500, 5e3, 5e4, 5e5, 5e6):
        n = np.arange(max(n0, 1), 2_000_000)
        l = np.where(n < j, lam[np.minimum(n, j)], np.inf)
        S = float(np.sum(np.minimum(np.minimum(l, Lam), n) / n.astype(float) ** 2) + min(Lam, 1e300) / 2e6)
        E = 4 * np.arcsin(min(1.0, exp(-Lam / (2 * j))))
        E = max(E, 1e-300)
        L = log(76 / E) if E > 1e-299 else Lam / (2 * j) + log(19)
        res.append((j, Lam, S, L, S / max(1e-9, log(L))))
        assert min(l.min(), Lam) <= 3 * n[0] * L + 1e-9
        assert np.all(np.minimum(l[:200000], Lam) <= 3 * n[:200000] * L)
print("4. f=cos^{2j}(x/2): j, Lambda, S(Lambda), log(76/|E|), S/loglog(76/|E|)")
for r in res:
    print("   %6d %9.0f %8.3f %12.4g %8.3f" % r)
print("   largest S/loglog =", round(max(r[-1] for r in res), 3), "(Theorem 1 allows 3e5+123 loglog)")
