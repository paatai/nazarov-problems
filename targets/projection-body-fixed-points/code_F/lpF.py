"""Orbit-reduced LP search for Polya-type certificates  sum_r lambda_r P_r = Q  (Q with nonnegative coefficients).

A group G of index permutations acts on variables and residuals (sysF.index_perm_maps / res_name_map); multipliers are
G-equivariant (one LP column per orbit of pairs (residual, monomial)), Q is G-invariant (one row per orbit of monomials).
LP: M lam >= 0 (rows of Q), sum of all coefficients of Q = 1, lam free.  Exact step: the basic solution of the final
simplex basis is recomputed in rational arithmetic (python-flint) and Q is expanded exactly.
"""
import time
import itertools
from fractions import Fraction
import numpy as np
import scipy.sparse as sps
import highspy
import flint
import sysF

# Z^6 weights: (bidegree under diag(alpha, alpha, t); rho-weights of Lemma 5.0 for the lines 1..4)
def weight(nm, N=4):
    z = [0] * (2 + N)
    if nm in ('sq', 'k0', 'z3'):
        z[1] = 1
    elif nm in ('a0', 'd0'):
        z[0] = 2
    elif nm[0] == 't' and len(nm) == 3:
        z[2 + int(nm[1]) - 1] -= 1
        z[2 + int(nm[2]) - 1] -= 1
    elif nm in ('A', 'B', 'C', 'u'):
        pass
    else:
        base, l = nm[:-1], int(nm[-1]) - 1
        if base == 's':
            z[0], z[2 + l] = 1, 1
        elif base in ('k', 'x', 'y'):
            z[0], z[2 + l] = 1, -1
        elif base == 'a':
            z[0], z[1], z[2 + l] = 1, 1, 1
        elif base == 'w':
            z[0], z[2 + l] = 1, 1
        elif base == 'v':
            z[1] = 1
        elif base == 'e':
            z[0], z[1], z[2 + l] = 1, 1, -1
        else:
            raise ValueError(nm)
    return tuple(z)


def mono_weight(m, W):
    out = [0] * len(W[0])
    for i, ex in enumerate(m):
        if ex:
            for j, wj in enumerate(W[i]):
                out[j] += ex * wj
    return tuple(out)


def monomials(nv, deg, allowed):
    out = []
    for d in range(deg + 1):
        for comb in itertools.combinations_with_replacement(allowed, d):
            e = [0] * nv
            for v in comb:
                e[v] += 1
            out.append(tuple(e))
    return out


def monomials_exact(nv, deg, allowed):
    out = []
    for comb in itertools.combinations_with_replacement(allowed, deg):
        e = [0] * nv
        for v in comb:
            e[v] += 1
        out.append(tuple(e))
    return out


class Problem:
    def __init__(self, P, names, N, group):
        self.names = names
        self.rnames = list(P)
        self.P = [P[n] for n in self.rnames]
        self.N = N
        self.nv = len(names)
        self.group = group
        self.VP = [sysF.index_perm_maps(N, names, pi) for pi in group]
        pos = {n: i for i, n in enumerate(self.rnames)}
        self.RP = []
        for pi in group:
            rm = sysF.res_name_map(N, pi)
            self.RP.append([pos[rm[n]] for n in self.rnames])
        assert sysF.check_equivariance(P, names, N, group)
        self._canon = {}

    def perm_mono(self, m, g):
        e = [0] * self.nv
        for i, ex in enumerate(m):
            if ex:
                e[g[i]] += ex
        return tuple(e)

    def canon(self, m):
        c = self._canon.get(m)
        if c is None:
            c = min(self.perm_mono(m, g) for g in self.VP)
            self._canon[m] = c
        return c

    def build(self, mult):
        """mult[r]: G-stable list of multiplier monomials for residual r."""
        t0 = time.time()
        seen = set()
        cols = []
        for r in range(len(self.P)):
            for m in mult[r]:
                if (r, m) in seen:
                    continue
                orb = []
                for g, h in zip(self.VP, self.RP):
                    e = (h[r], self.perm_mono(m, g))
                    if e not in orb:
                        orb.append(e)
                seen.update(orb)
                cols.append(orb)
        row_index, row_size, rows = {}, [], []
        ri, ci, data = [], [], []
        for j, orb in enumerate(cols):
            q = {}
            for r, m in orb:
                for mp, c in self.P[r].items():
                    mm = tuple(a + b for a, b in zip(m, mp))
                    q[mm] = q.get(mm, 0) + c
            for mm, c in q.items():
                if c == 0:
                    continue
                cm = self.canon(mm)
                if cm != mm:
                    continue
                i = row_index.get(cm)
                if i is None:
                    i = len(rows)
                    row_index[cm] = i
                    rows.append(cm)
                    row_size.append(len({self.perm_mono(cm, g) for g in self.VP}))
                ri.append(i)
                ci.append(j)
                data.append(c)
        self.cols, self.rows, self.rsize = cols, rows, np.array(row_size)
        self.Mex = (ri, ci, data)
        self.M = sps.csc_matrix((np.array(data, dtype=float), (ri, ci)), shape=(len(rows), len(cols)))
        self.build_time = time.time() - t0
        return self.M.shape

    def solve(self, solver='simplex', time_limit=600, threads=1, seed=0, tol=1e-9, verbose=False, norm='sum',
              objective=None):
        nr, nc = self.M.shape
        ri, ci, data = self.Mex
        normex = {}
        if norm == 'sum':
            for r_, c_, v_ in zip(ri, ci, data):
                normex[c_] = normex.get(c_, 0) + int(self.rsize[r_]) * v_
        self.normex = normex
        nrm = np.array([float(normex.get(j, 0)) for j in range(nc)])
        A1 = sps.vstack([self.M, sps.csr_matrix(nrm[None, :])]).tocsc()
        h = highspy.Highs()
        h.setOptionValue('output_flag', verbose)
        h.setOptionValue('solver', solver)
        h.setOptionValue('run_crossover', 'on')
        h.setOptionValue('random_seed', seed)
        h.setOptionValue('primal_feasibility_tolerance', tol)
        h.setOptionValue('dual_feasibility_tolerance', tol)
        h.setOptionValue('time_limit', float(time_limit))
        h.setOptionValue('threads', threads)
        lp = highspy.HighsLp()
        lp.num_col_, lp.num_row_ = nc, nr + 1
        lp.col_cost_ = np.zeros(nc) if objective is None else np.asarray(objective, dtype=float)
        lp.col_lower_ = np.full(nc, -np.inf)
        lp.col_upper_ = np.full(nc, np.inf)
        lp.row_lower_ = np.concatenate([np.zeros(nr), [1.0]])
        lp.row_upper_ = np.concatenate([np.full(nr, np.inf), [1.0]])
        lp.a_matrix_.format_ = highspy.MatrixFormat.kColwise
        lp.a_matrix_.start_ = A1.indptr
        lp.a_matrix_.index_ = A1.indices
        lp.a_matrix_.value_ = A1.data
        h.passModel(lp)
        t0 = time.time()
        h.run()
        self.h = h
        self.status = h.modelStatusToString(h.getModelStatus())
        self.solve_time = time.time() - t0
        self.pinf = h.getInfo().max_primal_infeasibility
        return self.status

    def exact_vertex(self):
        """Exact basic solution from the final basis; returns (lam dict, Q list) or None."""
        h = self.h
        nr, nc = self.M.shape
        basis = h.getBasis()
        B = highspy.HighsBasisStatus
        basic_cols = [j for j in range(nc) if basis.col_status[j] == B.kBasic]
        nb_rows = [i for i in range(nr + 1) if basis.row_status[i] != B.kBasic]
        if len(basic_cols) != len(nb_rows):
            print('basis shape mismatch', len(basic_cols), len(nb_rows))
            return None
        if any(basis.col_status[j] not in (B.kBasic, B.kZero) for j in range(nc)):
            # free nonbasic columns must sit at 0
            sol = h.getSolution().col_value
            bad = [j for j in range(nc) if basis.col_status[j] != B.kBasic and abs(sol[j]) > 1e-12]
            if bad:
                print('nonbasic free columns away from 0:', len(bad))
                return None
        colpos = {j: k for k, j in enumerate(basic_cols)}
        rowpos = {i: k for k, i in enumerate(nb_rows)}
        n = len(basic_cols)
        ri, ci, data = self.Mex
        Aex = flint.fmpz_mat(n, n)
        for r_, c_, v_ in zip(ri, ci, data):
            if r_ in rowpos and c_ in colpos:
                Aex[rowpos[r_], colpos[c_]] = int(v_)
        rhs = flint.fmpz_mat(n, 1)
        if nr in rowpos:
            for j, k in colpos.items():
                Aex[rowpos[nr], k] = int(self.normex.get(j, 0))
            rhs[rowpos[nr], 0] = 1
        t0 = time.time()
        try:
            Xq = flint.fmpq_mat(Aex).solve(flint.fmpq_mat(rhs))
        except ZeroDivisionError:
            print('singular basis')
            return None
        self.exact_time = time.time() - t0
        lam = {j: Fraction(int(Xq[k, 0].p), int(Xq[k, 0].q)) for j, k in colpos.items()}
        Q = [Fraction(0)] * nr
        for r_, c_, v_ in zip(ri, ci, data):
            if c_ in lam and lam[c_]:
                Q[r_] += lam[c_] * int(v_)
        return lam, Q


def to_integer_multipliers(prob, lam):
    """Per-residual integer multipliers (dict residual name -> {monomial: int})."""
    import math
    den = 1
    for v in lam.values():
        if v != 0:
            den = den * v.denominator // math.gcd(den, v.denominator)
    lamI = {j: int(v * den) for j, v in lam.items() if v != 0}
    g = 0
    for v in lamI.values():
        g = math.gcd(g, v)
    lamI = {j: v // g for j, v in lamI.items()}
    mult = {n: {} for n in prob.rnames}
    for j, v in lamI.items():
        for r, m in prob.cols[j]:
            d = mult[prob.rnames[r]]
            d[m] = d.get(m, 0) + v
    return {n: {m: c for m, c in d.items() if c} for n, d in mult.items()}
