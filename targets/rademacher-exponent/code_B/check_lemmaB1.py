r"""Sanity check of the refined white-part inequality (Lemma B1 in constructor_B.md).

For a set G in T = R/Z (discretized into K cells), a grid of N intervals of length L = 1/N,
a shift 0 <= s <= L and thresholds gamma, beta in (0,1]:
    Delta_s(G) <= m(W_gamma \ G) + m(G cap B_gamma) + m(G cap B_beta) + s/(beta L) * m(G),
where W_gamma (B_gamma) is the union of grid intervals J with m(G cap J) >= gamma L (< gamma L).
Exact arithmetic on the discretization (integers counted in cells).
"""
import numpy as np

rng = np.random.default_rng(12345)
K = 2 ** 14


def random_set(kind):
    g = np.zeros(K, dtype=bool)
    if kind == "intervals":
        for _ in range(rng.integers(1, 60)):
            a = rng.integers(0, K)
            ln = rng.integers(1, K // rng.choice([4, 16, 64, 256, 1024]))
            idx = (a + np.arange(ln)) % K
            g[idx] = True
    elif kind == "dust":
        p = rng.choice([0.001, 0.01, 0.05, 0.2])
        g = rng.random(K) < p
    elif kind == "cantor":
        g[:] = True
        for q in rng.choice([4, 16, 64, 256, 1024, 4096], size=rng.integers(1, 5), replace=False):
            eta = rng.uniform(0.02, 0.6)
            x = (np.arange(K) * q % K) / K
            g &= x >= eta
    elif kind == "mixed":
        g = random_set("cantor") & ~random_set("dust") | (random_set("dust") & random_set("intervals"))
    return g


def check(g, N, j, gamma, beta):
    L = K // N  # cells per grid interval
    s = j  # shift in cells, 0 <= s <= L
    mG = g.sum()
    delta = np.sum(np.roll(g, s) & ~g)  # (G + s) \ G
    dens = g.reshape(N, L).sum(axis=1)  # cells of G in each grid interval
    white = dens >= gamma * L
    gain = np.sum((~g.reshape(N, L))[white])
    black_g = dens[~white].sum()
    black_b = dens[dens < beta * L].sum()
    rhs = gain + black_g + black_b + s / (beta * L) * mG
    return delta, rhs


worst = 0.0
count = 0
for kind in ["intervals", "dust", "cantor", "mixed"]:
    for _ in range(400):
        g = random_set(kind)
        if g.sum() == 0:
            continue
        N = int(rng.choice([1, 2, 4, 8, 16, 64, 256, 1024]))
        L = K // N
        j = int(rng.integers(0, L + 1))
        gamma = float(rng.choice([1e-3, 1e-2, 0.05, 0.2, 0.5, 0.9]))
        beta = float(rng.choice([gamma, 1e-3, 1e-2, 0.1, 0.5]))
        d, r = check(g, N, j, gamma, beta)
        count += 1
        if d > r + 1e-9:
            print("VIOLATION", kind, N, j, gamma, beta, d, r)
        if r > 0:
            worst = max(worst, d / r)
print(f"tested {count} random configurations; max Delta/RHS = {worst:.4f} (must be <= 1)")

# near-extremal: E occupies the right end (length r*L) of every other grid interval; others empty
for N in [8, 64, 256]:
    L = K // N
    for r in [0.05, 0.3, 1.0]:
        g = np.zeros(K, dtype=bool)
        for i in range(0, N, 2):
            g[i * L + L - int(r * L): (i + 1) * L] = True
        for frac in [0.01, 0.2, 1.0]:
            j = max(1, int(frac * min(L, int(r * L))))
            d, rhs = check(g, N, j, gamma=r / 2, beta=r / 2)
            print(f"alternating N={N} r={r} s/L={j / L:.3f}: Delta={d} RHS={rhs:.1f} ratio={d / rhs:.3f}")
