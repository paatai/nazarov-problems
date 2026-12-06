"""Non-rigorous: Bellman violations of W = PL-in-t lower solution, and of dilations U = W(lam x).
usage: python3 viol_explore.py sol.npz"""
import numpy as np, sys
from scipy.special import erfc
SQ2 = np.sqrt(2.0)
def Phi(x): return np.sqrt(np.pi / 2) * erfc(np.asarray(x, float) / SQ2)
sol = np.load(sys.argv[1])
X, V = sol['X'], sol['V']
T = Phi(X)
tt = np.concatenate([[0.0], T[::-1]]); vv = np.concatenate([[0.0], V[::-1]])
def W(x):
    x = np.asarray(x, float); out = np.ones_like(x); p = x > 0
    out[p] = np.interp(Phi(x[p]), tt, vv); return out
u = np.linspace(0, 1, 3001)[1:-1]
taus = np.unique(np.concatenate([u, u ** 2, u ** 3, 1 - (1 - u) ** 2]))
xs = np.linspace(1.0, 1.76, 3041)[1:]
def maxviol(lam):
    out = np.zeros(len(xs)); arg = np.zeros(len(xs))
    for i, x in enumerate(xs):
        s = np.sqrt(1 - taus ** 2)
        r = 0.5 * (W(lam * (x + taus) / s) + W(lam * (x - taus) / s)) - W(np.array([lam * x]))[0]
        j = np.argmax(r); out[i] = r[j]; arg[i] = taus[j]
    return out, arg
for lam in [1.0, 1 - 1e-5, 1 - 3e-5, 1 - 1e-4, 1 - 3e-4, 1 - 1e-3]:
    mv, ar = maxviol(lam)
    k = np.argmax(mv)
    print('lam=1-%.0e: max viol %.3e at x=%.5f tau=%.5f ; #x with viol>0: %d' % (1 - lam, mv[k], xs[k], ar[k],
          np.sum(mv > 0)), flush=True)
    if lam == 1.0:
        o = np.argsort(-mv)[:15]
        for kk in o:
            print('   x=%.5f viol=%.3e tau=%.5f' % (xs[kk], mv[kk], ar[kk]))
