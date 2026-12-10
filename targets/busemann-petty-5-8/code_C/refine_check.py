"""Resolution dependence of eps(m) = min ||r||_inf subject to mu_1 = m (no convexity constraint), and shape of minimisers."""
import sys
import numpy as np
from scipy.optimize import least_squares
from bp6 import BP, gl01

W = 1e3
fine = 0.5 * np.arccos(np.cos(np.linspace(0, np.pi, 2001))[1:])
psi_f = np.linspace(0, np.pi / 2, 2001)


def solve(M, m, steps):
    bp = BP(m=M, n=6)
    zz, ww = gl01(300)

    def fun(q, mm):
        g, _ = bp.g_and_dg(q, zz)
        return np.concatenate([bp.residual(q), [W * (np.sum(ww * g) - mm)]])

    q = np.zeros(M)
    for mm in np.linspace(1.0, m, steps)[1:]:
        q = least_squares(fun, q, jac=lambda qq, mm: bp.jac(qq, lambda x: fun(x, mm)), args=(mm,), method="lm",
                          xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=500).x
    rf = bp.residual(q, fine)
    return bp, q, rf


for m in [float(a) for a in sys.argv[1:]] or [1.05, 0.95]:
    for M in (8, 12, 16, 24, 32):
        bp, q, rf = solve(M, m, 5)
        kap = bp.curvature(q, psi_f)
        lr = bp.logrho_x(q, np.cos(2 * psi_f))
        print(f"m={m} M={M:2d}: eps={np.max(np.abs(rf)):.4e}  l2={np.sqrt(np.mean(rf**2)):.3e}  min_curv={kap.min():8.3f} "
              f"at psi={psi_f[np.argmin(kap)]:.3f}  log rho at psi=0.1,0.4,0.8,1.2,1.5: "
              + " ".join(f"{np.interp(p, psi_f, lr):+.4f}" for p in (0.1, 0.4, 0.8, 1.2, 1.5)), flush=True)
