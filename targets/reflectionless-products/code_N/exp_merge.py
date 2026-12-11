"""Experiments for Section 5: (1) sanity, (2) does merging shrink other gaps in a window (L.9 transfer),
(3) local gap-law ratios gamma_i * D_loc / (c_i + c_{i+1}) for random weights."""
import numpy as np
from window_eq import Exterior, solve, local_density

rng = np.random.default_rng(1)

for beta in (0.3, 0.5, 0.8):
    kb = (1 - beta) ** (1 / beta)
    ext = Exterior(beta)
    N = 200
    c = np.full(N, 1.0 / N)
    q, res, it = solve(c, ext)
    g = np.diff(q)
    print(f"beta={beta}  kappa_beta={kb:.4f}")
    print(f"  (1) units N={N}: residual {res:.1e}, bulk gaps*N in [{(g[20:-20]*N).min():.4f},{(g[20:-20]*N).max():.4f}]")
    # (2) merge a block of p units in the middle into one atom
    for p in (2, 5, 20, 60):
        s = N // 2 - p // 2
        cm = np.concatenate([c[:s], [p / N], c[s + p:]])
        qm, resm, _ = solve(cm, ext)
        gm = np.diff(qm)
        # gaps between units outside the block: before indices (j,j+1) with j+1<s or j>=s+p ; after: shifted
        left_before = g[: s - 1]
        left_after = gm[: s - 1]
        right_before = g[s + p:]
        right_after = gm[s + 1:]
        ratio = np.concatenate([left_after / left_before, right_after / right_before])
        atom_gaps = (gm[s - 1], gm[s])
        Dloc = 1.0
        print(f"  (2) merge p={p:3d}: residual {resm:.1e}; other gaps after/before: min {ratio.min():.4f} max {ratio.max():.4f};"
              f" atom gaps*D/(w+1/N): {atom_gaps[0]*Dloc/(p/N+1/N):.4f}, {atom_gaps[1]*Dloc/(p/N+1/N):.4f}")
    # (3) random weights: log-uniform over 3 decades, plus a few heavy atoms
    worst = np.inf
    for trial in range(40):
        n = 120
        w = np.exp(rng.uniform(np.log(1e-3), 0, n))
        k = rng.integers(0, 4)
        idx = rng.choice(n, size=k, replace=False)
        w[idx] *= rng.uniform(5, 50, size=k)
        w = w / w.sum()
        ext2 = Exterior(beta, dL=rng.uniform(0.3, 3), dR=rng.uniform(0.3, 3),
                        atoms=[(rng.uniform(0, 0.3), -rng.uniform(0.05, 0.5)), (rng.uniform(0, 0.3), 1 + rng.uniform(0.05, 0.5))])
        cf = rng.uniform(-0.3, 0.3)
        try:
            qq, rr, _ = solve(w, ext2, cf=cf)
        except RuntimeError:
            continue
        gg = np.diff(qq)
        for i in range(n - 1):
            if 0.15 < qq[i] < 0.85:
                D = local_density(qq, w, i, 0.1)
                r = gg[i] * D / (w[i] + w[i + 1])
                worst = min(worst, r)
    print(f"  (3) random weights, interior pairs, ell=0.1: min gamma*D_loc/(c_i+c_i+1) = {worst:.4f}  (kappa_beta^2={kb**2:.4f})")
