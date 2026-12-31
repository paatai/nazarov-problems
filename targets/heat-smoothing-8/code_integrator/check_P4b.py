# Curated by Paata Ivanisvili
# N213, texts P4 and P4b: independent check by the integrator (no proof uses it). P_s = exp(-sN), u = P_tau f, f in T_d with values in R^2, a_i = (1+A)^i, r = r0+A tau, rho_i = a_{i-1} r, M_1 = P_{rho_1}|u|^2, G_1 = P_{rho_1} Gamma(u),
# M_{i+1} = P_{rho_{i+1}}(M_i^2), G_{i+1} = P_{rho_{i+1}}(a_i Gamma(M_i)+2 M_i G_i), J = E M_k^q, p = 2^k q.   (1) J' = -q E M_k^{q-1}(a_k N M_k+2 G_k) against a difference quotient; (2) R = -J'/J: R(tau)(1-e^{-2r})^{-1/A} is non-increasing;
# (3) R >= p d (1-e^{-2r})^{1/A}; (4) Theorem 2 and the classical bound exp(-(2/p)(1-e^{-2t}) d t) (Hoelder and Bonami), for optimised real f: exponent found divided by the exponent claimed; (5) table: exponents divided by d t.
import numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(12)
def walsh(n):
    X = np.array([[1 - 2 * ((k >> i) & 1) for i in range(n)] for k in range(2**n)]); W = np.array([X[:, [i for i in range(n) if (S >> i) & 1]].prod(1) for S in range(2**n)], float); return W, np.array([bin(S).count('1') for S in range(2**n)])
C = {n: walsh(n) for n in range(1, 7)}
def flow(c, n, k, q, A, r0, tau):
    W, lev = C[n]; op = lambda g, m: ((g @ W / 2**n) * m) @ W; P = lambda g, s: op(g, np.exp(-s * lev)); Gam = lambda g: (op(np.atleast_2d(g)**2, -lev / 2) + np.atleast_2d(g) * op(np.atleast_2d(g), lev)).sum(0)
    u = (c * np.exp(-tau * lev)) @ W; r = r0 + A * tau; M = P((u**2).sum(0), r); G = P(Gam(u), r); a = 1 + A
    for i in range(1, k): M, G = P(M * M, a * r), P(a * Gam(M) + 2 * M * G, a * r); a *= 1 + A
    return (M**q).mean(), -q * (M**(q - 1) * (a * op(M, lev) + 2 * G)).mean(), r
e1 = 0.; mono = -9.; low = 9.
for _ in range(4000):
    n = int(rng.integers(1, 5)); lev = C[n][1]; d = int(rng.integers(1, n + 1)); k = int(rng.integers(1, 4)); q = 1 + rng.random() * rng.choice([.2, 1]); A = rng.choice([.3, 1, 4]) * rng.exponential() + .05; r0 = .02 + rng.exponential() * .3; p = 2**k * q
    c = np.where(lev >= d, rng.normal(size=(2, 2**n)) * np.exp(rng.normal(size=(2, 2**n))), 0.); c[1] *= rng.choice([0, 1]); c /= np.sqrt((c**2).sum())
    t = np.sort(rng.exponential(size=6) * .5); v = []
    for s in t: J, D, r = flow(c, n, k, q, A, r0, s); v.append(-D / J * (1 - np.exp(-2 * r))**(-1 / A)); low = min(low, v[-1] / (p * d) )
    mono = max(mono, max((v[i + 1] - v[i]) / v[i] for i in range(5)))
    s = t[2] + .05; h = 1e-5; e1 = max(e1, abs((np.log(flow(c, n, k, q, A, r0, s + h)[0]) - np.log(flow(c, n, k, q, A, r0, s - h)[0])) / (2 * h) - flow(c, n, k, q, A, r0, s)[1] / flow(c, n, k, q, A, r0, s)[0]) / (p * n))
print("(1) formula for J', largest relative difference:", f"{e1:.1e}", "  (2) largest relative increase of R(1-e^{-2r})^{-1/A}:", f"{mono:.1e}", "(<= 0 up to rounding)   (3) smallest R(1-e^{-2r})^{-1/A}/(pd):", round(low, 5), "(>= 1)")
kk = lambda p: int(np.ceil(np.log2(p) - 1e-12)) - 1; new = lambda p, t: 1 / (4 * (np.e * (2 + np.log(1 / t)))**kk(p)) if t <= 1 else 1 / (8 * (2 * np.e)**kk(p)); old = lambda p, t: 2 / p * (1 - np.exp(-2 * t)); cor = lambda p, t: (p - 1) / (65536 * p * p * (1 + max(0, np.log2(1 / t)))**2)
w1 = w2 = 99.
for n in (2, 3, 4, 5):
    W, lev = C[n]
    for d in range(1, n + 1):
        idx = np.where(lev >= d)[0]
        for p in (2.5, 4., 7., 16.):
            for t in (.02, .2, 1., 2.):
                def ex(z): c = np.zeros(2**n); c[idx] = z; f = c @ W; m = abs(f).max(); return -np.log((abs((c * np.exp(-t * lev)) @ W / m)**p).mean() / (abs(f / m)**p).mean()) / p
                b = min(minimize(ex, rng.normal(size=idx.size) * np.exp(rng.normal(size=idx.size)), method="L-BFGS-B", options=dict(maxiter=200)).fun for _ in range(3)) / (d * t); w1 = min(w1, b / new(p, t)); w2 = min(w2, b / old(p, t))
print("(4) exponent found / exponent claimed, smallest value: Theorem 2 of P4b:", round(w1, 2), "  classical bound:", round(w2, 4), "(both >= 1)")
print("(5) exponent/(d t):  p, t, P4b Theorem 2, classical (Hoelder, Bonami), Cortooms' project (small times)")
for p in (4, 8, 16, 64):
    for t in (1e-12, 1e-6, 1e-3, 1): print("   ", p, t, *(f"{g(p, t):.1e}" for g in (new, old, cor)))
