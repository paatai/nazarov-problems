"""Scan sup |B(conj(G)/G)| over zero configurations (first-order distortion, constant kappa).
Evidence only. Run with: nice -n 10 python3 scan_first_order.py
"""
import numpy as np
from scipy.optimize import minimize
from first_order import bnu_residue

rng = np.random.default_rng(7)


def sup_on_grid(zeros, R=None, n=161):
    zeros = np.asarray(zeros, dtype=complex)
    if R is None:
        R = 1.5 * max(1e-9, np.max(np.abs(zeros))) + 1e-3
    x = np.linspace(-R, R, n)
    Z = (x[None, :] + 1j * x[:, None]).ravel()
    # add points near each zero at several scales and angles
    extra = []
    for a in zeros:
        for s in np.geomspace(1e-6, R, 25):
            extra.extend(a + s * np.exp(1j * np.linspace(0, 2 * np.pi, 12, endpoint=False)))
    Z = np.concatenate([Z, np.array(extra)])
    vals = bnu_residue(zeros, Z)
    return np.max(np.abs(vals))


def hierarchical(levels, per, ratio, rng):
    """zeros at scales ratio**j, 'per' zeros per level, random angles."""
    zs = [0.0]
    for j in range(1, levels + 1):
        ang = rng.uniform(0, 2 * np.pi, per)
        zs.extend(ratio ** j * np.exp(1j * ang))
    return np.array(zs, dtype=complex)


def tree(depth, branch, shrink, center=0.0, scale=1.0):
    """self-similar tree of clusters: each node spawns 'branch' children at distance scale."""
    if depth == 0:
        return [center]
    out = []
    for k in range(branch):
        c = center + scale * np.exp(2j * np.pi * (k + 0.37 * depth) / branch)
        out.extend(tree(depth - 1, branch, shrink, c, scale * shrink))
    return out


if __name__ == "__main__":
    print("random uniform in disc:")
    for n in (2, 5, 10, 20, 40, 80):
        m = max(sup_on_grid(np.sqrt(rng.uniform(0, 1, n)) * np.exp(2j * np.pi * rng.uniform(0, 1, n)))
                for _ in range(5))
        print(f"  n={n:3d}  max sup|Bnu| over 5 samples = {m:.4f}")
    print("z^n single zero (should be n/(n+1)):")
    for n in (1, 3, 10):
        print("  n=", n, sup_on_grid(np.zeros(n)), n / (n + 1))
    print("hierarchical (levels, per, ratio):")
    for (L, per, ratio) in [(5, 1, 0.3), (10, 1, 0.3), (10, 2, 0.2), (8, 3, 0.25), (12, 1, 0.5)]:
        m = max(sup_on_grid(hierarchical(L, per, ratio, rng)) for _ in range(4))
        print(f"  L={L} per={per} ratio={ratio}: {m:.4f}")
    print("trees (depth, branch, shrink):")
    for (d, b, s) in [(2, 3, 0.2), (3, 3, 0.15), (4, 2, 0.2), (3, 4, 0.1), (5, 2, 0.15)]:
        zs = np.array(tree(d, b, s), dtype=complex)
        print(f"  d={d} b={b} s={s}: nzeros={len(zs)} sup={sup_on_grid(zs):.4f}")
    print("line of zeros:")
    for n in (5, 20, 60):
        zs = np.linspace(-1, 1, n) + 0j
        print(f"  n={n}: {sup_on_grid(zs):.4f}")
