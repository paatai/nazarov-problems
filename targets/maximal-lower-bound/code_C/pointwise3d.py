r"""Pointwise bounds of Prop. 5.1 of constructor_C.md for the 3D Swiss cheese, with EXACT M_S (ms3d.py).

 (B1) z in an active level-i hole H (i < k):  M_S chi_E(z) <= min(1, D_i + lam_i / d_H(z)),
      d_H(z) = sup-norm distance from z to the boundary of H;     (i = k: M <= 1 = D_k)
 (B2) z outside Q0, X_j = dist(z_j,[0,1]), r = max X_j > 0:
      M_S chi_E(z) <= (D_0 + lam_0 (1 + 1/r)) prod_j (1 + X_j)^{-1}.
Sampling: for each level i, half of the points uniform in the active level-i holes (gives mean M^p over the
holes, a stratified Monte Carlo estimate of int_{holes} M^p), half uniform in the inner part of the holes where
the (B1) bound is < 1 (tests (B1) where it is non-trivial).  Outside: half near Q0, half far.
Also compares int_{Q0} M^p / |E| with the product set E1 x E1 x E1 (E1 = the 1D Swiss cheese with the same
parameters), for which M_S = M chi_E1 (x) M chi_E1 (x) M chi_E1 exactly.
Usage: python3 pointwise3d.py [npts_per_level] [nout] [config-set: small|large]
"""
import sys
import numpy as np
from swiss_nd import build
from ms3d import prefix3, ms_points

rng = np.random.default_rng(5)


def m1d_profile_integral(a, p, nsub=64):
    """int_0^P (M chi_a)^p dx for a 0/1 pixel vector a, by exact pointwise M on a fine grid (midpoint rule)."""
    P = len(a)
    c = np.concatenate([[0.0], np.cumsum(a, dtype=float)])
    xs = (np.arange(P * nsub) + 0.5) / nsub
    g = np.arange(P + 1, dtype=float)
    Fg = c
    i0 = np.minimum(np.floor(xs).astype(int), P - 1)
    Fx = c[i0] + (xs - i0) * (c[i0 + 1] - c[i0])
    best = np.zeros_like(xs)
    for t in range(P + 1):
        left = g[t] < xs
        v = np.where(left, (Fx - Fg[t]) / np.where(left, xs - g[t], 1), (Fg[t] - Fx) / np.where(~left, g[t] - xs, 1))
        best = np.maximum(best, v)
    return float((best ** p).mean() * P)


def run(m, N, nh=200, no=200, p=2.0):
    Sw = build(3, m, N)
    P, k, G = Sw['P'], Sw['k'], Sw['G']
    D, lam = Sw['D'], Sw['lam']
    S = prefix3(Sw['E'])
    lev = Sw['level']
    res = {}
    for i in range(1, k + 1):
        pix = np.argwhere(lev == i)
        Zu = pix[rng.integers(len(pix), size=nh // 2)] + rng.random((nh // 2, 3))
        if i < k:
            margin = lam[i] / (1 - D[i]) * P            # pixels; bound < 1 iff d_H > margin
            corners = np.floor(pix[rng.integers(len(pix), size=nh // 2)] / G[i]) * G[i]
            if 2 * margin < G[i]:
                Zi = corners + margin + rng.random((nh // 2, 3)) * (G[i] - 2 * margin)
            else:
                Zi = np.zeros((0, 3))
        else:
            Zi = np.zeros((0, 3))
        Z = np.vstack([Zu, Zi])
        Mz = ms_points(S, Z)
        c = np.floor(Z / G[i]) * G[i]
        d = np.minimum(Z - c, c + G[i] - Z).min(axis=1) / P
        if i < k:
            bound = np.minimum(1.0, D[i] + lam[i] / d)
            used = np.where(bound < 1, (Mz - D[i]) / (lam[i] / d), -np.inf)
        else:
            bound = np.ones(len(Z))
            used = np.array([-np.inf])
        nu = len(Zu)
        res[i] = dict(ratio=float((Mz / bound).max()), nontriv=int((bound < 1).sum()), npts=len(Z),
                      meanMp=float((Mz[:nu] ** p).mean()), se=float((Mz[:nu] ** p).std() / np.sqrt(nu)),
                      Dp=D[i] ** p, area=float((lev == i).mean()), maxM=float(Mz.max()),
                      used=float(used.max()), maxM_inner=float(Mz[nu:].max()) if len(Zi) else float('nan'))
    pix = np.argwhere(lev == 0)
    Z = pix[rng.integers(len(pix), size=40)] + rng.random((40, 3))
    ME = ms_points(S, Z)
    Z = []
    while len(Z) < no:
        z = rng.uniform(-0.25 * P, 1.25 * P, size=3) if len(Z) < no // 2 else rng.uniform(-3 * P, 4 * P, size=3)
        if not np.all((z >= 0) & (z <= P)):
            Z.append(z)
    Z = np.array(Z)
    Mo = ms_points(S, Z)
    X = np.maximum(0.0, np.maximum(-Z, Z - P)) / P
    r = X.max(axis=1)
    bound = (D[0] + lam[0] * (1 + 1 / r)) / np.prod(1 + X, axis=1)
    out = dict(ratio=float((Mo / bound).max()), nontriv=int((bound < 1).sum()))
    # product comparison: interior ratio of E1^3 = (1D interior ratio)^3
    E1 = build(1, m, N)['E']
    r1 = m1d_profile_integral(E1, p) / E1.sum()
    return Sw, res, out, float(ME.max()), r1


CONFIGS = {'small': [(2, [1, 2, 2]), (3, [1, 2]), (4, [1, 2]), (3, [1, 1, 2])],
           'large': [(2, [1, 8]), (2, [1, 16]), (3, [1, 6]), (2, [1, 4, 4]), (4, [1, 8])]}

if __name__ == '__main__':
    nh = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    no = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    which = sys.argv[3] if len(sys.argv) > 3 else 'small'
    p = 2.0
    for m, N in CONFIGS[which]:
        Sw, res, out, mE, r1 = run(m, N, nh, no, p)
        E = Sw['E'].mean()
        print(f"m={m} N={N} P={Sw['P']} k={Sw['k']} |E|={E:.4f}  (max M on E = {mE:.6f})", flush=True)
        tot_in = E
        for i, r in res.items():
            print(f"   level {i}: max M/bound(B1) = {r['ratio']:.4f} over {r['npts']} pts (bound<1 at {r['nontriv']}); "
                  f"max fraction of error term used = {r['used']:.3f}; max M = {r['maxM']:.4f} "
                  f"(inner pts {r['maxM_inner']:.4f}); mean M^p = {r['meanMp']:.4f} +- {r['se']:.4f} vs D_i^p = {r['Dp']:.4f}")
            tot_in += r['area'] * r['meanMp']
        ideal = E + sum(r['area'] * r['Dp'] for r in res.values())
        print(f"   outside: max M/bound(B2) = {out['ratio']:.4f} (bound<1 at {out['nontriv']}/{no})")
        print(f"   int_Q0 M^p/|E| ~ {tot_in / E:.4f}; ideal (M = D_i on level-i holes) = {ideal / E:.4f}; "
              f"1D Swiss cheese interior ratio = {r1:.4f}; product E1^3 interior ratio = {r1 ** 3:.4f}  (p = {p})",
              flush=True)
