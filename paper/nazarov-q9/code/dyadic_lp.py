"""Dyadic model of the fancy maximal function.

Leaves x = 0..2^D-1 of the dyadic tree on [0,1) (each of measure 2^-D).  Offsets a in [0, A].
Masses mu_a (finite measures, constant on leaves).  For a time n,
    X_n(x) = sum_a 2^{r} mu_a(D_r(x)),  r = n + a,
with D_r(x) the dyadic interval of length 2^{-r} containing x (r < 0: [0,2^{-r}) contains everything;
r > D: the leaf, density 2^D mu_a(leaf)).
Fancy maximal function: MX(x) = max_n X_n(x).

For a fixed time function tau (leaf -> n), the LP
    min sum_a mu_a([0,1))  s.t.  X_{tau(x)}(x) >= 1 for every leaf x
gives a configuration with weak-type ratio >= 1/LP.  Alternating with tau(x) = argmax_n X_n(x) is a
heuristic local search.
"""
import numpy as np
import scipy.sparse as sp
from scipy.optimize import linprog


def node_id(D, r, i):
    # nodes stored level by level: level r occupies [2^r - 1, 2^{r+1} - 1)
    return (1 << r) - 1 + i


def build_lp(D, A, tau):
    """Variables v[a, node] (a = 0..A, node = 0..2^{D+1}-2).  Returns (c, A_ub, b_ub, A_eq, b_eq, nvar)."""
    nnode = (1 << (D + 1)) - 1
    nvar = (A + 1) * nnode
    var = lambda a, nid: a * nnode + nid
    # equality (tree additivity)
    rows, cols, vals = [], [], []
    ne = 0
    for a in range(A + 1):
        for r in range(D):
            for i in range(1 << r):
                rows += [ne, ne, ne]
                cols += [var(a, node_id(D, r, i)), var(a, node_id(D, r + 1, 2 * i)), var(a, node_id(D, r + 1, 2 * i + 1))]
                vals += [1.0, -1.0, -1.0]
                ne += 1
    A_eq = sp.csr_matrix((vals, (rows, cols)), shape=(ne, nvar))
    b_eq = np.zeros(ne)
    # coverage  -sum coef * v <= -1
    rows, cols, vals = [], [], []
    N = 1 << D
    for x in range(N):
        n = tau[x]
        for a in range(A + 1):
            r = n + a
            if r < 0:
                rows.append(x); cols.append(var(a, node_id(D, 0, 0))); vals.append(-(2.0 ** r))
            elif r <= D:
                rows.append(x); cols.append(var(a, node_id(D, r, x >> (D - r)))); vals.append(-(2.0 ** r))
            else:
                rows.append(x); cols.append(var(a, node_id(D, D, x))); vals.append(-(2.0 ** D))
    A_ub = sp.csr_matrix((vals, (rows, cols)), shape=(N, nvar))
    b_ub = -np.ones(N)
    c = np.zeros(nvar)
    for a in range(A + 1):
        c[var(a, 0)] = 1.0
    return c, A_ub, b_ub, A_eq, b_eq, nvar, nnode


def solve_lp(D, A, tau):
    c, A_ub, b_ub, A_eq, b_eq, nvar, nnode = build_lp(D, A, tau)
    res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=(0, None), method='highs')
    assert res.status == 0, res.message
    v = res.x.reshape(A + 1, nnode)
    leaf = v[:, (1 << D) - 1:]  # masses on leaves, shape (A+1, 2^D)
    return res.fun, np.maximum(leaf, 0.0)


def X_all(D, A, leafmass, nmin, nmax):
    """X[n - nmin, x] for n in [nmin, nmax]."""
    N = 1 << D
    # prefix structure: mass of level-r interval containing x, for each a
    lev = []
    for r in range(D + 1):
        blk = leafmass.reshape(A + 1, 1 << r, N >> r).sum(axis=2)  # (A+1, 2^r)
        lev.append(np.repeat(blk, N >> r, axis=1))                 # (A+1, N)
    tot = leafmass.sum(axis=1)  # (A+1,)
    out = np.zeros((nmax - nmin + 1, N))
    for n in range(nmin, nmax + 1):
        s = np.zeros(N)
        for a in range(A + 1):
            r = n + a
            if r < 0:
                s += (2.0 ** r) * tot[a]
            elif r <= D:
                s += (2.0 ** r) * lev[r][a]
            else:
                s += (2.0 ** D) * lev[D][a]
        out[n - nmin] = s
    return out


def weak_ratio(D, A, leafmass):
    nmin, nmax = -A - 2, D + 2
    X = X_all(D, A, leafmass, nmin, nmax)
    MX = X.max(axis=0)
    mass = leafmass.sum()
    Ms = np.sort(MX)[::-1]
    meas = np.arange(1, len(Ms) + 1) / len(Ms)
    return float(np.max(Ms * meas) / mass), MX, X


def alternate(D, A, tau0, iters=30, verbose=False):
    tau = np.array(tau0, dtype=int)
    best = (0, None, None)
    nmin = -A - 2
    for it in range(iters):
        lp, leaf = solve_lp(D, A, tau)
        r, MX, X = weak_ratio(D, A, leaf)
        if verbose:
            print(f'  it {it}: LP ratio {1/lp:.4f}  true weak ratio {r:.4f}  tau range [{tau.min()},{tau.max()}]')
        if r > best[0] + 1e-12:
            best = (r, tau.copy(), leaf.copy())
        newtau = X.argmax(axis=0) + nmin
        if np.array_equal(newtau, tau):
            break
        tau = newtau
    return best


if __name__ == '__main__':
    import sys
    rng = np.random.default_rng(1)
    for D in [6, 8, 10]:
        A = D
        N = 1 << D
        trials = {
            'const': np.zeros(N, int),
            'dist0': np.array([D - int(x).bit_length() for x in range(N)]),  # = level of common ancestor with 0
            'popcount': np.array([bin(x).count('1') for x in range(N)]),
            'random': rng.integers(0, D, N),
        }
        for name, t0 in trials.items():
            r, tau, leaf = alternate(D, A, t0, iters=40)
            print(f'D={D} init={name:9s} best true weak ratio {r:.4f}')
        sys.stdout.flush()
