"""How tight is the per-gap bound on interior gaps / pieces? Also adversarial peaked densities,
and the transfer lemma (monotone weight) by LP, including the failure for increasing weights."""
import numpy as np
from scipy.optimize import linprog
from common import Mk, Lfun, random_density, Measure
from lp_tests import lp_max, test_gap, test_piece


def peaked(k, c, lam, nx=40001):
    x = np.linspace(0, 1, nx)
    xi = 0.5 * (x[1:] + x[:-1])
    if k == 0:
        p = np.exp(-lam * np.abs(xi - c))
    elif k > 0:
        phi = np.maximum(1 - lam * np.abs(xi - c), 0) + 1e-300
        p = phi**((1 - k) / k)
    else:
        psi = 1 + lam * np.abs(xi - c)
        p = psi**((1 - k) / k)
    return x, p


rng = np.random.default_rng(7)
print("interior gaps, random densities: min relative slack (L-LP)/L")
for k in [1.0, 0.5, 0.0, -0.5, -2.0]:
    sl = []
    for t in range(40):
        x, p = random_density(k, rng, nx=20001)
        mu = Measure(x, p)
        d = rng.uniform(0.05, 0.95)
        a, b = np.sort(rng.uniform(0.02, 0.98, 2))
        if b - a < 0.05:
            continue
        val, L = test_gap(mu, a, b, d, k, n=200)
        sl.append((L - val) / L)
    print(f"  kappa={k}: min slack={min(sl):.4f}, median={np.median(sl):.4f}")

print("interior gaps, peaked densities centred in the gap (adversarial):")
for k in [0.5, 0.0, -0.5]:
    for lam in [5, 20, 80, 300]:
        if k > 0 and lam > 1.9:
            # concave phi = 1 - lam|x-c| must stay positive on gap; restrict gap accordingly
            pass
        for d in [0.1, 0.5, 0.9]:
            c = 0.5
            w = 0.4 if k <= 0 else min(0.4, 0.99 / lam)
            a, b = c - w, c + w
            x, p = peaked(k, c, lam)
            mu = Measure(x, p)
            val, L = test_gap(mu, a, b, d, k, n=300)
            print(f"  k={k:5.2f} lam={lam:4d} d={d}: LP={val:.5f} L={L:.5f} slack={(L-val)/L:.4f}")

print("transfer lemma by LP: maximize |E| s.t. weighted one-sided sparsity (anchor at right end)")
for trial in range(6):
    n = 300
    d = rng.uniform(0.1, 0.9)
    w = np.sort(rng.exponential(1.0, n))[::-1] + 0.01  # nonincreasing towards the anchor
    A = np.triu(np.ones((n, n))) * w[None, :]
    bnd = d * (np.triu(np.ones((n, n))) @ w)
    res = linprog(-np.ones(n), A_ub=A, b_ub=bnd, bounds=[(0, 1)] * n, method="highs")
    print(f"  nonincreasing w: d={d:.3f}: max|E|/n = {-res.fun/n:.6f} (lemma: <= d)")
    w2 = w[::-1]  # increasing towards the anchor: lemma should fail
    A2 = np.triu(np.ones((n, n))) * w2[None, :]
    bnd2 = d * (np.triu(np.ones((n, n))) @ w2)
    res2 = linprog(-np.ones(n), A_ub=A2, b_ub=bnd2, bounds=[(0, 1)] * n, method="highs")
    print(f"  increasing    w: d={d:.3f}: max|E|/n = {-res2.fun/n:.6f} (exceeds d: lemma needs monotone direction)")
