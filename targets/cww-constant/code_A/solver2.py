"""Float64 lower value iteration with kink-landing candidate moves (non-rigorous; used to produce
near-optimal moves and grid values for the rigorous certificate).

Candidates for grid point x: tau with X(x,+tau)=theta or X(x,-tau)=theta for every node theta, plus a coarse
tau grid.  L = PL interpolation in t = Phi(x) through all nodes (bridge nodes on [0,1], grid nodes on
(1, XMAX]) and (0,0); after each sweep the grid values are replaced by the concave hull.

usage: python3 solver2.py grid.npy nbridge NT out.npz
"""
import numpy as np, sys
from scipy.special import erfc
SQ2 = np.sqrt(2.0)
def Phi(x):
    return np.sqrt(np.pi / 2) * erfc(np.asarray(x, float) / SQ2)
def Mmean(a, b):
    return (a + b) / np.sqrt(4 + (a - b) ** 2)
def bridge(n):
    m = 2 ** (n - 1)
    A = np.full(m + 1, np.nan); A[0] = 0.0; A[m] = 1.0
    step = m
    while step > 1:
        h = step // 2
        idx = np.arange(h, m, step)
        A[idx] = Mmean(A[idx - h], A[idx + h])
        step = h
    return A, 1.0 - np.arange(m + 1) / 2.0 ** n
def hull_idx(t, v):
    hull = []
    for i in range(len(t)):
        while len(hull) >= 2:
            i1, i2 = hull[-2], hull[-1]
            if (v[i2] - v[i1]) * (t[i] - t[i1]) <= (v[i] - v[i1]) * (t[i2] - t[i1]):
                hull.pop()
            else:
                break
        hull.append(i)
    return np.array(hull)

def landing_taus(x, theta):
    """all tau in (0,1) with X(x,tau)=theta or X(x,-tau)=theta (x scalar, theta array)."""
    out = []
    d = 1 + theta ** 2 - x ** 2
    ok = d >= 0
    th = theta[ok]; sd = np.sqrt(d[ok])
    for sgn in (+1, -1):
        out.append((-x + sgn * th * sd) / (1 + th ** 2))   # X(x,tau)=theta
        out.append((x + sgn * th * sd) / (1 + th ** 2))    # X(x,-tau)=theta
    t = np.concatenate(out)
    return t[(t > 0) & (t < 1)]

class Solver:
    def __init__(self, xg, nbridge):
        Ax, Ab = bridge(nbridge)
        self.Ax, self.Ab = Ax, Ab
        self.xg = np.sort(xg)
        X = np.concatenate([Ax, self.xg]); o = np.argsort(X)
        self.X = X[o]
        self.isg = np.concatenate([np.zeros(len(Ax), bool), np.ones(len(self.xg), bool)])[o]
        self.V = np.concatenate([Ab, 0.5 * Phi(self.xg) / Phi(1.0)])[o]
        self.T = Phi(self.X)
        self.gi = np.where(self.isg)[0]
        self.prep()
    def prep(self):
        self.tt = np.concatenate([[0.0], self.T[::-1]])
        self.vv = np.concatenate([[0.0], self.V[::-1]])
    def L(self, x):
        x = np.asarray(x, float); out = np.ones_like(x); p = x > 0
        out[p] = np.interp(Phi(x[p]), self.tt, self.vv); return out
    def best(self, x, coarse):
        taus = np.concatenate([landing_taus(x, self.X[self.X > 0]), coarse])
        s = np.sqrt(1 - taus ** 2)
        r = 0.5 * (self.L((x + taus) / s) + self.L((x - taus) / s))
        j = np.argmax(r)
        return r[j], taus[j]
    def sweep(self, coarse):
        newV = self.V.copy(); args = np.zeros(len(self.gi))
        for n, i in enumerate(self.gi):
            r, tb = self.best(self.X[i], coarse)
            args[n] = tb
            if r > newV[i]:
                newV[i] = r
        tt = np.concatenate([[0.0], self.T[::-1]]); vv = np.concatenate([[0.0], newV[::-1]])
        h = hull_idx(tt, vv)
        hv = np.interp(tt, tt[h], vv[h])[1:][::-1]
        newV = np.where(self.isg, np.maximum(hv, newV), self.V)
        d = np.max(np.abs(newV - self.V))
        self.V = newV; self.prep()
        return d, args

if __name__ == '__main__':
    xg = np.load(sys.argv[1]); nb = int(sys.argv[2]); NT = int(sys.argv[3]); out = sys.argv[4]
    S = Solver(xg, nb)
    u = np.linspace(0, 1, NT + 2)[1:-1]
    coarse = np.unique(np.concatenate([u, u ** 2, 1 - (1 - u) ** 2]))
    for it in range(400):
        d, args = S.sweep(coarse)
        c = S.L(np.array([np.sqrt(3)]))[0] / Phi(np.sqrt(3))
        cm = np.max(S.V[S.gi] / Phi(S.X[S.gi]))
        print(it, '%.3e' % d, repr(c), repr(cm), flush=True)
        if d < 1e-15:
            break
    np.savez(out, X=S.X, V=S.V, isg=S.isg, args=args, xg=S.xg)
