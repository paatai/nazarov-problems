# Curated by Paata Ivanisvili
"""Convergence in N of the sign of det DP_m(L) relative to the ball (exploration)."""
import numpy as np, sys
from stretched import mat, pnorm
one = lambda z: (np.ones_like(z), 0 * z)
for p in (2., 1.2):
    for m in (2, 4, 5, 8):
        for h in (4, 8, 12):
            out = []
            for n in (12, 20, 28, 40, 56, 80):
                B = mat(one, 1., m, n); A = mat(pnorm(p), h, m, n); s = np.linalg.slogdet(A)[0] * np.linalg.slogdet(B)[0]
                sv = np.linalg.svd(A, compute_uv=False); out.append("%d:%s(%.3f)" % (n, '+' if s > 0 else '-', sv[-1] / sv[-2]))
            print("p=%.1f m=%d h=%g  " % (p, m, h) + " ".join(out), flush=True)
