#!/usr/bin/env python3
"""Check of the sampler in bigbump_audit_s2.py: empirical covariance of f = bg + f(c) K_c at a few mesh points
against (x.y)^n, and of the derivative routines against finite differences.  Usage: python3 check_sampler.py"""
import numpy as np
from bigbump_audit_s2 import KostlanS2

rng = np.random.default_rng(1)
n, S = 40, 4000
K = KostlanS2(n, h=0.5)
pts = [(0, 0), (3, 5), (K.Nt // 3, 7), (K.Nt // 2, K.Np // 4), (K.Nt - 2, 11), (K.Nt - 1, 0), (5, K.Np // 2)]
xyz = np.array([[np.sin(K.th[i]) * np.cos(K.ph[j]), np.sin(K.th[i]) * np.sin(K.ph[j]), np.cos(K.th[i])] for i, j in pts])
exact = (xyz @ xyz.T) ** n
vals = np.zeros((S, len(pts)))
for s in range(S):
    bg, X, coefs = K.sample_bg(rng)
    c = rng.standard_normal()
    f = bg + c * K.Kc[:, None]
    vals[s] = [f[i, j] for i, j in pts]
emp = vals.T @ vals / S
print("n=%d S=%d  max |emp-exact| = %.3f  (s.e. of an entry ~ %.3f)" % (n, S, np.abs(emp - exact).max(), np.sqrt(2.0 / S)))
print("diag emp:", np.round(np.diag(emp), 3))
print("exact offdiag (row 0):", np.round(exact[0], 3))
print("emp   offdiag (row 0):", np.round(emp[0], 3))
# derivative check
bg, X, coefs = K.sample_bg(rng)
rows = np.arange(2, 6)
dth, dph = K.derivs(X, coefs, rows)
h = 1e-5
K2 = KostlanS2.__new__(KostlanS2)
# finite difference in phi
fd_ph = (np.roll(bg[rows], -1, axis=1) - np.roll(bg[rows], 1, axis=1)) / (2 * (K.ph[1] - K.ph[0]))
print("d/dphi spectral vs centred FD (coarse): max rel diff %.3g" % (np.abs(dph - fd_ph).max() / np.abs(dph).max()))
# theta derivative: compare with spectral evaluation on shifted rings
from scipy.special import gammaln
def ring_vals(theta):
    out = np.zeros((len(theta), K.Np // 2 + 1), complex)
    ct, st = np.cos(theta), np.sin(theta)
    for mu in range(K.mu_max + 1):
        ls = K.ls[mu]
        logc = (gammaln(n + 1) - gammaln(n - ls + 1) - ls * np.log(2.0)
                - gammaln((ls + mu) // 2 + 1) - gammaln((ls - mu) // 2 + 1) + (np.log(2.0) if mu > 0 else 0.0))
        Mm = np.sign(ct)[:, None] ** ((n - ls)[None, :]) * np.exp((n - ls)[None, :] * np.log(np.abs(ct))[:, None]
                                                                + ls[None, :] * np.log(st)[:, None] + 0.5 * logc[None, :])
        a, b = coefs[mu]
        out[:, mu] = (Mm @ a) * K.Np if mu == 0 else (Mm @ a - 1j * (Mm @ b)) * (K.Np / 2.0)
    return np.fft.irfft(out, n=K.Np, axis=1)
fd_th = (ring_vals(K.th[rows] + h) - ring_vals(K.th[rows] - h)) / (2 * h)
print("d/dtheta analytic vs FD: max rel diff %.3g" % (np.abs(dth - fd_th).max() / np.abs(dth).max()))
