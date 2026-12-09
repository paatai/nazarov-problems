"""LP relaxation for piecewise-time Bourgain--Bobkov plans (class PT of constructor_B.md).

A PT plan: Borel partition C = U P_j, times tau_j in [0,1], images T_{tau_j}(P_j) pairwise disjoint subsets of A.
Scheme's conclusion: mu(A) >= sum_j g(tau_j) mu_C(P_j).
Relaxation: pi[i,l] = fraction of source cell i sent at time tau_l (sum_l pi[i,l] <= 1); the image of cell i at time tau_l
is the interval I_il (T_tau monotone on a component of C); its true mu-mass is spread over y-cells proportionally to mu;
constraint: total image mass in each y-cell <= mu(A cap cell). Objective: sum pi[i,l] m_i g(tau_l).
(Evidence only: tau is discretized and images are smeared over y-cells.)
"""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from common import Measure, M
from vt_greedy import setup

def pt_lp(mu, Bint, delta, kappa, Nx=300, Nt=61, Ny=600, verbose=False, full=True):
    mask, Cints, Gn, s = setup(mu, Bint, delta)
    # source cells: equal mu_C mass, split at C-component boundaries
    ub = np.linspace(0, 1, Nx + 1)
    def Ginv(u):
        idx = np.searchsorted(Gn, u, side='left'); idx = np.clip(idx, 1, len(Gn) - 1)
        x0 = mu.xs[idx - 1]; x1 = mu.xs[idx]; g0 = Gn[idx - 1]; g1 = Gn[idx]
        lam = np.where(g1 > g0, (u - g0) / np.maximum(g1 - g0, 1e-300), 0.0)
        return x0 + lam * (x1 - x0)
    # boundaries in u of C components
    compu = sorted(set([float(np.interp(c[1], mu.xs, Gn)) for c in Cints[:-1]]))
    ub = np.unique(np.concatenate([ub, compu]))
    cells = []
    for a, b in zip(ub[:-1], ub[1:]):
        if b - a < 1e-12:
            continue
        xa = Ginv(np.array([a + 1e-12]))[0]; xb = Ginv(np.array([b - 1e-12]))[0]
        Ta = mu.Finv(a); Tb = mu.Finv(b)
        cells.append((b - a, xa, xb, Ta, Tb))
    taus = np.linspace(0, 1, Nt)
    gt = M(s, 1.0, taus, kappa)
    # y-cells: equal mu-mass
    yb = mu.Finv(np.linspace(0, 1, Ny + 1)); yb[0] = mu.al; yb[-1] = mu.be
    Fyb = mu.F(yb)
    # mu(A cap cell)
    Bmass = np.zeros(Ny)
    for (l, r) in Bint:
        lo = np.maximum(yb[:-1], l); hi = np.minimum(yb[1:], r)
        ok = hi > lo
        Bmass[ok] += mu.F(hi[ok]) - mu.F(lo[ok])
    cap = (Fyb[1:] - Fyb[:-1]) - Bmass
    rows = []; cols = []; vals = []; cobj = []
    var = 0
    nb = len(cells)
    src_rows = []; src_cols = []
    for i, (m, xa, xb, Ta, Tb) in enumerate(cells):
        for l, t in enumerate(taus):
            ya = t * xa + (1 - t) * Ta; yb_ = t * xb + (1 - t) * Tb
            lo, hi = min(ya, yb_), max(ya, yb_)
            Flo, Fhi = mu.F(lo), mu.F(hi)
            # distribute over y-cells
            j0 = max(np.searchsorted(yb, lo, side='right') - 1, 0)
            j1 = min(np.searchsorted(yb, hi, side='left'), Ny)
            for j in range(j0, j1):
                ov = min(Fhi, Fyb[j + 1]) - max(Flo, Fyb[j])
                if ov > 0:
                    rows.append(j); cols.append(var); vals.append(ov * 1.0)
            cobj.append(-m * gt[l])
            src_rows.append(i); src_cols.append(var)
            var += 1
    A1 = coo_matrix((vals, (rows, cols)), shape=(Ny, var))
    A2 = coo_matrix((np.ones(len(src_rows)), (src_rows, src_cols)), shape=(nb, var))
    from scipy.sparse import vstack
    if full:  # every source cell is sent (no discarding): sum_l pi[i,l] = 1
        res = linprog(np.array(cobj), A_ub=A1.tocsr(), b_ub=cap, A_eq=A2.tocsr(), b_eq=np.ones(nb),
                      bounds=(0, 1), method='highs')
    else:
        Aub = vstack([A1, A2]).tocsr()
        bub = np.concatenate([cap, np.ones(nb)])
        res = linprog(np.array(cobj), A_ub=Aub, b_ub=bub, bounds=(0, 1), method='highs')
    val = -res.fun if res.status == 0 else np.nan
    target = float(M(s, 1.0, delta, kappa))
    muA = 1.0 - sum(mu.mass(l, r) for (l, r) in Bint)
    return dict(lp=val, target=target, s=s, muA=muA, status=res.status, nvar=var)
