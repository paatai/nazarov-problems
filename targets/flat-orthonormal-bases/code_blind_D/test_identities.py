# Curated by Paata Ivanisvili
"""Checks of the exact identities of blind_reconstruction_D.md on random examples (floating point)."""
import numpy as np
from basis import Space, panels
rng = np.random.default_rng(0)
print("columns: orthonormality, D-D^* = i(P_0-P_T), invariance of H, int x|e_0|^2 + int (T-x)|e_T|^2 - N, representation of u_l, spectral averaging")
for name, Z, T, k in (("polynomials, N=30", [0j] * 30, 1.0, 40), ("random real, N=25", list(rng.uniform(-60, 60, 25) + 0j), 1.0, 30), ("random complex, N=25", list(rng.uniform(-30, 30, 25) + 1j * rng.uniform(-20, 20, 25)), 1.0, 30), ("two clusters, N=24", [5 + 2j] * 12 + [-3 - 1j] * 12, 1.0, 30), ("Laguerre, N=20, T=140", [.5j] * 20, 140.0, 60)):
    S = Space(Z, T, panels(T, k, 1.3, T / k / 200)); r1, r2, r3, n1, n2 = S.checks(); e1, e2 = .3, .7; t, U = S.basis(e1, e2); worst = 0
    for l in range(S.N):                                   # e^{-itx}u + i p alpha - i q beta = const
        u = U[l]; p, q = (.5j - e1) * u[0], -(.5j + e2) * u[-1]; E = np.exp(-1j * t[l] * S.x)
        cum = lambda f: S.solve(0j, f) / 1j               # integral from 0 to x
        al = cum(E * S.e0); al = al[-1] - al; be = cum(E * S.eT); c = E * u + 1j * p * al - 1j * q * be; worst = max(worst, abs(c - c.mean()).max() / (1 + abs(E * u).max()))
    # spectral averaging: int over eta1 of sum |u_l(0)|^2 g(t_l) = int g, g = Gaussian; substitution eta = tan
    y, w = np.polynomial.legendre.leggauss(300); th = y * np.pi / 2; tot = 0
    for a, wa in zip(th, w * np.pi / 2): tt, UU = S.basis(np.tan(a), .7); tot += wa / np.cos(a) ** 2 * (abs(UU[:, 0]) ** 2 * np.exp(-((tt - 1) / 4) ** 2)).sum()
    print("%-24s %.0e  %.0e  %.0e  %.1e  %.0e  %.6f" % (name, r1, r2, r3, n1 + n2 - S.N, worst, tot / (4 * np.sqrt(np.pi))), "  int x|e_0|^2=%.3f int (T-x)|e_T|^2=%.3f  largest |t_l|=%.0f, smallest component %.0e" % (n1, n2, abs(t).max(), S.loss), flush=True)
