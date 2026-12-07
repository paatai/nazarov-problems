"""Independent LP checks of P3 (boundary gap) and P4 (interior gap).

(1) kappa-concave densities whose mode lies INSIDE the gap (the NSV/BN 'exceptional' situation).
(2) Hostile test: the proof of P3 uses kappa-concavity only through the upper tail G(x)=mu((x,beta))
    (log G concave for kappa=0). Measures with log-concave G but NON-log-concave (even discontinuous,
    upward-jumping) density must still satisfy P3 if the proof is right.
(3) Control: G not log-concave -> P3 should fail somewhere (shows the LP detects violations).
"""
import numpy as np
from scipy.integrate import quad
from lp_audit import lp_gap, cell_weights, chi

rng = np.random.default_rng(20261207)


def p3_ratio(p, lo, x0, hi, kap, d, N=1500):
    Z = quad(p, lo, hi, limit=400, points=None)[0]
    pn = lambda x: p(x) / Z
    mJ = quad(pn, lo, x0, limit=400)[0]
    edges = np.linspace(lo, x0, N + 1)
    wmax, wmid = cell_weights(pn, edges)
    rhs = d * (x0 - edges[:-1])
    vmax, _ = lp_gap(edges, wmax, d, suffix_rhs=rhs)
    vmid, _ = lp_gap(edges, wmid, d, suffix_rhs=rhs)
    c = chi(mJ, kap, d)
    return vmid / c, vmax / c, mJ


def p4_ratio(p, lo, a, b, hi, kap, d, N=1500):
    Z = quad(p, lo, hi, limit=400)[0]
    pn = lambda x: p(x) / Z
    mJ = quad(pn, a, b, limit=400)[0]
    edges = np.linspace(a, b, N + 1)
    wmax, wmid = cell_weights(pn, edges)
    srhs = d * (b - edges[:-1])
    prhs = d * (edges[1:] - a)
    vmax, _ = lp_gap(edges, wmax, d, suffix_rhs=srhs, prefix_rhs=prhs)
    vmid, _ = lp_gap(edges, wmid, d, suffix_rhs=srhs, prefix_rhs=prhs)
    c = chi(mJ, kap, d)
    return vmid / c, vmax / c, mJ


def kappa_density(kap, mode, slopes):
    """unimodal kappa-concave density on (0,1) with mode inside: q tent (concave for kap>0, convex 'V' for kap<0)."""
    s1, s2 = slopes
    if kap == 0:
        return lambda x: np.exp(-s1 * np.abs(x - mode) ** 2 * 10 - s2 * (x - mode))
    e = (1 - kap) / kap
    if kap > 0:
        return lambda x: np.maximum(np.minimum(1 + s1 * (x - 0) / mode, 1 + s2 * (1 - x) / (1 - mode)), 1e-12) ** e
    return lambda x: (1 + s1 * np.abs(x - mode) + s2 * (x - mode) ** 2) ** e


if __name__ == "__main__":
    print("== (1) kappa-concave, mode inside the gap ==")
    worst3 = worst4 = 0
    for kap in [-2.0, -1.0, -0.5, 0.0, 0.25, 0.5, 0.9]:
        for d in [0.2, 0.5, 0.8]:
            for _ in range(3):
                mode = rng.uniform(0.3, 0.7)
                sl = (rng.uniform(0.5, 6), rng.uniform(0.5, 6)) if kap != 0 else (rng.uniform(0.5, 4), rng.uniform(-3, 3))
                p = kappa_density(kap, mode, sl)
                x0 = rng.uniform(mode + 0.05, 0.98)  # boundary gap (0,x0) contains the mode
                r3 = p3_ratio(p, 0.0, x0, 1.0, kap, d)
                a = rng.uniform(0.02, mode - 0.05); b = rng.uniform(mode + 0.05, 0.98)  # interior gap containing mode
                r4 = p4_ratio(p, 0.0, a, b, 1.0, kap, d)
                worst3 = max(worst3, r3[0]); worst4 = max(worst4, r4[0])
                print(f"kap={kap:5.2f} d={d:.1f} P3 mid/max={r3[0]:.5f}/{r3[1]:.5f} (mu(J)={r3[2]:.3f})"
                      f"  P4 mid/max={r4[0]:.5f}/{r4[1]:.5f} (mu(J)={r4[2]:.3f})")
    print("worst P3 (mid weights):", worst3, " worst P4:", worst4)

    print("== model measure kap=0 (equality case of P3) ==")
    for d in [0.2, 0.5, 0.8]:
        r = p3_ratio(lambda x: np.exp(-x), 0.0, 1.5, 60.0, 0.0, d, N=3000)
        print(f"d={d} ratio mid/max = {r[0]:.6f}/{r[1]:.6f}")

    print("== (2) tail-only class (log G concave, density jumps UP at x1) ==")
    for (r1, r2, x1) in [(1.0, 3.0, 1.0), (0.5, 4.0, 0.7), (1.0, 10.0, 0.3), (2.0, 2.5, 1.0)]:
        def p(x, r1=r1, r2=r2, x1=x1):
            x = np.asarray(x, float)
            Phi = np.where(x < x1, r1 * x, r1 * x1 + r2 * (x - x1))
            dPhi = np.where(x < x1, r1, r2)
            return dPhi * np.exp(-Phi)
        for x0 in [x1 + 0.1, x1 + 0.5, x1 + 1.5]:
            for d in [0.2, 0.5, 0.8]:
                r = p3_ratio(p, 0.0, x0, x1 + 40.0, 0.0, d, N=2000)
                print(f"r1={r1} r2={r2} x1={x1} x0={x0:.2f} d={d}: P3 ratio mid/max={r[0]:.5f}/{r[1]:.5f}")

    print("== (3) control: log G NOT concave (density jumps DOWN at x1) ==")
    for (r1, r2, x1) in [(3.0, 1.0, 1.0), (10.0, 1.0, 0.3), (4.0, 0.5, 0.7)]:
        def p(x, r1=r1, r2=r2, x1=x1):
            x = np.asarray(x, float)
            Phi = np.where(x < x1, r1 * x, r1 * x1 + r2 * (x - x1))
            dPhi = np.where(x < x1, r1, r2)
            return dPhi * np.exp(-Phi)
        for x0 in [x1 + 0.1, x1 + 0.5, x1 + 1.5]:
            for d in [0.2, 0.5, 0.8]:
                r = p3_ratio(p, 0.0, x0, x1 + 60.0, 0.0, d, N=2000)
                print(f"r1={r1} r2={r2} x1={x1} x0={x0:.2f} d={d}: P3 ratio mid/max={r[0]:.5f}/{r[1]:.5f}")
