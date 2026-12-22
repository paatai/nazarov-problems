# Curated by Paata Ivanisvili
"""Random plane wave in the disc of radius R: numbers N_ES(R,l) of components of {g>=l} contained in the disc, several levels l.
Checks (i) slope of the regression of N_ES on Q=int(g^2-1) against c(l) = -(l/2) nu'(l), with nu' from finite differences of the
mean density, (ii) Var N_ES / R^3 against (8/3) l^2 nu'(l)^2 (limit R -> infinity).  Numerical evidence only.
usage: python3 level_counts_mc.py R samples seed"""
import sys, time
import numpy as np
from scipy import ndimage
from scipy.special import jv
R, S, seed = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
rng = np.random.default_rng(seed)
h = 0.3
Nr = int(np.ceil(R / h)); r = (np.arange(Nr) + 0.5) * R / Nr
Nph = 2 * int(np.ceil(np.pi * R / h)); M = int(R + 6 * R ** (1 / 3) + 10)
m = np.arange(M + 1); J = jv(m[None, :], r[:, None])
w = r * (R / Nr) * (2 * np.pi / Nph)
levels = np.array([-1.5, -1.0, -0.5, 0.0, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0]); d = 0.1
allv = np.unique(np.round(np.concatenate([levels, levels - d, levels + d]), 6))
cross = ndimage.generate_binary_structure(2, 1)
def count(mask):
    """components of mask (rows = r, columns = phi, periodic) that do not touch the last row"""
    lab, k = ndimage.label(mask, structure=cross)
    if k == 0: return 0
    par = np.arange(k + 1)
    def find(a):
        while par[a] != a: par[a] = par[par[a]]; a = par[a]
        return a
    a, b = lab[:, 0], lab[:, -1]
    for u, v in zip(a, b):
        if u and v:
            ru, rv = find(u), find(v)
            if ru != rv: par[ru] = rv
    c = np.unique(lab[0]); c = c[c > 0]
    for v in c[1:]:
        ru, rv = find(c[0]), find(v)
        if ru != rv: par[ru] = rv
    roots = np.array([find(i) for i in range(1, k + 1)])
    outer = np.unique(lab[-1]); outer = {find(i) for i in outer if i}
    return len(set(roots.tolist()) - outer)
N = np.zeros((S, len(allv))); Q = np.zeros(S); t0 = time.time()
for s in range(S):
    z = (rng.standard_normal(M + 1) + 1j * rng.standard_normal(M + 1)) / np.sqrt(2)
    z[0] = rng.standard_normal()
    co = np.zeros((Nr, Nph // 2 + 1), complex); co[:, :M + 1] = J * z[None, :]
    g = np.fft.irfft(co, Nph, axis=1) * Nph        # g = a_0 J_0 + sum_k 2 Re(a_k J_k e^{ik phi}), E|a_k|^2=1
    Q[s] = (w[:, None] * (g * g - 1)).sum()
    for j, l in enumerate(allv): N[s, j] = count(g >= l)
A = np.pi * R * R; q = Q - Q.mean()
print(f"R={R:g} samples={S} time={time.time()-t0:.0f}s  Var Q/R^3={Q.var()/R**3:.3f} (limit 32/3={32/3:.3f})")
print("  level   density   nu'(fin.diff)   c=-(l/2)nu'   slope(+-se)          Var/R^3   (8/3)l^2nu'^2   corr(N,Q)")
idx = {v: i for i, v in enumerate(allv)}
for l in levels:
    i0, ip, im = (idx[round(x, 6)] for x in (l, l + d, l - d))
    dn = (N[:, ip].mean() - N[:, im].mean()) / (2 * d * A)
    y = N[:, i0] - N[:, i0].mean(); b = (y * q).mean() / (q * q).mean(); res = y - b * q
    se = np.sqrt((q * q * res * res).mean() / S) / (q * q).mean()
    print(f"{l:7.2f} {N[:,i0].mean()/A:9.5f} {dn:12.5f} {-(l/2)*dn:14.5f} {b:10.5f}+-{se:.5f} {y.var()/R**3:12.6f} {8/3*l*l*dn*dn:14.6f} {(y*q).mean()/np.sqrt(y.var()*q.var()):10.3f}")
