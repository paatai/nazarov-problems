# Curated by Paata Ivanisvili
"""Checks for blind_reconstruction_A_symmetric.md.  No proof depends on them.

1. Proposition 2.1: from a concave family lambda to lambda'' (product, energy, monotonicity), and the bound
   -<q,theta> <= sqrt2 |theta''_-| |q - sigma q|/2 for random q.
2. Theorem 5(a) for random invariant bodies of constant width 2 in R^3, R^4, R^5 (h = |x| + g, g odd and invariant).
3. Phi(M_m) by Newton's method, Vol(M_m) exactly; (m^m Phi/kappa_m)^(1/m) and (Vol/kappa_m)^(1/m) against r_0.
4. Lemma 3.2: the points built in its proof lie in the permutohedron.
"""
import numpy as np
import sympy as sp
from math import sqrt, log, exp, pi
from scipy.special import gammaln
from scipy.optimize import minimize_scalar, minimize
from scipy.integrate import quad
from scipy.linalg import solveh_banded

rng = np.random.default_rng(20)


# ---------- 1
def random_concave(m):
    d = np.sort(rng.exponential(size=m) ** rng.uniform(0.3, 4))[::-1]
    d = d * rng.uniform(0.2, 3) if rng.random() < .5 else d
    d = d - d.mean()
    return np.concatenate([[0], np.cumsum(d)[:-1], [0]])


def majorant(phi):                              # least concave majorant on 0..m
    pts = [0]
    for j in range(1, len(phi)):
        while len(pts) > 1 and (phi[pts[-1]] - phi[pts[-2]]) * (j - pts[-1]) <= (phi[j] - phi[pts[-1]]) * (pts[-1] - pts[-2]):
            pts.pop()
        pts.append(j)
    return np.interp(np.arange(len(phi)), pts, phi[pts])


def second(lam):
    m = len(lam) - 1
    i0 = int(np.argmax(lam))
    T = lam[i0]
    f1 = np.where(np.arange(m + 1) <= i0, lam, T)
    f2 = np.where(np.arange(m + 1) <= m - i0, lam[::-1], T)
    i1 = min(i0, m - i0)
    mu, lo = majorant(np.maximum(f1, f2)), np.minimum(f1, f2)
    return np.where(np.arange(m + 1) <= i1, mu, lo[::-1])


bad = 0
w1 = w2 = w3 = -9.0
for trial in range(20000):
    blocks = [int(rng.integers(2, 12)) for _ in range(int(rng.integers(1, 4)))]
    lams = [random_concave(m) for m in blocks]
    if min(l[1:-1].min() for l in lams) <= 1e-12:
        continue
    l2 = [second(l) for l in lams]
    th = np.concatenate([-np.diff(l) for l in lams])
    t2 = np.concatenate([-np.diff(l) for l in l2])
    w1 = max(w1, sum(np.log(l[1:-1]).sum() for l in lams) - sum(np.log(l[1:-1]).sum() for l in l2))
    w2 = max(w2, np.linalg.norm(t2) / np.linalg.norm(th) - 1)
    bad += any(np.diff(-np.diff(l)).min() < -1e-9 * np.abs(l).max() for l in l2)
    qs = [np.sort(rng.exponential(size=m) ** rng.uniform(0.3, 6) * rng.choice([-1, 1]))[::-1] for m in blocks]
    if rng.random() < .5:                       # q close to the extremal one
        qs = [np.maximum(np.diff(l), 0) ** rng.uniform(.8, 1.2) if rng.random() < .8 else np.minimum(np.diff(l), 0) for l in lams]
        qs = [np.sort(q)[::-1] for q in qs]
    q, r = np.concatenate(qs), np.concatenate([x[::-1] for x in qs])
    neg = np.linalg.norm(np.minimum(t2, 0))
    w3 = max(w3, (-(q @ th)) / (sqrt(2) * neg * np.linalg.norm(q - r) / 2 + 1e-300))
print("1. 20000 random families: max log(prod lam/prod lam'')=%.1e (<=0), max |th''|/|th|-1=%.1e (<=0), non-monotone: %d, max of -<q,th>/bound=%.6f (<=1)" % (w1, w2, bad, w3))


# ---------- 3 (used in 2)
def solve_gas(m, r, v=None):                    # maximize sum log(v_{i+1}-v_i) - |v_+|^2/2 - r|v_-|^2/2
    if v is None:
        v = np.linspace(-1.5 / sqrt(r), 2, m) * (1 + 0.3 * log(m + 1))
    f = lambda v: np.log(np.diff(v)).sum() - .5 * (np.maximum(v, 0) ** 2).sum() - .5 * r * (np.minimum(v, 0) ** 2).sum()
    for it in range(400):
        d = np.diff(v)
        k = np.where(v > 0, 1.0, r)
        gr = np.concatenate([[0], 1 / d]) - np.concatenate([1 / d, [0]]) - k * v
        a = np.concatenate([[0], 1 / d ** 2])
        ab = np.vstack([np.concatenate([[0], -1 / d ** 2]), a + np.concatenate([1 / d ** 2, [0]]) + k])
        st = solveh_banded(ab, gr)
        t, f0 = 1.0, f(v)
        while t > 1e-12 and (np.diff(v + t * st).min() <= 0 or f(v + t * st) < f0 + 1e-4 * t * (gr @ st)):
            t /= 2
        v = v + t * st
        if gr @ st < 1e-18 * m:
            break
    return v


def phi_M(m):                                   # log Phi for one block of size m
    cache = {}

    def val(lr):
        v = solve_gas(m, exp(lr), cache.get('v'))
        cache['v'] = v
        A, B = np.linalg.norm(np.maximum(v, 0)), np.linalg.norm(np.minimum(v, 0))
        s = (-sqrt(2) * B + sqrt(2 * B * B + 2 * (A * A + B * B))) / (A * A + B * B)
        cache['x'] = s * v
        return -(np.log(np.diff(v)).sum() + (m - 1) * log(s))
    o = minimize_scalar(val, bounds=(0, 7), method="bounded", options=dict(xatol=1e-9))
    return -o.fun, cache['x']


def logvol_M(n):                                # exact, by orthants with j negative coordinates
    lk = lambda m: m / 2 * log(pi) - gammaln(m / 2 + 1)
    out = []
    for j in range(n + 1):
        c = gammaln(n + 1) - gammaln(j + 1) - gammaln(n - j + 1) - n * log(2)
        if j == 0:
            out.append(c + lk(n) + n * log(sqrt(2)))
        elif j == n:
            out.append(c + lk(n) + n * log(2 - sqrt(2)))
        else:
            g = lambda b: j * np.log(b) - np.log(b) + (n - j) / 2 * np.log(np.maximum(4 - (b + sqrt(2)) ** 2, 1e-300))
            bs = np.linspace(1e-9, 2 - sqrt(2) - 1e-9, 20001)
            y = g(bs)
            M = y.max()
            out.append(c + lk(j) + lk(n - j) + log(j) + M + log(np.trapezoid(np.exp(y - M), bs)))
    M = max(out)
    return M + log(sum(exp(o - M) for o in out))


r0 = -minimize_scalar(lambda b: -.5 * ((4 - (b + sqrt(2)) ** 2) ** (1 / 3) + b ** (2 / 3)) ** 1.5, bounds=(1e-6, .58), method="bounded").fun
print("3. r_0 = %.6f" % r0)
for m in (3, 10, 30, 100, 300, 1000, 4000):
    lp, x = phi_M(m)
    lk = m / 2 * log(pi) - gammaln(m / 2 + 1)
    lv = logvol_M(m) if m <= 1000 else float('nan')
    c = np.linalg.norm(np.maximum(x, 0)) ** 2 + (np.linalg.norm(np.minimum(x, 0)) + sqrt(2)) ** 2
    print("   m=%5d: (m^m Phi/kappa)^(1/m)=%.5f  (Vol M_m/kappa)^(1/m)=%.5f  [log Vol - m log m - log Phi]/m=%.4f <= log(4 sqrt m)/m=%.4f  constraint %.6f"
          % (m, exp((m * log(m) + lp - lk) / m), exp((lv - lk) / m), (lv - m * log(m) - lp) / m, log(4 * sqrt(m)) / m, c))


# ---------- 2
def phi_M_blocks(blocks):                       # direct maximization for small n
    n = sum(blocks)
    idx = np.cumsum([0] + blocks)

    def vec(z):
        out = []
        for a, b in zip(idx[:-1], idx[1:]):
            out.append(np.cumsum(np.concatenate([[z[a]], np.exp(z[a + 1:b])])))
        return np.concatenate(out)

    def f(z):
        v = vec(z)
        A, B = np.linalg.norm(np.maximum(v, 0)), np.linalg.norm(np.minimum(v, 0))
        s = (-sqrt(2) * B + sqrt(2 * B * B + 2 * (A * A + B * B))) / (A * A + B * B)
        return -(sum(z[a + 1:b].sum() for a, b in zip(idx[:-1], idx[1:])) + (n - len(blocks)) * log(s))
    best = min((minimize(f, rng.normal(size=n), method="Nelder-Mead", options=dict(maxiter=20000, maxfev=20000, xatol=1e-9, fatol=1e-12)).fun for _ in range(6)))
    return exp(-best)


def test_bodies(blocks, count):
    n = sum(blocks)
    X = sp.symbols('x0:%d' % n, real=True)
    r2 = sum(x * x for x in X)
    idx = np.cumsum([0] + blocks)
    P = {(b, d): sum(X[i] ** d for i in range(idx[b], idx[b + 1])) for b in range(len(blocks)) for d in (1, 2, 3, 5)}
    polys = []
    for b in range(len(blocks)):
        polys += [(P[b, 3], 3), (P[b, 5], 5), (P[b, 1] ** 3, 3), (P[b, 1] * P[b, 2], 3), (P[b, 1] ** 2 * P[b, 3], 5)]
        for c in range(len(blocks)):
            if c != b:
                polys += [(P[b, 1] * P[c, 2], 3), (P[b, 1] ** 2 * P[c, 1], 3)]
    gs = [p / r2 ** sp.Rational(d - 1, 2) for p, d in polys]
    G = [sp.lambdify(X, [sp.diff(g, x) for x in X], 'numpy') for g in gs]
    H = [sp.lambdify(X, [[sp.diff(g, x, y) for y in X] for x in X], 'numpy') for g in gs]
    V = rng.normal(size=(6000, n))
    V /= np.linalg.norm(V, axis=1)[:, None]
    ev = lambda F, V, sh: np.array([np.stack(np.broadcast_arrays(*[np.asarray(c, float) * np.ones(len(V)) for c in row])) if sh else np.asarray(row, float) * np.ones(len(V)) for row in F(*V.T)])
    GV = [ev(g, V, False).T for g in G]
    HV = [np.moveaxis(ev(h, V, True), 2, 0) for h in H]
    lo = phi_M_blocks(blocks)
    res = []
    while len(res) < count:
        c = rng.normal(size=len(gs)) * (rng.random(len(gs)) < rng.uniform(.2, 1))
        t = np.abs(np.linalg.eigvalsh(sum(ci * h for ci, h in zip(c, HV)))).max()
        if t < 1e-6:
            continue
        c = c / (t * 1.03)
        act = [(ci, g) for ci, g in zip(c, G) if ci != 0]
        x = V + sum(ci * g for ci, g in zip(c, GV))
        gap = np.ones(len(x))
        for a, b in zip(idx[:-1], idx[1:]):
            gap = gap * np.prod(np.diff(np.sort(x[:, a:b], axis=1), axis=1), axis=1)

        def f(v):
            v = v / np.linalg.norm(v)
            y = v + sum(ci * np.asarray(g(*v), float) for ci, g in act)
            return -np.prod([np.prod(np.diff(np.sort(y[a:b]))) for a, b in zip(idx[:-1], idx[1:])])
        res.append(-minimize(f, V[gap.argmax()], method="Nelder-Mead", options=dict(maxiter=600, xatol=1e-7, fatol=1e-10)).fun)
    return lo, min(res), max(res)


for blocks, cnt in (([3], 60), ([4], 60), ([2, 2], 40), ([5], 25), ([3, 2], 25)):
    lo, a, b = test_bodies(blocks, cnt)
    print("2. blocks %-7s Phi(M_n)=%.5f; %d random invariant bodies: Phi between %.5f and %.5f (must be >= Phi(M_n))" % (blocks, lo, cnt, a, b))


def x_M(v):                                     # support point of M_n for a unit vector v
    P, Q = np.maximum(v, 0), np.maximum(-v, 0)
    p, q = np.linalg.norm(P), np.linalg.norm(Q)
    if q < sqrt(.5):
        return sqrt(2) * P / p
    return 2 * P - (2 - sqrt(2) / q) * Q


print("2b. K = c1 M_n + c2 (-M_n) + c3 B^n, one block: log(Phi(K)/Phi(M_n)) must be >= 0")
for n in (3, 5, 8, 12):
    lp, xs = phi_M(n)
    A, B = np.maximum(xs, 0), np.maximum(-xs, 0)
    nb = np.linalg.norm(B)
    nu = (A - (1 + sqrt(2) / nb) * B) / 2 if nb > 1e-6 else A / np.linalg.norm(A)
    row = []
    for c1, c2, c3 in ((1, 0, 0), (0, 1, 0), (.99, .01, 0), (.9, .1, 0), (.5, .5, 0), (.95, 0, .05), (.4, .3, .3)):
        def f(v):
            v = np.sort(v / np.linalg.norm(v))
            d = np.diff(c1 * x_M(v) - c2 * x_M(-v) + c3 * v)
            return -np.log(np.maximum(d, 1e-300)).sum()
        best = min(minimize(f, st, method="Nelder-Mead", options=dict(maxiter=20000, maxfev=20000, xatol=1e-10, fatol=1e-12, adaptive=True)).fun
                   for st in (nu, -nu[::-1], np.linspace(-1, 1, n)))
        row.append("(%g,%g,%g): %.5f" % (c1, c2, c3, -best - lp))
    print("    n=%d  %s" % (n, "; ".join(row)))

# ---------- 4
for m in (2000, 20000):
    worst = -9
    for trial in range(40):
        p = random_concave(m)
        if p[1:-1].min() <= 0:
            continue
        u = 1 / p[1:-1]
        L = int(np.ceil(m ** (1 / 3)))
        eta = m ** (-1 / 3)
        Dd = int(np.ceil(3 * L / eta))
        xi = rng.random(m - 1)
        xi[rng.random(m - 1) < .5] = 1.0
        l = Dd
        while l + L - 1 <= m - Dd:              # indices l..l+L-1 (1-based)
            z = rng.exponential(size=L) ** rng.uniform(.5, 4)
            xi[l - 1:l - 1 + L] = z / z.sum() * exp(-eta) * L
            l += L
        y, x = np.concatenate([[0], np.cumsum(u * xi)]), np.concatenate([[0], np.cumsum(u)])
        y, x = y - y.mean(), x - x.mean()
        Ty, Tx = np.cumsum(y[::-1])[:-1], np.cumsum(x[::-1])[:-1]
        worst = max(worst, ((Ty - Tx) / Tx).max())
    print("4. m=%d (L=%d, D=%d): max over 40 cases and all j of (T_j(y)-T_j(x))/T_j(x) = %.2e (must be <= 0)" % (m, L, Dd, worst))
