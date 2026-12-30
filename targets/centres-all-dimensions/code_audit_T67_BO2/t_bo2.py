# Curated by Paata Ivanisvili
# BO2: numerical tests.  (a) inequality (1.2) on random polygons / polytopes (non-smooth K) with random C^1 maps Y into P; (b) Theorem 5 on random bodies,
# also in the form |b-q| < d/(d+1) r for q in K, K in B(q,r); (c) Lemma 2 for random distributions; (d) the expansion of c_n in 4.1.
import numpy as np, mpmath as mp
from scipy.spatial import ConvexHull
from scipy.optimize import minimize, linprog
rng = np.random.default_rng(7)


def quad_boundary(P, m):
    """points, weights, normals on the boundary of conv P (dimension 2 or 3), normalised"""
    H = ConvexHull(P); d = P.shape[1]; X, W, N = [], [], []; g, w = np.polynomial.legendre.leggauss(m); g = (g + 1) / 2; w = w / 2
    for s, eq in zip(H.simplices, H.equations):
        T = P[s]
        if d == 2: X.append(T[0] + g[:, None] * (T[1] - T[0])); W.append(w * np.linalg.norm(T[1] - T[0]))
        else:
            a, b = np.meshgrid(g, g, indexing='ij'); ww = np.outer(w, w) * (1 - a); b = b * (1 - a); X.append(T[0] + a.reshape(-1, 1) * (T[1] - T[0]) + b.reshape(-1, 1) * (T[2] - T[0])); W.append(ww.ravel() * np.linalg.norm(np.cross(T[1] - T[0], T[2] - T[0])))
        N.append(np.repeat(eq[None, :d], len(X[-1]), 0))
    X, W, N = np.vstack(X), np.concatenate(W), np.vstack(N); return X, W / W.sum(), N, H


def diff12(P, p, B, c0, m):
    """left side minus right side of (1.2) for K = conv P, Y = sum of softmax weights times p_j"""
    d = p.shape[1]; X, W, N, H = quad_boundary(P, m); E = lambda f: (W * f).sum(); u = (1 - (X ** 2).sum(1)) / 2; h = (X * N).sum(1)
    q = X @ B.T + c0; q -= q.max(1)[:, None]; w = np.exp(q); w /= w.sum(1)[:, None]; Y = w @ p; gw = w[:, :, None] * (B[None] - (w @ B)[:, None, :]); DY = np.einsum('qjk,ji->qik', gw, p)
    dv = np.trace(DY, axis1=1, axis2=2) - np.einsum('qi,qik,qk->q', N, DY, N); b = (W[:, None] * X).sum(0); assert E(h) <= np.sqrt(E(((X - b) ** 2).sum(1))) + 1e-12
    return (d + 1) * E(u) - (1 - E(h * h) + E(u * dv) - E((X * Y).sum(1)) + E(h * (Y * N).sum(1))), b


worst = 9; loose = 0; wt = 0; rough = 0; nref = 0
for it in range(1500):
    d = 2 + it % 2; k = rng.integers(d + 1, d + 4)
    while True:
        p = rng.normal(size=(k, d)); p /= np.linalg.norm(p, axis=1)[:, None]
        if (ConvexHull(p).equations[:, -1] < -1e-3).all(): break
    ex = rng.normal(size=(rng.integers(0, 8), d)); ex = ex / np.linalg.norm(ex, axis=1)[:, None] * rng.uniform(0, 1, (len(ex), 1)) if len(ex) else ex; V = np.vstack([p, ex]) if len(ex) else p
    B = rng.normal(size=(k, d)) * rng.exponential(3); c0 = rng.normal(size=k) * 2; m = 24; v, b = diff12(V, p, B, c0, m); v0 = v
    while True:                                                # double the number of nodes until two values agree
        m *= 2; v2, b = diff12(V, p, B, c0, m)
        if abs(v2 - v) < 1e-7 or m >= (6000 if d == 2 else 400): break
        v = v2; nref += 1
    rough = max(rough, abs(v2 - v)); worst = min(worst, v2)
    if v2 < -1e-9: print('   negative value', it, d, v0, v2, m)
    loose = max(loose, np.linalg.norm(b) * (d + 1) / d); qq = rng.dirichlet(np.ones(len(V))) @ V; wt = max(wt, np.linalg.norm(b - qq) / (np.linalg.norm(V - qq, axis=1).max() * d / (d + 1)))
print('    last change of the quadrature <= %.1e, refinements %d' % (rough, nref))
print('(a) 1500 polygons and polytopes: min of left-right in (1.2) = %.2e' % worst); print('(b) max |b|/(d/(d+1)) = %.4f (centre o), %.4f (random centre q in K)' % (loose, wt))


def proj(y, p, c):
    """nearest point projection onto D_c = {<y,p_j> >= -c}, plane: inside, or on one line, or at a vertex"""
    y = np.atleast_2d(y); out = y.copy(); s = y @ p.T + c; bad = s.min(1) < 0; best = np.full(len(y), np.inf); cand = []
    for j in range(len(p)): cand.append(y - s[:, j:j + 1] * p[j])
    for i in range(len(p)):
        for j in range(i): A = np.array([p[i], p[j]]); cand += [np.repeat(np.linalg.solve(A, [-c, -c])[None], len(y), 0)] if abs(np.linalg.det(A)) > 1e-9 else []
    for z in cand:
        ok = ((z @ p.T + c).min(1) > -1e-9) & bad; D = ((z - y) ** 2).sum(1); up = ok & (D < best); out[up] = z[up]; best[up] = D[up]
    return out


mn = 9; mx = 0
for it in range(120):
    while True:
        an = np.sort(rng.uniform(0, 2 * np.pi, rng.integers(3, 6))); p = np.c_[np.cos(an), np.sin(an)]
        if (ConvexHull(p).equations[:, -1] < -1e-2).all(): break
    kind = it % 3; Z = rng.normal(size=(500, 2)) * np.exp(rng.normal(size=2)) if kind == 0 else rng.uniform(-1, 1, (500, 1)) * rng.normal(size=2) + .01 * rng.normal(size=(500, 2)) if kind == 1 else np.exp(rng.normal(size=(500, 2)) * 1.5); Z -= Z.mean(0); s1 = np.sqrt((Z ** 2).sum(1).mean()); eps = .1; a = np.sqrt(3) * s1 / np.sqrt(1 - 4 * eps ** 2); best = -9
    for c in np.linspace(eps * a, a, 25):
        f = lambda x: ((lambda y, q: (.5 * (y ** 2).sum(1) - .5 * ((y - q) ** 2).sum(1)).mean())(Z - x, proj(Z - x, p, c)), -proj(Z - x, p, c).mean(0)); r = minimize(f, np.zeros(2), jac=True, method='BFGS', options=dict(gtol=1e-9)); y = Z - r.x; fr = ((y @ p.T).min(1) >= -c - 1e-7).mean(); best = max(best, fr - c / a); mx = max(mx, np.linalg.norm(y, axis=1).mean() / (c + s1 ** 2 / c))
    mn = min(mn, best)
print('(c) Lemma 2, 120 random distributions of 500 points in the plane: min over the cases of max_c [P(z-x0 in D_c)-c/a] = %.4f (must be >= 0); max of E|z-x0|/(c+sigma^2/c) = %.3f' % (mn, mx))
mp.mp.dps = 40; w0 = mp.mpf(9) / 8; print('(d) (1-1/n-c_n) n^(4/3), limit (9/8)^(1/3) = %s' % mp.nstr(w0 ** (mp.mpf(1) / 3), 8))
for n in (10, 100, 1000, 10 ** 4, 10 ** 5, 10 ** 6, 10 ** 7):
    def F(om):
        h = 1 - om * mp.mpf(n) ** (-mp.mpf(4) / 3); g = h * n / (n + 1); L = mp.quad(lambda s: 2 * s * (1 - s * s - g) * (1 - s * s) ** (n - 2) * mp.sqrt(s * s * (2 - s * s)), [0, mp.sqrt(1 - h)]); return L * (n - 1) * n * (n + 1) / h ** n - 1     # t = 1-s^2
    om = mp.findroot(F, (1.0, 1.1), solver='anderson', tol=1e-20); h = 1 - om * mp.mpf(n) ** (-mp.mpf(4) / 3); cn = h * n / (n + 1); print('    n=%d: c_n = %s, %s' % (n, mp.nstr(cn, 10), mp.nstr((1 - mp.mpf(1) / n - cn) * mp.mpf(n) ** (mp.mpf(4) / 3), 8)))
