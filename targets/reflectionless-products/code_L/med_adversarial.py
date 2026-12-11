"""Constructor L, scratch numerics (evidence only).

Adversarial patterns for (MED) on the class N (no two atoms adjacent): atoms separated by short runs of units,
heavy and tiny atoms alternating, random dyadic atom sizes. Records min unit-unit gap / m, min atom gap / (kappa_beta W),
and (Stretch) for re-merging the first atom (split equilibrium vs merged equilibrium, external gaps).
"""
import sys
import numpy as np
sys.path.insert(0, "../code_J")
from qmin import minimise


def equilibrium(parts, b):
    c = np.array(parts, dtype=float)
    c = c / c.sum()
    q0 = np.cumsum(c) - c / 2
    q, gn = minimise(q0.copy(), c, b, tol=1e-12, maxit=600)
    return q, gn


def gaps(q):
    return np.diff(np.concatenate([q, [q[0] + 1]]))


def analyse(parts, b):
    n = len(parts)
    N = sum(parts)
    m = 1.0 / N
    kb = (1 - b) ** (1 / b)
    q, gn = equilibrium(parts, b)
    g = gaps(q)
    med = min([g[i] / m for i in range(n) if parts[i] == 1 and parts[(i + 1) % n] == 1] or [np.nan])
    at = []
    for i in range(n):
        if parts[i] > 1:
            W = parts[i] * m
            at.append(min(g[i], g[(i - 1) % n]) / (kb * W))
    # Stretch for the first atom
    j = [i for i in range(n) if parts[i] > 1][0]
    p = parts[j]
    split = parts[:j] + [1] * p + parts[j + 1:]
    qs, gns = equilibrium(split, b)
    gs = gaps(qs)
    ws = np.inf
    for i in range(n):
        if i in ((j - 1) % n, j):
            continue
        ii = i if i < j else i + p - 1
        ws = min(ws, (g[i] - gs[ii]) / m)
    return med, min(at), ws, max(gn, gns)


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    pats = []
    for p in [2, 10, 100, 1000]:
        for k in [4, 16, 64]:
            pats.append((f"[{p},1,1]x{k}", [p, 1, 1] * k))
    for p in [2, 100]:
        pats.append((f"[{p},1,1,1]x32", [p, 1, 1, 1] * 32))
    for P in [100, 1000]:
        pats.append((f"[{P},1,1,2,1,1]x16", [P, 1, 1, 2, 1, 1] * 16))
    for s in range(3):
        a = rng.integers(1, 13, size=40)
        parts = []
        for x in a:
            parts += [int(2 ** x)] + [1] * int(rng.integers(2, 4))
        pats.append((f"dyadic random 40 atoms (seed {s})", parts))
    for b in [0.3, 0.5, 0.9]:
        for name, parts in pats:
            med, at, ws, gn = analyse(parts, b)
            print(f"beta={b} {name}: min unit-unit gap/m={med:.4f}  min atom gap/(kappa_b W)={at:.3f}  "
                  f"stretch min/m={ws:+.3e}  residual={gn:.1e}", flush=True)
