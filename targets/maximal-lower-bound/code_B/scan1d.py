"""Scan ||M chi_E||_p^p / |E| for the hierarchical sets E(m, delta, K) of constructor_B.md,
against the proved bound  (p/(p-1)) (1 + delta + tau_K^(p-1)).
Output: table rows  m delta K  p  ratio  ratio/(p/(p-1))  bound/(p/(p-1))."""
import sys
import time
import numpy as np
from oned import hier_set, level_data, tau_K


def F_on_grid(s, e, xs):
    ts = np.exp(xs)
    return np.array([level_data(s, e, t)[2] if t < 1 else (e - s).sum() for t in ts])


def integrate(xs, F, p, E, t_lo):
    ts = np.exp(xs)
    integrand = p * ts ** p * F
    h = xs[1] - xs[0]
    simp = h / 3 * (integrand[0] + integrand[-1] + 4 * integrand[1:-1:2].sum()
                    + 2 * integrand[2:-1:2].sum())
    return simp + 2 * E * p * t_lo ** (p - 1) / (p - 1)


if __name__ == "__main__":
    ps = (1.5, 2.0, 3.0)
    t_lo = 1e-14
    configs = [(2, d, K) for d in (0.4, 0.2, 0.1) for K in (4, 8, 12, 16, 20)]
    if len(sys.argv) > 1 and sys.argv[1] == "quick":
        configs = [(2, d, K) for d in (0.4, 0.2) for K in (4, 8, 12)]
    for (m, d, K) in configs:
        t0 = time.time()
        s, e = hier_set(m, d, K)
        E = (e - s).sum()
        res = []
        for n_t in (1500, 3000):  # two grids -> quadrature error estimate
            xs = np.linspace(np.log(t_lo), 0.0, 2 * n_t + 1)
            F = F_on_grid(s, e, xs)
            res.append([integrate(xs, F, p, E, t_lo) / E for p in ps])
        tk = tau_K(m, d, K)
        for j, p in enumerate(ps):
            c = p / (p - 1)
            r = res[1][j]
            err = abs(res[1][j] - res[0][j])
            bound = 1 + d + tk ** (p - 1)
            print(f"m={m} delta={d:.2f} K={K:2d} p={p}: ratio={r:.6f} (+-{err:.1e})  "
                  f"ratio/c={r/c:.6f}  bound/c={bound:.6f}  tauK={tk:.4f}", flush=True)
        print(f"   [{time.time()-t0:.1f}s, {len(s)} intervals]", flush=True)
