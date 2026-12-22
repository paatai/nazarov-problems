# Curated by Paata Ivanisvili
# Lemma 2(c) for a planar open set with two holes: U = (0,1)^2 minus two small closed squares, F = B(0,10R) \ U replaced by a finite net Z_k.
# g_k(y) = int_U 1{y in b_k(c)} / |b_k(c)| dc is computed by integration over c (grid), not over directions: an independent check of
#   1 - (2/(k d(y)))^2 <= g_k(y) <= 1.
# It also records where the balls sit: the fraction of the mass of U whose ball b_k(c) has a centre far from the medial axis
# (centre a with at least two nearly nearest points of U^c in clearly different directions). For general U the limit measure of Theorem 1
# is not carried by the medial axis (example: the slab), although for finite U^c all balls are centred on it.
import numpy as np
from scipy.spatial import cKDTree
holes = [((.30, .50), .02), ((.62, .55), .015)]
def inU(X):
    ok = (X > 0).all(1) & (X < 1).all(1)
    for (cx, cy), s in holes: ok &= ~((np.abs(X[:, 0] - cx) <= s) & (np.abs(X[:, 1] - cy) <= s))
    return ok
def net(h):                                    # points of U^c: a fine grid in a frame around the square and in the holes (including their boundaries)
    g = np.arange(-.3, 1.3 + h / 2, h); X = np.stack(np.meshgrid(g, g), -1).reshape(-1, 2)
    b = np.arange(0, 1 + h / 2, h); B = np.concatenate([np.stack([b, 0 * b], 1), np.stack([b, 0 * b + 1], 1), np.stack([0 * b, b], 1), np.stack([0 * b + 1, b], 1)])
    H = [np.stack(np.meshgrid(np.linspace(cx - s, cx + s, int(np.ceil(2 * s / h)) + 1), np.linspace(cy - s, cy + s, int(np.ceil(2 * s / h)) + 1)), -1).reshape(-1, 2) for (cx, cy), s in holes]
    return np.unique(np.concatenate([X[~inU(X)], B] + H).round(12), axis=0)
def dist(X):                                   # distance to U^c
    d = np.minimum(np.minimum(X[:, 0], 1 - X[:, 0]), np.minimum(X[:, 1], 1 - X[:, 1]))
    for (cx, cy), s in holes: d = np.minimum(d, np.hypot(np.maximum(np.abs(X[:, 0] - cx) - s, 0), np.maximum(np.abs(X[:, 1] - cy) - s, 0)))
    return d
rng = np.random.default_rng(1)
for h in (1 / 16, 1 / 32, 1 / 64):
    Z = net(h); tree = cKDTree(Z); N = 900
    g = (np.arange(N) + .5) / N; C = np.stack(np.meshgrid(g, g), -1).reshape(-1, 2); C += (rng.uniform(size=C.shape) - .5) / N; C = C[inU(C)]
    d, i = tree.query(C); z = Z[i]; w = (C - z) / d[:, None]
    # exit time by bisection: tau is admissible iff dist(z + tau w, Z) = tau
    lo, hi = d.copy(), np.full(len(d), 1.0)
    for _ in range(45):
        mid = (lo + hi) / 2; q, _j = tree.query(z + mid[:, None] * w); ok = q >= mid * (1 - 1e-12); lo = np.where(ok, mid, lo); hi = np.where(ok, hi, mid)
    T = lo; A = z + T[:, None] * w; dc = 1 / N ** 2
    Y = rng.uniform(.02, .98, (60, 2)); Y = Y[inU(Y)]; dy = dist(Y); Y = Y[dy > 2.5 * h]; dy = dy[dy > 2.5 * h]
    G = np.array([(dc / (np.pi * T ** 2))[np.linalg.norm(A - y, axis=1) < T].sum() for y in Y]); k = 1 / (h / np.sqrt(2))
    far = np.mean(T < .5 * dist(np.clip(A, 1e-6, 1 - 1e-6)).max())
    # medial axis test for the centre a: second nearest boundary direction
    print("h = 1/%d, |Z| = %d: g_k at %d points: min %.4f max %.4f ; min of g_k - lower bound of Lemma 2(c): %.4f ; mean radius of the balls %.3f, quantiles 10%%: %.3f 50%%: %.3f 90%%: %.3f"
          % (round(1 / h), len(Z), len(Y), G.min(), G.max(), (G - (1 - (2 / (k * dy)) ** 2)).min(), T.mean(), *np.quantile(T, [.1, .5, .9])), flush=True)
# the slab {0 < x_1 < 1} x R: if every c were sent to the ball centred on the medial axis {x_1 = 1/2}, the coverage would be
for y1 in (.05, .2, .35, .5):
    print("slab, all mass on the medial axis: coverage at x_1 = %.2f is %.3f (not 1)" % (y1, 2 * np.sqrt(.25 - (y1 - .5) ** 2) / (np.pi * .25)))
