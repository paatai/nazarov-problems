"""Closed form for |{M chi_E > t}| and ||M chi_E||_p^p / |E| for the hierarchical sets
E = E(m, delta, K) of constructor_B.md (Section 3), derived from Claims A and B there.

Notation (ell_0 = 1):  r = 1/(1 + (1-1/m) delta),  rho_j = r^j,  mu_j = m^j,  ell_j = mu_j/rho_j,
tau_0 = 1,  tau_k = rho_{k-1}/(1+delta).

  t in [tau_k, tau_{k-1}), 1<=k<=K:  |{M>t}| = |E|/t + m^{K-k} [ (m-1) min(d_k - s, s) + s ],
                                       s = (rho_{k-1}/t - 1) ell_{k-1},  d_k = delta ell_{k-1};
  t < tau_K:                          |{M>t}| = 2|E|/t - ell_K.

Hence  ratio = p/(p-1) + X  with
  X = (1/m) [ J(0) + J(s*) sum_{i=1}^{K-1} r^{i(p-1)} ] + p tau_K^(p-1)/(p-1) - tau_K^p / rho_K,
  J(a) = int_a^delta p (1+sig)^(-p-1) [ (m-1) min(delta - sig, sig) + sig ] dsig,
  s* = (delta/m) / (1 + (1-1/m) delta).

Part 1 checks the pointwise formula against the exact level-set code (oned.level_data),
part 2 checks the ratio against the direct quadrature of scan1d_out.txt,
part 3 tabulates the ratio for large K and K = infinity.
"""
import numpy as np
from scipy.integrate import quad
from oned import hier_set, level_data


def params(m, delta, K):
    r = 1.0 / (1.0 + (1.0 - 1.0 / m) * delta)
    rho = r ** np.arange(K + 1)
    ell = (float(m) ** np.arange(K + 1)) / rho
    tau = np.empty(K + 1)
    tau[0] = 1.0
    tau[1:] = rho[:-1] / (1.0 + delta)
    return r, rho, ell, tau


def F_closed(m, delta, K, t):
    r, rho, ell, tau = params(m, delta, K)
    E = float(m) ** K
    if t < tau[K]:
        return 2 * E / t - ell[K]
    k = int(np.searchsorted(-tau, -t, side="right"))  # tau[k] <= t < tau[k-1]
    s = (rho[k - 1] / t - 1.0) * ell[k - 1]
    d = delta * ell[k - 1]
    return E / t + float(m) ** (K - k) * ((m - 1) * min(d - s, s) + s)


def J(m, delta, p, a):
    f = lambda sg: p * (1 + sg) ** (-p - 1) * ((m - 1) * min(delta - sg, sg) + sg)
    pts = [delta / 2] if a < delta / 2 else None
    return quad(f, a, delta, points=pts, epsabs=1e-15, epsrel=1e-13, limit=200)[0]


def ratio_closed(m, delta, K, p):
    """||M chi_E||_p^p / |E|; K = np.inf allowed."""
    r = 1.0 / (1.0 + (1.0 - 1.0 / m) * delta)
    sstar = (delta / m) / (1.0 + (1.0 - 1.0 / m) * delta)
    q = r ** (p - 1)
    if np.isinf(K):
        geo, tail = q / (1 - q), 0.0
    else:
        geo = q * (1 - q ** (K - 1)) / (1 - q)
        lr, l1d = np.log(r), np.log1p(delta)
        tail = (p / (p - 1) * np.exp((p - 1) * ((K - 1) * lr - l1d))
                - np.exp(p * ((K - 1) * lr - l1d) - K * lr))
    X = (J(m, delta, p, 0.0) + J(m, delta, p, sstar) * geo) / m + tail
    return p / (p - 1) + X


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    print("Part 1: pointwise |{M>t}|, closed form vs exact level sets (max relative error)")
    for (m, d, K) in [(2, 0.4, 6), (2, 0.1, 10), (3, 0.3, 5), (4, 0.25, 4), (2, 1.0, 8), (5, 0.05, 4)]:
        s, e = hier_set(m, d, K)
        _, _, _, tau = params(m, d, K)
        ts = np.concatenate([rng.uniform(1e-4, 1, 300), tau[1:] * (1 + 1e-9), tau[1:] * (1 - 1e-9),
                             np.exp(rng.uniform(np.log(1e-6), 0, 300))])
        ts = ts[(ts > 0) & (ts < 1)]
        err = max(abs(F_closed(m, d, K, t) - level_data(s, e, t)[2]) / level_data(s, e, t)[2]
                  for t in ts)
        print(f"  m={m} delta={d} K={K}: {len(ts)} values of t, max rel. error {err:.2e}")

    print("\nPart 2: ratio, closed form vs direct quadrature (scan1d_out.txt values)")
    direct = {(16, 1.5): 3.807113, (16, 2.0): 2.324350, (16, 3.0): 1.699396}
    try:
        for line in open("scan1d_out.txt"):
            if line.startswith("m=2 delta=0.40"):
                K = int(line.split("K=")[1].split()[0])
                p = float(line.split(" p=")[1].split(":")[0])
                direct[(K, p)] = float(line.split("ratio=")[1].split()[0])
    except FileNotFoundError:
        pass
    for (K, p), v in sorted(direct.items()):
        print(f"  m=2 delta=0.4 K={K:2d} p={p}: direct {v:.6f}   closed {ratio_closed(2, 0.4, K, p):.6f}")

    print("\nPart 3: ratio / (p/(p-1)) for the hierarchical sets")
    for p in (1.2, 1.5, 2.0, 3.0, 6.0):
        c = p / (p - 1)
        print(f"  p={p}")
        for m in (2, 3):
            for d in (0.4, 0.1, 0.01, 0.001):
                row = []
                for K in (10, 100, 1000, 10 ** 4, 10 ** 5, np.inf):
                    row.append(ratio_closed(m, d, K, p) / c)
                cells = " ".join(f"{x:.6f}" for x in row)
                print(f"    m={m} delta={d:<6}: K=10,1e2,1e3,1e4,1e5,inf -> {cells}"
                      f"   (proved bound K=inf: {1 + d:.6f})")
