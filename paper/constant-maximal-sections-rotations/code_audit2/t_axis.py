# Curated by Paata Ivanisvili
# Independent test of Theorem 1.1 and Remark 2.2 (paper audit 2, N110): slices, not hulls of the whole body.
# K = conv of the orbits of points (x_i, y_i), x_i in E = R^2, y_i in R^k (k = d-2 = 1, 2).
# r_y(w), h_y(w) are computed by linear programming on a grid of y; the ratio of the integrals is compared with the bounds.
import numpy as np
from scipy.optimize import linprog
rng = np.random.default_rng(7)
def lp(V, y, w, central):
    # maximise <x,w> (or r with x = r w) over (x,y) in conv V
    m = len(V); k = len(y)
    A = [np.ones(m)] + [V[:, 2 + j] for j in range(k)]; b = [1.0] + list(y)
    if central:
        p = np.array([-w[1], w[0]]); A.append(V[:, :2] @ p); b.append(0.0)
    r = linprog(-(V[:, :2] @ w), A_eq=np.array(A), b_eq=np.array(b), bounds=(0, None), method='highs')
    return -r.fun if r.status == 0 else None
for k in (1, 2):
    for N in (2, 3, 4, 5, 8):
        worst = 9; pointw = 9
        for trial in range(12 if k == 1 else 5):
            m = rng.integers(2, 5); P = rng.normal(size=(m + k, 2 + k)); a = 2 * np.pi * np.arange(N) / N
            V = np.concatenate([np.concatenate([np.stack([P[:, 0] * np.cos(t) - P[:, 1] * np.sin(t), P[:, 0] * np.sin(t) + P[:, 1] * np.cos(t)], 1), P[:, 2:]], 1) for t in a])
            lo, hi = P[:, 2:].min(0), P[:, 2:].max(0); G = 25 if k == 1 else 9
            grid = np.stack(np.meshgrid(*[np.linspace(lo[j], hi[j], G + 2)[1:-1] for j in range(k)], indexing='ij'), -1).reshape(-1, k)
            for b in rng.uniform(0, np.pi, 3):
                v = np.array([np.cos(b), np.sin(b)]); S = Q = 0.0
                for y in grid:
                    for w in (v, -v):
                        h = lp(V, y, w, False)
                        if h is None: continue
                        r = lp(V, y, w, True); S += r; Q += h
                        if h > 1e-9: pointw = min(pointw, r / h)
                worst = min(worst, S / Q)
        c = np.cos(np.pi / N)
        print('d=%d N=%d: min quotient of the integrals %.4f, min of r_y/h_y %.4f, cos %.4f, 1-tan^2(pi/2N) %.4f' % (k + 2, N, worst, pointw, c, 1 - np.tan(np.pi / (2 * N)) ** 2))
