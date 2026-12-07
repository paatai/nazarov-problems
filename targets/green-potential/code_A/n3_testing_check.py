"""N3 (evidence only): testing conditions of constructor_A §6.6 for the Cantor pair on random intervals.

omega = middle-third Cantor measure; atoms of level k < NA, mass (2/9)^k, at the zeros of H omega (sigma) or at the
gap centres (sigma-dot).  For an interval I = [p, q] (and a truncation radius r) computes
  dual    D(I, r) = sum_{z in I} s_z |H(1_{I cap (z-r, z+r)} omega)(z)|^2 / omega(I),
  forward F(I)    = int_I |H(1_I sigma)|^2 domega / sigma(I)          (omega by level-M midpoints),
and the Poisson A2 quantity P(sigma, I) P(omega, I).  H mu(x) = int dmu(t)/(x-t).
Run: OMP_NUM_THREADS=1 python3 n3_testing_check.py [NA] [n_random]
"""
import sys
import numpy as np
from scipy.optimize import brentq
from n2_cantor_pair import H_omega, gaps, level_intervals

D = 34


def pieces(p, q, a=0.0, L=1.0, mass=1.0, depth=0):
    """maximal Cantor intervals [a, a+L] inside [p, q] (to depth D), as (a, L, mass)"""
    if a >= p and a + L <= q:
        return [(a, L, mass)]
    if a + L < p or a > q or depth >= D:
        return []
    return (pieces(p, q, a, L / 3, mass / 2, depth + 1)
            + pieces(p, q, a + 2 * L / 3, L / 3, mass / 2, depth + 1))


def H_piecewise(z, pcs):
    return sum(H_omega(z, a, L, ms) for (a, L, ms) in pcs)


def poisson(I_len, dist, w):
    return np.sum(w * I_len / (I_len ** 2 + dist ** 2))


def main(NA, NR, seed=1):
    rng = np.random.default_rng(seed)
    g = gaps(NA)
    lev = np.array([k for (k, l, r) in g])
    cen = np.array([(l + r) / 2 for (k, l, r) in g])
    zer = np.array([brentq(H_omega, l + (r - l) * 1e-9, r - (r - l) * 1e-9, xtol=1e-15 * (r - l)) for (k, l, r) in g])
    s = (2.0 / 9.0) ** lev
    M = NA + 4
    a_M, L_M = level_intervals(M)
    nodes = a_M + L_M / 2
    wts = np.full(len(nodes), 2.0 ** (-M))

    def interval_list():
        out = [(0.0, 1.0), (-1.0, 2.0), (1 / 3 - 1e-3, 2 / 3 + 1e-3), (0.1, 0.9), (2 / 9, 7 / 9)]
        for _ in range(NR):
            l = rng.integers(0, NA)
            x0 = np.sum(2 * rng.integers(0, 2, size=30) * 3.0 ** -np.arange(1, 31))
            length = 3.0 ** (-l) * rng.uniform(0.05, 3.0)
            p = x0 - length * rng.uniform(0, 1)
            out.append((p, p + length))
        return out

    res = {"zeros": [], "centres": []}
    for (p, q) in interval_list():
        pcs = pieces(p, q)
        om = sum(ms for (_, _, ms) in pcs)
        if om < 1e-12:
            continue
        for name, at in (("zeros", zer), ("centres", cen)):
            inside = (at >= p) & (at <= q)
            if not inside.any():
                continue
            zs, ss = at[inside], s[inside]
            dual = [np.sum(ss * np.array([H_piecewise(z, pcs) for z in zs]) ** 2) / om]
            for r in (3.0 ** -np.arange(1, NA, 2)):
                vals = np.array([H_piecewise(z, pieces(max(p, z - r), min(q, z + r))) for z in zs])
                dual.append(np.sum(ss * vals ** 2) / om)
            xin = (nodes >= p) & (nodes <= q)
            x, wx = nodes[xin], wts[xin]
            Hs = (ss[None, :] / (x[:, None] - zs[None, :])).sum(axis=1)
            fwd = np.sum(wx * Hs ** 2) / ss.sum()
            Ilen = q - p
            d_at = np.maximum(0.0, np.maximum(p - at, at - q))
            d_om = np.maximum(0.0, np.maximum(p - nodes, nodes - q))
            a2 = poisson(Ilen, d_at, s) * poisson(Ilen, d_om, wts)
            res[name].append((p, q, max(dual), dual[0], fwd, a2))
    for name in ("zeros", "centres"):
        arr = np.array([r[2:] for r in res[name]])
        print(f"atoms at {name}: {len(arr)} intervals; max over intervals of")
        print(f"   dual testing (sup over truncations) {arr[:,0].max():.4f}   (untruncated {arr[:,1].max():.4f})")
        print(f"   forward testing {arr[:,2].max():.4f}   Poisson A2 {arr[:,3].max():.4f}")
        worst = res[name][int(np.argmax(arr[:, 0]))]
        print(f"   worst dual interval [{worst[0]:.6g}, {worst[1]:.6g}]")
        if name == "zeros":
            print(f"   [0,1] dual (untruncated) = {res[name][0][3]:.4e}")
        else:
            print(f"   [0,1] dual (untruncated) = {res[name][0][3]:.4f}")


if __name__ == "__main__":
    NA = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    NR = int(sys.argv[2]) if len(sys.argv) > 2 else 150
    main(NA, NR)
