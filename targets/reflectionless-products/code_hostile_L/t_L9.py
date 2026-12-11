"""Hostile audit L: independent tests of L.9 (merging never shrinks external gaps), L.1d (0 < D < Gamma),
L.3 (gap after merged block >= kappa_beta p l) and L.10' (gap_r >= kappa_beta^2 (c_r+c_{r+1})/sum c) for arbitrary weights."""
import sys
import numpy as np
from core import equilibrium, kappa


def merge(c, gaps, r):
    """Merge particles r, r+1 (r < n-1 after rotation). Returns rotated arrays so that the pair is (0,1)."""
    n = len(c)
    c2 = np.roll(c, -r)
    g2 = np.roll(gaps, -r)
    cm = np.concatenate([[c2[0] + c2[1]], c2[2:]])
    return c2, g2, cm


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 11
    ntrial = int(sys.argv[2]) if len(sys.argv) > 2 else 150
    rng = np.random.default_rng(seed)
    worst_L9, worst_L1d, worst_L10p, worst_res = np.inf, np.inf, np.inf, 0.0
    worst_L3 = np.inf
    for trial in range(ntrial):
        b = float(rng.choice([0.1, 0.5, 0.9, 0.97]))
        n = int(rng.integers(3, 22))
        style = trial % 3
        if style == 0:
            c = np.exp(rng.uniform(-4, 4, n))
        elif style == 1:  # heavy atom(s) among units
            c = np.ones(n)
            c[rng.integers(0, n, size=max(1, n // 6))] = 10.0 ** rng.uniform(1, 3)
        else:  # tiny and huge mixed
            c = 10.0 ** rng.choice([-3, 0, 3], n)
        c = c / c.sum()
        g, res, _ = equilibrium(c, b, tol=1e-11, maxit=300)
        worst_res = max(worst_res, res)
        kb = kappa(b)
        ratio = g / (kb ** 2 * (c + np.roll(c, -1)))
        worst_L10p = min(worst_L10p, ratio.min())
        r = int(rng.integers(0, n))
        c2, g2, cm = merge(c, g, r)
        gm, resm, _ = equilibrium(cm, b, tol=1e-11, maxit=300)
        worst_res = max(worst_res, resm)
        # external gaps: in c2 order, gaps g2[2..n-2] are between particles (2,3),...,(n-2,n-1); in merged order these are gm[1..n-3]
        if n >= 4:
            ext_before = g2[2:n - 1]
            ext_after = gm[1:n - 2]
            rel = (ext_after - ext_before) / ext_before
            worst_L9 = min(worst_L9, rel.min())
        # L.1d: align merged atom at y_p = q2_1; external D = q*_sigma - q**_sigma, sigma = 2..n-1
        q2 = np.concatenate([[0.0], np.cumsum(g2)[:-1]])
        qm = np.concatenate([[0.0], np.cumsum(gm)[:-1]]) + q2[1]
        D = qm[1:] - q2[2:]
        Gam = q2[1] - q2[0]
        worst_L1d = min(worst_L1d, min(D.min(), (Gam - D).min()) / Gam)
        # L.3 on blocks of equal weights: style 1 configurations have units; find a block of p>=2 consecutive units
        if style == 1:
            units = np.isclose(c, c.min())
            for start in range(n):
                p = 0
                while p < n - 1 and units[(start + p) % n]:
                    p += 1
                if p >= 2 and not units[(start - 1) % n]:
                    p_use = int(rng.integers(2, p + 1))
                    gg = np.roll(g, -start)
                    cc = np.roll(c, -start)
                    ell = min(gg[:p_use].min(), gg[p_use - 1])  # internal gaps gg[0..p_use-2], gap after gg[p_use-1]
                    ell = min(gg[:p_use - 1].min(), gg[p_use - 1])
                    cmb = np.concatenate([[cc[:p_use].sum()], cc[p_use:]])
                    gb, resb, _ = equilibrium(cmb, b, tol=1e-11, maxit=300)
                    worst_res = max(worst_res, resb)
                    worst_L3 = min(worst_L3, gb[0] / (kb * p_use * ell))
                    break
        if trial % 25 == 0:
            print(f"trial {trial}: worst L.9 rel change {worst_L9:+.3e}, L.1d {worst_L1d:+.3e}, L.10' {worst_L10p:.3f}, "
                  f"L.3 {worst_L3:.3f}, residual {worst_res:.1e}", flush=True)
    print(f"{ntrial} trials (seed {seed}): min relative change of external gaps under merging = {worst_L9:+.3e} (L.9 needs >= 0); "
          f"min of min(D, Gamma-D)/Gamma = {worst_L1d:+.3e} (L.1d needs > 0); "
          f"min gap/(kappa^2 (c_r+c_r+1)) = {worst_L10p:.3f} (L.10' needs >= 1); "
          f"min gap/(kappa p l) after block merge = {worst_L3:.3f} (L.3 needs >= 1); max residual {worst_res:.1e}", flush=True)
