"""Constructor L, scratch numerics (evidence only).

Test of the candidate monotonicity (Stretch): if a block B of consecutive unit masses of an equilibrium q**
is merged into one atom (equilibrium q*), then no gap between two consecutive external particles decreases.
Also records the minimal medium-medium ratio (MED) in each configuration.
Weights: multiples of m = 1/N; configurations: random atoms (parts) in a sea of unit masses.
"""
import sys
import numpy as np
sys.path.insert(0, "../code_J")
from qmin import minimise


def equilibrium(parts, b):
    c = np.array(parts, dtype=float)
    c = c / c.sum()
    q0 = np.cumsum(c) - c / 2  # ratio-1 start
    q, gn = minimise(q0.copy(), c, b, tol=1e-12, maxit=400)
    return q, c, gn


def gaps(q):
    return np.diff(np.concatenate([q, [q[0] + 1]]))


def run(b, N, natoms, seed):
    rng = np.random.default_rng(seed)
    # random composition: atoms of random sizes at random places among unit masses
    sizes = rng.integers(2, max(3, N // (2 * natoms)), size=natoms)
    nunits = N - sizes.sum()
    if nunits < natoms:
        return None
    slots = np.sort(rng.choice(nunits + natoms, size=natoms, replace=False))
    parts = []
    k = 0
    for s in range(nunits + natoms):
        if k < natoms and s == slots[k]:
            parts.append(int(sizes[k])); k += 1
        else:
            parts.append(1)
    q, c, gn = equilibrium(parts, b)
    g = gaps(q)
    n = len(parts)
    med = [g[i] / (1.0 / N) for i in range(n) if parts[i] == 1 and parts[(i + 1) % n] == 1]
    worst_stretch = np.inf
    # merge a random existing atom's split: choose atom j, split it, compare split eq with merged eq
    for j in [i for i in range(n) if parts[i] > 1][:3]:
        p = parts[j]
        split = parts[:j] + [1] * p + parts[j + 1:]
        qs, cs, gns = equilibrium(split, b)
        gs = gaps(qs)
        # external gaps: in merged indexing, gaps i with i != j-1, j (the two atom gaps)
        # merged index i (i<j) <-> split index i ; merged index i>j <-> split index i+p-1
        for i in range(n):
            if i in ((j - 1) % n, j):
                continue
            ii = i if i < j else i + p - 1
            worst_stretch = min(worst_stretch, g[i] - gs[ii])
    return min(med) if med else np.nan, worst_stretch * N, gn


if __name__ == "__main__":
    for b in [0.3, 0.5, 0.9]:
        for (N, na) in [(60, 2), (120, 4), (200, 6), (300, 10)]:
            for seed in range(3):
                r = run(b, N, na, seed)
                if r is None:
                    continue
                med, ws, gn = r
                print(f"beta={b} N={N} atoms={na} seed={seed}: min medium ratio={med:.4f} "
                      f"min (merged ext gap - split ext gap)/m={ws:+.4e} residual={gn:.1e}", flush=True)
