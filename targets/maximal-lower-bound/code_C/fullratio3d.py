r"""Monte Carlo estimate of ||M_S chi_E||_p^p / |E| for the 3D Swiss cheese (exact M_S at each sample point).

Inside Q0: |E| + sum_i |level-i holes| * mean(M^p over level-i holes)  (stratified, uniform within each level).
Outside Q0: importance sampling with the product density rho(z) = prod_j (1 + dist(z_j,[0,1]))^{-q} / Z_q,
            q = 1.5 (finite variance for p > 1.25), Z_q = 1 + 2/(q-1); points of Q0 are discarded.
Reference values: far-field model |E|^{p-1} K_{3,p}, K_{n,p} = ((p+1)/(p-1))^n - 1 (the outside integral of
(|E| W)^p); the product set E1^3 has ratio (1D ratio)^3 exactly.
Usage: python3 fullratio3d.py [n_in_per_level] [n_out]
"""
import sys
import numpy as np
from swiss_nd import build
from ms3d import prefix3, ms_points
from pointwise3d import m1d_profile_integral

rng = np.random.default_rng(23)
PS = [1.5, 2.0, 3.0]


def sample_out(nout, q=1.5):
    Zq = 1 + 2 / (q - 1)
    Z, dens = [], []
    while len(Z) < nout:
        z = np.empty(3)
        d = 1.0
        for j in range(3):
            if rng.random() < 1 / Zq:
                z[j] = rng.random()
                s = 0.0
            else:
                s = rng.random() ** (-1 / (q - 1)) - 1
                z[j] = -s if rng.random() < 0.5 else 1 + s
            d *= (1 + s) ** (-q) / Zq
        if np.all((z >= 0) & (z <= 1)):
            continue
        Z.append(z)
        dens.append(d)
    return np.array(Z), np.array(dens), Zq


def m1d_outside_integral(a, p, smax=2000.0, n=4000):
    """int over R minus [0,1] of (M chi_E1)^p for the 1D set (pixel vector a), by log-spaced quadrature."""
    P = len(a)
    c = np.concatenate([[0.0], np.cumsum(a, dtype=float)])
    s = np.exp(np.linspace(np.log(1e-6), np.log(smax), n))
    tot = 0.0
    for side in (0, 1):
        vals = []
        for si in s:
            x = -si * P if side == 0 else P + si * P
            g = np.arange(P + 1, dtype=float)
            if side == 0:
                v = (c[1:] - 0.0) / (g[1:] - x)
            else:
                v = (c[-1] - c[:-1]) / (x - g[:-1])
            vals.append(v.max() ** p)
        vals = np.array(vals)
        tot += np.trapezoid(vals, s) + vals[-1] * smax / (p - 1)   # tail ~ (const/s)^p
    return tot


def run(m, N, nin, nout):
    Sw = build(3, m, N)
    P, k = Sw['P'], Sw['k']
    S = prefix3(Sw['E'])
    lev = Sw['level']
    E = Sw['E'].mean()
    inside = {p: E for p in PS}
    se_in = {p: 0.0 for p in PS}
    for i in range(1, k + 1):
        pix = np.argwhere(lev == i)
        Z = pix[rng.integers(len(pix), size=nin)] + rng.random((nin, 3))
        Mz = ms_points(S, Z)
        a = (lev == i).mean()
        for p in PS:
            inside[p] += a * (Mz ** p).mean()
            se_in[p] += (a * (Mz ** p).std() / np.sqrt(nin)) ** 2
    Zu, dens, _ = sample_out(nout)
    Mo = ms_points(S, Zu * P)
    out, se_out = {}, {}
    for p in PS:
        w = Mo ** p / dens
        out[p] = w.sum() / nout          # discarded Q0 samples: integrand set to 0 there (correct normalization below)
        se_out[p] = w.std() / np.sqrt(nout)
    # correction: we conditioned on z outside Q0; P(outside) = 1 - (1/Zq)^3
    pout = 1 - (1 / (1 + 2 / 0.5)) ** 3
    for p in PS:
        out[p] *= pout
        se_out[p] *= pout
    E1 = build(1, m, N)['E']
    res = []
    for p in PS:
        r1 = (m1d_profile_integral(E1, p) + m1d_outside_integral(E1, p) * len(E1)) / E1.sum()
        K3 = ((p + 1) / (p - 1)) ** 3 - 1
        res.append((p, inside[p] / E, np.sqrt(se_in[p]) / E, out[p] / E, se_out[p] / E,
                    E ** (p - 1) * K3, r1, r1 ** 3))
    return Sw, E, res


if __name__ == '__main__':
    nin = int(sys.argv[1]) if len(sys.argv) > 1 else 150
    nout = int(sys.argv[2]) if len(sys.argv) > 2 else 400
    for m, N in [(2, [1, 8]), (3, [1, 6]), (4, [1, 8]), (2, [1, 4, 4])]:
        Sw, E, res = run(m, N, nin, nout)
        print(f"m={m} N={N} P={Sw['P']} k={Sw['k']} |E|={E:.4f}", flush=True)
        for (p, rin, sein, rout, seout, ff, r1, r1c) in res:
            print(f"   p={p}: inside {rin:.3f}+-{sein:.3f}, outside {rout:.3f}+-{seout:.3f} "
                  f"(far-field model |E|^(p-1)K_3p = {ff:.3f}); total {rin + rout:.3f}; "
                  f"p/(p-1) = {p / (p - 1):.3f}; 1D Swiss ratio {r1:.3f}; product E1^3 ratio {r1c:.3f}", flush=True)
