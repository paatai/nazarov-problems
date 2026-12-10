"""Symmetric LP certificate search for the (P_4) system on the slice theta == 1, sq = s1 = s2 = s3 = 1.

Usage: python3 lp_slice.py DEGQ DEGC [tag]
  DEGQ: multiplier degree for the quadratic residuals, DEGC: for the cubic residuals (D0, D_l).
Stages: (1) interior-point feasibility (Q >= 0, sum of coefficients = 1) -> forced zero rows F (Q_r < tol);
        (2) LP with Q_r = 0 on F and Q_r >= 1 elsewhere, simplex -> basis;
        (3) exact recomputation of the basic solution, exact expansion of Q.
"""
import sys
import json
import time
import itertools
from fractions import Fraction
import numpy as np
import sympy as sp
import sysn
from polyE import from_sympy, monomials_upto, mono_mul, add_into
from lpsym import (build_columns, build_matrix, highs_solve, exact_from_basis, check_equivariance, column_poly)

DEGQ = int(sys.argv[1]) if len(sys.argv) > 1 else 2
DEGC = int(sys.argv[2]) if len(sys.argv) > 2 else DEGQ - 1
TAG = sys.argv[3] if len(sys.argv) > 3 else f'q{DEGQ}c{DEGC}'
N = 3
one = sp.Integer(1)
R, I = sysn.build(N, sysn.theta_ones(N), masses=(one, (one, one, one)))
V = I['V']
VARS = sysn.body_vars(V)
names = list(R)
P = [from_sympy(R[n], VARS) for n in names]
nv = len(VARS)
vidx = {str(v): i for i, v in enumerate(VARS)}


def var_perm(pi):
    g = list(range(nv))
    for base in 'kxyawve':
        for l in range(N):
            g[vidx[f'{base}{l+1}']] = vidx[f'{base}{pi[l]+1}']
    return g


def res_perm(pi):
    h = list(range(len(names)))
    pos = {n: i for i, n in enumerate(names)}
    for n in names:
        if n[-1].isdigit() and n not in ('At0', 'D0'):
            l = int(n[-1]) - 1
            h[pos[n]] = pos[n[:-1] + str(pi[l] + 1)]
    return h


perms = list(itertools.permutations(range(N)))
VP = [var_perm(p) for p in perms]
RP = [res_perm(p) for p in perms]
print('equivariant:', check_equivariance(P, VP, RP), flush=True)
degs = [max(sum(m) for m in p) for p in P]
mult = [monomials_upto(nv, DEGQ if degs[r] <= 2 else DEGC) for r in range(len(P))]
t0 = time.time()
cols = build_columns(P, mult, VP, RP)
M, Mex, rows, rsize = build_matrix(P, cols, VP)
nr, nc = M.shape
print(f'columns {nc}, rows {nr}, nnz {M.nnz}, build {time.time()-t0:.1f}s', flush=True)

# stage 1
norm = (rsize[:, None] * M.toarray()).sum(axis=0) if nc * nr < 4e7 else np.asarray(M.T @ rsize).ravel()
import scipy.sparse as sps
A1 = sps.vstack([M, sps.csr_matrix(norm[None, :])]).tocsc()
lo = np.concatenate([np.zeros(nr), [1.0]])
hi = np.concatenate([np.full(nr, np.inf), [1.0]])
h, st, x, rv, basis, tt = highs_solve(A1, lo, hi, np.full(nc, -np.inf), np.full(nc, np.inf), np.zeros(nc),
                                      solver='ipm', crossover='off')
print('stage 1:', h.modelStatusToString(st), f'{tt:.1f}s', flush=True)
if 'ptimal' not in h.modelStatusToString(st):
    sys.exit(0)
Q = rv[:nr]
scale = Q.max()
F = [i for i in range(nr) if Q[i] < 1e-7 * scale]
Pos = [i for i in range(nr) if i not in set(F)]
print(f'  min Q {Q.min():.3e}, max {scale:.3e}, positive rows {len(Pos)}, zero rows {len(F)}', flush=True)

# stage 2
lo2 = np.zeros(nr)
hi2 = np.zeros(nr)
lo2[Pos] = 1.0
hi2[Pos] = np.inf
h2, st2, x2, rv2, basis2, tt2 = highs_solve(M, lo2, hi2, np.full(nc, -np.inf), np.full(nc, np.inf), np.zeros(nc),
                                            solver='simplex')
print('stage 2:', h2.modelStatusToString(st2), f'{tt2:.1f}s', flush=True)
if 'ptimal' not in h2.modelStatusToString(st2):
    sys.exit(0)
print(f'  min over Pos {rv2[Pos].min():.4f}, max |Q| on F {np.abs(rv2[F]).max() if F else 0:.2e}', flush=True)

# stage 3
lam = exact_from_basis(Mex, M.shape, basis2, lo2, hi2)
if lam is None:
    sys.exit(0)
Qex = {}
for j, orb in enumerate(cols):
    if lam[j] != 0:
        add_into(Qex, column_poly(P, orb), lam[j])
neg = [cf for cf in Qex.values() if cf < 0]
print(f'exact Q: {len(Qex)} terms, negative {len(neg)}, min {min(Qex.values()) if Qex else None}', flush=True)
if Qex and not neg:
    den = 1
    for v in lam:
        den = den * v.denominator // np.gcd(den, v.denominator) if v != 0 else den
    import math
    den = 1
    for v in lam:
        if v != 0:
            den = den * v.denominator // math.gcd(den, v.denominator)
    lamI = [v * den for v in lam]
    g = 0
    for v in lamI:
        g = math.gcd(g, int(v))
    lamI = [int(v) // g for v in lamI]
    out = {'system': 'theta == 1, sq = s1 = s2 = s3 = 1 (sysn.build)', 'variables': [str(v) for v in VARS],
           'equations': names,
           'multipliers': [[[names[r], list(m)] for r, m in orb] + [lamI[j]] for j, orb in enumerate(cols) if lamI[j] != 0]}
    json.dump(out, open(f'cert_slice_{TAG}.json', 'w'))
    print(f'CERTIFICATE FOUND: cert_slice_{TAG}.json ({sum(1 for v in lamI if v)} orbit multipliers)')
