"""Non-rigorous float64 lower value iteration (with concavification in t = Phi(x)) for the CWW Bellman
function; saves the converged grid function for later analysis.

usage: python3 solver.py N XMAX NT nbridge out.npz [grid=uniform|cheb]
"""
import numpy as np
from scipy.special import erfc
import sys

SQ2 = np.sqrt(2.0)
def Phi(x):
    return np.sqrt(np.pi / 2) * erfc(x / SQ2)

def Mmean(a, b):
    return (a + b) / np.sqrt(4 + (a - b) ** 2)

def bridge(n):
    m = 2 ** (n - 1)
    A = np.full(m + 1, np.nan)
    A[0] = 0.0
    A[m] = 1.0
    step = m
    while step > 1:
        h = step // 2
        idx = np.arange(h, m, step)
        A[idx] = Mmean(A[idx - h], A[idx + h])
        step = h
    k = np.arange(m + 1)
    return A, 1.0 - k / 2.0 ** n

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

class Lower:
    def __init__(self, N, XMAX, nbridge, xg=None):
        Ax, Ab = bridge(nbridge)
        if xg is None:
            xg = np.linspace(1.0, XMAX, N + 1)[1:]
        self.xg = xg
        X_all = np.concatenate([Ax, xg])
        order = np.argsort(X_all)
        self.X = X_all[order]
        self.isgrid = np.concatenate([np.zeros(len(Ax), bool), np.ones(len(xg), bool)])[order]
        self.V = np.concatenate([Ab, 0.5 * Phi(xg) / Phi(1.0)])[order]
        self.T = Phi(self.X)
        self.gi = np.where(self.isgrid)[0]
        self._prep()

    def _prep(self):
        self.tt = np.concatenate([[0.0], self.T[::-1]])
        self.vv = np.concatenate([[0.0], self.V[::-1]])

    def L(self, x):
        x = np.asarray(x, float)
        out = np.ones_like(x)
        pos = x > 0
        out[pos] = np.interp(Phi(x[pos]), self.tt, self.vv)
        return out

    def bellman_max(self, xs, taus, chunk=200):
        best = np.empty(len(xs))
        arg = np.empty(len(xs))
        sq = np.sqrt(1 - taus ** 2)
        for a in range(0, len(xs), chunk):
            xx = xs[a:a + chunk]
            Xp = (xx[:, None] + taus[None, :]) / sq[None, :]
            Xm = (xx[:, None] - taus[None, :]) / sq[None, :]
            R = 0.5 * (self.L(Xp) + self.L(Xm))
            j = R.argmax(axis=1)
            best[a:a + chunk] = R[np.arange(len(xx)), j]
            arg[a:a + chunk] = taus[j]
        return best, arg

    def step(self, taus):
        xs = self.X[self.gi]
        best, _ = self.bellman_max(xs, taus)
        newV = self.V.copy()
        newV[self.gi] = np.maximum(self.V[self.gi], best)
        tt = np.concatenate([[0.0], self.T[::-1]])
        vv = np.concatenate([[0.0], newV[::-1]])
        h = hull_idx(tt, vv)
        hv = np.interp(tt, tt[h], vv[h])[1:][::-1]
        newV = np.where(self.isgrid, hv, self.V)
        d = np.max(np.abs(newV - self.V))
        self.V = newV
        self._prep()
        return d

def tau_grid(NT):
    u = np.linspace(0, 1, NT + 2)[1:-1]
    taus = np.unique(np.concatenate([u ** 2, 1 - (1 - u) ** 2, u, u ** 3]))
    return taus[(taus > 0) & (taus < 1)]

if __name__ == '__main__':
    N = int(sys.argv[1]); XMAX = float(sys.argv[2]); NT = int(sys.argv[3]); nb = int(sys.argv[4])
    out = sys.argv[5]
    S = Lower(N, XMAX, nb)
    taus = tau_grid(NT)
    for it in range(1000):
        d = S.step(taus)
        c = S.L(np.array([np.sqrt(3)]))[0] / Phi(np.sqrt(3))
        if it % 10 == 0:
            print(it, d, repr(c), flush=True)
        if d < 1e-14:
            break
    print('final', it, d, repr(c))
    np.savez(out, X=S.X, V=S.V, isgrid=S.isgrid, taus=taus)
