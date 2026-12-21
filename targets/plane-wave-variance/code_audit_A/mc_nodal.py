#!/usr/bin/env python3
"""Small Monte Carlo of N(R) for the random plane wave (sanity checks only, not a proof).

F(x) = M^{-1/2} sum_m (a_m cos(lam_m.x) + b_m sin(lam_m.x)), lam_m = (cos psi_m, sin psi_m), psi_m = pi(m+1/2)/M,
a, b i.i.d. N(0,1).  Its covariance is (1/M) sum_m cos(lam_m.(x-y)), which differs from J_0(|x-y|) by the trapezoid
error 2 sum_{q>=1} (-1)^{qM} J_{2qM}(r)cos(2qM theta); this is checked below to be negligible on the sampling window.

Nodal components are counted on an h-grid as adjacent (positive domain, negative domain) pairs, with 4-connected
positive and 8-connected negative domains: in the plane two nodal domains share at most one nodal component (the
Jordan-curve argument of Lemma P6(b)).  A component counts towards N(R) when all its interface midpoints lie in D(R).

Reported: N(R)/R^2 (Bogomolny-Schmit/numerics predict about 0.0147 for covariance J_0), the Faber-Krahn bound
N(R) <= R^2/j_{0,1}^2 (Lemma P6/P3), Z_grid against the Rice value 1.414 R^2 and the Lemma G bound, N(R) - N(R-1)
against R^{3/2} (Lemma B), large-component counts against Z_grid/(L/2) (Lemma 3'), and a rough variance growth.
Run: OMP_NUM_THREADS=2 nice -n 10 python3 mc_nodal.py
"""
import time

import numpy as np
from scipy import ndimage, special

H = 0.1
M = 256
PSI = np.pi * (np.arange(M) + 0.5) / M
LAM1, LAM2 = np.cos(PSI), np.sin(PSI)
J01 = special.jn_zeros(0, 1)[0]


def covariance_error(rmax):
    r = np.linspace(0.0, rmax, 4001)
    worst = 0.0
    for th in np.linspace(0.0, np.pi, 13):
        approx = np.cos(np.outer(r, np.cos(PSI - th))).mean(axis=1)
        worst = max(worst, np.abs(approx - special.j0(r)).max())
    return worst


def sample_field(rng, xs):
    a = rng.standard_normal(M)
    b = rng.standard_normal(M)
    p1 = np.outer(xs, LAM1)
    p2 = np.outer(xs, LAM2)
    c1, s1, c2, s2 = np.cos(p1), np.sin(p1), np.cos(p2), np.sin(p2)
    return ((c1 * a + s1 * b) @ c2.T + (c1 * b - s1 * a) @ s2.T) / np.sqrt(M)


def nodal_pairs(F, xs):
    """Return per-component (max interface radius, x-extent, y-extent) for all adjacent (+,-) domain pairs."""
    pos = F > 0
    lp, _ = ndimage.label(pos, structure=[[0, 1, 0], [1, 1, 1], [0, 1, 0]])
    ln, nn = ndimage.label(~pos, structure=np.ones((3, 3), dtype=int))
    keys, rad, xm, ym = [], [], [], []
    for axis in (0, 1):
        A = pos[:-1, :] if axis == 0 else pos[:, :-1]
        B = pos[1:, :] if axis == 0 else pos[:, 1:]
        mask = A != B
        i, j = np.nonzero(mask)
        i2, j2 = (i + 1, j) if axis == 0 else (i, j + 1)
        p_is_first = pos[i, j]
        lab_p = np.where(p_is_first, lp[i, j], lp[i2, j2])
        lab_n = np.where(p_is_first, ln[i2, j2], ln[i, j])
        keys.append(lab_p.astype(np.int64) * (nn + 1) + lab_n)
        x = 0.5 * (xs[i] + xs[i2])
        y = 0.5 * (xs[j] + xs[j2])
        xm.append(x)
        ym.append(y)
        rad.append(np.hypot(x, y))
    keys, rad, xm, ym = map(np.concatenate, (keys, rad, xm, ym))
    uk, inv = np.unique(keys, return_inverse=True)
    rmax = np.full(len(uk), -np.inf)
    np.maximum.at(rmax, inv, rad)
    stats = {}
    for name, v in (("x", xm), ("y", ym)):
        lo = np.full(len(uk), np.inf)
        hi = np.full(len(uk), -np.inf)
        np.minimum.at(lo, inv, v)
        np.maximum.at(hi, inv, v)
        stats[name] = hi - lo
    return rmax, stats["x"], stats["y"]


def grid_zeros(F, xs, R, W):
    """Sign changes of F along the lines x1 = k and x2 = k (|k| < R), between consecutive grid points inside D(R)."""
    Z = 0
    for k in range(-int(np.ceil(R)) + 1, int(np.ceil(R))):
        if abs(k) >= R:
            continue
        idx = int(round((k + W) / H))
        inside = np.hypot(xs, k) < R
        ok = inside[:-1] & inside[1:]
        for line in (F[idx, :], F[:, idx]):
            Z += int(np.count_nonzero((np.sign(line[:-1]) != np.sign(line[1:])) & ok))
    return Z


def run(R, nsamp, seed):
    W = int(R) + 2
    n = int(round(2 * W / H)) + 1
    xs = -W + H * np.arange(n)
    rng = np.random.default_rng(seed)
    N, Nm1, Zg, big_ok, layer = [], [], [], True, []
    L = R ** (2.0 / 3.0)  # Lemma 3' with m = 1 (L >= 4 for R >= 8); max(dx, dy) >= L/sqrt2 over-counts diam >= L
    worst_large_ratio = 0.0
    for _ in range(nsamp):
        F = sample_field(rng, xs)
        rmax, dx, dy = nodal_pairs(F, xs)
        inR = rmax < R
        N.append(int(np.count_nonzero(inR)))
        Nm1.append(int(np.count_nonzero(rmax < R - 1)))
        Z = grid_zeros(F, xs, R, W)
        Zg.append(Z)
        diam_lb = np.maximum(dx, dy)[inR]
        n_large = int(np.count_nonzero(diam_lb >= L / np.sqrt(2)))
        if L >= 4:
            ratio = n_large / max(Z / (L / 2), 1e-9)
            worst_large_ratio = max(worst_large_ratio, ratio)
            big_ok &= n_large <= Z / (L / 2) + 1e-9
        layer.append(N[-1] - Nm1[-1])
    N, Nm1, Zg, layer = map(np.array, (N, Nm1, Zg, layer))
    return dict(R=R, n=nsamp, N=N, Zg=Zg, layer=layer, big_ok=big_ok, L=L, worst_large=worst_large_ratio)


def main():
    t0 = time.time()
    print("=== mc_nodal.py: RPW Monte Carlo, grid h = %.2f, M = %d directions" % (H, M))
    err = covariance_error(2 * np.sqrt(2) * 82)
    print("max |trapezoid covariance - J0(r)| for r <= %.0f: %.2e" % (2 * np.sqrt(2) * 82, err))
    assert err < 1e-10
    ok = True
    results = []
    plan = [(10, 4000, 1), (20, 2000, 2), (40, 1000, 3), (80, 400, 4)]
    for R, ns, seed in plan:
        res = run(R, ns, seed)
        results.append(res)
        N, Zg, layer = res["N"], res["Zg"], res["layer"]
        fk = R * R / J01 ** 2
        lemmaG = (4 * R + 2) * (758 * R + 1.45 * np.log(2 * 10.0))
        mean, var = N.mean(), N.var(ddof=1)
        boot = np.random.default_rng(99).choice(N, size=(400, len(N)), replace=True).var(axis=1, ddof=1)
        print("R=%3d n=%4d  E N/R^2=%.4f  N/R^2 range [%.4f, %.4f]  FK bound N/R^2<=%.4f  Var N=%.1f (boot sd %.1f)"
              % (R, ns, mean / R ** 2, N.min() / R ** 2, N.max() / R ** 2, fk / R ** 2, var, boot.std()))
        print("        E Z_grid/R^2=%.3f (Rice 1.414)  max Z_grid/LemmaG bound=%.2e  max (N(R)-N(R-1))/R^1.5=%.3f  "
              "Lemma3' L=%.2f worst n_large/(Z/(L/2))=%.3f ok=%s"
              % (Zg.mean() / R ** 2, Zg.max() / lemmaG, layer.max() / R ** 1.5, res["L"], res["worst_large"],
                 res["big_ok"]))
        ok &= bool(N.max() <= fk) and bool(Zg.max() <= lemmaG) and res["big_ok"]
    print("rough variance growth exponents (log Var ratio / log R ratio):")
    for a, b in zip(results[:-1], results[1:]):
        va, vb = a["N"].var(ddof=1), b["N"].var(ddof=1)
        print("   R %d -> %d: %.2f" % (a["R"], b["R"], np.log(vb / va) / np.log(b["R"] / a["R"])))
    print("elapsed %.0f s" % (time.time() - t0))
    print("ALL OK" if ok else "SOME CHECK FAILED")


if __name__ == "__main__":
    main()
