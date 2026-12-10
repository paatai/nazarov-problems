"""LP search over a user-chosen basis of (derived) equations, S_3-symmetric, L1-minimal.

Basis (c eliminated; variables a,w,z,d,k):
  Dst_i = D*_i = LHS* - RHS*                       (diffuse support at e_i, c = 4 A_i sigma_i substituted)
  L_ij                                              (line part on E_i read at e_k)
  K_i  = A_i - E_i  (i.e. 4 A_i sigma_i - c-expression of the atom equation)
  C_ij = A_i sigma_i - A_j sigma_j                  (one value of c)
  T_i  = support of Pi^2 K at e_i  (derived; = combination of the above)
Usage: python3 lp_basis.py DEG 'Dst,L,K,C,T'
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
from lp_sym import PERMS, var_perm

GENS = ALLVARS_K[1:]


def basis_eqs():
    e0 = kappa_form()
    B = {}
    for i in (1, 2, 3):
        j, kk = jk(i)
        s = sigma_k(i)
        lhs = s * a[i] * (k[i] + 4 * w[(j, i)] + 4 * w[(kk, i)] + 4) + 16 * s * (w[(kk, i)] * w[(i, j)] + w[(j, i)] * w[(i, kk)]) \
            + 64 * w[(kk, i)] * w[(j, i)]
        rhs = 16 * a[i] + 16 * d[i] + 16 * k[i] * z[i] + 64 * z[i]
        B[f'Dst{i}'] = sp.expand(lhs - rhs)
        B[f'K{i}'] = sp.expand(e0[f'A{i}'] - e0[f'E{i}'])
        al_ij = a[j] + 4 * w[(j, kk)]
        al_ik = a[kk] + 4 * w[(kk, j)]
        B[f'T{i}'] = sp.expand(k[i] * (16 * H(i) - s * a[i]) - (4 * s * (w[(i, j)] * al_ij + w[(i, kk)] * al_ik)
                                                                 + 16 * H(i) * (al_ij + al_ik) + 4 * al_ij * al_ik))
    for (i, j) in PAIRS:
        B[f'L{i}{j}'] = e0[f'L{i}{j}']
        if i < j:
            B[f'C{i}{j}'] = sp.expand(A(i) * sigma_k(i) - A(j) * sigma_k(j))
    return B


def eqp(n, p):
    pm = {i: p[i - 1] for i in (1, 2, 3)}
    if n[0] in 'LC':
        return n[0] + f'{pm[int(n[1])]}{pm[int(n[2])]}'
    return n[:-1] + f'{pm[int(n[-1])]}'


def main(deg, use, extra_deg=None):
    B = basis_eqs()
    use = use.split(',')
    names = [n for n in B if any(n.startswith(u) and n[len(u):].isdigit() for u in use)]
    # C_ij antisymmetric: orbit under S3 maps C12 -> C21 = -C12; handle by including C_ji = -C_ij as separate names
    for (i, j) in PAIRS:
        if f'C{min(i,j)}{max(i,j)}' in names and i > j:
            B[f'C{i}{j}'] = -B[f'C{j}{i}']
            names.append(f'C{i}{j}')
    gens = GENS
    nv = len(gens)
    pd = {}
    for n in names:
        P = sp.Poly(B[n], *gens)
        pd[n] = {m: float(cf) for m, cf in zip(P.monoms(), P.coeffs())}
    vperms = [var_perm(gens, p) for p in PERMS]
    orbit_id, orbits = {}, []
    for n in names:
        dg = deg if extra_deg is None else extra_deg.get(n.rstrip('0123456789'), deg)
        for m in monomials(nv, dg):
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
    print(f'deg {deg} basis {names}: {nc} orbit vars, {nr} rows', flush=True)
    ones = np.asarray(M.sum(axis=0)).ravel()
    sizes = np.array([len(o) for o in orbits], dtype=float)
    res = linprog(np.concatenate([sizes, sizes]), A_ub=sps.hstack([-M, M]).tocsr(), b_ub=np.zeros(nr),
                  A_eq=np.concatenate([ones, -ones])[None, :], b_eq=[1.0], bounds=[(0, None)] * (2 * nc),
                  method='highs', options={'time_limit': 3000})
    print('status', res.status, res.message, flush=True)
    if res.status != 0:
        return None
    x = res.x[:nc] - res.x[nc:]
    big = np.abs(x).max()
    nzo = [o for o in range(nc) if abs(x[o]) > 1e-9 * big]
    small = min(abs(x[o]) for o in nzo)
    print('nonzero orbits:', len(nzo), ' total multiplier terms:', sum(len(orbits[o]) for o in nzo))
    for o in nzo:
        n, m = orbits[o][0]
        mon = '*'.join(f'{g}^{e}' if e > 1 else f'{g}' for g, e in zip(gens, m) if e) or '1'
        print(f'  {n}: {x[o]/small:+.6g} * {mon}')
    return names, gens, orbits, x


if __name__ == '__main__':
    main(int(sys.argv[1]), sys.argv[2])
