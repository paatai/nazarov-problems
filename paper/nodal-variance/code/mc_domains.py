"""Monte Carlo estimate of Var N(f_n) by counting nodal domains on a grid.

Evidence only (Section 8 of the note); nothing here is used in the proofs.

f_n = sum_k xi_k Y_k with a real orthonormal basis Y_k of degree-n spherical
harmonics, sampled at the cell centres of a (res*n) x (2*res*n) grid in the
polar and azimuthal angles.  Positive and negative nodal domains are counted as
connected components of the sign pattern, with 8- and 4-connectivity
respectively, with the identification along the seam phi = 0 ~ 2 pi, and with
all same-sign cells of the ring next to a pole joined when the mean over that
ring has the same sign.  Grid counting can misjudge nearly degenerate saddles.

The error bar is the normal-approximation standard error Var * sqrt(2/(M-1)).

Usage:  python3 mc_domains.py n M seed [res]
The runs in mc_domains_output.txt are
    python3 mc_domains.py 20 2000 11
    python3 mc_domains.py 40 1000 12
    python3 mc_domains.py 80 300 13
"""
import sys

import numpy as np
from scipy import ndimage
from scipy.special import sph_harm_y


def setup(n, kt, kp):
    """Real orthonormal basis on the grid, separated as Theta_m(theta) * trig_m(phi)."""
    th = (np.arange(kt) + 0.5) * np.pi / kt
    ph = np.arange(kp) * 2 * np.pi / kp
    Th = np.zeros((2 * n + 1, kt))
    Tr = np.zeros((2 * n + 1, kp))
    Th[0] = np.real(sph_harm_y(n, 0, th, 0.0))
    Tr[0] = 1.0
    j = 1
    for m in range(1, n + 1):
        a = np.real(sph_harm_y(n, m, th, 0.0)) * np.sqrt(2.0)
        Th[j] = a
        Tr[j] = np.cos(m * ph)
        j += 1
        Th[j] = a
        Tr[j] = np.sin(m * ph)
        j += 1
    return Th, Tr


def count_domains(F):
    kt, kp = F.shape
    total = 0
    for sgn, struct in ((1, np.ones((3, 3), int)), (-1, None)):
        lab, k = ndimage.label((sgn * F) > 0, structure=struct)
        parent = list(range(k + 1))

        def find(a):
            while parent[a] != a:
                parent[a] = parent[parent[a]]
                a = parent[a]
            return a

        def union(a, b):
            if a and b:
                ra, rb = find(a), find(b)
                if ra != rb:
                    parent[ra] = rb

        for i in range(kt):
            union(lab[i, 0], lab[i, -1])
            if struct is not None and i > 0:
                union(lab[i, 0], lab[i - 1, -1])
                union(lab[i - 1, 0], lab[i, -1])
        for row in (0, kt - 1):
            if sgn * F[row].mean() > 0:
                ids = [x for x in np.unique(lab[row]) if x]
                for a in ids[1:]:
                    union(ids[0], a)
        total += len(set(find(a) for a in range(1, k + 1)))
    return total


if __name__ == "__main__":
    n, M, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    res = int(sys.argv[4]) if len(sys.argv) > 4 else 12
    rng = np.random.default_rng(seed)
    Th, Tr = setup(n, res * n, 2 * res * n)
    counts = np.array([count_domains((Th * rng.standard_normal(2 * n + 1)[:, None]).T @ Tr)
                       for _ in range(M)], float)
    v = counts.var(ddof=1)
    err = v * np.sqrt(2 / (M - 1))
    print(f"n={n} M={M} seed={seed} grid={res * n}x{2 * res * n}: mean domains/n^2={counts.mean() / n**2:.4f}"
          f"  Var N={v:.2f} +- {err:.2f}  Var N/n^2={v / n**2:.4f} +- {err / n**2:.4f}")
