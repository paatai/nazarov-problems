"""LP tests of the per-gap bound (Prop. 7), the one-sided piece bound (Prop. 5) and the transfer lemma (Lemma 3).
Fractional relaxation: phi in [0,1] per cell, uniform inside a cell; constraints at cell edges are exact
for such densities (both sides affine in the free endpoint inside a cell)."""
import sys
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix, csr_matrix
from common import Mk, Phi, Lfun, random_density, Measure, model_density


def lp_max(masses, h, d, left=True, right=True):
    n = len(masses)
    rows = []
    rhs = []
    tri = np.tril(np.ones((n, n)))  # row k: cells 0..k
    if left:
        rows.append(tri)                      # sum_{i<=k} phi_i h <= d (k+1) h
        rhs.append(d * np.arange(1, n + 1))
    if right:
        rows.append(np.triu(np.ones((n, n))))  # row k: cells k..n-1 <= d (n-k) h
        rhs.append(d * (n - np.arange(n)))
    Aub = np.vstack(rows)
    bub = np.concatenate(rhs)
    res = linprog(-np.asarray(masses), A_ub=Aub, b_ub=bub, bounds=[(0, 1)] * n, method="highs")
    assert res.status == 0, res.message
    return -res.fun, res.x


def test_gap(mu, a, b, d, k, n=300):
    e = np.linspace(a, b, n + 1)
    masses = mu.F(e[1:]) - mu.F(e[:-1])
    h = (b - a) / n
    val, _ = lp_max(masses, h, d, left=(a > 0), right=(b < 1))
    g = mu.mass(a, b)
    return val, float(Lfun(g, d, k))


def test_piece(mu, g0, b, d, k, n=300):
    # right-anchored piece (g0,b): only right-anchor constraints
    e = np.linspace(g0, b, n + 1)
    masses = mu.F(e[1:]) - mu.F(e[:-1])
    h = (b - g0) / n
    val, _ = lp_max(masses, h, d, left=False, right=True)
    bound = float(mu.R(g0) - Mk(mu.R(b), mu.R(g0), d, k))
    return val, bound


def main(seed=0, trials=60):
    rng = np.random.default_rng(seed)
    kappas = [1.0, 0.75, 0.5, 0.25, 0.1, 0.0, -0.2, -0.5, -1.0, -3.0]
    worst_gap = -1e9
    worst_piece = -1e9
    for k in kappas:
        for t in range(trials):
            x, p = random_density(k, rng, nx=20001)
            mu = Measure(x, p)
            d = rng.uniform(0.05, 0.95)
            typ = rng.integers(0, 3)
            if typ == 0:
                a, b = 0.0, rng.uniform(0.05, 0.95)
            elif typ == 1:
                a, b = rng.uniform(0.05, 0.95), 1.0
            else:
                a, b = np.sort(rng.uniform(0.02, 0.98, 2))
                if b - a < 0.02:
                    continue
            val, L = test_gap(mu, a, b, d, k, n=200)
            worst_gap = max(worst_gap, val - L)
            if val > L + 1e-6:
                print("GAP VIOLATION", k, d, a, b, val, L)
            g0, b2 = np.sort(rng.uniform(0.0, 1.0, 2))
            if b2 - g0 > 0.02 and b2 < 0.999:
                v2, B2 = test_piece(mu, g0, b2, d, k, n=200)
                worst_piece = max(worst_piece, v2 - B2)
                if v2 > B2 + 1e-6:
                    print("PIECE VIOLATION", k, d, g0, b2, v2, B2)
        print(f"kappa={k:6.2f}: worst (LP - L) over gaps so far = {worst_gap:.3e}; worst (LP - piece bound) = {worst_piece:.3e}", flush=True)
    # tightness: model nu_k (k>0) end gap (0,b): LP should match L
    for k in [0.25, 0.5, 1.0]:
        x, p = model_density(k, nx=40001)
        mu = Measure(x, p)
        for d in [0.2, 0.5, 0.8]:
            for b in [0.3, 0.6, 0.9]:
                val, L = test_gap(mu, 0.0, b, d, k, n=400)
                print(f"model k={k} d={d} gap (0,{b}): LP={val:.6f}  L={L:.6f}  diff={val-L:.2e}")


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    trials = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    main(seed, trials)
