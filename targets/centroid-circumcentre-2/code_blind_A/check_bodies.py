# Curated by Paata Ivanisvili
"""Checks of Theorems 1, 1', 2 and of the two propositions about chords parallel to e_1 on convex polytopes in R^d, d = 2, 3, 4.
Floating point, evidence only.  For a polytope with projection [0,1] to the first axis:
  c1 = <c(bd K), e_1>, v1 = <c(K), e_1>, s1 = <s(K), e_1> (d = 2: exact, exterior angles; d >= 3: random directions, error about 0.002),
  M = mean over the shadow K|e_1^perp of the midpoint of the chord parallel to e_1 (exact, from the facets),
  T = sup over a sample of omega of the smallest maximizer of t -> w_{K_t}(omega), Tp = the same with the largest maximizer
      (so that some width function is nondecreasing on [0, Tp])."""
import numpy as np
from scipy.spatial import ConvexHull
from math import factorial
from check_1d import D

rng = np.random.default_rng(11)


def directions(d, n):
    x = rng.normal(size=(n, d)); return x / np.linalg.norm(x, axis=1)[:, None]


def data(P, nw=400, ns=60000):
    P = np.asarray(P, float); d = P.shape[1]; P = P.copy()
    P[:, 0] = (P[:, 0] - P[:, 0].min()) / (P[:, 0].max() - P[:, 0].min())
    H = ConvexHull(P); V = P[H.vertices]; o = V.mean(0)
    X = P[H.simplices]; E = X[:, 1:] - X[:, :1]
    area = np.sqrt(np.maximum(np.linalg.det(E @ E.transpose(0, 2, 1)), 0)) / factorial(d - 1)
    cen = X.mean(1); n1 = np.abs(H.equations[:, 0])
    c1 = (area @ cen[:, 0]) / area.sum()
    M = (area * n1 @ cen[:, 0]) / (area * n1).sum()
    vol = np.abs(np.linalg.det(X - o)); v1 = (vol @ ((X[:, :, 0].sum(1) + o[0]) / (d + 1))) / vol.sum()
    th = directions(d, ns); th[:, 0] = np.abs(th[:, 0]); tm = th * np.r_[-1, np.ones(d - 1)]
    s1 = d * np.mean(th[:, 0] * ((V @ th.T).max(0) - (V @ tm.T).max(0))) / 2 / (d * np.mean(th[:, 0] ** 2))
    if d == 2:                                   # exact: exterior angles
        e = np.roll(V, -1, axis=0) - V; an = np.arctan2(e[:, 1], e[:, 0]); s1 = (((an - np.roll(an, 1)) % (2 * np.pi)) @ V[:, 0]) / (2 * np.pi)
    om = np.array([[1.0]]) if d == 2 else directions(d - 1, nw)
    ts = np.unique(V[:, 0]); T = Tp = 0.0
    A = V[:, 0]
    for w in om:
        z = V[:, 1:] @ w; f = []
        hu = hull_eval(A, z, ts); hl = -hull_eval(A, -z, ts); f = hu - hl
        i = np.where(f >= f.max() - 1e-10)[0]; T = max(T, ts[i[0]]); Tp = max(Tp, ts[i[-1]])
    return dict(d=d, c1=c1, v1=v1, s1=s1, M=M, T=T, Tp=Tp)


def hull_eval(x, y, t):          # upper concave envelope of the points (x, y), evaluated at t
    i = np.lexsort((-y, x)); x, y = x[i], y[i]; keep = np.r_[True, np.diff(x) > 1e-14]; x, y = x[keep], y[keep]; h = [0]
    for k in range(1, len(x)):
        while len(h) > 1 and (y[h[-1]] - y[h[-2]]) * (x[k] - x[h[-1]]) <= (y[k] - y[h[-1]]) * (x[h[-1]] - x[h[-2]]): h.pop()
        h.append(k)
    return np.interp(t, x[h], y[h])


def random_body(d):
    k = rng.integers(d + 2, 4 * d + 6); P = rng.normal(size=(k, d)) @ np.diag(np.exp(rng.normal(size=d) * 1.5))
    if rng.random() < 0.5: P[:, 1:] *= (rng.random() + np.abs(P[:, :1]) ** rng.integers(1, 3))
    if rng.random() < 0.5: P[:, 1:] += P[:, :1] * rng.normal(size=(1, d - 1)) * 5          # shear
    return P


if __name__ == '__main__':
    for d, N in [(2, 1500), (3, 1200), (4, 400)]:
        Dd = D(d)[0]; r = [data(random_body(d), nw=300 if d > 2 else 1, ns=20000) for _ in range(N)]
        g = lambda k: np.array([x[k] for x in r])
        n = d - 1
        print(f"d={d}: min(c1 - Tp/(2(d-1))) = {(g('c1') - g('Tp') / (2 * n)).min():.4f}, min(M - Tp/(2(d-1))) = {(g('M') - g('Tp') / (2 * n)).min():.4f}, "
              f"min((1+T)/2 - s1) = {((1 + g('T')) / 2 - g('s1')).min():.4f},\n     max|s1-c1| = {np.abs(g('s1') - g('c1')).max():.4f} (bound {(2 * d - 3) / (2 * d - 2):.4f}), "
              f"max|c1-v1| = {np.abs(g('c1') - g('v1')).max():.4f}, max|M-v1| = {np.abs(g('M') - g('v1')).max():.4f} (bound D_d = {Dd:.4f})", flush=True)
    print('extremal family for Theorem 1: K = {|y| <= (1-t) r, |z| <= (R/2)(1 + eps t)}, eps = R^(-1/2)')
    for d in [3, 4]:
        for r0, R in [(3, 1e3), (10, 1e6), (30, 1e8)]:
            eps = R ** -.5; Y = np.array([[-1.0], [1.0]]) if d == 3 else np.array([[np.cos(a), np.sin(a)] for a in np.arange(40) * np.pi / 20])
            P = [np.r_[0, y * r0, z * R / 2] for y in Y for z in (-1, 1)] + [np.r_[1, np.zeros(d - 2), z * R / 2 * (1 + eps)] for z in (-1, 1)]
            x = data(P, nw=300, ns=400000); print(f"  d={d} r={r0} R={R:.0e}: s1 - c1 = {x['s1'] - x['c1']:.4f} (bound {(2 * d - 3) / (2 * d - 2):.4f}), c1 = {x['c1']:.4f} (1/(2(d-1)) = {1 / (2 * d - 2):.4f})", flush=True)
    print("last sentence of Theorem 1': cones {|y| <= (1-t) r} times a segment |z| <= R/2 (constant width in the direction z)")
    for d in [3, 4]:
        for r0, R in [(3, 1e3), (30, 1e8)]:
            Y = np.array([[-1.0], [1.0]]) if d == 3 else np.array([[np.cos(a), np.sin(a)] for a in np.arange(40) * np.pi / 20])
            P = [np.r_[0, y * r0, z * R / 2] for y in Y for z in (-1, 1)] + [np.r_[1, np.zeros(d - 2), z * R / 2] for z in (-1, 1)]
            x = data(P, nw=10, ns=1000); print(f"  d={d} r={r0} R={R:.0e}: c1 = {x['c1']:.4f} (1/(2(d-1)) = {1 / (2 * d - 2):.4f})", flush=True)
    print('extremal family for Theorem 3: K = {y in e l(t) A, 0 <= z <= e dl t}')
    for d in [2, 3, 4]:
        Dd, k = D(d); e, dl = 1e-3, 1e-2
        A = {2: np.zeros((1, 0)), 3: np.array([[-.5], [.5]]), 4: np.array([[-.5, -.5], [-.5, .5], [.5, -.5], [.5, .5]])}[d]
        P = np.array([np.r_[t, a * e * ((1 - t) + k * t), z * e * dl * t] for t in (0, 1) for a in A for z in (0, 1)]); P = np.unique(P, axis=0)
        x = data(P * np.r_[1, np.full(d - 1, 1.0)], nw=10, ns=1000) if d == 2 else None
        X = P.copy(); H = ConvexHull(X, qhull_options='QJ' if d == 4 else 'Qt'); S = X[H.simplices]; E = S[:, 1:] - S[:, :1]
        ar = np.sqrt(np.maximum(np.linalg.det(E @ E.transpose(0, 2, 1)), 0)); c1 = (ar @ S.mean(1)[:, 0]) / ar.sum(); o = X.mean(0)
        vo = np.abs(np.linalg.det(S - o)); v1 = (vo @ ((S[:, :, 0].sum(1) + o[0]) / (d + 1))) / vo.sum()
        print(f"  d={d}: |c1 - v1| = {abs(c1 - v1):.5f}, D_d = {Dd:.5f}", flush=True)
