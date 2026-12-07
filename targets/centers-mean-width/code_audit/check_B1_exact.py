"""Theorem B1 with closed-form arc integrals (no quadrature): RHS vs exact Steiner point on random multi-scale polytopes."""
import numpy as np
from poly3_audit import Poly3, normalize_e1

rng = np.random.default_rng(20261207)


def rand_poly(nv):
    sc = np.exp(rng.uniform(-3, 3, size=3))
    P = rng.normal(size=(nv, 3)) * sc
    R = np.linalg.qr(rng.normal(size=(3, 3)))[0]
    return P @ R.T


if __name__ == "__main__":
    worst_q = worst_e = 0.0
    for trial in range(200):
        P = normalize_e1(rand_poly(rng.integers(5, 13)))
        K = Poly3(P)
        s, _ = K.steiner()
        worst_q = max(worst_q, abs(K.cross_section_rhs() - s[0]))
        worst_e = max(worst_e, abs(K.cross_section_rhs_exact() - s[0]))
    print("B1 on 200 random multi-scale polytopes: max |RHS_quadrature - s_x| = %.2e, max |RHS_closed_form - s_x| = %.2e"
          % (worst_q, worst_e))
