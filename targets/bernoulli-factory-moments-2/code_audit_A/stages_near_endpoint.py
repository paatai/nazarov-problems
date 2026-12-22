"""Curated by Paata Ivanisvili
Audit of N186, Theorem 6.1 at an end point outside of the set P (beta = 0): M_n(p) = P_p(G tau > n), M_n(0) = 1 for all n.
g_0(p) = sin(c log_2 p) (1-p)^2 has no limit at p = 0; its local approximation numbers are O((np)^{-s}) for every s, so the hypothesis holds.
The stages g_{i+1}(p) = sum_n P_p(T_i = n) (I - B_{Kn})^nu g_i(p) are computed with exact binomial laws; g_i(0) := 0 as in the proof.
Heights u_i = kappa B^{-i}; the factor C_2^4 is replaced by 1. As p -> 0 the problem is invariant under p -> p/8, so the stage
functions are continued with this period below p = 2^-10. Printed: sup |g_i| near 0, in the middle and up to p = 0.6.
Usage: gamma nu lambda K B R0 stages  (kappa = R0^-gamma)"""
import numpy as np, sys
from scipy.stats import binom
from scipy.interpolate import CubicSpline
gamma, nu, lam, K = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); B, R0 = float(sys.argv[5]), float(sys.argv[6]); stages = int(sys.argv[7])
PER = 3; c = 2 * np.pi / PER; L = 14; LO = -L + 4; x = np.concatenate([np.arange(-L, -2, 1 / 10), np.log2(np.linspace(.25, .9, 27))]); p = 2 ** x


def M(k, z):                                                               # survival function of G_gamma * tau
    s = np.zeros_like(z, dtype=float); i = 0
    while k >> i >= 1: s += 2 ** (-gamma * i) * (z ** (k >> i) + (1 - z) ** (k >> i)) * (1.0 if (k >> i) > 1 else 1.0); i += 1
    return (1 - 2 ** -gamma) * s + 2 ** (-gamma * i)


def interp(vals):                                                          # interpolation in log p, value 0 at z = 0
    sp = CubicSpline(x, vals)
    return lambda z: np.where(np.asarray(z) > 0, sp(np.clip(np.log2(np.where(np.asarray(z) > 0, z, 1.0)), x[0], x[-1])), 0.0)


def periodic(vals):                                                        # below 2^LO a stage function is continued with period 3 in log_2 p
    sp = CubicSpline(x, vals); return np.where(x < LO, sp(LO + np.mod(x - LO, PER)), vals)


def bern(g, N):                                                            # B_N g on the grid
    out = np.empty(len(p))
    for a, pp in enumerate(p):
        m, s = N * pp, np.sqrt(N * pp * (1 - pp)); lo, hi = max(0, int(m - 11 * s - 25)), min(N, int(m + 11 * s + 45)); S = np.arange(lo, hi + 1)
        out[a] = binom.pmf(S, N, pp) @ g(S / N)
    return out


def stopping(u):                                                           # P_p(T_u = lam k) for k = 2^j, exact dynamic programming in the number of heads
    J, cap = 26, 6000; W = np.zeros((J, len(p)))
    for a, pp in enumerate(p):
        cur = binom.pmf(np.arange(lam + 1), lam, pp)
        for j in range(J):
            k = 2 ** j; n = lam * k; go = M(k, np.arange(len(cur)) / n) >= u; W[j, a] = cur[~go].sum(); cur = np.where(go, cur, 0)
            if cur.sum() < 1e-14: break
            inc = binom.pmf(np.arange(min(n, cap) + 1), n, pp); cur = np.convolve(cur, inc)[:min(2 * n, cap) + 1]
    return W[:np.nonzero(W.max(1) > 1e-14)[0].max() + 1]


g = np.sin(c * x) * (1 - p) ** 2; A = 1.0; zones = [('2^-10..2^-7', (x >= LO) & (p < 2 ** -7)), ('2^-7..0.1', (p >= 2 ** -7) & (p < .1)), ('0.1..0.6', (p >= .1) & (p <= .6))]
kappa = R0 ** -gamma
print(f'gamma={gamma} nu={nu} lambda={lam} K={K} B={B} R0={R0}')
for i in range(stages + 1):
    print(f' stage {i}: ' + '  '.join(f'{nm}: {abs(g[z]).max():.3e}' for nm, z in zones), flush=True)
    if i == stages: break
    W = stopping(kappa * B ** -i); new = np.zeros(len(p))
    for j in range(len(W)):
        if W[j].max() < 1e-13: continue
        N = K * lam * 2 ** j; r = g.copy()
        for _ in range(nu): r = r - bern(interp(r), N)
        new += W[j] * r
    g = periodic(new)
