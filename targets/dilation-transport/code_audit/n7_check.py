"""N7 spot check: 1D marginal of the uniform measure on a cone in R^n, density (n kappa)(1+kappa x)^{n-1}... normalized on (-1/kappa,0),
kappa = 1/n. Boundary gap J = (-1/kappa, x0) with mu(J) = 0.05, C = [x0,0), T: mu_C -> mu increasing, X = T^{-1}.
LP over relaxed B in J subject only to (H_T): |B cap (y,x0)| <= delta (X(y) - y); compare with chi_kappa(mu(J)).
Also LP with the true constraint |B cap (y,x0)| <= delta (x0 - y) (must be <= chi by P3)."""
import numpy as np
from lp_audit import lp_gap, chi
for n in [2, 3, 4]:
    kap = 1.0 / n
    c = 1 / kap
    F = lambda x: ((x + c) / c) ** n            # mu((-c, x))
    Finv = lambda u: c * u ** (1.0 / n) - c
    mJ = 0.05
    x0 = Finv(mJ)
    X = lambda y: Finv(mJ + (1 - mJ) * F(y))     # mu_C((x0, X(y))) = mu((-c, y))
    for d in [0.2, 0.5, 0.8]:
        out = []
        for N in [1000, 4000]:
            edges = np.linspace(-c, x0, N + 1)
            w = np.diff(F(edges))
            a = edges[:-1]
            v_ht, _ = lp_gap(edges, w, d, suffix_rhs=d * (X(a) - a))
            v_true, _ = lp_gap(edges, w, d, suffix_rhs=d * (x0 - a))
            out.append((v_ht / chi(mJ, kap, d), v_true / chi(mJ, kap, d)))
        print(f"n={n} kappa=1/{n} delta={d}: (H_T)-only LP / chi = {out[0][0]:.4f} (N=1000), {out[1][0]:.4f} (N=4000);"
              f" true-constraint LP / chi = {out[0][1]:.5f}, {out[1][1]:.5f}")
