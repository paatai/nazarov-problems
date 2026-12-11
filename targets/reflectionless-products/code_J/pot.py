"""Constructor J, scratch numerics for O2 (evidence only).

For the finite-level minimisers of qmin.py, report
  P_atom = max over atoms p of   sum_{tau != p} c_tau d(q_tau - p)^(-beta),
  P_slab = max over interval particles t of the same sum,
  G_atom = max over atoms p and r of  nu({0 < d(tau - p) <= r}) / r,
  E_H1   = sum_{i != j} c_i c_j d(q_i - q_j)^(-beta)  (punctured energy of one period),
with d the distance on R/Z.  sup_t of the punctured potential bounds the local energy,
so P or E_H1 bounded in the level is evidence for (H1) of the Cantor limit (question O2).
"""
import sys
import numpy as np
from qmin import scheme, build, minimise


def potentials(q, c, kind, b):
    D = np.abs(q[:, None] - q[None, :])
    D = np.minimum(D, 1.0 - D)
    np.fill_diagonal(D, np.inf)
    P = (c[None, :] * D ** (-b)).sum(axis=1)
    G = 0.0
    for i in np.where(kind == 1)[0]:
        order = np.argsort(D[i])[:-1]
        cum = np.cumsum(c[order])
        G = max(G, np.max(cum / D[i, order]))
    return P[kind == 1].max(), P[kind == 0].max(), G, float(c @ P)


if __name__ == "__main__":
    b = float(sys.argv[1])
    theta = float(sys.argv[2])
    Lmax = int(sys.argv[3])
    K = int(sys.argv[4])
    print(f"beta={b} theta={theta} K={K}")
    for L in range(1, Lmax + 1):
        ints, holes = scheme(L, theta)
        s, c, kind = build(ints, holes, K)
        q, gn = minimise(s.copy(), c, b)
        Pa, Ps, G, EH = potentials(q, c, kind, b)
        print(f"L={L} n={len(q)} field={gn:.1e} P_atom={Pa:.4f} P_slab={Ps:.4f} G_atom={G:.4f} "
              f"E_H1={EH:.4f}", flush=True)
