"""Recompute the numbers of Section 6 from the text files in configs/.

For each configuration, 1-separation (or Delta-separation) is checked and int_{-1/2}^{1/2}|f| is recomputed by
core.l1norm_graded: Gauss-Legendre on panels graded geometrically toward every local minimum of |f|^2, with 10 and
with 20 nodes per panel; the difference is printed as an error estimate.  Values of rho and of int|f| at explicit
configurations are upper bounds for C_N(Delta) and L_N(Delta), so they are rounded UP in the last digit shown
(column "up", computed from value + max(error, 1e-12)).  Ratios, differences and ||D_N||_1 are rounded to nearest.

usage: OMP_NUM_THREADS=1 python3 -u verify_tables.py > verify_tables.txt
"""
import glob
import os
from decimal import ROUND_CEILING, Decimal

import numpy as np
from scipy.optimize import minimize_scalar

from check_constants import L, dilated
from core import breakpoints, l1norm_graded, mps_sum

HERE = os.path.dirname(os.path.abspath(__file__))
MPS_N = [8, 16, 24, 32, 48, 64, 96, 128]
LW_N = [8, 16, 32, 64, 128, 256]
DELTAS = [1.00, 1.25, 1.50, 1.65, 1.75, 1.85, 1.95, 1.96, 1.97, 1.98, 1.99, 2.00, 2.10, 2.50, 3.00, 3.90, 4.00]


def load(name):
    d = np.loadtxt(os.path.join(HERE, "configs", name), ndmin=2)
    lam = d[:, 0]
    a = d[:, 1] + 1j * d[:, 2] if d.shape[1] == 3 else np.ones(len(lam), complex)
    assert np.all(np.diff(lam) > 0)
    return lam, a


def exact_gaps(name):
    with open(os.path.join(HERE, "configs", name)) as fh:
        lam = [Decimal(s.split()[0]) for s in fh if s.strip() and not s.startswith("#")]
    g = [y - x for x, y in zip(lam, lam[1:])]
    return min(g), max(g)


def l1(lam, a):
    bps = breakpoints(lam, a)
    v20 = l1norm_graded(lam, a, nodes=20, bps=bps)
    v10 = l1norm_graded(lam, a, nodes=10, bps=bps)
    return v20, abs(v20 - v10)


def up(v, err, digits=5):
    q = Decimal(1).scaleb(-digits)
    return str(Decimal(repr(v + max(err, 1e-12))).quantize(q, rounding=ROUND_CEILING))


def unimodal(g):
    k = int(np.argmax(g))
    return bool(np.all(np.diff(g[: k + 1]) >= -1e-9) and np.all(np.diff(g[k:]) <= 1e-9)), k


if __name__ == "__main__":
    print("Table 1: rho(Lambda, a) for the best configurations found (Delta = 1)")
    print("   N   rho_best          (err)    up        rho_int           (err)    up        ratio  min_gap max_gap"
          "  unimodal argmax_gap/N  phase_spread  argmax_j|a_j|/N")
    rint = {}
    for N in MPS_N:
        lam, a = load(f"mps_N{N}.txt")
        g = np.diff(lam)
        assert g.min() >= 1 - 1e-12 and len(lam) == N
        vb, eb = l1(lam, a)
        rb, eb = vb / mps_sum(a), eb / mps_sum(a)
        li, ai = load(f"int_N{N}.txt")
        assert np.allclose(li, np.arange(N))
        vi, ei = l1(li, ai)
        ri, ei = vi / mps_sum(ai), ei / mps_sum(ai)
        rint[N] = ri
        u, k = unimodal(g)
        c = a[np.argmax(np.abs(a))] / np.abs(a).max()
        spread = np.max(np.abs(np.angle(a / c)))
        ka = int(np.argmax(np.arange(1, N + 1) * np.abs(a)))
        print(f"{N:4d}   {rb:.12f}  {eb:.0e}  {up(rb, eb)}   {ri:.12f}  {ei:.0e}  {up(ri, ei)}   {rb / ri:.3f}  "
              f"{g.min():.3f}   {g.max():.3f}    {u!s:5}    {(k + 1) / N:.2f}          {spread:.1e}       "
              f"{(ka + 1) / N:.2f}", flush=True)

    print()
    print("Table 2: Littlewood case a = 1 (Delta = 1).  The dilation {0, g, ..., (N-1)g} is evaluated at the best step g")
    print("rounded to 3 decimals (closed form of |D_N| with panels at its zeros, and l1norm_graded as a check).")
    print("   N   best_found        (err)    up        g      dilation          (check)  up        ||D_N||_1  "
          "best-(2/pi^2)logN  min_gap max_gap  interior_gaps(drop N/8 each end)")
    for N in LW_N:
        lam, a = load(f"lw_N{N}.txt")
        g = np.diff(lam)
        assert g.min() >= 1 - 1e-12 and len(lam) == N
        v, e = l1(lam, a)
        gs = np.arange(1.0, 2.0, 0.005)
        k = int(np.argmin([dilated(N, s) for s in gs]))
        res = minimize_scalar(lambda s: dilated(N, s), bounds=(gs[max(k - 1, 0)], gs[min(k + 1, len(gs) - 1)]),
                              method="bounded", options={"xatol": 1e-7})
        gd = round(float(res.x), 3)
        vd = dilated(N, gd)
        vd2, _ = l1(gd * np.arange(N, dtype=float), np.ones(N, complex))
        m = max(N // 8, 1)
        gi = g[m:len(g) - m] if len(g) > 2 * m else g
        print(f"{N:4d}   {v:.12f}  {e:.0e}  {up(v, e)}   {gd:.3f}  {vd:.12f}  {abs(vd - vd2):.0e}  "
              f"{up(vd, abs(vd - vd2))}   {L(N):.5f}    {v - 2 / np.pi**2 * np.log(N):.3f}              "
              f"{g.min():.3f}   {g.max():.3f}    [{gi.min():.3f}, {gi.max():.3f}]", flush=True)

    print()
    print("Section 6.3: N = 32.  For each Delta, the smallest rho over all stored configurations that are")
    print("Delta-separated (configs/mps_N32.txt and configs/delta_N32_D*.txt); the gaps are computed exactly from the")
    print("decimal frequencies in the files.")
    cfgs = []
    for name in ["mps_N32.txt"] + sorted(os.path.basename(p) for p in glob.glob(os.path.join(HERE, "configs",
                                                                                            "delta_N32_D*.txt"))):
        lam, a = load(name)
        v, e = l1(lam, a)
        gmin, gmax = exact_gaps(name)
        cfgs.append((name, gmin, gmax, v / mps_sum(a), e / mps_sum(a)))
        print(f"  {name:22s} gaps [{gmin}, {gmax}]  rho {cfgs[-1][3]:.12f}  (err {cfgs[-1][4]:.0e})", flush=True)
    for D in DELTAS:
        ok = [c for c in cfgs if c[1] >= Decimal(f"{D:.2f}")]
        name, gmin, gmax, r, e = min(ok, key=lambda c: c[3])
        print(f"  Delta={D:.2f}: C_32(Delta) <= {r:.12f}  up {up(r, e)}   from {name}, gaps [{gmin:.3f}, {gmax:.3f}]")

    print()
    print("Section 6.5: two-block sets Lambda_{N/2}^{1/2}, best coefficients found (configs/twoblock_N*.txt).")
    for N in [16, 32, 64, 128]:
        p = os.path.join(HERE, "configs", f"twoblock_N{N}.txt")
        if not os.path.exists(p):
            continue
        lam, a = load(os.path.basename(p))
        assert np.diff(lam).min() >= 1 - 1e-12
        v, e = l1(lam, a)
        r = v / mps_sum(a)
        print(f"  N={N:4d}: rho {r:.12f}  (err {e / mps_sum(a):.0e})  integers {rint[N]:.12f}  "
              f"r_N {r / rint[N]:.6f}  r_N up {up(r / rint[N], e / mps_sum(a), 4)}")
