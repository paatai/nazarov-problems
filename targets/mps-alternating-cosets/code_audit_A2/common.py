"""Curated by Paata Ivanisvili
Hostile audit A2: common routines (own code, independent of code_A).  Notation of constructor_A2.md."""
import os
os.environ.setdefault('OMP_NUM_THREADS', '2')
import numpy as np
LOG2 = np.log(2)
def beta(n, k):
    """beta(n) = int_0^n 2 chi_D, D = max(2^k, 16)"""
    D = max(2 ** k, 16); return np.clip(np.log(np.maximum(n, 1e-9) / (D / 2)) / LOG2, 0, 2)
def V(y, k):
    """V_k(y) for real y (not a pole), from the finite product; signs kept"""
    y = np.atleast_1d(np.asarray(y, float)); D = max(2 ** k, 16); M = 2 * D; n = np.arange(D // 2 + 1, M, dtype=float); b = beta(n, k)
    out = np.zeros(len(y)); sg = np.ones(len(y))
    for s in range(0, len(y), 4000):
        r = (y[s:s + 4000, None] + n + b) / (y[s:s + 4000, None] + n); out[s:s + 4000] = np.log(np.abs(r)).sum(1); sg[s:s + 4000] = np.prod(np.sign(r), axis=1)
    e = (y + M) * (y + M + 1); return sg * np.sign(e) * np.exp(out) / np.abs(e)
def complete(lam, eta_start, X_left, X_right):
    """completed sequence of Section 3 for a set lam with lam[0] = 1 and residues in the arc [a, a+eta]; a = eta_start.  Returns z (z_m = m for m <= 1) and the positions of lam"""
    a = eta_start; f = np.mod(lam - a, 1.0); f[f > 1 - 1e-9] = 0; nn = np.rint(lam - a - f).astype(int); n1 = nn[0]
    n = np.arange(n1 - 1 - X_left, max(nn[-1] + 1, n1 + X_right)); j = np.searchsorted(nn, n, side='right') - 1; phi = np.where(j >= 0, f[np.maximum(j, 0)], f[0])
    z = n + a + phi; pos = np.searchsorted(n, nn); assert np.allclose(z[pos], lam); return z, pos, f
def alternating(theta, L, N):
    """runs of L consecutive elements, alternately in Z and theta+Z, 1-separated, as dense as possible, first element 1"""
    lam = [1.0]; c = 0
    while len(lam) < N:
        if len(lam) % L == 0:
            c ^= 1; t = theta if c else 0.0; x = np.ceil(lam[-1] + 1 - t - 1e-12) + t; lam.append(x)
        else: lam.append(lam[-1] + 1)
    return np.array(lam)
def random_set(eta, N, rnd, mode, Q=2.0):
    """1-separated, residues in [0, eta], lam_1 = 1 + r_1 shifted later; mode: iid / walk / blocks; density condition enforced by the gaps"""
    lam = []; x = 1; r = 0.
    for j in range(N):
        if mode == 'iid': r2 = rnd.uniform(0, eta)
        elif mode == 'ends': r2 = eta * rnd.integers(0, 2)
        elif mode == 'walk': r2 = np.clip(r + rnd.normal() * eta / 8, 0, eta)
        else: r2 = r if rnd.random() > .02 else rnd.uniform(0, eta)
        step = 1 + (rnd.random() < .25) * rnd.integers(0, int(2 * Q))
        if lam and x + step + r2 - lam[-1] < 1: step += 1
        x = x + step if lam else x; lam.append(x + r2); r = r2
    lam = np.array(lam); return lam
