# Curated by Paata Ivanisvili
"""Lemmas 4.1 - 4.4 of the report for weights rho^(d-2) with rho concave (floating point, evidence only).
Random concave piecewise linear functions on [0,1]; grid of midpoints.  Printed: maxima of
  L1 = Var(s)/E(s)                        (bound D_d),
  L2 = |Cov(s,L)|/E(L), L >= 0 concave    (bound D_d),
  L3 = Var(S)/E(S), S concave in [0,1]    (bound 1/3),
  L4i = (Var g - Var b)/(2 E(g-b)), L4ii = (Var a - Var g)/(2 E(a-g)), g the chord of a   (bounds D_d),
  P1 = J(a) - max_q J(a_qq), J = Var - 2 D_d E   (step (ii.1): bound 0)."""
import numpy as np
from check_1d import D, s, G

rng = np.random.default_rng(5)


def concave():                          # minimum of a few affine functions with values in [0,1] at the end points
    k = rng.integers(1, 6); e = rng.random((k, 2)) ** rng.choice([0.3, 1, 3], size=(k, 2))
    if rng.random() < 0.3: e = np.vstack([e * 5, [1, 1], [0, 8]])[:, ::rng.choice([1, -1])]
    f = np.minimum(1, (e[:, :1] * (1 - s) + e[:, 1:] * s).min(0)); return f


def ends(f): return 1.5 * f[0] - 0.5 * f[1], 1.5 * f[-1] - 0.5 * f[-2]


if __name__ == '__main__':
    for d in [2, 3, 4, 6, 10]:
        Dd = D(d)[0]; m = np.zeros(5); p1 = -1.0
        for it in range(20000):
            w = concave() ** (d - 2); w /= w.sum(); E = lambda f: w @ f; V = lambda f: w @ (f * f) - (w @ f) ** 2
            m[0] = max(m[0], V(s) / E(s), V(s) / E(1 - s))
            L = concave(); m[1] = max(m[1], abs(E(s * L) - E(s) * E(L)) / E(L)); m[2] = max(m[2], V(L) / E(L))
            a = concave(); a0, a1 = ends(a); g = (1 - s) * a0 + s * a1
            b = np.maximum(0, (np.outer(rng.random(3), g) - np.outer(rng.random(3) * .5, 1 - 0 * s)).max(0)); b = np.maximum(b, g + rng.random() * np.minimum(0, -4 * s * (1 - s)))
            b = np.minimum(b, g)
            if E(g - b) > 1e-6 and (np.diff(b, 2) > -1e-12).all(): m[3] = max(m[3], abs(V(g) - V(b)) / (2 * E(g - b)))
            if E(a - g) > 1e-6: m[4] = max(m[4], (V(a) - V(g)) / (2 * E(a - g)))
            if it < 1500:
                J = lambda f: V(f) - 2 * Dd * E(f); best = J(g)
                for i in range(100, G, 100):
                    q = s[i]; h = np.where(s <= q, a0 + (a[i] - a0) * s / q, a1 + (a[i] - a1) * (1 - s) / (1 - q)); best = max(best, J(h))
                p1 = max(p1, J(a) - best)
        print(f"d={d}: D_d={Dd:.5f}  L1={m[0]:.5f}  L2={m[1]:.5f}  L3={m[2]:.5f} (1/3)  L4i={m[3]:.5f}  L4ii={m[4]:.5f}  P1={p1:.1e}", flush=True)
