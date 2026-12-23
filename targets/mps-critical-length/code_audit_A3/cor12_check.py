# Curated by Paata Ivanisvili
"""Corollary 12: dual function built from S only (ranks taken in Lambda), tested at the frequencies of the lattice runs R.
Printed (by dual_check.run): max over R of r|P|, and its quotient by C_2 = A^{-1/2}B(2W+4/rho^2)+1/2; error at S divided by eps.
Lambda = run, S-part, run, S-part, ...; the runs lie in different cosets of Z, S-parts have gaps 1,1,1,3/2 or 1,2."""
import numpy as np
from dual_check import run


def build(blocks):
    """blocks: list of (kind, length, gap pattern or None, jump before the block)"""
    pts, isS, x = [], [], 0.
    for kind, L, pat, jump in blocks:
        x += jump; g = np.resize([1.] if pat is None else pat, L)
        for i in range(L):
            pts.append(x); isS.append(kind == 'S'); x += g[i]
        x -= g[L - 1]
    pts = np.array(pts); assert np.diff(pts).min() >= 1 - 1e-12
    return pts, np.where(isS)[0]


if __name__ == '__main__':
    for m in (16, 32, 64):
        lam, s = build([('R', m, None, 0), ('S', 2 * m, [1, 1, 1, 1.5], 1.3), ('R', 2 * m, None, 1.0), ('S', 4 * m, [1, 1, 1, 1.5], 1.7)])
        run(lam, 1, .04, "R S R S, m=%d" % m, sub=s, eps=.1, gamma=1.0)
        lam, s = build([('S', m, [1, 2], 0), ('R', 4 * m, None, 1.0), ('S', m, [1, 2], 1.0), ('R', 4 * m, None, 1.5)])
        run(lam, 1, .08, "S R S R, m=%d" % m, sub=s, eps=.1, gamma=1.0)
