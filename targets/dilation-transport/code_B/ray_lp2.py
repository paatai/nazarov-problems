"""Fast LP for the ray information (I2) of the BB plan, using the reduction to gap endpoints.

For a gap J=(a,b) of C with BB centre z = T(a) = T(b):
  if z < b: |B cap (y,b)| <= delta (b-y) for all y in [max(z, al), b)      (suffix constraint from b, up to z)
  if z > a: |B cap (a,y)| <= delta (y-a) for all y in (a, min(z, be)]     (prefix constraint from a, up to z)
(constraints from interior points of components of C are implied by these.)
mode 'I2' as above; mode 'full': the same constraints with z replaced by the ends of K (= the full core property).
Relaxed sets b in [0,1]; maximize mu(B); compare with 1 - phi(mu(C)).
"""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix, vstack
from common import M

def bb_centres(mu, Cints):
    s = sum(mu.mass(c0, c1) for (c0, c1) in Cints)
    cum = 0.0; zs = []
    for k in range(len(Cints) - 1):
        cum += mu.mass(*Cints[k])
        zs.append(float(mu.Finv(cum / s)))
    return s, zs

def ray_lp2(mu, Cints, delta, kappa, Nu=4000, Nm=2000, mode='I2'):
    al, be = mu.al, mu.be
    s, zs = bb_centres(mu, Cints)
    gaps = []
    if Cints[0][0] > al + 1e-12:
        gaps.append((al, Cints[0][0], al))          # left boundary gap, centre = al
    for k in range(len(Cints) - 1):
        gaps.append((Cints[k][1], Cints[k + 1][0], zs[k]))
    if Cints[-1][1] < be - 1e-12:
        gaps.append((Cints[-1][1], be, be))         # right boundary gap, centre = be
    ends = [al, be] + [c for ci in Cints for c in ci] + [g[2] for g in gaps]
    yg = np.unique(np.concatenate([np.linspace(al, be, Nu + 1), mu.Finv(np.linspace(0, 1, Nm + 1)), ends]))
    yg = yg[(yg >= al) & (yg <= be)]
    n = len(yg)
    mid = 0.5 * (yg[:-1] + yg[1:])
    cellC = np.zeros(n - 1, bool)
    for (c0, c1) in Cints:
        cellC |= (mid > c0) & (mid < c1)
    rows = []; cols = []; vals = []; rhs = []; r = 0
    for (a, b, z) in gaps:
        ia = np.searchsorted(yg, a); ib = np.searchsorted(yg, b)
        if mode == 'full':
            zl, zr = al, be
        else:
            zl, zr = z, z
        if zl < b and b < be - 1e-12:
            # suffix from b down to max(zl, al)
            js = np.where((yg >= max(zl, al) - 1e-15) & (yg < b))[0]
            for j in js:
                rows += [r, r]; cols += [ib, j]; vals += [1.0, -1.0]; rhs.append(delta * (b - yg[j])); r += 1
        if zr > a and a > al + 1e-12:
            js = np.where((yg > a) & (yg <= min(zr, be) + 1e-15))[0]
            for j in js:
                rows += [r, r]; cols += [j, ia]; vals += [1.0, -1.0]; rhs.append(delta * (yg[j] - a)); r += 1
    lens = np.diff(yg)
    k = np.arange(n - 1)
    ub = np.where(cellC, 0.0, lens)
    rows2 = np.concatenate([np.arange(n - 1), np.arange(n - 1)]) + r
    cols2 = np.concatenate([k + 1, k]); vals2 = np.concatenate([np.ones(n - 1), -np.ones(n - 1)])
    Aub = coo_matrix((np.concatenate([vals, vals2]), (np.concatenate([rows, rows2]), np.concatenate([cols, cols2]))),
                     shape=(r + n - 1, n)).tocsr()
    bub = np.concatenate([rhs, ub])
    # nonnegativity of increments: Q_{k+1} - Q_k >= 0
    Aneg = coo_matrix((np.concatenate([-np.ones(n - 1), np.ones(n - 1)]), (np.concatenate([k, k]), np.concatenate([k + 1, k]))),
                      shape=(n - 1, n)).tocsr()
    A = vstack([Aub, Aneg]).tocsr(); bvec = np.concatenate([bub, np.zeros(n - 1)])
    dens = (mu.F(yg[1:]) - mu.F(yg[:-1])) / np.maximum(lens, 1e-300)
    c = np.zeros(n); c[1:] -= dens; c[:-1] += dens
    bounds = [(0, 0)] + [(0, None)] * (n - 1)
    res = linprog(c, A_ub=A, b_ub=bvec, bounds=bounds, method='highs')
    if res.status != 0:
        return dict(status=res.status)
    Q = res.x
    muB = float(np.sum(np.diff(Q) * dens))
    target = 1.0 - float(M(s, 1.0, delta, kappa))
    return dict(status=0, muB=muB, bound=target, s=s, ratio=muB / target, excess=muB - target, yg=yg,
                b=np.diff(Q) / np.maximum(lens, 1e-300), gaps=gaps, ncons=r)
