# Curated by Paata Ivanisvili
"""Hostile audit A: numerical attack (floating point, evidence only).
Bodies of R^n with the symmetry O(n-1) (axis e): rho = rho(theta), density of theta on S^{n-1}: c sin^{n-2}(theta).
Every lemma of Sections 2-6 and Theorem B are tested in isotropic position with E rho^{n-1} = 1; then Theorem B is attacked by minimising the quotient of its two sides."""
import numpy as np, sys
from math import gamma, factorial, pi, sqrt
from scipy.optimize import minimize
rng = np.random.default_rng(113)
GL = {}
def gl(m):
    if m not in GL: GL[m] = np.polynomial.legendre.leggauss(m)
    return GL[m]
kap = lambda n: pi ** (n / 2) / gamma(n / 2 + 1)

class Body:
    """profile given by the vertices (s_i, y_i) of a convex polygon in the quarter plane s, y >= 0 (s along the axis, y = distance from the axis)"""
    def __init__(b, P, n):
        b.n = n; P = np.asarray(P, float); P = P[np.argsort(np.arctan2(P[:, 1], P[:, 0]))]; b.P = P
    def edges(b):
        P = b.P; Q = [P[0]] if P[0, 1] == 0 else [np.array([P[0, 0], 0.0]), P[0]]
        for p in P[1:]: Q.append(p)
        if P[-1, 0] > 0: Q.append(np.array([0.0, P[-1, 1]]))
        return np.array(Q)
    def scaled(b, a, c): return Body(b.P * np.array([a, c]), b.n)
    def grid(b, m=60):
        E = b.edges(); th = np.arctan2(E[:, 1], E[:, 0]); x, w = gl(m); T, W, N = [], [], []
        for i in range(len(E) - 1):
            if th[i + 1] - th[i] < 1e-13: continue
            T.append((th[i] + th[i + 1]) / 2 + (th[i + 1] - th[i]) / 2 * x); W.append(w * (th[i + 1] - th[i]) / 2)
            d = E[i + 1] - E[i]; nn = np.array([d[1], -d[0]]); nn = nn / np.hypot(*nn); N.append((np.full(m, nn @ E[i]), np.full(m, nn[0]), np.full(m, nn[1])))
        T, W = np.concatenate(T), np.concatenate(W); h, n1, n2 = [np.concatenate([q[k] for q in N]) for k in range(3)]
        dn = np.sin(T) ** (b.n - 2); c = 2 * gamma(b.n / 2) / (sqrt(pi) * gamma((b.n - 1) / 2))
        rho = h / (np.cos(T) * n1 + np.sin(T) * n2)
        return T, W * dn * c, rho, h
    def rho(b, th):
        E = b.edges(); r = np.full(th.shape, np.inf); c, s = np.abs(np.cos(th)), np.sin(th)
        for i in range(len(E) - 1):
            d = E[i + 1] - E[i]
            if np.hypot(*d) < 1e-13: continue
            nn = np.array([d[1], -d[0]]); nn = nn / np.hypot(*nn); h = nn @ E[i]; r = np.minimum(r, h / np.maximum(c * nn[0] + s * nn[1], 1e-300))
        return r
    def isotropic(b):
        K = b; n = b.n
        for _ in range(12):                                                                # iterate: the first quadrature is inaccurate for thin bodies
            T, W, r, h = K.grid(); q = r ** (n + 2); A = np.sum(W * q * np.cos(T) ** 2); B = np.sum(W * q * np.sin(T) ** 2) / (n - 1); K = K.scaled((B / A) ** .5, 1)
        T, W, r, h = K.grid(); q = r ** (n + 2); assert abs(np.sum(W * q * np.cos(T) ** 2) * (n - 1) / np.sum(W * q * np.sin(T) ** 2) - 1) < 1e-9
        T, W, r, h = K.grid(); return K.scaled(*(2 * [np.sum(W * r ** (n - 1)) ** (-1 / (n - 1))]))

def eps_dual(n, p): return gamma((p + 1) / 2) * gamma(n / 2) / (sqrt(pi) * gamma((n + p) / 2))
def cp(n, p): return (n + p) / (n * eps_dual(n, p)) * factorial(p) * factorial(n) / factorial(n + p) * ((n + 1) / 2) ** (p / 2)

def quantities(K, full=False):
    n = K.n; T, W, r, h = K.grid(); E = lambda f: np.sum(W * f)
    # section function: great subsphere, <w,e> = sin(psi) tau, tau with density (1-tau^2)^{(n-4)/2}; substitution tau = sin(phi)
    ps, wp = gl(120); psi = (ps + 1) * pi / 4; wpsi = wp * pi / 4 * np.sin(psi) ** (n - 2) * 2 * gamma(n / 2) / (sqrt(pi) * gamma((n - 1) / 2))
    x, w = gl(400); phi = (x + 1) * pi / 4; wphi = w * np.cos(phi) ** (n - 3); wphi /= wphi.sum()
    a = np.array([np.sum(wphi * K.rho(np.arccos(np.sin(s) * np.sin(phi))) ** (n - 1)) for s in psi]); Ea = lambda f: np.sum(wpsi * f)
    V = E(r ** n / h); J = np.log(Ea(a ** (n + 1))) - (n + 1) / n * np.log(Ea(a ** n)); L = np.log(V) - (n - 1) / n * np.log(E(r ** n))
    if not full: return L, J
    lam = E(r ** (n + 2)) / E(r ** n); r0 = sqrt(3 * lam / (n + 2)); R = sqrt((n + 1) * lam / 2); res = {}
    res['E a = 1'] = abs(Ea(a) - 1); res['r <= min h'] = h.min() - r0; res['rho <= R'] = R - max(r.max(), K.edges().max(axis=0).max())
    res['lam >= (E rho^n)^2'] = lam - E(r ** n) ** 2; res['lam <= (n+2)/3'] = (n + 2) / 3 - lam
    for p in (1, 3, 4, 8, 20, 40): res['(d) p=%d' % p] = (cp(n, p) * lam ** (p / 2) * E(r ** n) - E(r ** (n + p))) * (1 if p > 2 else -1) / (cp(n, p) * lam ** (p / 2))
    M = kap(n) / kap(n - 1) * n / sqrt(2 * (n + 1)); res['(e)'] = M * E(r ** n) / sqrt(lam) - a.max()
    # omega by quadrature of omega'
    xs, ws = gl(60); om = lambda x: np.array([(t - 1) / 2 * np.sum(ws * np.sqrt(r0 * (z := (t + 1) / 2 + (t - 1) / 2 * xs) ** (n - 3) / (r0 + z))) for t in x])
    o = om(r); D = V - 1; tan2 = (r / h) ** 2 - 1; res['Lemma 3'] = D - E(r0 * r ** (n - 3) / (r0 + r) * r ** 2 * tan2)
    res['E omega <= 0'] = -E(o); res['Lemma 4'] = min(D - 4 * (n + 2) * (E(o ** 2) - E(o) ** 2) + (2 * n + 8) * E((o - c * (r ** (n + 2) - 1) - k) ** 2) for c in (0, .01, .027, .05) for k in (-.05, 0, .02))
    y = r ** (n - 1) - 1; n2, n4 = 1 / (n - 1) ** 2, 9 / ((n - 1) * (n + 1)) ** 2; t2 = Ea((a - 1) ** 2)
    EU = min(E(n4 * y ** 2 + (n2 - n4) * (y - c * (r ** (n + 2) - 1) - k) ** 2) for c in (0, .1, .2, .3) for k in (-.1, 0, .05)); res['Lemma 5: E U - E t^2'] = EU - t2
    res['Lemma 5: C* E t^2 - J'] = sum(j * a.max() ** (j - 1) for j in range(1, n + 1)) / n * t2 - J; res['Theorem B: L - J'] = L - J
    return L, J, lam, res

def randprofile(m):
    kind = rng.integers(4)
    if kind == 0: P = rng.random((m, 2)) ** rng.uniform(.3, 3)
    elif kind == 1: P = np.array([[1, 0.], [1, rng.random()], [rng.random(), 1.]])
    elif kind == 2: P = np.array([[1, 0.], [0, 1.]] + [[t, (1 - t) * (1 + rng.random() * .5)] for t in rng.random(m)])
    else: th = np.sort(rng.random(m)) * pi / 2; P = np.c_[np.cos(th), np.sin(th)] * (1 + rng.random((m, 1)) * rng.choice([.01, .1, .5]))
    return hullq(P)
def hullq(P):
    """convex hull of the points and their reflections, restricted to the quarter plane"""
    from scipy.spatial import ConvexHull
    P = np.abs(np.asarray(P, float)) + 1e-9; Q = np.concatenate([P, P * [1, -1], P * [-1, 1], -P]); H = Q[ConvexHull(Q).vertices]; H = H[(H[:, 0] > 0) & (H[:, 1] > 0)]
    return H
if __name__ == "__main__":
    for n in (3, 4, 5, 6, 8):
        worst = {}; qmin = 1e9; lr = [9, 0]
        for it in range(150):
            K = Body(randprofile(rng.integers(1, 7)), n).isotropic(); L, J, lam, res = quantities(K, True); qmin = min(qmin, L / J) if J > 1e-10 else qmin; lr = [min(lr[0], lam), max(lr[1], lam)]
            for k, v in res.items(): worst[k] = max(worst.get(k, 0), v) if k == 'E a = 1' else min(worst.get(k, 9), v)
        print('n = %d, 150 bodies, lambda in [%.4f,%.4f]; min of L/J: %.3f' % (n, lr[0], lr[1], qmin)); print('   smallest slack:', ', '.join('%s: %.1e' % kv for kv in worst.items()), flush=True)
    n = 4; best = 1e9
    for s in range(12):
        m = rng.integers(2, 6); x0 = rng.normal(size=2 * m) * .5
        def f(x):
            try: L, J = quantities(Body(hullq(np.exp(x.reshape(-1, 2))), n).isotropic()); return L / J if J > 1e-7 else 50.
            except Exception: return 50.
        o = minimize(f, x0, method='Nelder-Mead', options=dict(maxiter=400, maxfev=500)); best = min(best, o.fun); print('n = 4, minimisation of L/J, start %d (%d points): %.4f' % (s, m, o.fun), flush=True)
    print('smallest quotient found: %.4f' % best)
