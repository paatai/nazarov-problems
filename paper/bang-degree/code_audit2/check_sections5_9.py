# Curated by Paata Ivanisvili
"""Tests for Sections 1.4 and 5-9 (floating point; evidence only)."""
import numpy as np
from math import lgamma, log, exp, e, asinh, sqrt, floor, ceil, comb

rng = np.random.default_rng(5)


def NA(A, l, theta=e, cap=10 ** 7):
    """largest N with sum_{l<j<=N} 1/A(j) < theta; A is a function"""
    s = 0.0; N = int(floor(l))
    while N < cap:
        s += 1 / A(N + 1)
        if s >= theta: return N
        N += 1
    return cap


# --- examples of Section 1.4
f = lambda x: .5 + .3 * x
print("Sec 1.4(2): n_f =", NA(lambda j: j / e, log(1 / .8)), "(claim 0), ||f'|| = .3 <= 1/e:", .3 <= 1 / e)
c = .99 * exp(-2); nf = NA(lambda j: 1 / e, log(1 / (2.5 * c)))
print("Sec 1.4(2): second example n_f =", nf, "; min B_f = %.5f < e^{-n_f-1} = %.5f" % (c, exp(-nf - 1)))
print("Sec 1.4(1): K = 1:", floor(log(1 / (4 / e * .25)) + 1e-12), " ||f'|| = %.3f <= 2, ||f''|| = %.3f <= 4" % (4 / e, 8 / e))

# --- (6.1) and the asymptotics of Lambda
from numpy.polynomial import chebyshev as Ch
for d in (3, 6, 9):
    t = np.zeros(d + 1); t[d] = 1
    for j in range(d + 1):
        v = Ch.chebval(1.0, Ch.chebder(t, j)) if j else 1.0
        w = 4.0 ** j * d / (d + j) * comb(d + j, 2 * j) * exp(lgamma(j + 1)) / 2 ** j
        assert abs(v - w) < 1e-7 * max(1, abs(w)), (d, j, v, w)
for r in (.25, 1, 4):
    out = []
    for d in (50, 400, 3000):
        L = max(j * log(4 * r) + log(d / (d + j)) + lgamma(d + j + 1) - lgamma(2 * j + 1) - lgamma(d - j + 1) for j in range(d + 1))
        out.append("%.4f" % ((L - 2 * asinh(sqrt(r)) * d) / log(d)))
    print("Lambda_A(d)-2arcsinh(sqrt r)d over log d, r =", r, out)

# --- Lemma 2.1(5): both bounds
bad = 0
for r in (.3, 1, 2.5):
    for l in np.linspace(0, 40, 161):
        n = NA(lambda j: j / r, l)
        if not (exp(e / r) * floor(l) - 1 <= n < exp(e / r) * (floor(l) + 1) or n >= 10 ** 7): bad += 1
print("Lemma 2.1(5): violations", bad)

# --- Theorem 1.6: claims in the proof
bad = 0
for _ in range(20000):
    k = int(rng.integers(1, 12)); a = np.sort(rng.exponential(1, k)) * rng.choice([.2, 1, 5]); mu = np.concatenate([[1], np.cumprod(a)])
    parts = []; left = k
    while left: q = int(rng.integers(1, left + 1)); parts.append(q); left -= q
    if np.prod(mu[parts]) > mu[k] * a[0] ** len(parts) / mu[len(parts)] * (1 + 1e-12): bad += 1
print("Theorem 1.6(2), claim on products: violations", bad)
for t in (.05, .03, .02):
    # best possible weight containing q_t: M'_j >= ||q_t^(j)||; lower bound for N from 1/A'(j) <= 5t/j
    N = floor(exp(e / (5 * t) - 1)) - 1
    print("  example, t = %.2f: exp(e/(5t)-1)-1 = %.3g >= e^{1/(4t)} = %.3g: %s" % (t, N, exp(1 / (4 * t)), N >= exp(1 / (4 * t))))

# --- Lemma 5.3 (Landau)
x = np.linspace(0, 1, 2001); worst = 9
for _ in range(4000):
    m = int(rng.integers(1, 7)); w = rng.uniform(0, 12, m); ph = rng.uniform(0, 7, m); co = rng.normal(size=m) * np.exp(rng.normal(size=m)); b = rng.normal(size=3) * np.exp(2 * rng.normal(size=3))
    u = (co[:, None] * np.cos(w[:, None] * x + ph[:, None])).sum(0) + b[0] + b[1] * x + b[2] * x ** 2
    u1 = -(co[:, None] * w[:, None] * np.sin(w[:, None] * x + ph[:, None])).sum(0) + b[1] + 2 * b[2] * x
    u2 = -(co[:, None] * w[:, None] ** 2 * np.cos(w[:, None] * x + ph[:, None])).sum(0) + 2 * b[2]
    K = abs(u2).max() + 1e-300; p = abs(u1).max(); u = u - (u.max() + u.min()) / 2
    worst = min(worst, abs(u).max() / min(p * p / (4 * K), p / 8))
print("Lemma 5.3: smallest ratio %.4f (must be >= 1)" % worst)

# --- Theorem 1.7: n' = N_A(e^{-(ell+1)})-1
bad = 0
for _ in range(3000):
    A = np.cumsum(rng.exponential(.7, 400)) + .05; ell = rng.uniform(0, 5)
    n1 = NA(lambda j: A[min(j, 399)], ell); n2 = NA(lambda j: A[min(j - 1, 399)], ell + 1) - 1
    bad += n1 != n2
print("Theorem 1.7(1), shift rule: violations", bad)

# --- Lemma 8.2 (windows)
worst = 0
for _ in range(20000):
    N = int(rng.integers(2, 40)); A = np.cumsum(rng.exponential(1, N + 1)) * np.exp(rng.normal()); A2 = np.cumsum(rng.exponential(1, N + 1)) * np.exp(rng.normal()); q = np.exp(rng.normal() * .5)
    lM = np.concatenate([[0], np.cumsum(np.log(A[1:]))]); lM2 = np.concatenate([[0], np.cumsum(np.log(A2[1:]))]); D = max(0, (np.arange(N + 1) * log(q) + lM - lM2).max())
    L = int(rng.integers(1, N)); lhs = (1 / A2[L + 1:]).sum(); rhs = (1 / A[L + 1:]).sum() / q + exp(D / L) * L / (e * q * exp(lM[L] / L)); worst = max(worst, lhs / rhs)
print("Lemma 8.2: largest left/right = %.4f (must be <= 1)" % worst)

# --- Lemma 8.1 and Theorem 1.11(2) for phi = x + x(1-x)/10 at x_0 = 0: P_j(B) = [z^j] exp(iB(1.1 z - 0.1 z^2))
for j in (20, 60, 150):
    for mult in (3, 10, 40):
        B = mult * j; best = -1e9
        for Bp in np.linspace(.6 * B, B, 400):
            # |P_j| j!/ B^j: sum over k of (1.1)^(j-2k)(-.1)^k (iBp)^(j-k)/((j-2k)! k!)
            k = np.arange(0, j // 2 + 1); lt = (j - 2 * k) * log(1.1) + k * log(.1) + (j - k) * log(Bp) - np.array([lgamma(j - 2 * i + 1) + lgamma(i + 1) for i in k])
            z = (np.exp(lt - lt.max()) * (-1.) ** k * (1j) ** (j - k)).sum(); best = max(best, lt.max() + log(abs(z) + 1e-300) + lgamma(j + 1) - j * log(B))
        print("  phi=x+x(1-x)/10, j=%d, A(j)=%dj: (W_j/M_j)^(1/j) >= %.4f (kappa = 1.1, kappa/2 = .55)" % (j, mult, exp(best / j)))
