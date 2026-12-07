"""P3 for measures with log-concave upper tail G = exp(-Phi) (Phi convex, piecewise linear) but
non-log-concave (upward-jumping) density; exact cell masses G(a)-G(b); x0 chosen so mu(J) is moderate.
Control: Phi concave (density jumps down) -> violations expected."""
import numpy as np
from lp_audit import lp_gap, chi


def make(r1, r2, x1):
    Phi = lambda x: np.where(x < x1, r1 * x, r1 * x1 + r2 * (x - x1))
    p = lambda x: np.where(x < x1, r1, r2) * np.exp(-Phi(x))
    return Phi, p


def p3_exact(Phi, p, x0, d, x1, N):
    edges = np.linspace(0.0, x0, N + 1)
    G = np.exp(-Phi(edges))
    w = G[:-1] - G[1:]                       # exact cell masses (relaxed sets, uniform in cell)
    a, b = edges[:-1], edges[1:]
    pmax = np.maximum(p(a), p(np.minimum(b, np.where((a < x1) & (b > x1), x1 + 1e-15, b))))
    pmax = np.maximum(pmax, np.where((a < x1) & (b > x1), p(np.array(x1 + 1e-15)), 0))
    wmax = (b - a) * np.maximum(pmax, p(b - 1e-15))
    rhs = d * (x0 - a)
    v, _ = lp_gap(edges, w, d, suffix_rhs=rhs)
    vm, _ = lp_gap(edges, wmax, d, suffix_rhs=rhs)
    mJ = 1 - G[-1]
    return v / chi(mJ, 0.0, d), vm / chi(mJ, 0.0, d), mJ


if __name__ == "__main__":
    for label, params in [("tail log-concave (jump up)", [(1.0, 3.0, 1.0), (0.5, 4.0, 0.7), (1.0, 10.0, 0.3), (0.2, 5.0, 0.5)]),
                          ("control (jump down)", [(3.0, 1.0, 1.0), (10.0, 1.0, 0.3), (4.0, 0.5, 0.7)])]:
        print("==", label, "==")
        worst = 0
        for (r1, r2, x1) in params:
            Phi, p = make(r1, r2, x1)
            for target in [0.3, 0.6, 0.9, 0.97]:
                # solve Phi(x0) = -log(1-target)
                L = -np.log(1 - target)
                x0 = L / r1 if L < r1 * x1 else x1 + (L - r1 * x1) / r2
                for d in [0.2, 0.5, 0.8]:
                    r = [p3_exact(Phi, p, x0, d, x1, N) for N in (1000, 4000)]
                    worst = max(worst, r[1][0])
                    print(f"r1={r1} r2={r2} x1={x1} mu(J)={r[0][2]:.2f} x0={x0:.3f} d={d}: "
                          f"ratio(N=1000)={r[0][0]:.6f} ratio(N=4000)={r[1][0]:.6f} upper(N=4000)={r[1][1]:.6f}")
        print("worst ratio (N=4000, exact masses):", worst)
