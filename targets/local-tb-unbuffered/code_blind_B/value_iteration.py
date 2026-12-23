"""Martingale model for step 1 (evidence only, not part of a proof).

State (A, g). One step: choose g_plus, g_minus with (g_plus + g_minus)/2 = g; with prob. 1/2 the state becomes
(A + g_plus, g_plus), with prob. 1/2 (A - g_minus, g_minus). This is A_T = sum_{k<=T} eps_k g_k for a martingale g
on a dyadic tree, i.e. A = T_0 b for T_0 = sum_k eps_{k-1} E_{k-1} and b = g_T.
v_0 = |A|^s + |g|^s, v_{n+1} = min over the split of the average of v_n.
v_n is homogeneous of degree s, so v_n(A, g) = (A^2+g^2)^{s/2} psi_n(angle), psi_n has period pi.
Printed: v_n(0, 1) for growing n. Bounded as n -> infinity for s < 2 would give step 1.
"""
import sys
import numpy as np

s = float(sys.argv[1]); N = int(sys.argv[2])
M = 3001                                   # angles in [0, pi)
al = np.arange(M) * np.pi / M
A = np.cos(al); G = np.sin(al)
tt = np.concatenate([np.linspace(-1.5, 1.5, 601), np.sinh(np.linspace(-6, 6, 241))])
tt = np.unique(tt)


def v(psi, X, Y):
    r2 = X * X + Y * Y
    a = np.arctan2(Y, X) % np.pi
    idx = a / np.pi * M
    i0 = np.floor(idx).astype(int) % M
    f = idx - np.floor(idx)
    return r2 ** (s / 2) * ((1 - f) * psi[i0] + f * psi[(i0 + 1) % M])


psi = np.abs(A) ** s + np.abs(G) ** s
out = []
next_print = 1
for n in range(1, N + 1):
    # split g_plus = g + t*rho0, g_minus = g - t*rho0 with rho0 = 1 (state has norm 1)
    T = tt[None, :]
    gp = G[:, None] + T; gm = G[:, None] - T
    val = 0.5 * (v(psi, A[:, None] + gp, gp) + v(psi, A[:, None] - gm, gm))
    j = np.argmin(val, axis=1)
    best = val[np.arange(M), j]
    # local refinement of t
    for h in (0.02, 0.004):
        t0 = tt[j] if h == 0.02 else tref
        cand = t0[:, None] + np.linspace(-h, h, 11)[None, :]
        gp = G[:, None] + cand; gm = G[:, None] - cand
        val2 = 0.5 * (v(psi, A[:, None] + gp, gp) + v(psi, A[:, None] - gm, gm))
        k = np.argmin(val2, axis=1)
        b2 = val2[np.arange(M), k]
        better = b2 < best
        best = np.where(better, b2, best)
        tref = np.where(better, cand[np.arange(M), k], t0)
    psi = best
    if n == next_print or n == N:
        out.append((n, float(v(psi, np.array(0.0), np.array(1.0)))))
        print(f's={s} n={n} v_n(0,1)={out[-1][1]:.4f}', flush=True)
        next_print = max(next_print + 1, int(next_print * 1.7))
