# Theorem 1 (b) in the plane, discrete test (evidence only): mu uniform on the square (kappa = 1/2), n x n pixels.
# C = random union of discs and half planes. The optimal plan from mu_C to mu for the cost |x-y| is computed as a linear program.
# A = (all points at distance <= 3.5 pixels from C) united with random discs. So pieces [x,y'] shorter than 3.5 pixels lie in A and can be left out.
# delta* = sup of 1-|A cap [x,y']|/|x-y'| over the pairs (x,y) of the plan and the longer pieces y' in [x,y] (sampled);
# printed is mu(A) - (delta* mu(C)^(1/2) + 1 - delta*)^2, which must be >= 0 up to the pixel error. Two resolutions.
# Also tested: the dual potential of the program is 1-Lipschitz and has slope one on the pairs of the plan (statement (a)).
import sys

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

rng = np.random.default_rng(7)
n = int(sys.argv[1])
g = (np.arange(n) + 0.5) / n
P = np.array([(a, b) for a in g for b in g])
NN = len(P)


def pixels(kind):
    if kind == 0:
        c, r = rng.uniform(0.1, 0.9, 2), rng.uniform(0.2, 0.45)
        return ((P - c) ** 2).sum(1) < r * r
    v = rng.normal(size=2)
    v /= np.linalg.norm(v)
    return (P - 0.5) @ v < rng.uniform(-0.3, 0.0)


def solve(C):
    I = np.nonzero(C)[0]
    m = len(I)
    cost = np.linalg.norm(P[I][:, None] - P[None], axis=2)
    r, c = np.divmod(np.arange(m * NN), NN)
    var = np.arange(m * NN)
    A_eq = coo_matrix((np.ones(2 * m * NN), (np.r_[r, m + c], np.r_[var, var])), shape=(m + NN, m * NN)).tocsr()
    res = linprog(cost.ravel(), A_eq=A_eq, b_eq=np.r_[np.full(m, 1 / m), np.full(NN, 1 / NN)], bounds=(0, None), method='highs')
    assert res.status == 0, res.message
    dual = res.eqlin.marginals
    return I, cost, res.x.reshape(m, NN), dual[:m], -dual[m:]


worst, lines, gap_a = np.inf, [], 0.0
for trial in range(8):
    C = pixels(trial % 2) if trial < 4 else pixels(0) & ~pixels(1) | pixels(1) & pixels(0)
    while not 0.04 < C.mean() < 0.3:
        C = pixels(0) & pixels(1)
    I, cost, plan, up, low = solve(C)
    # potential: up on C (first marginal), low on all pixels; u(x)-u(y) <= |x-y| for all pairs, equality on the plan
    pairs = np.argwhere(plan > 1e-9)
    viol = (up[:, None] - low[None] - cost).max()
    slack = max(abs(up[i] - low[j] - cost[i, j]) for i, j in pairs)
    gap_a = max(gap_a, viol, slack)
    s = C.mean()
    lam = (np.arange(60) + 0.5) / 60
    near = np.linalg.norm(P[:, None] - P[I][None], axis=2).min(axis=1) <= 3.5 / n
    for rep in range(40):
        A = near.copy()
        for _ in range(int(rng.integers(1, 6))):
            c, r = rng.uniform(0, 1, 2), rng.uniform(0.05, 0.4)
            A |= ((P - c) ** 2).sum(1) < r * r
        delta = 0.0
        for i, j in pairs:
            if cost[i, j] < 3.5 / n:
                continue
            seg = P[I[i]] + lam[:, None] * (P[j] - P[I[i]])
            idx = np.minimum((seg * n).astype(int), n - 1)
            inside = A[idx[:, 0] * n + idx[:, 1]]
            frac = np.cumsum(inside) / np.arange(1, 61)
            k0 = int(np.ceil(60 * 3.5 / n / cost[i, j]))              # ignore pieces shorter than 3.5 pixels
            delta = max(delta, 1 - frac[k0 - 1:].min())
        if 0.02 < delta < 0.98:
            marg = A.mean() - (delta * np.sqrt(s) + 1 - delta) ** 2
            if marg < worst:
                worst = marg
                lines = [trial, round(float(s), 3), round(float(A.mean()), 3), round(float(delta), 3)]
print('n = %d. Potential: largest violation of (a) %.1e' % (n, gap_a))
print('   smallest mu(A) - phi over 8 sets C and 320 sets A: %.3f at (trial, mu(C), mu(A), delta*) = %s; pixel size %.3f' % (worst, lines, 1 / n))
