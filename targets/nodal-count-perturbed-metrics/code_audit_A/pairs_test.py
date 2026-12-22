# Curated by Paata Ivanisvili
"""Hostile audit, numerical test of two steps (evidence only).

Metric exp(2F) g_0 without symmetry as in asym_test.py.  (1) Pairs: by Proposition 7.1 most eigenvalues come in pairs (tori T and -T):
the two eigenvalues of a pair are much closer to each other than to the rest.  (2) Parameter: for g_t = exp(2 t f) g the logarithmic
speed of lam is -2 <f>, and for pairs with different levels the speeds differ; compare lam(t) from two diagonalizations with the
quasi-linear law, and count how many pairs are 'isolated' (distance of sqrt(lam) to the other pairs > iso).
usage: pairs_test.py eps eps1 n L half_window seed
"""
import sys, time
import numpy as np
from scipy.linalg import eigh
eps, eps1, n, L, hw, seed = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6])
src = open(__file__.replace('pairs_test', 'asym_test')).read()
pre = src.split("nt, npn = L + 14")[0].replace('ppw, seed = float(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7])', 'ppw = 0').replace('hw, ppw = 0', 'ppw = 0')
exec(pre)
rng = np.random.default_rng(seed)
nt, npn = L + 14, 2*L + 28
x, w = np.polynomial.legendre.leggauss(nt); ph = np.arange(npn)*2*np.pi/npn
P = plm(L, x); C, S = basis(P, ph); f, f1 = F_parts(x, ph); f1 = f1/f1max
Y = np.empty((nt*npn, len(idx)))
for i, (l, m) in enumerate(idx): Y[:, i] = (P[l, abs(m)][:, None]*(C[m] if m >= 0 else S[-m])[None, :]).ravel()
q = (w[:, None]*np.ones(npn)[None, :]*2*np.pi/npn).ravel(); A = np.diag([l*(l + 1.) for l, m in idx])
def solve(e, want_f=False):
    W = np.exp(2*(e*f + eps1*f1)).ravel(); B = Y.T@(Y*(q*W)[:, None]); B = (B + B.T)/2
    lam, V = eigh(A, B, subset_by_value=((n - hw - .3)**2, (n + hw + .3)**2)); r = np.sqrt(lam)
    if want_f:
        Z = Y@V; return r, (Z*Z*(q*W*f.ravel())[:, None]).sum(0)
    return r, None
r, mf = solve(eps, True)
k = np.abs(r - n) < hw; r, mf = r[k], mf[k]
# greedy pairing by neighbouring eigenvalues with the same <f>
used = np.zeros(len(r), bool); pairs = []
order = np.argsort(np.diff(r))
for i in order:
    if not used[i] and not used[i + 1] and abs(mf[i] - mf[i + 1]) < .02: used[i] = used[i + 1] = True; pairs.append(i)
pairs = np.array(sorted(pairs)); c = (r[pairs] + r[pairs + 1])/2; split = r[pairs + 1] - r[pairs]
d = np.array([np.min(np.abs(np.delete(c, j) - c[j])) for j in range(len(c))])
print("n=%d: %d eigenvalues, %d in %d pairs; splitting inside pairs: median %.1e, 90%% quantile %.1e; distance between pairs: median %.1e, min %.1e; mean spacing of pairs %.1e"
      % (n, len(r), 2*len(pairs), len(pairs), np.median(split), np.quantile(split, .9), np.median(d), d.min(), 2*hw/len(pairs)))
dt = 1e-3; r2, _ = solve(eps + dt)
pred = c*np.exp(-dt*mf[pairs]); err = np.array([np.min(np.abs(r2 - p)) for p in pred])
print("parameter: predicted sqrt(lam(t+dt)) = sqrt(lam) exp(-dt <f>), dt=%.0e: shift up to %.1e, error median %.1e, max %.1e" % (dt, np.abs(pred - c).max(), np.median(err), err.max()))
