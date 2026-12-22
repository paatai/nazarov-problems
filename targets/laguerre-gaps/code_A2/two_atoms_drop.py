r"""Curated by Paata Ivanisvili.  Numerics for constructor_A2.md (laguerre-gaps, N134); evidence only.
Measure t*mubar, mubar = two equal atoms at exp(+-ib); one missing index: J = {0,...,k-1} minus {k-m}.  By duality
lambda(t) = log dist_t(C_k, span C_J) = (1/2) log(1 + |phi_m|^2/sum_{j<m}|phi_j|^2), phi = exp(2t sum_q mubar^(q) z^q).
Printed: max over b, tau of lambda(tau)-lambda(tau+ell) for ell = 1,2,4,8,16, and of int |e|^2 dmubar = 1-lambda'."""
import numpy as np
LD = np.longdouble
def lam(b, ts, m):
    q = np.arange(1, m+1); a = (2*q*np.cos(q*b)).astype(LD); ts = ts.astype(LD)
    ph = np.zeros((len(ts), m+1), LD); ph[:, 0] = 1
    for j in range(1, m+1):
        ph[:, j] = ts/j*(ph[:, j-1::-1][:, :j]@a[:j])
        if j % 8 == 0: ph /= np.max(np.abs(ph[:, :j+1]), axis=1)[:, None]
    return (LD(0.5)*np.log1p(ph[:, m]**2/np.sum(ph[:, :m]**2, axis=1))).astype(float)
for m, nb, tmax in ((4, 400, 200), (8, 400, 200), (16, 300, 200), (32, 200, 200), (64, 120, 200)):
    U = {1: 0, 2: 0, 4: 0, 8: 0, 16: 0}; G = 0
    for b in np.linspace(0.01, np.pi/2, nb):
        ts = np.arange(0.25, tmax, 0.25); l = lam(b, ts, m)
        for ell in U: U[ell] = max(U[ell], float(np.max(l[:-4*ell]-l[4*ell:])))
        G = max(G, float(np.max(1-(lam(b, ts+1e-3, m)-lam(b, ts-1e-3, m))/2e-3)))
    print('m', m, 'max drop over time ell:', {k: round(v, 3) for k, v in U.items()}, ' max int|e|^2 dmubar:', round(G, 3), flush=True)
