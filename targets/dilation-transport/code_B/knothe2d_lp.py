"""2D test of the ray information for a Knothe plan.

mu = Unif(0,1) x Exp(1) (log-concave, kappa = 0).  C = {x2 >= h_j on column j} (h piecewise constant on n1 columns, multiple of
the row height), so C is a union of cells and s = sum_j d1 exp(-h_j).  Knothe map of mu_C -> mu (x1 first):
  T1 = monotone map of the marginal density ~ exp(-h_j) onto Unif(0,1) (piecewise linear), T2(x1,x2) = x2 - h_j.
Relaxed B: density b_c in [0,1] on the cells below h.  Constraints (I2): for sampled x in C and every point y of the segment
[x, T(x)], |B cap [x,y]|_1 <= delta |x-y|, imposed at the exits of B-eligible cells (sufficient for cellwise-constant b).
Cumulative variables q along each ray keep the matrix sparse.  Objective: max mu(B); compare with chi(1-s) = 1 - s^delta.
"""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix


def setup(hfun, n1, d2):
    d1 = 1.0 / n1
    xc = (np.arange(n1) + 0.5) * d1
    h = d2 * np.round(hfun(xc) / d2)
    s = float(np.sum(d1 * np.exp(-h)))
    cum = np.concatenate([[0.0], np.cumsum(d1 * np.exp(-h))])
    return d1, h, s, cum


def T1(x1, n1, d1, h, s, cum):
    j = np.minimum((x1 / d1).astype(int), n1 - 1)
    return (cum[j] + (x1 - j * d1) * np.exp(-h[j])) / s


def ray_cells(x, y, d1, d2, n1, nrow):
    """cells crossed by the segment x -> y with parameter intervals [l0, l1] (l in [0,1])."""
    lam = [0.0, 1.0]
    for k in range(2):
        a, b = x[k], y[k]
        dk = d1 if k == 0 else d2
        if abs(b - a) > 1e-15:
            lo, hi = min(a, b), max(a, b)
            g = np.arange(np.ceil(lo / dk), np.floor(hi / dk) + 1) * dk
            lam += list((g - a) / (b - a))
    lam = np.unique(np.clip(lam, 0, 1))
    out = []
    for l0, l1 in zip(lam[:-1], lam[1:]):
        if l1 - l0 < 1e-13:
            continue
        m = 0.5 * (l0 + l1)
        p = x + m * (y - x)
        j = int(min(max(p[0] / d1, 0), n1 - 1e-9)); i = int(p[1] / d2)
        if i < nrow:
            out.append((j, i, l0, l1))
    return out


def knothe_lp(hfun, delta, n1=40, d2=0.025, nx_per_col=3, heights=(0.0, 0.1, 0.25, 0.5, 1.0), verbose=False, method='highs', edges=False):
    d1, h, s, cum = setup(hfun, n1, d2)
    nrow = int(round(h.max() / d2))
    elig = np.zeros((n1, nrow), bool)
    for j in range(n1):
        elig[j, :int(round(h[j] / d2))] = True
    idx = -np.ones((n1, nrow), int); idx[elig] = np.arange(elig.sum())
    nb = int(elig.sum())
    rows_i = np.arange(nrow)
    cellmass = d1 * (np.exp(-rows_i * d2) - np.exp(-(rows_i + 1) * d2))
    # rays
    eq_r, eq_c, eq_v = [], [], []
    qub = []
    nq = 0; neq = 0
    for j in range(n1):
        xs_col = [(j + (a + 0.5) / nx_per_col) * d1 for a in range(nx_per_col)]
        if edges:
            xs_col += [j * d1 + 1e-9, (j + 1) * d1 - 1e-9]
        for x1 in xs_col:
            t1 = float(T1(np.array([x1]), n1, d1, h, s, cum)[0])
            for hh in heights:
                x2 = h[j] + hh * h.max()
                x = np.array([x1, x2]); y = np.array([t1, x2 - h[j]])
                cells = [(jj, ii, l0, l1) for (jj, ii, l0, l1) in ray_cells(x, y, d1, d2, n1, nrow) if elig[jj, ii]]
                prev = None
                for (jj, ii, l0, l1) in cells:
                    # q_new - q_prev - (l1-l0) b = 0
                    qn = nb + nq
                    eq_r += [neq, neq]; eq_c += [qn, idx[jj, ii]]; eq_v += [1.0, -(l1 - l0)]
                    if prev is not None:
                        eq_r.append(neq); eq_c.append(prev); eq_v.append(-1.0)
                    qub.append(delta * l1)
                    prev = qn; nq += 1; neq += 1
    nvar = nb + nq
    Aeq = coo_matrix((eq_v, (eq_r, eq_c)), shape=(neq, nvar)).tocsr()
    c = np.zeros(nvar)
    bm = np.zeros(nb)
    for j in range(n1):
        for i in range(nrow):
            if elig[j, i]:
                bm[idx[j, i]] = cellmass[i]
    c[:nb] = -bm
    bounds = [(0, 1)] * nb + [(0, u) for u in qub]
    res = linprog(c, A_eq=Aeq, b_eq=np.zeros(neq), bounds=bounds, method=method)
    if res.status != 0:
        return dict(status=res.status, msg=res.message)
    muB = -res.fun
    target = 1 - s ** delta
    b = np.zeros((n1, nrow)); b[elig] = res.x[:nb]
    fib = float(np.sum(d1 * (1 - np.exp(-delta * h))))
    return dict(status=0, muB=muB, target=target, ratio=muB / target, s=s, fibrewise=fib, b=b, h=h, nvar=nvar, neq=neq,
                d1=d1, d2=d2)


if __name__ == '__main__':
    import sys, time
    cases = {
        'linear 0.3+1.2x': lambda x: 0.3 + 1.2 * x,
        'two-level 0.4/1.6': lambda x: np.where(x < 0.5, 0.4, 1.6),
        'steep 0.1+2.5x': lambda x: 0.1 + 2.5 * x,
        'V-shape': lambda x: 0.3 + 2.0 * np.abs(x - 0.5),
        'constant 1.0': lambda x: 1.0 + 0 * x,
    }
    for delta in [0.5, 0.25, 0.8]:
        for name, hf in cases.items():
            for (n1, d2, nxc) in [(30, 0.04, 2), (60, 0.02, 3)]:
                t0 = time.time()
                r = knothe_lp(hf, delta, n1=n1, d2=d2, nx_per_col=nxc)
                if r['status'] != 0:
                    print(name, delta, 'LP status', r); continue
                print(f"delta={delta} {name:18s} n1={n1:3d} d2={d2}: max muB={r['muB']:.5f} target={r['target']:.5f} "
                      f"ratio={r['ratio']:.4f} fibrewise-extremal={r['fibrewise']:.5f} (vars {r['nvar']}, {time.time()-t0:.1f}s)",
                      flush=True)
