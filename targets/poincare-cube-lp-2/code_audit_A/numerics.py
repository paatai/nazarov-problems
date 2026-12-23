# Curated by Paata Ivanisvili
"""Audit numerics for constructor_A.md (floating point; evidence only, no part of the proof).

A. J(l) from the definition (2.3) (exact expectation over eta in {0,1}^n, quadrature in q) against formula (2.7) for l >= 0, and J(l) <= J(|l|).
B. Norm of T on L^infty for n <= 7: max over unit l of E_z |sum_j l_j k_j(z)|, k_j = sum_{S containing j} w_S/|S|; compared with J(1,...,1)/sqrt(n).
C. Proposition 4.1: largest value found of (|E g|^q + kappa^{-(q-4)} E|Tg|^q)/E|g|^q, and Theorem 2 (q = 4).
D. Theorem 3: smallest value found of E|grad f|^p/(E|f|^p-|E f|^p), compared with (2/pi)^{(4-3p)/2}.
E. The Fourier coefficients of Step 2: M(k) <= M(-k) for random products, M computed by FFT.
usage: python3 numerics.py
"""
import math
import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize

rng = np.random.default_rng(7)
KAP = math.sqrt(math.pi / 2)


def cube(n):
    N = 1 << n
    x = np.array([[1 - 2 * ((i >> j) & 1) for j in range(n)] for i in range(N)], float)
    w = np.array([[1 - 2 * (bin(i & S).count("1") & 1) for S in range(N)] for i in range(N)], float)   # w[x,S]
    lev = np.array([bin(S).count("1") for S in range(N)], float)
    inc = np.array([[(S >> j) & 1 for j in range(n)] for S in range(N)], float)
    return N, x, w, lev, inc


def T_op(n):
    """tensor t[j,x,y]: (Tg)_j(x) = sum_y t[j,x,y] g(y)"""
    N, x, w, lev, inc = cube(n)
    m = np.where(lev > 0, 1 / np.maximum(lev, 1), 0)
    return np.array([(w * (m * inc[:, j])) @ w.T / N for j in range(n)])


# ---------- A
print("A. J(l): definition (2.3) / formula (2.7)")
gx, gw = np.polynomial.legendre.leggauss(400)


def J_def(l):
    l = np.asarray(l, float)
    n = len(l)
    eta = np.array([[(i >> j) & 1 for j in range(n)] for i in range(1 << n)], float)
    al = (gx + 1) * math.pi / 4                                  # q = sin^2(al): dq/(q(1-q)) = 2 dal/(sin al cos al)
    wt = gw * math.pi / 4
    q = np.sin(al) ** 2
    s = 0.0
    for a, qq, c in zip(al, q, wt):
        pr = np.prod(np.where(eta > 0, qq, 1 - qq), axis=1)
        s += c * (pr @ np.abs((eta - qq) @ l)) / (math.sin(a) * math.cos(a))
    return s


def J_for(l):
    l = np.asarray(l, float)

    def f(r):
        if r < 1e-4:
            return float((l ** 2).sum()) / 2
        return -math.expm1(float(np.log1p(l * r).sum() - (l * r).sum())) / r ** 2
    return quad(f, 0, 1, limit=200)[0] + quad(f, 1, np.inf, limit=200)[0]


worst = 0
for _ in range(12):
    l = np.abs(rng.normal(size=rng.integers(1, 7)))
    worst = max(worst, abs(J_def(l) / J_for(l) - 1))
print("   largest relative difference for 12 random l >= 0: %.1e (quadrature error)" % worst)
mn = np.inf
for _ in range(60):
    l = rng.normal(size=rng.integers(2, 7))
    mn = min(mn, J_def(np.abs(l)) - J_def(l))
print("   min of J(|l|)-J(l) for 60 random l: %.1e (claim >= 0; it is 0 if all signs agree)" % mn)

# ---------- B
print("B. norm of T on L^infty (bound sqrt(pi/2) = %.6f)" % KAP)
for n in range(1, 8):
    t = T_op(n)[:, 0, :]                                         # kernel at the point (1,...,1)
    best = 0
    for _ in range(60):
        l = rng.normal(size=n)
        l /= np.linalg.norm(l)
        for _ in range(200):
            g = np.sign(l @ t)
            l2 = t @ g
            l2 /= np.linalg.norm(l2)
            if np.allclose(l2, l, atol=1e-13):
                break
            l = l2
        best = max(best, np.abs(l @ t).sum())
    print("   n = %d: norm %.6f, J(1,...,1)/sqrt(n) = %.6f" % (n, best, J_for(np.ones(n)) / math.sqrt(n)))

# ---------- C
print("C. Proposition 4.1 (largest ratio found; claim <= 1; the value 1 is attained by constants)")
for n in (2, 3, 4):
    t = T_op(n)
    N = 1 << n
    for q in (4, 4.5, 6, 10, 30):
        kq = KAP ** (-(q - 4))

        def ratio(g):
            m = np.abs(g).max()
            g = g / m
            Tg = np.tensordot(t, g, axes=(2, 0))
            return (abs(g.mean()) ** q + kq * (np.sqrt((Tg ** 2).sum(0)) ** q).mean()) / (np.abs(g) ** q).mean()
        best = 0
        zero = 0
        x1 = cube(n)[1][:, 0]
        for k in range(36):
            h = rng.normal(size=N)
            g0 = [h, 1 + 0.3 * h, 1 + h, x1 + 0.3 * h, 1 + x1 + 0.3 * h, rng.choice([-1.0, 1.0], size=N) + 0.05 * h][k % 6]
            r = minimize(lambda g: -ratio(g), g0, method="BFGS", options={"maxiter": 150})
            best = max(best, -r.fun)
            r = minimize(lambda g: -ratio(g - g.mean()), g0, method="BFGS", options={"maxiter": 150})
            zero = max(zero, -r.fun)
        print("   n = %d, q = %-4g: %.9f; with E g = 0: %.6f (x_1 gives %.6f)" % (n, q, best, zero, kq))

# ---------- D
print("D. Theorem 3 (smallest ratio found, lower bound claimed)")
for n in (1, 2, 3, 4, 5):
    N, x, w, lev, inc = cube(n)
    flip = np.array([[i ^ (1 << j) for j in range(n)] for i in range(N)])
    out = []
    for p in (1.0, 1.05, 1.1, 1.2, 1.3, 4 / 3):
        def R(f):
            f = f / np.abs(f).max()
            d = (f[:, None] - f[flip]) / 2
            num = (np.sqrt((d ** 2).sum(1) + 1e-30) ** p).mean()
            den = (np.abs(f) ** p).mean() - abs(f.mean()) ** p
            return num / den if den > 1e-9 else 1e3
        best = 1e9
        s = x.sum(1)
        starts = [np.sign(s), np.tanh(s), s, (s > 0) * 1.0, (s >= n) * 1.0]
        starts += [rng.normal(size=N) for _ in range(12)] + [rng.choice([-1.0, 1.0], size=N) for _ in range(12)]
        for f0 in starts:
            r = minimize(R, f0 + 1e-3 * rng.normal(size=N), method="BFGS", options={"maxiter": 200})
            best = min(best, r.fun)
        out.append("p=%.3g: %.4f >= %.4f" % (p, best, (2 / math.pi) ** ((4 - 3 * p) / 2)))
    print("   n = %d: " % n + ", ".join(out))

# ---------- E
print("E. Step 2: Fourier coefficients of E e^{irX} in q")
bad = 0
Q = 4096
q = np.arange(Q) / Q
for _ in range(300):
    c = np.abs(rng.normal(size=rng.integers(1, 6))) * rng.choice([1, 5, 2 * math.pi])
    phi = np.prod([np.exp(-1j * a * q) * (1 + q * (np.exp(1j * a) - 1)) for a in c], axis=0)
    M = np.fft.fft(phi) / Q
    k = np.arange(1, 200)
    bad = max(bad, (M[k].real - M[-k].real).max(), np.abs(M[:200].imag).max())
print("   max over 300 products of M(k)-M(-k), k >= 1, and of |Im M|: %.1e (claim <= 0 and = 0, aliasing error)" % bad)
