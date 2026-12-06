"""Recompute every number in the tables of Section 6 from the text files in configs/.

For each configuration: 1-separation is checked, rho = int_{-1/2}^{1/2}|f| / sum_j |a_j|/j is recomputed with
composite Gauss-Legendre quadrature (core.l1norm_acc) at two resolutions, and the gap profile is summarised.

usage: OMP_NUM_THREADS=1 python3 -u verify_tables.py > verify_tables.txt
"""
import os

import numpy as np
from scipy.optimize import minimize_scalar

from check_constants import L, dilated
from core import l1norm_acc, mps_sum

HERE = os.path.dirname(os.path.abspath(__file__))
MPS_N = [8, 16, 24, 32, 48, 64, 96, 128]
LW_N = [8, 16, 32, 64, 128, 256]


def load(name):
    d = np.loadtxt(os.path.join(HERE, "configs", name), ndmin=2)
    lam = d[:, 0]
    a = d[:, 1] + 1j * d[:, 2] if d.shape[1] == 3 else np.ones(len(lam), complex)
    assert np.all(np.diff(lam) > 0)
    return lam, a


def unimodal(g):
    k = int(np.argmax(g))
    return bool(np.all(np.diff(g[: k + 1]) >= -1e-9) and np.all(np.diff(g[k:]) <= 1e-9)), k


def rho(lam, a):
    r8 = l1norm_acc(lam, a, per_unit=8) / mps_sum(a)
    r16 = l1norm_acc(lam, a, per_unit=16) / mps_sum(a)
    return r16, abs(r16 - r8)


if __name__ == "__main__":
    print("Table 1: rho(Lambda, a) for the best configurations found (Delta = 1)")
    print("   N   rho_best   (+-)      rho_int   (+-)      ratio   min_gap  max_gap  gaps_unimodal  argmax_gap/N"
          "  phase_spread  argmax_j|a_j|/N")
    for N in MPS_N:
        lam, a = load(f"mps_N{N}.txt")
        g = np.diff(lam)
        assert g.min() >= 1 - 1e-12 and len(lam) == N
        rb, eb = rho(lam, a)
        li, ai = load(f"int_N{N}.txt")
        assert np.allclose(li, np.arange(N))
        ri, ei = rho(li, ai)
        u, k = unimodal(g)
        c = a[np.argmax(np.abs(a))] / np.abs(a).max()
        spread = np.max(np.abs(np.angle(a / c)))
        ka = int(np.argmax(np.arange(1, N + 1) * np.abs(a)))
        print(f"{N:4d}   {rb:.5f}  {eb:.0e}   {ri:.5f}  {ei:.0e}   {rb/ri:.4f}  {g.min():.3f}    {g.max():.3f}    "
              f"{u!s:5}          {(k + 1) / N:.2f}          {spread:.1e}       {(ka + 1) / N:.2f}", flush=True)

    print()
    print("Table 2: Littlewood case a = 1 (Delta = 1)")
    print("   N   best_found  (+-)    best_dilation (step)   ||D_N||_1   best-(2/pi^2)logN  min_gap  max_gap  unimodal")
    for N in LW_N:
        lam, a = load(f"lw_N{N}.txt")
        g = np.diff(lam)
        assert g.min() >= 1 - 1e-12 and len(lam) == N
        v16 = l1norm_acc(lam, a, per_unit=16)
        v8 = l1norm_acc(lam, a, per_unit=8)
        gs = np.arange(1.0, 2.0, 0.005)
        k = int(np.argmin([dilated(N, s) for s in gs]))
        res = minimize_scalar(lambda s: dilated(N, s), bounds=(gs[max(k - 1, 0)], gs[min(k + 1, len(gs) - 1)]),
                              method="bounded", options={"xatol": 1e-7})
        u, _ = unimodal(g)
        print(f"{N:4d}   {v16:.5f}   {abs(v16 - v8):.0e}   {res.fun:.5f} ({res.x:.4f})      {L(N):.5f}     "
              f"{v16 - 2 / np.pi**2 * np.log(N):.4f}            {g.min():.3f}    {g.max():.3f}    {u}", flush=True)
