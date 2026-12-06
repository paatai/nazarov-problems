"""Exploratory (non-rigorous, float64) lower value iteration for the CWW Bellman function.

B is the least supersolution of B(x) >= (B(X(x,t)) + B(X(x,-t)))/2, X(x,t) = (x+t)/sqrt(1-t^2),
B = 1 on (-inf,0].  Known: B = 1 - A^{-1} on [0,1] (dyadic suspension bridge), B o Psi concave
(Psi = Phi^{-1}), B/Phi nondecreasing.  We iterate from below:
    L <- concave hull (in t = Phi(x)) of max(L, T L) on a grid in (1, XMAX],
with L fixed (exact) on [0,1] and the point (t=0, v=0) included (ratio monotonicity).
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
    """x-values A(k/2^n), k=0..2^(n-1); B-values 1-k/2^n."""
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

def upper_hull_concave(t, v):
    """Least concave majorant of points (t,v), t increasing. Returns hull values at all t."""
    # monotone chain upper hull
    hull = []
    for i in range(len(t)):
        while len(hull) >= 2:
            i1, i2 = hull[-2], hull[-1]
            # remove i2 if it lies below segment i1-i
            if (v[i2] - v[i1]) * (t[i] - t[i1]) <= (v[i] - v[i1]) * (t[i2] - t[i1]):
                hull.pop()
            else:
                break
        hull.append(i)
    hull = np.array(hull)
    return np.interp(t, t[hull], v[hull])

def main(N=1500, XMAX=5.0, NT=3000, iters=200, nbridge=14):
    Ax, Ab = bridge(nbridge)
    xg = np.linspace(1.0, XMAX, N + 1)[1:]
    # all nodes sorted by x
    X_all = np.concatenate([Ax, xg])
    order = np.argsort(X_all)
    X_all = X_all[order]
    isgrid = np.concatenate([np.zeros(len(Ax), bool), np.ones(N, bool)])[order]
    V_all = np.concatenate([Ab, 0.5 * Phi(xg) / Phi(1.0)])[order]
    # t coordinates (decreasing in x); work with increasing t arrays
    T_all = Phi(X_all)
    # tau grid: dense near 0 and near 1
    u = np.linspace(0, 1, NT + 2)[1:-1]
    taus = np.unique(np.concatenate([u ** 2, 1 - (1 - u) ** 2, u]))
    taus = taus[(taus > 0) & (taus < 1)]
    gi = np.where(isgrid)[0]
    xs = X_all[gi]

    def Lval(x):
        # L at points x (any shape); x<=0 -> 1 ; beyond XMAX: ratio extension
        x = np.asarray(x)
        out = np.ones_like(x)
        pos = x > 0
        t = Phi(x[pos])
        tt = T_all[::-1]
        vv = V_all[::-1]
        # include origin (t=0,v=0)
        tt2 = np.concatenate([[0.0], tt])
        vv2 = np.concatenate([[0.0], vv])
        out[pos] = np.interp(t, tt2, vv2)
        return out

    hist = []
    for it in range(iters):
        sq = np.sqrt(1 - taus ** 2)
        Xp = (xs[:, None] + taus[None, :]) / sq[None, :]
        Xm = (xs[:, None] - taus[None, :]) / sq[None, :]
        R = 0.5 * (Lval(Xp) + Lval(Xm))
        best = R.max(axis=1)
        newV = V_all.copy()
        newV[gi] = np.maximum(V_all[gi], best)
        # concave hull in t (increasing t means decreasing x)
        tt = np.concatenate([[0.0], T_all[::-1]])
        vv = np.concatenate([[0.0], newV[::-1]])
        hv = upper_hull_concave(tt, vv)[1:][::-1]
        # keep exact bridge values on [0,1] (hull could only raise them if inconsistent)
        newV = np.where(isgrid, hv, V_all)
        delta = np.max(np.abs(newV - V_all))
        V_all = newV
        c_est = Lval(np.array([np.sqrt(3)]))[0] / Phi(np.sqrt(3))
        ratio = V_all[gi] / Phi(xs)
        hist.append((it, delta, c_est, ratio.max()))
        if it % 10 == 0 or delta < 1e-13:
            print(it, delta, c_est, ratio.max(), flush=True)
        if delta < 1e-13:
            break
    np.savez('explore_out.npz', X_all=X_all, V_all=V_all, isgrid=isgrid, taus=taus, xs=xs)
    # report argmax tau structure
    sq = np.sqrt(1 - taus ** 2)
    Xp = (xs[:, None] + taus[None, :]) / sq[None, :]
    Xm = (xs[:, None] - taus[None, :]) / sq[None, :]
    R = 0.5 * (Lval(Xp) + Lval(Xm))
    Lx = Lval(xs)
    jb = R.argmax(axis=1)
    for i in range(0, len(xs), max(1, len(xs) // 60)):
        print('x=%.4f L=%.8f L/Phi=%.6f  best tau=%.4f  X-=%.4f X+=%.4f  gap=%.2e' % (
            xs[i], Lx[i], Lx[i] / Phi(xs[i]), taus[jb[i]], Xm[i, jb[i]], Xp[i, jb[i]], Lx[i] - R[i, jb[i]]))

if __name__ == '__main__':
    args = [float(a) for a in sys.argv[1:]]
    kw = {}
    names = ['N', 'XMAX', 'NT', 'iters', 'nbridge']
    for n, a in zip(names, args):
        kw[n] = int(a) if n != 'XMAX' else a
    main(**kw)
