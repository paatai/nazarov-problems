# Curated by Paata Ivanisvili
"""Tests for Lemma 9.10, for the proof of Theorem 9.16 (a) and for the counterexample to the last new
sentence of the abstract (version 1.2).  n = 1.  Evidence only.

1. Lemma 9.10: the integers R_j are chosen by the rule of the proof; norm of the matrix |x-y|^-1.
2. (9.14), (9.15): cubes Q(x,t_j) with almost maximal averages; the product <mu>_Q <1/M mu>_Q.
3. mu = nu = delta_0: all truncated operators vanish, the product of the averages is |Q|^-2.
"""
import numpy as np

rng = np.random.default_rng(7)

# ---------------------------------------------------------------- 1
worst = 0
for _ in range(200):
    J = rng.integers(3, 12)
    a = 4.0 ** rng.uniform(-8, 8, J)
    b = rng.uniform(.1, 1, J) / a
    R = [1]
    for j in range(1, J):
        need = max((b[i] * a[j] + b[j] * a[i]) * 4.0 ** (j + 1) for i in range(j))
        R.append(int(R[-1] + 2 + np.ceil(np.sqrt(need))))
    x, y = np.array(R, float), np.array(R, float) + .5
    A = np.sqrt(np.outer(b, a)) / abs(y[:, None] - x[None, :])
    worst = max(worst, np.linalg.norm(A, 2))
print("1. Lemma 9.10, a_j b_j <= 1: largest norm of (b_i^(1/2)|y_i-x_j|^-1 a_j^(1/2)): %.4f (bound of the proof: 2 + M^(1/2))" % worst)


# ---------------------------------------------------------------- 2
def maximal(pts, w, ys):
    """uncentred maximal function of the atomic measure at the points ys (closed intervals)"""
    c = np.concatenate([[0], np.cumsum(w)])
    mass = c[None, 1:] - c[:-1, None]            # mass of the atoms i..j
    out = np.empty(len(ys))
    for q, y in enumerate(ys):
        L = np.maximum(pts[None, :], y) - np.minimum(pts[:, None], y)
        with np.errstate(divide='ignore', invalid='ignore'):
            v = np.where((mass > 0) & (L > 0), mass / L, 0)
        out[q] = v.max()
    return out


def test(name, pts, w, tmin):
    o = np.argsort(pts)
    pts, w = pts[o], w[o]
    c = np.concatenate([[0], np.cumsum(w)])
    avg = lambda x, t: (c[np.searchsorted(pts, x + t / 2)] - c[np.searchsorted(pts, x - t / 2)]) / t
    res = []
    for x in rng.choice(pts, 12):
        ts = 2.0 ** np.arange(4, np.log2(tmin), -.25)
        hs = np.array([avg(x, t) for t in ts])
        for m in range(8, len(ts), 8):
            i = np.argmax(hs[:m + 1])             # h_x(t) <= h_x(t_j) for t >= t_j on the grid
            t = ts[i]
            ys = x + t * (rng.random(60) - .5)
            M = maximal(pts, w, ys)
            res.append((t, hs[i] * np.mean(1 / M)))
    res = np.array(res)
    small = res[res[:, 0] < np.median(res[:, 0])]
    print("2. %-34s min of <mu>_Q<1/M mu>_Q over the cubes Q(x,t_j): %.3f, over the smaller half: %.3f" % (name, res[:, 1].min(), small[:, 1].min()))


C = np.array([0.0])
for k in range(8):
    C = np.concatenate([C, C + 3 * 4.0 ** (-k - 1)])
test("Cantor measure (2^8 cells)", C, np.full(len(C), 1 / len(C)), 4.0 ** -6)
test("random atoms 2^-j", rng.random(40), 2.0 ** -np.arange(40.0), 1e-4)
u = (np.arange(200) + .5) / 200
test("Lebesgue on [0,1] + point mass", np.concatenate([u, [0.40625]]), np.concatenate([np.full(200, 1 / 200), [.3]]), .02)

# ---------------------------------------------------------------- 3
chi = lambda s: np.clip(s - 1, 0, 1)
K = lambda x, y, d: 0.0 if x == y else chi(abs(x - y) / d) / (x - y)
print("3. mu = nu = delta_0: values of T_{mu,delta}1 on the support of nu for delta = 1, 0.1, 0.01:", [K(0.0, 0.0, d) for d in (1, .1, .01)],
      "; product of the averages for |Q| = 1, 0.1, 0.01:", [round(q ** -2.0) for q in (1, .1, .01)])
