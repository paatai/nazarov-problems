"""LP: is the delta-property along the transport rays of the Bourgain--Bobkov plan enough?

Given a closed set C (finite union of intervals) in K, mu, delta. T: mu_C -> mu increasing.
(I2) for every x in C: |B cap [y,x]| <= delta |x-y| for all y between T(x) and x   (ray information),
     B cap C = empty.
Maximize mu(B) over relaxed sets (densities b in [0,1]); compare with 1 - phi(mu(C)).
Variables: cumulative B-length Q_k at grid points y_k.
Optionally add (I1) only (H_T: y = T(x) only) or full core constraints (all y) for comparison.
"""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from common import M

def ray_lp(mu, Cints, delta, kappa, Ny=800, mode='I2', grid=None):
    al, be = mu.al, mu.be
    if grid is None:
        # equal-mu-mass grid plus C endpoints
        yg = mu.Finv(np.linspace(0, 1, Ny + 1)); yg[0] = al; yg[-1] = be
        extra = [c for ci in Cints for c in ci]
        yg = np.unique(np.concatenate([yg, extra]))
    else:
        yg = np.unique(grid)
    n = len(yg)
    inC = np.zeros(n, bool)
    for (c0, c1) in Cints:
        inC |= (yg >= c0 - 1e-15) & (yg <= c1 + 1e-15)
    cellC = np.zeros(n - 1, bool)
    for (c0, c1) in Cints:
        mid = 0.5 * (yg[:-1] + yg[1:])
        cellC |= (mid >= c0) & (mid <= c1)
    s = sum(mu.mass(c0, c1) for (c0, c1) in Cints)
    # T on C grid points: F(T(x)) = mu(C cap (al,x))/s
    def muC_left(x):
        return sum(mu.mass(c0, min(c1, x)) for (c0, c1) in Cints if x > c0)
    src = np.where(inC)[0]
    Tvals = np.array([float(mu.Finv(muC_left(yg[k]) / s)) for k in src])
    rows = []; cols = []; vals = []; rhs = []
    r = 0
    for kk, k in enumerate(src):
        x = yg[k]; Tx = Tvals[kk]
        if mode == 'I2':
            if Tx < x:
                ks = np.where((yg >= Tx - 1e-15) & (yg < x))[0]
            else:
                ks = np.where((yg > x) & (yg <= Tx + 1e-15))[0]
        elif mode == 'I1':
            # only the endpoint T(x): use nearest grid point inside the ray (conservative: the one closest to T(x))
            j = np.argmin(np.abs(yg - Tx))
            ks = np.array([j]) if j != k else np.array([], int)
        elif mode == 'full':
            ks = np.array([j for j in range(n) if j != k])
        for j in ks:
            # |B cap [yj, x]| = |Q_k - Q_j| <= delta |x - yj|
            if j < k:
                rows += [r, r]; cols += [k, j]; vals += [1.0, -1.0]; rhs.append(delta * (x - yg[j]))
            else:
                rows += [r, r]; cols += [j, k]; vals += [1.0, -1.0]; rhs.append(delta * (yg[j] - x))
            r += 1
    Aub = coo_matrix((vals, (rows, cols)), shape=(r, n)).tocsr()
    bub = np.array(rhs)
    # increments: 0 <= Q_{k+1} - Q_k <= len_k (0 on C cells)
    lens = np.diff(yg)
    rows2 = []; cols2 = []; vals2 = []; rhs2 = []
    rr = 0
    for k in range(n - 1):
        ub = 0.0 if cellC[k] else lens[k]
        rows2 += [rr, rr]; cols2 += [k + 1, k]; vals2 += [1.0, -1.0]; rhs2.append(ub); rr += 1
        rows2 += [rr, rr]; cols2 += [k + 1, k]; vals2 += [-1.0, 1.0]; rhs2.append(0.0); rr += 1
    A2 = coo_matrix((vals2, (rows2, cols2)), shape=(rr, n)).tocsr()
    from scipy.sparse import vstack
    Aall = vstack([Aub, A2]).tocsr(); ball = np.concatenate([bub, rhs2])
    # objective: maximize sum_k (Q_{k+1}-Q_k) * mu(cell_k)/len_k
    dens = (mu.F(yg[1:]) - mu.F(yg[:-1])) / np.maximum(lens, 1e-300)
    c = np.zeros(n)
    c[1:] -= dens; c[:-1] += dens   # minimize -sum dens_k (Q_{k+1}-Q_k)
    bounds = [(0, 0)] + [(0, None)] * (n - 1)
    res = linprog(c, A_ub=Aall, b_ub=ball, bounds=bounds, method='highs')
    if res.status != 0:
        return dict(status=res.status)
    Q = res.x
    b = np.diff(Q) / np.maximum(lens, 1e-300)
    muB = float(np.sum(np.diff(Q) * dens))
    target = 1.0 - float(M(s, 1.0, delta, kappa))
    return dict(status=0, muB=muB, bound=target, s=s, excess=muB - target, ratio=muB / target if target > 0 else np.nan,
                yg=yg, b=b, ncons=r)
