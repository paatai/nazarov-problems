"""Hostile audit N: direct check of N.12 Step 2 (runs stretch).

P: unit cells of lengths in [m,2m] and a few atom cells (lengths W_j >= 2m) at random places in the sequence.
P0: the same with every atom cell split into pieces of lengths in [m,2m].
Check: every gap between consecutive unit particles of a run (no atom cell between them) is at least as large in q^P as in q^P0.
Walls allowed (pattern-enumeration solver of wall_switch.py). Usage: python3 run_stretch.py SEED TRIALS
"""
import sys
import numpy as np
from wall_merge import Ext
from wall_switch import solve

SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 21
NTR = int(sys.argv[2]) if len(sys.argv) > 2 else 6
rng = np.random.default_rng(SEED)


def pieces(L, m):
    k = int(np.floor(L / m))
    while k > 1 and L / k > 2 * m:
        k += 1
    k = max(1, min(k, int(L / m)))
    return [L / k] * k


def trial(beta):
    nu = int(rng.integers(20, 50))
    na = int(rng.integers(1, 4))
    m = 1.0
    unit = list(rng.uniform(m, 2 * m, nu))
    atoms = list(m * rng.uniform(2.0, 8.0, na))
    pos = sorted(rng.choice(np.arange(1, nu), size=na, replace=False))
    cells, kind = [], []
    j = 0
    for i in range(nu):
        if j < na and i == pos[j]:
            cells.append(atoms[j]); kind.append(("A", j)); j += 1
        cells.append(unit[i]); kind.append(("U", i))
    cells0, kind0 = [], []
    for L, kd in zip(cells, kind):
        if kd[0] == "A":
            for p in pieces(L, m):
                cells0.append(p); kind0.append(("a", kd[1]))
        else:
            cells0.append(L); kind0.append(kd)
    tot = sum(cells)
    c = np.array(cells) / tot
    c0 = np.array(cells0) / tot
    ext = Ext(beta, rng.uniform(0.2, 2.0), rng.uniform(0.2, 2.0),
              [(10.0 ** rng.uniform(-2, 0), -10.0 ** rng.uniform(-2, -0.5)), (10.0 ** rng.uniform(-2, 0), 1 + 10.0 ** rng.uniform(-2, -0.5))])
    cf = rng.normal(0.0, 1.0)
    q, pat = solve(c, ext, cf, np.linspace(0.02, 0.98, len(c)))
    q0, pat0 = solve(c0, ext, cf, np.linspace(0.02, 0.98, len(c0)))
    iu = {kd[1]: k for k, kd in enumerate(kind) if kd[0] == "U"}
    iu0 = {kd[1]: k for k, kd in enumerate(kind0) if kd[0] == "U"}
    worst, ngaps = np.inf, 0
    for k in range(len(kind) - 1):
        if kind[k][0] == "U" and kind[k + 1][0] == "U":
            a, b = kind[k][1], kind[k + 1][1]
            g, g0 = q[iu[b]] - q[iu[a]], q0[iu0[b]] - q0[iu0[a]]
            worst = min(worst, (g - g0) / g0)
            ngaps += 1
    return dict(N=len(c), N0=len(c0), na=na, worst=worst, ngaps=ngaps, pat=pat, pat0=pat0)


def main():
    out, tot, worst = [], 0, np.inf
    for beta in (0.3, 0.5, 0.8):
        for k in range(NTR):
            try:
                R = trial(beta)
            except (RuntimeError, np.linalg.LinAlgError) as e:
                out.append(f"beta={beta} trial {k}: failure {e!r}")
                continue
            tot += 1
            worst = min(worst, R["worst"])
            out.append(f"beta={beta} N={R['N']} N0={R['N0']} atoms={R['na']} walls P={R['pat']} P0={R['pat0']} "
                       f"run gaps={R['ngaps']} min relative change (P vs P0)={R['worst']:.3e}")
    out.append(f"SEED={SEED} trials={tot}; min relative change of run gaps (P vs P0) = {worst:.3e}")
    print("\n".join(out))


if __name__ == "__main__":
    main()
