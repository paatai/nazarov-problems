"""Symmetric LP search for Polya-type certificates  sum_r lambda_r P_r = Q,  Q with nonnegative coefficients.

The group G acts on variables (var_perms) and on residuals (res_perms) with P_{g r}(g x) = P_r(x).  Multipliers are
G-equivariant (one LP column per orbit of pairs (residual, multiplier monomial)), so Q is G-invariant (one LP row per
orbit of monomials).  Exact step: a basic solution of the final LP is recomputed exactly (python-flint) from its
basis, and Q is expanded exactly.
"""
import time
from fractions import Fraction
import numpy as np
import scipy.sparse as sps
import highspy
import flint
from polyE import permute_mono, mono_mul, add_into


def canon(m, var_perms):
    return min(permute_mono(m, g) for g in var_perms)


def check_equivariance(P, var_perms, res_perms):
    from polyE import permute_poly
    for g, h in zip(var_perms, res_perms):
        for r, p in enumerate(P):
            if permute_poly(p, g) != P[h[r]]:
                return False
    return True


def build_columns(P, mult_monos, var_perms, res_perms):
    """mult_monos[r]: list of monomials allowed for the multiplier of residual r (must be G-stable)."""
    seen = set()
    cols = []   # each: list of (r, m) in the orbit
    for r in range(len(P)):
        for m in mult_monos[r]:
            if (r, m) in seen:
                continue
            orb = []
            for g, h in zip(var_perms, res_perms):
                e = (h[r], permute_mono(m, g))
                if e not in orb:
                    orb.append(e)
            for e in orb:
                seen.add(e)
            cols.append(orb)
    return cols


def column_poly(P, orb):
    q = {}
    for r, m in orb:
        add_into(q, mono_mul(m, P[r]))
    return q


def build_matrix(P, cols, var_perms):
    row_index, row_size = {}, []
    data, ri, ci = [], [], []
    for j, orb in enumerate(cols):
        q = column_poly(P, orb)
        reps = {}
        for m, cf in q.items():
            cm = canon(m, var_perms)
            if cm == m:
                reps[cm] = cf
        for cm, cf in reps.items():
            if cm not in row_index:
                row_index[cm] = len(row_index)
                orbit = {permute_mono(cm, g) for g in var_perms}
                row_size.append(len(orbit))
            ri.append(row_index[cm])
            ci.append(j)
            data.append(cf)
    rows = [None] * len(row_index)
    for m, i in row_index.items():
        rows[i] = m
    M = sps.csc_matrix((np.array([float(x) for x in data]), (ri, ci)), shape=(len(rows), len(cols)))
    Mexact = (ri, ci, data)
    return M, Mexact, rows, np.array(row_size)


def highs_solve(M, row_lo, row_hi, col_lo, col_hi, cost, solver='ipm', crossover='off', time_limit=1200,
                threads=2, verbose=False):
    h = highspy.Highs()
    h.setOptionValue('output_flag', verbose)
    h.setOptionValue('solver', solver)
    h.setOptionValue('run_crossover', crossover)
    h.setOptionValue('time_limit', float(time_limit))
    h.setOptionValue('threads', threads)
    lp = highspy.HighsLp()
    nr, nc = M.shape
    lp.num_col_, lp.num_row_ = nc, nr
    lp.col_cost_ = np.asarray(cost, dtype=float)
    lp.col_lower_ = np.asarray(col_lo, dtype=float)
    lp.col_upper_ = np.asarray(col_hi, dtype=float)
    lp.row_lower_ = np.asarray(row_lo, dtype=float)
    lp.row_upper_ = np.asarray(row_hi, dtype=float)
    Mc = sps.csc_matrix(M)
    lp.a_matrix_.format_ = highspy.MatrixFormat.kColwise
    lp.a_matrix_.start_ = Mc.indptr
    lp.a_matrix_.index_ = Mc.indices
    lp.a_matrix_.value_ = Mc.data
    h.passModel(lp)
    t0 = time.time()
    h.run()
    st = h.getModelStatus()
    sol = h.getSolution()
    basis = h.getBasis()
    return h, st, np.array(sol.col_value), np.array(sol.row_value), basis, time.time() - t0


def exact_from_basis(Mexact, shape, basis, row_lo, row_hi, extra_rows=None):
    """Recompute the basic solution exactly.  Nonbasic rows are at their (finite) bound; nonbasic columns at 0
    (columns are free or bounded at 0 only).  Returns the exact column vector (list of Fractions) or None."""
    nr, nc = shape
    B = flint  # noqa
    basic_cols = [j for j in range(nc) if basis.col_status[j] == highspy.HighsBasisStatus.kBasic]
    nb_rows = [i for i in range(nr) if basis.row_status[i] != highspy.HighsBasisStatus.kBasic]
    if len(basic_cols) != len(nb_rows):
        print('  basis shape mismatch', len(basic_cols), len(nb_rows))
        return None
    colpos = {j: k for k, j in enumerate(basic_cols)}
    rowpos = {i: k for k, i in enumerate(nb_rows)}
    n = len(basic_cols)
    A = flint.fmpq_mat(n, n)
    ri, ci, data = Mexact
    for r, c, v in zip(ri, ci, data):
        if r in rowpos and c in colpos:
            A[rowpos[r], colpos[c]] = flint.fmpq(v.numerator, v.denominator) if isinstance(v, Fraction) else v
    rhs = flint.fmpq_mat(n, 1)
    for i in nb_rows:
        st = basis.row_status[i]
        bound = row_lo[i] if st == highspy.HighsBasisStatus.kLower else row_hi[i]
        if st not in (highspy.HighsBasisStatus.kLower, highspy.HighsBasisStatus.kUpper):
            bound = row_lo[i] if np.isfinite(row_lo[i]) else row_hi[i]
        rhs[rowpos[i], 0] = flint.fmpq(Fraction(bound).limit_denominator(10 ** 12).numerator,
                                       Fraction(bound).limit_denominator(10 ** 12).denominator)
    t0 = time.time()
    X = A.solve(rhs)
    print(f'  exact basis solve {n}x{n}: {time.time() - t0:.1f}s')
    lam = [Fraction(0)] * nc
    for j, k in colpos.items():
        q = X[k, 0]
        lam[j] = Fraction(int(q.p), int(q.q))
    return lam
