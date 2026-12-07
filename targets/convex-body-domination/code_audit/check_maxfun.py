"""Hostile audit: numerical lower estimate of int_R M_{1,1} for the test functions (Prop. 2.7), n = 2, 3, L = 3.

M_{1,1}(x) = sup_{I ni x} P_{1,1}(I). Intervals inside [0,1) with endpoints on the grid of mesh (cell)/R are enumerated
exhaustively (so the computed M is a lower estimate of the true M; a value above the proven bound would refute Prop. 2.7).
Outside [0,1): M(x) = sup_b (b/(b+delta))^2 P([0,b)) (left) and the mirror image (right), by Lemma 2.5.
Usage: python3 check_maxfun.py n R ex.   Single-threaded.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import itertools
import math
import sys
import numpy as np

n, R, ex = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
L = 3
PAT = {"S": ((1, -1, 0, 0), (0, 0, 1, -1)), "H": ((1, 0, -1, 0), (0, 1, 0, -1))}
M = L * n + 2
ncell = 2 ** M
cells = np.arange(ncell)
fv = np.zeros((ncell, n), int); gv = np.zeros((ncell, n), int)
for k in range(1, n + 1):
    qi = (cells >> (L * (n - k))) & 3
    fv[:, k - 1] = np.array(PAT[ex][0])[qi]
    gv[:, k - 1] = np.array(PAT[ex][1])[qi]
cl = [v for v in itertools.product((-1, 0, 1), repeat=n) if any(v) and next(c for c in v if c) > 0]
idx = {v: i for i, v in enumerate(cl)}
idx.update({tuple(-c for c in v): i for i, v in enumerate(cl)})
cf = np.array([idx.get(tuple(r), -1) for r in fv]); cg = np.array([idx.get(tuple(r), -1) for r in gv])
m = len(cl)
Dsig = np.array([[np.dot(w, v) for v in cl] for w in cl], float)
npt = ncell * R
# cumulative class counts at the points p/R (in cell units)
Cf = np.zeros((npt + 1, m)); Cg = np.zeros((npt + 1, m))
for p in range(npt):
    c = p // R
    Cf[p + 1] = Cf[p]; Cg[p + 1] = Cg[p]
    if cf[c] >= 0: Cf[p + 1, cf[c]] += 1.0 / R
    if cg[c] >= 0: Cg[p + 1, cg[c]] += 1.0 / R
eps = np.array(list(itertools.product((-1, 1), repeat=m - 1)), float)
eps = np.hstack([np.ones((eps.shape[0], 1)), eps])


def P11(i, j):
    ln = (j - i) / R
    mu = (Cf[j] - Cf[i]) / ln
    nu = (Cg[j] - Cg[i]) / ln
    A = nu[:, None] * Dsig
    return (np.abs(eps @ A) @ mu).max()


# M on fine cells: Mx[p] = max over grid intervals [i,j) with i <= p < j
Mx = np.zeros(npt)
P0 = np.zeros(npt + 1)   # P([0, j))
P1 = np.zeros(npt + 1)   # P([i, 1))
for i in range(npt):
    best_from_i = np.zeros(npt - i)        # running max over j for cells p in [i, j)
    vals = np.array([P11(i, j) for j in range(i + 1, npt + 1)])
    if i == 0:
        P0[1:] = vals
    P1[i] = vals[-1]
    # cell p (i <= p) is covered by [i,j) iff j > p: max_{j>p} vals[j-i-1]
    suffix = np.maximum.accumulate(vals[::-1])[::-1]
    Mx[i:] = np.maximum(Mx[i:], suffix)
h = 1.0 / npt
inside = Mx.sum() * h
# outside: left side, x = -delta
b = np.arange(1, npt + 1) * h
deltas = np.concatenate([np.linspace(0, 1, 2001)[1:], np.exp(np.linspace(0, np.log(1e4), 4001))[1:]])
left = np.array([np.max((b / (b + d)) ** 2 * P0[1:]) for d in deltas])
bb = (1 - np.arange(0, npt) * h)
right = np.array([np.max((bb / (bb + d)) ** 2 * P1[:npt]) for d in deltas])
dd = np.concatenate([[0.0], deltas])
lv = np.concatenate([[left[0]], left]); rv = np.concatenate([[right[0]], right])
out = np.trapezoid(lv + rv, dd) + (np.max(b ** 2 * P0[1:]) + np.max(bb ** 2 * P1[:npt])) / deltas[-1]
tot = inside + out
lam = {"S": n / 2}
cH = 0.3712268727107722
print("ex %s n=%d L=%d R=%d: int_[0,1) M >= %.4f, outside >= %.4f, int_R M >= %.4f;  max M = %.4f" % (ex, n, L, R, inside, out, tot, Mx.max()))
bound = 0.75 + 2 ** (-L - 1) + 1 / (2 * (2 ** L - 1))
bound = bound + 0.25 * (2 + n / L * (1 + 1 / math.log(2))) + 2 * (bound + 0.25)
print("   Prop. 2.7 bound (L=3, (1,1)): %.4f" % bound)
