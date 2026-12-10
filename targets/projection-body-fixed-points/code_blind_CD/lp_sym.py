"""S_3-symmetric LP search for a certificate (orbit variables), with L1 minimization for sparsity.

Usage: python3 lp_sym.py FORM DEG
S_3 permutes the indices 1,2,3 simultaneously in all variables and equations; the system is equivariant, so the
average of a certificate over S_3 is a certificate.  We search directly in the space of equivariant multipliers.
"""
import sys
import itertools
import time
import numpy as np
import scipy.sparse as sps
from scipy.optimize import linprog
import sympy as sp
from system import *
from lp_search import monomials

PERMS = list(itertools.permutations((1, 2, 3)))


def var_perm(gens, p):
    """index map of variables under permutation p (dict i->p[i-1])."""
    pm = {i: p[i - 1] for i in (1, 2, 3)}
    name2idx = {str(g): t for t, g in enumerate(gens)}
    out = []
    for g in gens:
        s = str(g)
        if s == 'c':
            out.append(name2idx['c'])
        elif s[0] == 'w':
            i, j = int(s[1]), int(s[2])
            out.append(name2idx[f'w{pm[i]}{pm[j]}'])
        else:
            out.append(name2idx[f'{s[0]}{pm[int(s[1])]}'])
    return out


def eq_perm(name, p):
    pm = {i: p[i - 1] for i in (1, 2, 3)}
    if name[0] == 'L':
        return f'L{pm[int(name[1])]}{pm[int(name[2])]}'
    return f'{name[0]}{pm[int(name[1])]}'


def main(form, deg):
    if form == 'kappa':
        eqs = kappa_form(); gens = ALLVARS_K
    elif form == 'red':
        eqs0 = kappa_form(); gens = ALLVARS_K[1:]
        eqs = {}
        sub = {}
        for i in (1, 2, 3):
            eqs[f'A{i}'] = sp.expand(eqs0[f'A{i}'] - eqs0[f'E{i}'])
            eqs[f'D{i}'] = sp.expand(eqs0[f'D{i}'] - z[i] * eqs0[f'E{i}'])
        for (i, j) in PAIRS:
            eqs[f'L{i}{j}'] = eqs0[f'L{i}{j}']
            # consistency A_i sigma_i = A_j sigma_j  (antisymmetric under i<->j; keep both, harmless)
            eqs[f'C{i}{j}'] = sp.expand((eqs0[f'E{j}'] - eqs0[f'E{i}']) / 4)
        for n in eqs:
            assert c not in eqs[n].free_symbols, n
    else:
        eqs = cleared_original(); gens = ALLVARS_ORIG
    names = list(eqs)
    nv = len(gens)
    pd = {n: {m: float(cf) for m, cf in zip(*[sp.Poly(eqs[n], *gens).monoms(), sp.Poly(eqs[n], *gens).coeffs()])}
          for n in names}
    vperms = [var_perm(gens, p) for p in PERMS]

    def eqp(n, p):
        if n[0] == 'C':
            pm = {i: p[i - 1] for i in (1, 2, 3)}
            return f'C{pm[int(n[1])]}{pm[int(n[2])]}'
        return eq_perm(n, p)

    mons = monomials(nv, deg)
    # orbit of (eq, monomial)
    orbit_id = {}
    orbits = []
    for n in names:
        for m in mons:
            if (n, m) in orbit_id:
                continue
            orb = set()
            for p, vp in zip(PERMS, vperms):
                m2 = [0] * nv
                for t, e in enumerate(m):
                    m2[vp[t]] += e
                orb.add((eqp(n, p), tuple(m2)))
            oid = len(orbits)
            orbits.append(sorted(orb))
            for x in orb:
                orbit_id[x] = oid
    # each orbit variable contributes lambda_{(n,m)} = x_oid for all members (equivariant)
    rowidx = {}
    I, J, V = [], [], []
    for oid, orb in enumerate(orbits):
        for (n, m) in orb:
            for mon, cf in pd[n].items():
                prod = tuple(x + y for x, y in zip(m, mon))
                row = rowidx.setdefault(prod, len(rowidx))
                I.append(row); J.append(oid); V.append(cf)
    M = sps.csr_matrix((V, (I, J)), shape=(len(rowidx), len(orbits)))
    M.sum_duplicates()
    nr, nc = M.shape
    print(f'{form} deg {deg}: {nc} orbit variables, {nr} Q-monomials', flush=True)
    ones = np.asarray(M.sum(axis=0)).ravel()
    sizes = np.array([len(o) for o in orbits], dtype=float)
    A_ub = sps.hstack([-M, M]).tocsr()
    A_eq = np.concatenate([ones, -ones])[None, :]
    cost = np.concatenate([sizes, sizes])
    t0 = time.time()
    res = linprog(cost, A_ub=A_ub, b_ub=np.zeros(nr), A_eq=A_eq, b_eq=[1.0], bounds=[(0, None)] * (2 * nc),
                  method='highs', options={'time_limit': 3000})
    print('status', res.status, res.message, f'{time.time()-t0:.1f}s', flush=True)
    if res.status != 0:
        return
    x = res.x[:nc] - res.x[nc:]
    np.save(f'/tmp/lamsym_{form}_{deg}.npy', x)
    import pickle
    with open(f'/tmp/orbits_{form}_{deg}.pkl', 'wb') as f:
        pickle.dump((names, [str(g) for g in gens], orbits), f)
    nzo = [(orbits[o][0], x[o]) for o in range(nc) if abs(x[o]) > 1e-9 * np.abs(x).max()]
    print('nonzero orbits:', len(nzo), ' total multiplier terms:', sum(len(orbits[o]) for o in range(nc) if abs(x[o]) > 1e-9 * np.abs(x).max()))
    for (n, m), v in nzo:
        mon = '*'.join(f'{g}^{e}' if e > 1 else f'{g}' for g, e in zip(gens, m) if e) or '1'
        print(f'  {n}: {v:+.6g} * {mon}')


if __name__ == '__main__':
    main(sys.argv[1], int(sys.argv[2]))
