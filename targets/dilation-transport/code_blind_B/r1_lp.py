"""LP test of R1 (single-plan theorem) and of the equality structure R3.

Discretize K = (al, be) into N equal cells.  Variables: b_j in [0,1] (fraction of cell j in B; b_j = 0 on cells of C)
and cumulative Lebesgue measures S_j of B up to node j.  Constraints (I2): for every node x_k of C and every node y on the
closed segment between x_k and T(x_k) (plus the endpoint T(x_k) itself, by linear interpolation inside its cell),
|B cap (x_k, y)| <= delta |y - x_k|.  Objective: max sum_j b_j mu(cell_j).  The LP is a relaxation of the set problem
(cell averages of any admissible B are LP-feasible), so LP <= 1 - phi(s) (up to O(h)) is evidence for R1, and a value
above the bound would indicate a counterexample.

mode 'full'      : constraints from every node of C;
mode 'endpoints' : constraints only from the endpoints of the gaps (the only ones used in the written proof).

Also computed: the proof's intermediate bound  sum_P mu(P) psi(u_P)  (psi(u) = chi(u)/u), which must dominate the LP.
"""
import sys
import numpy as np
import scipy.sparse as sp
from scipy.optimize import linprog

rng = np.random.default_rng(20261209)


def phi(u, kap, dl):
    u = np.asarray(u, float)
    if kap == 0:
        return u ** dl
    return (dl * u ** kap + 1 - dl) ** (1 / kap)


def chi(w, kap, dl):
    return 1 - phi(1 - w, kap, dl)


def make_density(kind, kap, rng):
    """Return (al, be, p) with p a vectorized positive kappa-concave density (unnormalized) on (al, be)."""
    if kap == 1:
        return 0.0, 1.0, (lambda x: np.ones_like(x))
    g = kap / (1 - kap) if kap != 0 else None
    if kind == 'model':                       # nu_kappa (decreasing), truncated for kappa <= 0
        be = 1 / kap if kap > 0 else 6.0
        if kap == 0:
            return 0.0, be, (lambda x: np.exp(-x))
        return 0.0, be, (lambda x: np.maximum(1 - kap * x, 1e-300) ** (1 / kap - 1))
    if kind == 'refl':                        # reflected model (increasing)
        al, be, p = make_density('model', kap, rng)
        return -be, -al, (lambda x: p(-x))
    if kind == 'tent':                        # two-sided model with peak at c (kappa-concave)
        c = rng.uniform(0.3, 0.7)
        sl, sr = rng.uniform(0.5, 2.0, 2)
        if kap > 0:
            al, be = c - 1 / (kap * sl), c + 1 / (kap * sr)
        else:
            al, be = c - 5 / sl, c + 5 / sr
        def p(x):
            t = np.where(x < c, sl * (c - x), sr * (x - c))
            if kap == 0:
                return np.exp(-t)
            return np.maximum(1 - kap * t, 1e-300) ** (1 / kap - 1)
        return al, be, p
    # random: p^gamma = min of affine (kap>0), log p = min of affine (kap=0), p^gamma = max of affine (kap<0)
    al, be = 0.0, 1.0
    m = rng.integers(2, 5)
    sl = rng.normal(0, 3, m)
    xs = rng.uniform(al, be, m)
    if kap > 0:
        fun = lambda x: np.min([1 + sl[i] * (x - xs[i]) for i in range(m)], axis=0)
        lo = fun(np.linspace(al, be, 2001)).min()
        shift = max(0.0, 0.05 - lo)
        return al, be, (lambda x: (fun(x) + shift) ** (1 / g))
    if kap == 0:
        fun = lambda x: np.min([sl[i] * (x - xs[i]) for i in range(m)], axis=0)
        return al, be, (lambda x: np.exp(fun(x)))
    fun = lambda x: np.max([1 + sl[i] * (x - xs[i]) for i in range(m)], axis=0)
    lo = fun(np.linspace(al, be, 2001)).min()
    shift = max(0.0, 0.2 - lo)
    return al, be, (lambda x: (fun(x) + shift) ** (1 / g))


def setup(al, be, p, N, sub=40):
    xf = np.linspace(al, be, N * sub + 1)
    pf = p(xf)
    cf = np.concatenate([[0], np.cumsum((pf[1:] + pf[:-1]) / 2 * np.diff(xf))])
    Z = cf[-1]
    cf /= Z
    nodes = xf[::sub]
    Fn = cf[::sub]
    m = np.diff(Fn)
    return xf, cf, nodes, Fn, m


def solve(kap, dl, al, be, p, N, Ccells, Cpts, mode='full'):
    """Ccells: boolean array (N,) of cells in C; Cpts: extra isolated nodes of C (indices)."""
    xf, cf, nodes, Fn, m = setup(al, be, p, N)
    h = nodes[1] - nodes[0]
    s = m[Ccells].sum()
    # nodes of C: endpoints of C cells and isolated points; F_C at nodes
    Cnode = np.zeros(N + 1, bool)
    Cnode[:-1] |= Ccells
    Cnode[1:] |= Ccells
    Cnode[list(Cpts)] = True
    Cnode[0] = Cnode[0] and False   # al not in K
    Cnode[-1] = Cnode[-1] and False
    FC = np.concatenate([[0], np.cumsum(np.where(Ccells, m, 0.0))]) / s
    T = np.interp(FC, cf, xf)
    # gap endpoints
    gapcell = ~Ccells
    ends = []
    for k in range(1, N):
        if Cnode[k] and (gapcell[k - 1] or gapcell[k]):
            ends.append(k)
    src = [k for k in range(1, N) if Cnode[k]] if mode == 'full' else ends
    nv = (N + 1) + N            # S_0..S_N, b_1..b_N  (b index j -> cell j, j=0..N-1)
    iS = lambda j: j
    ib = lambda j: N + 1 + j
    rows, cols, vals, rhs = [], [], [], []
    r = 0
    for k in src:
        z = T[k]
        xk = nodes[k]
        if z > xk + 1e-15:
            jmax = np.searchsorted(nodes, z, side='right') - 1     # nodes[jmax] <= z
            for j in range(k + 1, jmax + 1):
                rows += [r, r]; cols += [iS(j), iS(k)]; vals += [1, -1]; rhs.append(dl * (nodes[j] - xk)); r += 1
            if jmax < N and z > nodes[jmax] + 1e-15:
                rows += [r, r, r]; cols += [iS(jmax), ib(jmax), iS(k)]; vals += [1, z - nodes[jmax], -1]
                rhs.append(dl * (z - xk)); r += 1
        elif z < xk - 1e-15:
            jmin = np.searchsorted(nodes, z, side='left')            # nodes[jmin] >= z
            for j in range(jmin, k):
                rows += [r, r]; cols += [iS(k), iS(j)]; vals += [1, -1]; rhs.append(dl * (xk - nodes[j])); r += 1
            if jmin > 0 and z < nodes[jmin] - 1e-15:
                rows += [r, r, r]; cols += [iS(k), iS(jmin), ib(jmin - 1)]; vals += [1, -1, nodes[jmin] - z]
                rhs.append(dl * (xk - z)); r += 1
    A_ub = sp.csr_matrix((vals, (rows, cols)), shape=(r, nv)) if r else None
    b_ub = np.array(rhs) if r else None
    er, ec, ev = [], [], []
    for j in range(N):
        er += [j, j, j]; ec += [iS(j + 1), iS(j), ib(j)]; ev += [1, -1, -h]
    er += [N]; ec += [iS(0)]; ev += [1]
    A_eq = sp.csr_matrix((ev, (er, ec)), shape=(N + 1, nv))
    b_eq = np.zeros(N + 1)
    bounds = [(None, None)] * (N + 1) + [(0, 0) if Ccells[j] else (0, 1) for j in range(N)]
    c = np.zeros(nv)
    c[N + 1:] = -m
    res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=bounds, method='highs')
    lp = -res.fun
    # proof bound: pieces of each gap
    psi = lambda u: chi(u, kap, dl) / u if u > 0 else 0.0
    pb = 0.0
    # gaps as maximal runs of gap cells, split by isolated C points
    j = 0
    while j < N:
        if Ccells[j]:
            j += 1; continue
        a = j
        while j < N and not Ccells[j] and not (j > a and j in Cpts):
            j += 1
        bnode = j
        anode = a
        Fa, Fb = Fn[anode], Fn[bnode]
        zF = FC[anode] if anode > 0 else 0.0
        # right-moving piece (a, min(z,b)), left-moving piece (max(z,a), b)
        if anode > 0 and zF > Fa:
            Fbp = min(zF, Fb)
            pb += (Fbp - Fa) * psi(1 - Fa / Fbp)
        if bnode < N and zF < Fb:
            Fap = max(zF, Fa)
            pb += (Fb - Fap) * psi((Fb - Fap) / (1 - Fap))
    return lp, 1 - phi(s, kap, dl), pb, s, res.status


def random_C(N, rng, ngaps):
    cuts = np.sort(rng.choice(np.arange(2, N - 1), 2 * ngaps, replace=False))
    C = np.ones(N, bool)
    for i in range(ngaps):
        C[cuts[2 * i]:cuts[2 * i + 1]] = False
    if rng.random() < 0.3:      # boundary gaps
        C[:rng.integers(1, N // 6)] = False
    if rng.random() < 0.3:
        C[N - rng.integers(1, N // 6):] = False
    if C.sum() == 0:
        C[N // 2] = True
    return C, set()


if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 240
    trials = int(sys.argv[2]) if len(sys.argv) > 2 else 60
    worst = {}
    print(f"N={N} cells, {trials} random trials per kappa (modes alternate full/endpoints)")
    print("worst case fields: delta, density kind, #interior gaps requested, mode, s, LP, 1-phi(s), LP/(1-phi), proofbound/(1-phi)")
    nviol = 0
    for kap in [-1.0, -0.4, 0.0, 0.25, 0.5, 0.8, 1.0]:
        wr = 0
        for t in range(trials):
            dl = float(rng.uniform(0.1, 0.9))
            kind = str(rng.choice(['model', 'refl', 'tent', 'random']))
            al, be, p = make_density(kind, kap, rng)
            ng = int(rng.integers(1, 6))
            C, pts = random_C(N, rng, ng)
            mode = 'full' if t % 2 == 0 else 'endpoints'
            lp, bd, pb, s, st = solve(kap, dl, al, be, p, N, C, pts, mode)
            if not (0 < s < 1) or st != 0:
                continue
            ratio = lp / bd
            if lp > pb + 2e-3 or ratio > 1 + 2e-3:
                nviol += 1
                print("  VIOLATION", kap, dl, kind, ng, mode, s, lp, bd, pb)
            if ratio > wr:
                wr = ratio
                worst[kap] = (round(dl, 3), kind, ng, mode, round(float(s), 4), round(float(lp), 5), round(float(bd), 5),
                              round(float(ratio), 4), round(float(pb / bd), 4))
        print(f"kappa={kap:5}: max LP/(1-phi(s)) = {wr:.4f}   worst case {worst.get(kap)}")
    print("violations (LP > 1-phi(s) + 2e-3 relative, or LP > proof bound + 2e-3):", nviol)
