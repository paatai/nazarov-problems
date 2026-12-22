# Curated by Paata Ivanisvili
# Evidence only: simulation of the walk in the proof of Lemma 10.4 (one jump of radius Lambda*t near Y), d = 1, Omega = B(0,8).
#  (b) V >= v0 * (uniform measure on B(y,t)), v0 = c (t/d)^(n-2):   printed: visits of B(y,t), times (d/t)^(n-2), for the points y
#  (a) v <= C d^(2-n) max(dist(.,Y),t)^(-2):                        printed: v * |B_1| * max(dist,t)^2 on dyadic shells of dist(.,Y)
import numpy as np
rng = np.random.default_rng(7)

def ball(N, n):
    g = rng.normal(size=(N, n)); g /= np.linalg.norm(g, axis=1)[:, None]
    return g * rng.random(N)[:, None] ** (1 / n)

def points(n, m, sep):
    Y = []
    for _ in range(20000):
        if len(Y) == m: break
        y = ball(1, n)[0]
        if all(np.linalg.norm(y - u) >= sep for u in Y): Y.append(y)
    return np.array(Y)

def run(n, Lam, t, m, N, batches):
    L = Lam + 1; assert t <= 1 / (4 * L) + 1e-12
    Y = points(n, m, 2 * L * t); K = len(Y); vis = np.zeros(K); tot = 0
    edges = t * 2.0 ** np.arange(0, 12); edges = edges[edges <= 4]; sh = np.zeros(len(edges))   # sh[0]: dist <= t
    # volumes of the shells in units of |B_1|: exact while the balls around Y are disjoint, otherwise by sampling B(0,2+4)
    S = 5 * ball(300000, n); D = np.linalg.norm(S[:, None, :] - Y[None, :, :], axis=2).min(axis=1)
    cum = np.array([K * r ** n if r <= L * t else np.mean(D <= r) * 5.0 ** n for r in edges]); vol = np.diff(np.concatenate(([0], cum)))
    for _ in range(batches):
        X = 2 * ball(N, n); tot += N
        while len(X):
            dist = np.linalg.norm(X[:, None, :] - Y[None, :, :], axis=2); j = dist.argmin(axis=1); dy = dist[np.arange(len(X)), j]
            np.add.at(vis, j[dy <= t], 1); k = np.searchsorted(edges, dy); np.add.at(sh, k[k < len(sh)], 1)
            rho = np.where(dy > 2 * t, dy / 2, np.where(dy > t, 3 * t, Lam * t))
            X = X + rho[:, None] * ball(len(X), n); X = X[np.sum(X * X, axis=1) < 64]
    w = vis / tot * t ** (2 - n); mid = np.concatenate(([t], np.sqrt(edges[:-1] * edges[1:])))
    print(f'n={n} Lambda={Lam} t={t:.4f} points={K} walks={tot}: (b) min {w.min():.3f} mean {w.mean():.3f} max {w.max():.3f}  (visits per point {vis.min():.0f}-{vis.max():.0f});'
          f'  (a) {np.array2string(sh / tot / vol * mid ** 2, precision=2)}', flush=True)

for a in ((3, 3, 1/16, 1, 40000, 2), (3, 3, 1/16, 8, 40000, 2), (3, 3, 1/32, 20, 40000, 2), (3, 9, 1/40, 6, 40000, 2), (4, 3, 1/16, 10, 60000, 2), (5, 3, 1/16, 10, 60000, 4)):
    run(*a)
