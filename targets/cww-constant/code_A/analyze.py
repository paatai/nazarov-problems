"""Analyze a converged lower solution: kink locations/sizes of V = B o Psi in t, and active Bellman moves."""
import numpy as np, sys
from scipy.special import erfc
from scipy.optimize import minimize_scalar
SQ2 = np.sqrt(2.0)
Phi = lambda x: np.sqrt(np.pi / 2) * erfc(np.asarray(x, float) / SQ2)

d = np.load(sys.argv[1] if len(sys.argv) > 1 else 'sol_2000.npz')
X, V = d['X'], d['V']
T = Phi(X)
tt = np.concatenate([[0.0], T[::-1]]); vv = np.concatenate([[0.0], V[::-1]])
def L(x):
    x = np.asarray(x, float); out = np.ones_like(x); p = x > 0
    out[p] = np.interp(Phi(x[p]), tt, vv); return out
def R(x, tau):
    s = np.sqrt(1 - tau * tau)
    return 0.5 * (L((x + tau) / s) + L((x - tau) / s))

s = (V[:-1] - V[1:]) / (T[:-1] - T[1:])          # slope on segment [X_j, X_{j+1}]
kink = s[1:] - s[:-1]                              # at node X_{j+1}; >0 for concavity
xn = X[1:-1]
sel = (xn > 0.999) & (xn < 1.75)
idx = np.where(sel)[0]
top = idx[np.argsort(-kink[idx])][:25]
print('largest kinks (dV/dt jumps) on [1,1.75]:')
for j in sorted(top, key=lambda j: xn[j]):
    x0 = xn[j]
    # active moves at x0: maximize R over tau on fine grid, list local maxima close to L(x0)
    taus = np.linspace(1e-4, 0.9999, 200000)
    r = R(np.full_like(taus, x0), taus)
    l0 = L(np.array([x0]))[0]
    loc = np.where((r[1:-1] >= r[:-2]) & (r[1:-1] >= r[2:]) & (r[1:-1] > l0 - 2e-7))[0] + 1
    mv = []
    for k in loc[:6]:
        tk = taus[k]; sq = np.sqrt(1 - tk * tk)
        mv.append('tau=%.5f X-=%.5f X+=%.5f gap=%.1e' % (tk, (x0 - tk) / sq, (x0 + tk) / sq, l0 - r[k]))
    print('x=%.6f kink=%.3e  B=%.7f  B/Phi=%.6f | %s' % (x0, kink[j], l0, l0 / Phi(x0), ' ; '.join(mv)))
