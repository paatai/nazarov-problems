# Curated by Paata Ivanisvili
"""Tests for Part II (evidence only, except item 0 which is exact).
0. (exact, rationals) the duality identity (2.1) of the cube, D_j N_r g = r (1-r^2)^(-1/2) E[eta_j g(x xi)] in the form
   (1-r^2) D_j N_r g(x) = r E[(xi_j - r) g(x xi)], and Tg = int_0^1 grad N_r g dr/r, for random integer g, n <= 4.
1. Proposition 5.1: largest ratio (|m|^q + (2/pi)^(q-4) E|Tg|^q)/E|g|^q by gradient ascent over all functions, n <= 6, q = 4.5 ... 40,
   and over functions of the Hamming weight, n <= 1000.  Also the unconditional variant with (2/pi)^(q-2) for q >= 2, and the
   (false) variant with constant 1 in front of E|Tg|^q, as a control that the search can find violations.
2. Theorem 2: largest ratio (E|f|^p - |Ef|^p)/((pi/2)^(4-3p) E|grad f|^p) for the dual functions f = F_q(g) and by direct ascent.
3. Known bounds: table of (2/pi)^(4-3p), (2/pi)^(2-p), (2/pi)^p, s_{p'}^p.
"""
import itertools
import numpy as np
from fractions import Fraction as Fr
from scipy.optimize import minimize
from scipy.special import gammaln
import mpmath as mp

print("Curated by Paata Ivanisvili\nOutput of cube_numerics.py")
rng = np.random.default_rng(5)

# 0 exact
def walsh(n):
    pts = list(itertools.product((1, -1), repeat=n))
    sets = list(itertools.product((0, 1), repeat=n))
    chi = lambda S, x: int(np.prod([x[i] for i in range(n) if S[i]])) if any(S) else 1
    return pts, sets, chi
for n in (1, 2, 3, 4):
    pts, sets, chi = walsh(n)
    N = len(pts)
    for _ in range(3):
        g = {x: Fr(int(rng.integers(-9, 10))) for x in pts}
        f = {x: Fr(int(rng.integers(-9, 10))) for x in pts}
        hat = lambda u: {S: sum(u[x] * chi(S, x) for x in pts) / N for S in sets}
        gh, fh = hat(g), hat(f)
        flip = lambda x, j: x[:j] + (-x[j],) + x[j + 1:]
        T = {x: [sum(gh[S] / sum(S) * chi(S, x) for S in sets if S[j]) for j in range(n)] for x in pts}
        Df = {x: [(f[x] - f[flip(x, j)]) / 2 for j in range(n)] for x in pts}
        assert sum(f[x] * g[x] for x in pts) / N == fh[(0,) * n] * gh[(0,) * n] + sum(sum(a * b for a, b in zip(Df[x], T[x])) for x in pts) / N
        r = Fr(3, 7)
        for x in pts:
            for j in range(n):
                L = (1 - r * r) * sum(r ** sum(S) * gh[S] * chi(S, x) for S in sets if S[j])
                Rr = r * sum(np.prod([(1 + r * e) / 2 for e in xi]) * (xi[j] - r) * g[tuple(a * b for a, b in zip(x, xi))] for xi in pts)
                assert L == Rr
print("0. exact identities: duality formula and the representation of D_j N_r g verified for n <= 4")

# 1
def ops(n):
    N = 1 << n
    idx = np.arange(N)
    H = np.array([[(-1) ** bin(i & j).count("1") for j in range(N)] for i in range(N)], float)
    size = np.array([bin(i).count("1") for i in range(N)])
    Ts = [(H * np.where((idx >> j) & 1, 1.0 / np.maximum(size, 1), 0)[None, :]) @ H.T / N for j in range(n)]
    Ds = [(H * np.where((idx >> j) & 1, 1.0, 0)[None, :]) @ H.T / N for j in range(n)]
    return np.array(Ts), np.array(Ds)

def ascend(T, q, c, starts, spread=0.05):
    N = T.shape[1]
    def f(g):
        m = g.mean()
        v = T @ g
        r2 = (v ** 2).sum(0)
        A = abs(m) ** q + c * (r2 ** (q / 2)).mean()
        B = (np.abs(g) ** q).mean()
        w = r2 ** (q / 2 - 1)
        gA = q * abs(m) ** (q - 1) * np.sign(m) / N + c * q * np.einsum('jyx,jy->x', T, v * w) / N
        gB = q * np.abs(g) ** (q - 1) * np.sign(g) / N
        return -np.log(A / B), -(gA / A - gB / B)
    top, topnc = 0, 0
    for s in range(starts):
        g = rng.standard_normal(N) + rng.choice([0, 1, 3]) * rng.standard_normal()
        if s % 3 == 0:
            g = np.sign(g) * np.abs(g) ** .2
        g /= np.abs(g).max()
        o = minimize(f, g, jac=True, method="L-BFGS-B", options=dict(maxiter=800))
        g = o.x / np.abs(o.x).max()
        val = np.exp(-o.fun)
        top = max(top, val)
        if g.std() > spread * np.sqrt((g ** 2).mean()):
            topnc = max(topnc, val)
    return top, topnc

C = np.pi / 2
for n in (2, 4, 6):
    T, D = ops(n)
    out = []
    for q in (4.5, 6, 8, 12, 20, 40):
        a = ascend(T, q, C ** (4 - q), 12)
        b = ascend(T, q, C ** (2 - q), 6)
        out.append(f"q={q}: {a[0]:.6f}/{a[1]:.4f}/{b[1]:.4f}")
    print(f"1. n={n}: Prop. 5.1 max ratio / non-constant g / variant (2/pi)^(q-2) non-constant: " + "; ".join(out), flush=True)

# weight functions
def weight(n):
    k = np.arange(n + 1)
    P = np.exp(gammaln(n + 1) - gammaln(k + 1) - gammaln(n - k + 1) - n * np.log(2))
    return k, P
def T_weight(g, k, P, n):
    """field with sum_j D_j b_j = g-m for functions of the number k of minus signs, u = Delta^{-1}(g-m):
    flux relation  (n-k)(u_k-u_{k+1})/2 * P_k = sum_{i<=k} (g_i-m) P_i"""
    m = (P * g).sum()
    F = np.cumsum((g - m) * P)
    F2 = -np.cumsum(((g - m) * P)[::-1])[::-1]                      # -sum_{i>k-1}
    F = np.where(k < n / 2, F, np.append(F2[1:], 0))
    d = np.where(k < n, 2 * F / np.maximum((n - k) * P, 1e-300), 0)  # u_k - u_{k+1}
    dm = np.append(0, -d[:-1])                                       # u_k - u_{k-1}
    return m, np.sqrt((n - k) * d ** 2 + k * dm ** 2) / 2
for q in (6, 8, 9.65, 10.5, 12, 21):
    w0 = w1 = 0
    for n in (20, 100, 400, 1000):
        k, P = weight(n)
        t = (n - 2 * k) / np.sqrt(n)
        for a in np.linspace(.2, 3, 15):
            for th in (0.1, .3, .5, .8, 1.0):
                for sh in (0, .2, 1):
                    g = np.tanh(a * (t - sh)); g = np.sign(g) * np.abs(g) ** th
                    g = np.where(P > 1e-13, g, 0)
                    m, b = T_weight(g, k, P, n)
                    ok = P > 1e-13
                    e4 = (P[ok] * b[ok] ** q).sum(); B = (P[ok] * np.abs(g[ok]) ** q).sum()
                    w0 = max(w0, (abs(m) ** q + C ** (4 - q) * e4) / B); w1 = max(w1, (abs(m) ** q + e4) / B)
    print(f"1'. weight functions, n <= 1000, q={q}: Prop. 5.1 ratio {w0:.4f}; control with constant 1 instead of (2/pi)^(q-4): {w1:.4f}" + ("  > 1, as expected for q > q_*" if w1 > 1 else ""), flush=True)

# 2
def primal(D, p, starts):
    N = D.shape[1]
    top = 0
    for s in range(starts):
        f = rng.standard_normal(N) + rng.choice([0, .5]) * rng.standard_normal()
        def F(f):
            gr = np.sqrt(((D @ f) ** 2).sum(0) + 1e-18)
            A = (np.abs(f) ** p).mean() - abs(f.mean()) ** p
            B = (gr ** p).mean()
            gA = p * np.abs(f) ** (p - 1) * np.sign(f) / N - p * abs(f.mean()) ** (p - 1) * np.sign(f.mean()) / N
            gB = p * np.einsum('jyx,jy->x', D, (D @ f) * gr ** (p - 2)) / N
            return -A / B, -(gA / B - A * gB / B ** 2)
        o = minimize(F, f, jac=True, method="L-BFGS-B", options=dict(maxiter=500))
        top = max(top, -o.fun)
    return top
for n in (2, 3, 5):
    T, D = ops(n)
    print(f"2. n={n}: max (E|f|^p-|Ef|^p)/E|grad f|^p found: " + ", ".join(f"p={p}: {primal(D, p, 10):.5f} (bound {(C) ** (4 - 3 * p):.4f})" for p in (1.02, 1.1, 1.2, 1.3)), flush=True)
for p in (1.02, 1.05, 1.1, 1.2):
    q = p / (p - 1); top = 0
    for n in (100, 1000):
        k, P = weight(n)
        t = (n - 2 * k) / np.sqrt(n)
        for a in np.linspace(.1, 3, 40):
            for sh in (0, .3, 1):
                for th in (1, 1.5, 3):
                    f = np.sign(t - sh) * np.minimum(np.abs(t - sh), a) ** th if th != 1 else np.tanh(a * (t - sh))
                    gr = np.sqrt((n - k) * np.append(f[1:] - f[:-1], 0) ** 2 + k * np.append(0, f[:-1] - f[1:]) ** 2) / 2
                    top = max(top, ((P * np.abs(f) ** p).sum() - abs((P * f).sum()) ** p) / (P * gr ** p).sum())
    print(f"2'. weight functions p={p}: max ratio {top:.4f}, bound (pi/2)^(4-3p) = {C ** (4 - 3 * p):.4f}", flush=True)

# 3
def s_zero(q):
    f = lambda x: mp.hyp1f1(-mp.mpf(q) / 2, mp.mpf(1) / 2, x * x / 2)
    x = mp.mpf("0.02")
    while f(x) > 0:
        x += mp.mpf("0.02")
    return mp.findroot(f, (x - mp.mpf("0.02"), x), solver="anderson")
print("3. p, (2/pi)^(4-3p), (2/pi)^(2-p), (2/pi)^p, s_{p'}^p")
for p in (1.02, 1.05, 1.1, 8 / 7, 1.2, 1.25, 1.3, 4 / 3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, 1.99):
    q = p / (p - 1); s = float(s_zero(q))
    print(f"   {p:.4f}  {(1 / C) ** (4 - 3 * p) if p <= 4 / 3 + 1e-9 else float('nan'):.4f}  {(1 / C) ** (2 - p):.4f}  {(1 / C) ** p:.4f}  {s ** p:.4f}")
