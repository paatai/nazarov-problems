"""Independent spot check (paper audit 2): E_k of the cusp u(x) = |x - 1/2|^{2 alpha} on [0,1].

Evidence only. Discretized minimax by linear programming (HiGHS), Chebyshev basis T_j(2x-1), grid = 6001
uniform points plus points clustered geometrically at 1/2 (the discretized error is a lower bound for
E_k, and the refinement near the cusp makes it essentially exact). Prints k^{2 alpha} E_k(u), which
Proposition C(a) asserts to be bounded above and below. For alpha = 1/2 the limit is
(1/2) * Bernstein's constant 0.28017 = 0.14008 (E_k(|t|;[-1,1]) ~ 0.28017/k, and u = |t|/2).
Also checks the identity Delta^2_h f0(1/2-h) = 2 c h^{2 alpha} used in the lower bound.
"""
import numpy as np
from scipy.optimize import linprog
from numpy.polynomial import chebyshev as Ch


def grid():
    g = np.linspace(0, 1, 6001)
    d = np.geomspace(1e-9, 0.5, 600)
    return np.unique(np.concatenate([g, 0.5 + d, 0.5 - d, [0.5]]))


def Ek(fvals, x, k):
    t = 2 * x - 1
    V = Ch.chebvander(t, k)                    # len(x) x (k+1)
    m = V.shape[1]
    # variables: c_0..c_k, e ; minimize e s.t. |f - V c| <= e
    cobj = np.zeros(m + 1); cobj[-1] = 1
    A = np.vstack([np.hstack([V, -np.ones((len(x), 1))]), np.hstack([-V, -np.ones((len(x), 1))])])
    b = np.concatenate([fvals, -fvals])
    res = linprog(cobj, A_ub=A, b_ub=b, bounds=[(None, None)] * m + [(0, None)], method="highs")
    return res.x[-1]


if __name__ == "__main__":
    x = grid()
    for alpha in [0.25, 0.5, 0.75, 0.9]:
        u = np.abs(x - 0.5) ** (2 * alpha)
        row = []
        for k in [1, 2, 4, 8, 16, 32, 48, 64, 96]:
            e = Ek(u, x, k)
            row.append(f"k={k}:{k ** (2 * alpha) * e:.4f}")
        print(f"alpha={alpha}: k^(2a) E_k(u) ->", "  ".join(row))
    c, alpha = 0.3, 0.4
    f0 = lambda y: 0.5 + c * np.abs(y - 0.5) ** (2 * alpha)
    for h in [0.25, 0.1, 1e-3]:
        print(f"second difference check h={h}: {f0(0.5 + h) - 2 * f0(0.5) + f0(0.5 - h):.6e} vs 2ch^(2a) = {2 * c * h ** (2 * alpha):.6e}")
