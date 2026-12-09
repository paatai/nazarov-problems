"""Hostile audit A, item 7: independent re-evaluation (evidence only) of the stored optimisers of constructor A, and a
consistency test of Theorem A1 in its per-function form.

Per-function A1: for f(0) = 0 with R_beta = ||f||_1 / ||Re(e^{i beta} f)||_1, the proof of A1 gives, for every beta,
   mu_f(e^{-i beta} Sigma_eps)/||f|| >= (1 - (2R_beta - 1)c)/(2R_beta(1 - c))  (eps <= pi/2),   >= 1/(2 R_beta) (eps = pi/2).
A violation would falsify the proof of A1. Grids: (G1) Gauss-Legendre in r x shifted trapezoid in t; (G2) midpoint rule in
r^2 (equal-area rings) x trapezoid with an irrational angular offset. Both differ from constructor A's grids.
"""
import json
import os
import sys

import numpy as np

A = "/workspace/targets/bergman-angular-mass/code_A/"


def grid_G1(nr, nt):
    x, w = np.polynomial.legendre.leggauss(nr)
    r = 0.5 * (x + 1)
    wr = 0.5 * w * r
    t = (np.arange(nt) + 0.37) * 2 * np.pi / nt
    return r, wr, t, np.full(nt, 2 * np.pi / nt)


def grid_G2(nr, nt):
    s = (np.arange(nr) + 0.5) / nr          # s = r^2 uniform -> equal-area rings
    r = np.sqrt(s)
    wr = np.full(nr, 0.5 / nr)               # r dr = ds/2
    t = (np.arange(nt) + np.sqrt(2) - 1) * 2 * np.pi / nt
    return r, wr, t, np.full(nt, 2 * np.pi / nt)


def ratio_rows(fun, grid, eps_list, betas=(0.0,), chunk=64):
    """Accumulate, row by row in r, the masses needed: total, sector masses for each (eps, beta), ||Re e^{ib} f||."""
    r, wr, t, wt = grid
    tot = 0.0
    sec = np.zeros((len(eps_list), len(betas)))
    re_ = np.zeros(len(betas))
    bal = 0.0 + 0.0j
    for i0 in range(0, len(r), chunk):
        R = r[i0:i0 + chunk, None]
        Z = R * np.exp(1j * t[None, :])
        v = fun(Z)
        W = wr[i0:i0 + chunk, None] * wt[None, :]
        a = np.abs(v) * W
        tot += a.sum()
        bal += (v * W).sum()
        for j, b in enumerate(betas):
            vb = v * np.exp(1j * b)
            ang = np.abs(np.angle(vb))
            for k, e in enumerate(eps_list):
                sec[k, j] += a[ang < e].sum()
            re_[j] += (np.abs(vb.real) * W).sum()
    return tot, sec, re_, bal


def horner(c):
    """p(z) = sum_{k=1}^n c_k z^k."""
    def f(Z):
        acc = np.zeros_like(Z)
        for ck in c[::-1]:
            acc = (acc + ck) * Z
        return acc
    return f


def horner0(c):
    """p(z) = sum_{k=0}^n c_k z^k."""
    def f(Z):
        acc = np.zeros_like(Z)
        for ck in c[::-1]:
            acc = acc * Z + ck
        return acc
    return f


def a1_bound(R, eps):
    c = np.cos(eps)
    if eps >= np.pi / 2 - 1e-12:
        return max(1 / (2 * R), abs(c) / (1 + abs(c)))
    return (1 - (2 * R - 1) * c) / (2 * R * (1 - c))


def check_poly(name, c, eps_deg, claimed, grids):
    eps = np.radians(eps_deg)
    f = horner(c)
    betas = np.linspace(0, 2 * np.pi, 24, endpoint=False)
    for gname, g in grids:
        tot, sec, re_, bal = ratio_rows(f, g, [eps, np.pi / 2], betas)
        ratio0 = sec[0, 0] / tot
        # per-function A1 at the target eps and at pi/2, all rotations: report min slack
        slack = []
        for j, b in enumerate(betas):
            Rb = tot / re_[j]
            slack.append(sec[0, j] / tot - a1_bound(Rb, eps))
            slack.append(sec[1, j] / tot - a1_bound(Rb, np.pi / 2))
        print(f"  {name} [{gname}] ratio(beta=0) = {ratio0:.5f}  (claimed {claimed})  |int f|/||f|| = {abs(bal) / tot:.1e}  "
              f"R(beta=0) = {tot / re_[0]:.4f}  min A1 slack over 24 rotations = {min(slack):+.4f}")
        sys.stdout.flush()


def exp_series(b, NS=320):
    m = len(b)
    kb = np.arange(1, m + 1) * b
    a = np.zeros(NS + 1, dtype=complex)
    a[0] = 1.0
    for n in range(NS):
        kmax = min(m, n + 1)
        a[n + 1] = np.dot(kb[:kmax], a[n + 1 - np.arange(1, kmax + 1)]) / (n + 1)
    return a


def main():
    G1 = ("G1 900x7200", grid_G1(900, 7200))
    G2 = ("G2 1500x6000", grid_G2(1500, 6000))
    grids = [G1, G2]

    print("== polynomial optimisers (B2) ==")
    for fn, n_claim, eps_deg in [("sector_min_eps30_hi.json", ".0343 (n=96)", 30), ("sector_min_eps45_hi2.json", ".0774 (n=128)", 45),
                                 ("sector_min_eps90.json", ".3842 (n=24)", 90), ("sector_min_eps60.json", ".1690 (n=32)", 60)]:
        d = json.load(open(A + fn))
        c = np.array(d["best_coeffs_re"]) + 1j * np.array(d["best_coeffs_im"])
        check_poly(f"{fn} deg {len(c)}", c, eps_deg, n_claim, grids)

    print("== real-coefficient optimiser (C5), 45 deg ==")
    d = json.load(open(A + "real_min_eps45.json"))
    c = np.array(d["best_coeffs"], dtype=complex)
    check_poly(f"real_min deg {len(c)}", c, 45, ".0921 (n<=32 running min)", grids)

    print("== locally univalent maps (C4) ==")
    for fn, claimed in [("locuni_eps30.json", ".0452 (deg h=6)"), ("locuni_eps45_deg4.json", ".1018 (deg h=4)")]:
        d = json.load(open(A + fn))
        b = np.array(d["best_b_re"]) + 1j * np.array(d["best_b_im"])
        a = exp_series(b)
        n = np.arange(len(a))
        coeffs = np.concatenate([[0], a / (n + 1)])      # f = sum a_n z^{n+1}/(n+1)
        tail = np.max(np.abs(a[-10:])) / np.max(np.abs(a))
        c = np.exp(1j * d["best_beta"]) * coeffs[1:]
        print(f"  {fn}: series tail {tail:.1e}, f'(z) = e^h never 0 by construction")
        check_poly(fn, c, d["eps_deg"], claimed, grids)

    print("== half-plane probe (B3), 45 deg: f(z)(1-z)^4 in Sigma ==")
    d = json.load(open(A + "halfplane_eps45.json"))
    c = np.array(d["best_coeffs_re"]) + 1j * np.array(d["best_coeffs_im"])
    p = horner0(c)
    eps = np.radians(45)
    for gname, g in grids:
        r, wr, t, wt = g
        tot = sec = 0.0
        for i0 in range(0, len(r), 64):
            Z = r[i0:i0 + 64, None] * np.exp(1j * t[None, :])
            v = p(Z)
            W = wr[i0:i0 + 64, None] * wt[None, :]
            a = np.abs(v) * W
            tot += a.sum()
            sec += a[np.abs(np.angle(v * (1 - Z) ** 4)) < eps].sum()
        print(f"  halfplane deg {len(c) - 1} [{gname}] ratio = {sec / tot:.5f} (claimed .1788)")


if __name__ == "__main__":
    main()
