"""Tail class: positive density p on K with log F and log G concave (F(x)=mu((alpha,x)), G = 1-F) but p not log-concave.
Check the class membership numerically and run the P3 / P4 LPs (exact cell masses from F)."""
import numpy as np
from lp_audit import lp_gap, chi

def make(eps, om, ph, L, rate):
    xs = np.linspace(0, L, 400001)
    p = np.exp(-rate * xs) * (1 + eps * np.sin(om * xs + ph))
    F = np.concatenate([[0], np.cumsum((p[1:] + p[:-1]) / 2 * np.diff(xs))])
    Z = F[-1]; F /= Z; p = p / Z
    return xs, p, F

for (eps, om, ph, L, rate) in [(0.2, 3.0, np.pi, 1.0, 0.0), (0.15, 6.0, 0.0, 3.0, 1.0), (0.1, 12.0, 0.5, 4.0, 2.0)]:
    xs, p, F = make(eps, om, ph, L, rate)
    G = 1 - F
    lF, lG, lp = np.log(F[1:-1]), np.log(G[1:-1]), np.log(p)
    d2 = lambda y: np.diff(y, 2)
    print(f"eps={eps} om={om} rate={rate}: max (log F)''={d2(lF)[100:-100].max():.2e}  max (log G)''={d2(lG)[100:-100].max():.2e}"
          f"  max (log p)''={d2(lp).max():.2e}  (positive => not log-concave)")
    Fi = lambda x: np.interp(x, xs, F)
    for d in [0.2, 0.5, 0.8]:
        worst3 = worst4 = 0
        for x0 in np.linspace(0.1 * L, 0.9 * L, 9):
            e = np.linspace(0, x0, 2001); w = np.diff(Fi(e))
            v, _ = lp_gap(e, w, d, suffix_rhs=d * (x0 - e[:-1]))
            worst3 = max(worst3, v / chi(Fi(x0), 0.0, d))
            # right boundary gap (x0, L): mirror (prefix constraint)
            e = np.linspace(x0, L, 2001); w = np.diff(Fi(e))
            v, _ = lp_gap(e, w, d, prefix_rhs=d * (e[1:] - x0))
            worst3 = max(worst3, v / chi(1 - Fi(x0), 0.0, d))
        for a in np.linspace(0.05 * L, 0.6 * L, 6):
            for b in np.linspace(a + 0.1 * L, 0.95 * L, 5):
                e = np.linspace(a, b, 2001); w = np.diff(Fi(e))
                v, _ = lp_gap(e, w, d, suffix_rhs=d * (b - e[:-1]), prefix_rhs=d * (e[1:] - a))
                worst4 = max(worst4, v / chi(Fi(b) - Fi(a), 0.0, d))
        print(f"   delta={d}: worst P3-type ratio {worst3:.5f}, worst P4 ratio {worst4:.5f}")
