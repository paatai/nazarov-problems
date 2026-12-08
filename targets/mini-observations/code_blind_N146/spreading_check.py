"""Sanity checks (evidence only) for the potential-theoretic spreading lemma.

(1) g_[0,1](z) <= 2 sqrt(dist(z,[0,1])) at random z.
(2) For random discrete admissible u (mass <= 1, max_[0,1] u = 0) and random intervals I,
    with K = {u <= -delta} cap I (grid approximation), check
        sup_I u <= M - (M + delta) * theta,   M = 2 sqrt(R),
        theta = log((R-l)/l) / log(4 (R-l)/|K|),
    which the lemma proves for every R >= 2 l.
"""
import numpy as np

rng = np.random.default_rng(1)


def g01(z):
    w = 2 * z - 1
    s = np.sqrt(w * w - 1 + 0j)
    return np.log(np.maximum(np.abs(w + s), np.abs(w - s)))


z = rng.uniform(-0.5, 1.5, 20000) + 1j * rng.uniform(-1, 1, 20000) * rng.uniform(0, 1, 20000) ** 3
d = np.where((z.real >= 0) & (z.real <= 1), np.abs(z.imag),
             np.minimum(np.abs(z), np.abs(z - 1)))
print("(1) max of g/(2 sqrt(dist)) over samples:", np.max(g01(z) / (2 * np.sqrt(d))))

xs = np.linspace(0, 1, 400001)
dx = xs[1] - xs[0]
worst = -np.inf
count = 0
for trial in range(300):
    k = rng.integers(1, 6)
    pts = rng.uniform(-0.1, 1.1, k) + 1j * rng.choice([0, 1], k) * rng.normal(0, 0.05, k)
    w = rng.dirichlet(np.ones(k)) * rng.uniform(0.3, 1.0)
    U = np.zeros_like(xs)
    for p, mm in zip(pts, w):
        U += mm * np.log(np.abs(xs - p) + 1e-300)
    U -= U.max()
    for delta in [0.05, 0.3, 1.0]:
        E = U <= -delta
        if E.sum() == 0:
            continue
        for _ in range(20):
            l = 10 ** rng.uniform(-4, -1)
            x0 = rng.uniform(0, 1 - l)
            sel = (xs >= x0) & (xs <= x0 + l)
            K = (E & sel).sum() * dx
            if K <= 4 * dx:
                continue
            for R in [2 * l, 10 * l, min(1.0, 100 * l)]:
                if R < 2 * l:
                    continue
                M = 2 * np.sqrt(R)
                theta = np.log((R - l) / l) / np.log(4 * (R - l) / K)
                bound = M - (M + delta) * theta
                lhs = U[sel].max()
                worst = max(worst, lhs - bound)
                count += 1
print(f"(2) {count} tests; max of [sup_I u - bound] = {worst:.4f} (should be <= ~0 up to grid error)")
