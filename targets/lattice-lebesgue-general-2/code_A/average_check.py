# Curated by Paata Ivanisvili
# Numerical check of the averaging estimate (5.8) in constructor_A.md for the arc g(xi) = xi^2/2
# (lambda = Lambda = 1, p_0 = 0, z = 0): for lattice points k with xi_k in (xi_-/2, 2 xi_+),
#   sum over v_1 in V, |k_1 - v_1| < U, of m((k_1-v_1)/L_1) m((k_2-v_2)/L_2)
# is compared with L_1 min(1, (L_2/|d_k|)^3); (5.8) claims the ratio is at most 4000.
import numpy as np

A = (8 / np.pi) ** 4
m = lambda x: np.minimum(1.0, A / np.maximum(np.abs(x), 1e-30) ** 4)
rng = np.random.default_rng(1)
N = 2.0**24
worst = 0.0
for d, j in [(6, 3), (6, 6), (8, 5), (10, 4), (8, 8), (12, 3)]:
    L1, L2 = 2.0 ** (d + j), 2.0**d
    lo, hi = 5 / 6 * 2.0**-j * N, 6 / 5 * 2.0**-j * N
    v1 = np.arange(np.ceil(lo), np.floor(hi) + 1)
    v2 = np.round(v1**2 / (2 * N))
    U = 5 / 12 * 2.0**-j * N
    res = 0.0
    for _ in range(300):
        k1 = np.round(rng.uniform(lo / 2, 2 * hi))
        dk = rng.choice([0, 1, 3, 10, 30, 100, 300]) * L2 * rng.uniform(0.3, 3) * rng.choice([-1, 1])
        k2 = np.round(k1**2 / (2 * N) + dk)
        dk = k2 - k1**2 / (2 * N)
        s = np.abs(k1 - v1) < U
        val = np.sum(m((k1 - v1[s]) / L1) * m((k2 - v2[s]) / L2))
        bound = L1 * min(1.0, (L2 / max(abs(dk), 1e-9)) ** 3)
        res = max(res, val / bound)
    worst = max(worst, res)
    print("d = %2d, j = %d: max ratio %.1f" % (d, j, res))
print("overall max ratio %.1f (claimed bound 4000)" % worst)
