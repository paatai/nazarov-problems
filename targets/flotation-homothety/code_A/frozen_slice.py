"""Residual floor of K^D = lam K on the slice {a_0 = 1, a_2 = 0, a_6 = a6*} through a non-elliptic Radon body.
Theory (Theorem 9 / Sec. 6 of constructor_A.md): no solutions near the Radon body, and the best residual is ~ lam^2 * const > 0.
"""
import numpy as np
from full_solve import lm, resid

c0 = np.loadtxt("radon_eps0.01.txt")
with open("frozen_slice.log", "w") as log:
    for lam in [0.1, 0.05, 0.025]:
        coef, r = lm(c0, lam, fixed=(0, 1, 3), iters=25)
        msg = (f"lam={lam}: start |res|/lam^2={np.max(np.abs(resid(c0, lam))) / lam ** 2:.5f}; "
               f"best on slice |res|_inf={np.max(np.abs(r)):.4e}, |res|/lam^2={np.max(np.abs(r)) / lam ** 2:.5f}, "
               f"|res|_2/sqrt(M)/lam^2={np.linalg.norm(r) / np.sqrt(len(r)) / lam ** 2:.5f}")
        print(msg, flush=True)
        log.write(msg + "\n"); log.flush()
