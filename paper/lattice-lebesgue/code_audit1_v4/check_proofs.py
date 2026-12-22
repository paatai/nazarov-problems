"""Audit 1 of version 4: numerical tests of single steps of the proofs (evidence only, no proof depends on them).

 (1) Theorem 3.1, Step 2: the induction with places, on random trees with a prescribed number of poor nodes put FIRST.
 (2) Theorem 1.4, Steps 1-4: the matrix A, (5.2), the inclusion of balls and horns under T, the identification of a_m, V = W and V = complement.
 (3) Theorem 1.8: places of the good nodes, a planar domain with many thin parts.
 (4) Theorem 1.10, Steps 2-3: S_a = Z^n cap lambda U_a point by point, n = 1, 2, two frequencies; (8.2).
 (5) Theorem 1.11: Z^n cap p_i W = R_i minus p_i Z^n, together with Q_{p_i}.
 (6) Proposition 9.1: free class, places, a_m >= (3/4)^n, lower bound of the weighted tree sum, n = 1, 2, 3.
 (7) Lemmas 4.1 and 4.2 on sets that satisfy the hypotheses with equality in the size of the holes (Cantor sets; graphs).
 (8) Lemma 2.2(1) with complex coefficients against exact norms in dimension 1, 2.
"""
import numpy as np, itertools
from math import *
rng = np.random.default_rng(20261222)
ball = lambda n: pi ** (n / 2) / gamma(n / 2 + 1)

def weights(S):
    S = sorted(set(map(tuple, S))); n = len(S[0]); kids = {}
    for m in S:
        for i in range(n): kids.setdefault(m[:i], set()).add(m[i])
    place = {p: {t: j + 1 for j, t in enumerate(sorted(v))} for p, v in kids.items()}
    return {m: prod(1.0 / place[m[:i]][m[i]] for i in range(n)) for m in S}

def phi(v, r=1.0, n=2):
    """normalised volume of B(0,r/2) cap B(v,r/2); v = distance"""
    d = np.minimum(np.abs(v) / r, 1.0)
    if n == 1: return 1 - d
    if n == 2: return (2 / pi) * (np.arccos(d) - d * np.sqrt(1 - d * d))
    if n == 3: return (1 - d) ** 2 * (1 + d / 2)
    raise ValueError

# ------------------------------------------------------------------ (0) the window
for n in (1, 2, 3):
    assert phi(np.array([.25]), 1.0, n)[0] >= .75 ** n - 1e-12
    assert phi(np.array([.999]), 1.0, n)[0] > 0 and phi(np.array([1.0]), 1.0, n)[0] < 1e-12

# ------------------------------------------------------------------ (1) places: poor nodes in front, level 1, n = 2
def H(k): return np.concatenate([[0], np.cumsum(1.0 / np.arange(1, k + 1))])
out = []
for g in (1.0, .5):
    s1 = g / 8
    for lam in (1e6, 1e8, 1e10, 1e12):
        # nodes of level 1: P poor ones with one child each stand first, then lam good ones with lam^{1-1/2}.. children
        P = 2 * lam ** (1 - g * 1 / 2); M1 = log(lam + 1) - log(lam ** (1 - s1) + 1)
        lo = max(lam ** (1 - s1), P)
        good = log((lam + P) / lo)            # sum of 1/place over the good nodes with place >= lam^{1-s1}
        T = good * log(lam ** .5)
        out.append((g, lam, T / log(lam) ** 2, (s1 / 8) * (1 / 8)))
        assert T / log(lam) ** 2 >= (s1 / 8) * (1 / 8)
print("(1) n=2, poor nodes in front: tree sum / ln^2 >= %.4f, bound of Theorem 3.1 (without C_0) %.4f" % (min(o[2] for o in out), max(o[3] for o in out)))

# ------------------------------------------------------------------ (2) Theorem 1.4
def randO(n, xi):
    M = rng.normal(size=(n, n)); M[:, 0] = xi; Q, R = np.linalg.qr(M); Q[:, 0] *= np.sign(Q[:, 0] @ xi)
    return Q
viol = 0; cnt = 0
for trial in range(60):
    n = int(rng.integers(2, 4)); xi = rng.normal(size=n); xi /= np.linalg.norm(xi); O = randO(n, xi)
    assert np.allclose(O[:, 0], xi) and np.allclose(O.T @ O, np.eye(n))
    N = 10 ** rng.uniform(3, 6); lam = sqrt(N); A = np.rint(lam * O); E = A / lam - O
    assert np.linalg.norm(E, 2) <= n / lam + 1e-12
    T = np.linalg.inv(O + E); assert np.linalg.norm(T, 2) <= 2 and np.linalg.norm(np.linalg.inv(T), 2) <= 2
    X = rng.normal(size=(400, n)); X /= np.maximum(1, np.linalg.norm(X, axis=1))[:, None]
    assert np.abs((X @ T.T)[:, 0] - X @ xi).max() <= 2 * n / lam + 1e-12
    # (A m - b)/N = T^{-1} p_m
    b = rng.normal(size=n) * N; m = rng.integers(-50, 50, size=(50, n)); bs = np.linalg.solve(A, b)
    assert np.allclose((m @ A.T - b) / N, ((m - bs) / lam) @ np.linalg.inv(T).T, atol=1e-7)
    # balls: T B(z, rho) contains B(Tz, rho/2);  horns: directions and radii
    rho = rng.uniform(.01, .1); u = rng.normal(size=(200, n)); u *= (rho / 2) / np.linalg.norm(u, axis=1)[:, None]
    assert (np.linalg.norm(u @ np.linalg.inv(T).T, axis=1) <= rho + 1e-12).all()
    al = rng.uniform(.3, 1); c0 = rng.uniform(.1, 1); nu = rng.normal(size=n); nu /= np.linalg.norm(nu)
    mu = np.linalg.norm(T @ nu); sp = rng.uniform(0, .1); s = sp / mu; c0p = 2 ** (-1 - 1 / al) * c0
    assert sp / 2 - 1e-12 <= s <= 2 * sp + 1e-12 and .5 * c0 * s ** (1 / al) >= c0p * sp ** (1 / al) - 1e-15
    cnt += 1
print("(2) matrix, change of variables, balls and horns under T: %d random cases, no violation" % cnt)

def polar_norm(coef, M):
    """L1 norm of a planar exponential sum given on an integer array (exact up to the grid M)"""
    a = np.zeros((M, M), complex)
    for (x, y), c in coef.items(): a[x % M, y % M] += c
    return np.abs(np.fft.fft2(a)).mean()
# V = W and V = complement: ||P|| <= 1 + ||R|| for a corner with an arbitrary set far away
for comp in (0, 1):
    worst = -9
    for trial in range(12):
        N = 144.0; b = rng.uniform(-1, 1, 2) * 5
        far = rng.random((400, 400)) < .5                      # arbitrary part of W
        def inW(p):                                            # W near 0: quadrant x>=0,y>=0 (or its complement)
            q = (p[0] >= 0 and p[1] >= 0)
            if hypot(*p) < 1: return q if not comp else not q
            if max(abs(p[0]), abs(p[1])) > 1.3: return False
            return bool(far[int(200 + 150 * p[0]), int(200 + 150 * p[1])])
        L = int(1.3 * N) + 7
        R = {(x, y): 1.0 for x in range(-L, L + 1) for y in range(-L, L + 1) if inW(((x - b[0]) / N, (y - b[1]) / N))}
        xi = np.array([1, 1]) / sqrt(2); lam = sqrt(N); O = np.array([[xi[0], -xi[1]], [xi[1], xi[0]]]); A = np.rint(lam * O).astype(int)
        P = {}
        for m1 in range(-40, 41):
            for m2 in range(-40, 41):
                k = A @ np.array([m1, m2]); v = (k - b) / N; r = hypot(*v)
                if r < 1 and (inW(v) != bool(comp)): P[(m1, m2)] = float(phi(r))
        nR = polar_norm(R, 1024); nP = polar_norm(P, 1024); worst = max(worst, nP - nR)
        assert nP <= 1 + nR + 1e-6
    print("(2) V = %s: largest ||P|| - ||R|| = %.2f <= 1" % ("complement" if comp else "W", worst))

# ------------------------------------------------------------------ (3) Theorem 1.8: comb domain, thin parts over a dense set of x_1
def comb(N, J=40):
    """W = {0<x_1<1, 0<x_2<f(x_1)}, f lower semicontinuous, very small near many points"""
    x = np.arange(1, int(N)) / N; f = np.full(x.shape, .5)
    for j in range(1, J):
        c = (j * 0.6180339887498949) % 1; f = np.where(np.abs(x - c) < .3 * 2.0 ** -j, np.minimum(f, exp(-j * j)), f)
    return np.maximum(np.ceil(N * f) - 1, 0).astype(np.int64)
for N in (10 ** 4, 10 ** 5, 10 ** 6):
    c = comb(N); c = c[c > 0]; h = H(int(c.max())); T = (h[c] / np.arange(1, len(c) + 1)).sum()
    print("(3) N=%8d: tree sum / ln N = %.2f (grows)" % (N, T / log(N)))

# ------------------------------------------------------------------ (4) Theorem 1.10, Steps 2 and 3
def frac(t): return t - np.floor(t)
def F1(x): return np.maximum(0, .9 - np.sqrt(np.abs(x[..., 0])) * .8) if x.shape[-1] == 1 else np.clip(1.2 - np.sqrt((x ** 2).sum(-1)) ** .5, 0, 1)
for n, th in ((1, np.array([sqrt(2) - 1])), (2, np.array([2 ** (1 / 3) - 1, 4 ** (1 / 3) - 1])), (2, np.array([sqrt(2) - 1, sqrt(3) - 1]))):
    s = max(1, n); beta = 1 / (4 * (s + 1)); D = 1.5; bad = 0; tot = 0
    for N in (10 ** 5, 10 ** 6) if n == 2 else (10 ** 5, 10 ** 7):
        lam = N ** beta; K = int(sqrt(N)); w = []; d = []
        box = np.array(list(itertools.product(range(min(K, 400)), repeat=n)))
        for i in range(n):
            e = np.zeros(n); e[i] = floor(N / lam); v = (box + e) @ th; dd = v - np.rint(v); j = np.argmin(np.abs(dd)); w.append(box[j] + e); d.append(dd[j])
        A = np.array(w).T; d = np.array(d); E = A * lam / N - np.eye(n); assert np.linalg.norm(E, 2) < .5
        grid = np.array(list(itertools.product(np.linspace(-D, D, 201 if n == 2 else 4001), repeat=n))); M = F1(grid).max()
        a = box[rng.integers(len(box))]; tries = 0
        while not (M / 4 <= frac(a @ th) <= M / 2): a = box[rng.integers(len(box))]
        u = frac(a @ th); R = int(3 * (D + 1) * lam) + 2
        m = np.array(list(itertools.product(range(-R, R + 1), repeat=n)))
        k = a + m @ A.T; F = lambda x: np.where(np.sqrt((x ** 2).sum(-1)) < D, F1(x), 0)
        inS = frac(k @ th) < F(k / N)
        x = m / lam; Phi = F(a / N + x @ (np.eye(n) + E).T) - lam * (x @ d); inU = (np.sqrt((x ** 2).sum(-1)) <= 2 * (D + 1)) & (Phi > u)
        assert (np.abs(m @ d)[np.sqrt((x ** 2).sum(-1)) <= 2 * (D + 1)] < M / 8).all(), "N too small"
        bad += int((inS != inU).sum()); tot += len(m)
    print("(4) n=%d: S_a = Z^n cap lambda U_a in %d points, %d differences" % (n, tot, bad)); assert bad == 0

# ------------------------------------------------------------------ (5) Theorem 1.11, construction of Z
from fractions import Fraction as Fr
for n in (1, 2):
    ps = [5, 13, 29, 61] if n == 2 else [5, 13, 29, 61, 127]; C = 2; Rs = {}
    for p in ps:
        Q = set(itertools.product(range(p), repeat=n)); X = {tuple(int(t) for t in rng.integers(-2 * C * p, 2 * C * p + 1, n)) for _ in range(3 * p)}
        Rs[p] = Q | X
    Z = set()
    for p in ps: Z |= {tuple(Fr(t, p) for t in k) for k in Rs[p] if any(t % p for t in k)}
    for p in ps:
        zz = {tuple(int(t * p) for t in z) for z in Z if all((t * p).denominator == 1 for t in z)}
        Q = set(itertools.product(range(p), repeat=n)); W = Q | zz
        assert zz == {k for k in Rs[p] if any(t % p for t in k)} and all(all(t % p == 0 for t in k) for k in W ^ Rs[p]) and len(W ^ Rs[p]) <= (4 * C + 1) ** n
print("(5) construction of Z: identity verified for the primes used")

# ------------------------------------------------------------------ (6) Proposition 9.1
lowest = 9
for trial in range(120):
    n = int(rng.integers(1, 4)); mu = rng.uniform(4 * sqrt(n), 60 if n < 3 else 24); b = -rng.random(n) * (1 if trial % 2 else 3)
    r = [range(ceil(b[i]), ceil(b[i]) + int(mu) + 2) for i in range(n)]
    G = np.array(np.meshgrid(*r, indexing='ij')).reshape(n, -1).T; dist = np.linalg.norm(G - b, axis=1); S = G[dist < mu]
    w = weights(S); J = floor(mu / (4 * sqrt(n))); tot = 0
    for m in S:
        pl = [m[i] - ceil(b[i]) + 1 for i in range(n)]; assert abs(w[tuple(m)] - prod(1 / q for q in pl)) < 1e-12
        am = float(phi(np.linalg.norm(m - b), mu, n)); tot += am * w[tuple(m)]
        if max(pl) <= J: assert am >= .75 ** n - 1e-12
    low = .75 ** n * log(mu / (4 * sqrt(n))) ** n if mu > 4 * sqrt(n) else 0; assert tot >= low - 1e-12; lowest = min(lowest, tot - low)
print("(6) places, window and lower bound in %d cases, smallest difference %.3f" % (120, lowest))

# ------------------------------------------------------------------ (7) Lemmas 4.1 and 4.2
def cantor(level, d):           # middle third Cantor set in [0,1]^d at finite depth: porous
    pts = np.array([0.0]); L = 1.0
    for _ in range(level): L /= 3; pts = np.concatenate([pts, pts + 2 * L])
    return pts, L
for lam in (3 ** 5, 3 ** 7, 3 ** 9):
    pts, L = cantor(12, 1); q = np.floor(pts * lam); cnt = len(np.unique(q)); eta = 1 - log(2) / log(3)
    print("(7) porous set, lambda=%6d: number / lambda^{1-eta} = %.2f with eta = %.3f" % (lam, cnt / lam ** (1 - eta), eta))
for al in (1.0, .5):
    r = []
    for lam in (200, 800, 3200):
        # Y = strip of width s_0 below a graph with Hoelder exponent alpha, a = vertical direction: (4.1) holds with c_0 small
        x = np.arange(0, lam) / lam; g = .5 + .2 * np.sum([2.0 ** (-al * j) * np.cos(2 * pi * 2 ** j * x) for j in range(12)], axis=0) / 3; s0 = 4 * lam ** (-al)
        n = np.floor(g * lam) - np.floor((g - s0) * lam); r.append(n.sum() / ((s0 + lam ** -al) * lam ** 2))
    print("(7) thin in one direction, alpha=%.1f: number / ((s_0+lambda^-alpha) lambda^2) = %s" % (al, ", ".join("%.2f" % t for t in r))); assert max(r) < 2

# ------------------------------------------------------------------ (8) weighted tree inequality
worst = 9
for trial in range(300):
    n = 1 + trial % 2; L = 14 if n == 2 else 60; p = rng.uniform(.05, .9)
    S = [m for m in np.ndindex(*(L,) * n) if rng.random() < p]
    if not S: continue
    c = {m: rng.normal() + 1j * rng.normal() for m in S}; w = weights(S); M = 16 * L; a = np.zeros((M,) * n, complex)
    for m in S: a[m] = c[m]
    worst = min(worst, np.abs(np.fft.fftn(a)).mean() / sum(abs(c[m]) * w[m] for m in S))
print("(8) smallest norm / weighted tree sum with random complex coefficients: %.3f (> 0)" % worst)
