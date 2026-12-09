"""Greedy variable-time Bourgain--Bobkov plan (class VT of constructor_B.md).

Plan: T: mu_C -> mu increasing (C = closed core). Z(x) = T(x) + tau(x) (x - T(x)), tau in [0,1].
Admissible: Z(x) notin B; Z nondecreasing; Jacobian condition tau'(x)(x - T(x)) >= 0 inside components of C
(tau nondecreasing where T < x, nonincreasing where T > x); across a gap of C only Z(b) >= Z(c).
Conclusion of the scheme: mu(A) >= int g(tau) dmu_C, g(t) = M_kappa(s,1;t), s = mu(C).
The admissible class is a lattice under pointwise min, so the greedy (pointwise minimal tau) maximizes the bound.
"""
import numpy as np
from common import Measure, M, core_mask, core_mask_fast, mask_to_intervals

def setup(mu, Bint, delta):
    xs = mu.xs
    mask = core_mask_fast(xs, Bint, delta)
    Cints = mask_to_intervals(xs, mask)
    w = mu.p * mask
    G = np.concatenate([[0.0], np.cumsum(0.5 * (w[1:] + w[:-1]) * np.diff(xs))])
    s = G[-1]
    return mask, Cints, G / s, s

def source_points(mu, Cints, Gn, N):
    u = (np.arange(N) + 0.5) / N
    idx = np.searchsorted(Gn, u, side='left')
    idx = np.clip(idx, 1, len(Gn) - 1)
    x0 = mu.xs[idx - 1]; x1 = mu.xs[idx]; g0 = Gn[idx - 1]; g1 = Gn[idx]
    lam = np.where(g1 > g0, (u - g0) / np.maximum(g1 - g0, 1e-300), 0.0)
    x = x0 + lam * (x1 - x0)
    T = mu.Finv(u)
    starts = np.array([c[0] for c in Cints]); comp = np.searchsorted(starts, x, side='right') - 1
    return u, x, T, comp

def greedy(mu, Bint, delta, kappa, N=20000, return_all=False):
    Bint = sorted(Bint)
    Bl = np.array([b[0] for b in Bint]); Br = np.array([b[1] for b in Bint])
    mask, Cints, Gn, s = setup(mu, Bint, delta)
    u, x, T, comp = source_points(mu, Cints, Gn, N)
    d = x - T
    tau = np.zeros(N); Z = np.zeros(N)
    nB = len(Bl)
    i = 0
    while i < N:
        j = i
        pos = d[i] > 0
        while j + 1 < N and (d[j + 1] > 0) == pos:
            j += 1
        if pos:  # T < x: tau nondecreasing in x, process left to right
            tc = 0.0; Zprev = None
            for k in range(i, j + 1):
                if Zprev is not None and comp[k] != comp[k - 1]:
                    tc = max(0.0, (Zprev - T[k]) / d[k])
                z = T[k] + tc * d[k]
                zlo = z if Zprev is None else Zprev
                if Zprev is None:
                    h = np.searchsorted(Bl, z, side='right') - 1
                    if h >= 0 and Br[h] > z:
                        jump = Br[h] - z; tc += jump / d[k]; z += jump; zlo = z
                while True:
                    h = np.searchsorted(Br, zlo, side='right')  # first interval with r > zlo
                    if h >= nB or Bl[h] >= z:
                        break
                    jump = Br[h] - max(Bl[h], zlo)
                    tc += jump / d[k]; z += jump; zlo = Br[h]
                tau[k] = tc; Z[k] = z; Zprev = z
        else:  # T >= x: tau nonincreasing in x, process right to left
            tc = 0.0; Zprev = None
            for k in range(j, i - 1, -1):
                if d[k] == 0:
                    tau[k] = 0.0; Z[k] = x[k]; Zprev = x[k]; continue
                if Zprev is not None and comp[k] != comp[k + 1]:
                    tc = max(0.0, (T[k] - Zprev) / (-d[k]))
                z = T[k] + tc * d[k]
                zhi = z if Zprev is None else Zprev
                if Zprev is None:
                    h = np.searchsorted(Bl, z, side='left') - 1
                    if h >= 0 and Br[h] > z and Bl[h] < z:
                        jump = z - Bl[h]; tc += jump / (-d[k]); z -= jump; zhi = z
                while True:
                    h = np.searchsorted(Bl, zhi, side='left') - 1  # last interval with l < zhi
                    if h < 0 or Br[h] <= z:
                        break
                    jump = min(Br[h], zhi) - Bl[h]
                    tc += jump / (-d[k]); z -= jump; zhi = Bl[h]
                tau[k] = tc; Z[k] = z; Zprev = z
        i = j + 1
    g = M(s, 1.0, np.minimum(tau, 1.0), kappa)
    obj = float(g.mean())
    target = float(M(s, 1.0, delta, kappa))
    muA = 1.0 - sum(mu.mass(l, r) for (l, r) in Bint)
    out = dict(s=s, obj=obj, target=target, muA=muA, Etau=float(tau.mean()), taumax=float(tau.max()),
               ncomp=len(Cints))
    if return_all:
        out.update(x=x, T=T, tau=tau, Z=Z, comp=comp, Cints=Cints, d=d)
    return out
