"""S_N-orbit LP for the (P_n) system with free thetas and masses 1, for any N (= n - 1).

Orbits of monomials (and of pairs (residual, monomial)) under S_N are identified by a canonical form computed by colour
refinement on the index multigraph (vertex colours: exponents of the indexed variables; edges: theta exponents) followed by
brute force over the remaining ties.  The canonical form does not depend on N.
LP data are computed from one base polynomial f_j = m P_r per column orbit:  row O, column j:  S_{O,j} = sum_{mm in O} coeff_mm(f_j);
with lam'_j = |orbit_j| lam_j the coefficient of Q at every member of O is (1/|O|) sum_j lam'_j S_{O,j}.
"""
import time
import itertools
import math
from fractions import Fraction
import numpy as np
import scipy.sparse as sps
import highspy
import flint
import sysF

IDX_BASES = ['k', 'x', 'y', 'a', 'w', 'v', 'e', 's']
FREE = ['k0', 'a0', 'd0', 'z3', 'sq']


class Layout:
    def __init__(self, names, N):
        self.names, self.N, self.nv = names, N, len(names)
        self.free = []          # (pos in FREE list, var index)
        self.indexed = []       # (base pos, l, var index)
        self.theta = []         # (l, m, var index)
        for i, nm in enumerate(names):
            if nm in FREE:
                self.free.append((FREE.index(nm), i))
            elif nm[0] == 't' and len(nm) == 3:
                self.theta.append((int(nm[1]) - 1, int(nm[2]) - 1, i))
            else:
                self.indexed.append((IDX_BASES.index(nm[:-1]), int(nm[-1]) - 1, i))
        self.nb = len(IDX_BASES)

    def canon(self, m, mark=None):
        """Canonical key of monomial m (exponent tuple); mark = distinguished index (residual index) or None."""
        free = [0] * len(FREE)
        for p, i in self.free:
            if m[i]:
                free[p] = m[i]
        col = {}
        for b, l, i in self.indexed:
            if m[i]:
                col.setdefault(l, [0] * self.nb)[b] = m[i]
        edges = {}
        for l, mm, i in self.theta:
            if m[i]:
                edges[(l, mm)] = m[i]
                col.setdefault(l, [0] * self.nb)
                col.setdefault(mm, [0] * self.nb)
        if mark is not None:
            col.setdefault(mark, [0] * self.nb)
        inv = sorted(col)
        if not inv:
            return (tuple(free), (), ())
        adj = {l: [] for l in inv}
        for (l, mm), ex in edges.items():
            adj[l].append((mm, ex))
            adj[mm].append((l, ex))
        c = {l: (1 if l == mark else 0, tuple(col[l])) for l in inv}
        for _ in range(len(inv)):
            nc = {l: (c[l], tuple(sorted((ex, c[o]) for o, ex in adj[l]))) for l in inv}
            # compress
            keys = sorted(set(nc.values()))
            rk = {k: i for i, k in enumerate(keys)}
            nc2 = {l: rk[nc[l]] for l in inv}
            if len(set(nc2.values())) == len(set(c.values())) and _ > 0:
                c = nc2
                break
            c = nc2
        # final colour must carry the original data for the encoding: sort by (refined colour)
        classes = {}
        for l in inv:
            classes.setdefault(c[l], []).append(l)
        order_classes = [classes[k] for k in sorted(classes)]
        best = None
        for combo in itertools.product(*[itertools.permutations(cl) for cl in order_classes]):
            order = [l for grp in combo for l in grp]
            pos = {l: i for i, l in enumerate(order)}
            enc_v = tuple((1 if l == mark else 0,) + tuple(col[l]) for l in order)
            enc_e = tuple(sorted((min(pos[l], pos[mm]), max(pos[l], pos[mm]), ex) for (l, mm), ex in edges.items()))
            key = (enc_v, enc_e)
            if best is None or key < best:
                best = key
        return (tuple(free), best[0], best[1])


def res_index(name):
    if name in ('At0', 'D0'):
        return None
    return int(name[-1]) - 1


def res_type(name):
    if name in ('At0', 'D0'):
        return name
    return name[:-1]


class NProblem:
    def __init__(self, N, H, BT, DQ, DC, RR=-99):
        self.N = N
        P, ring = sysF.build(N, 'vars', tuple([1] * (N + 1)))
        Pv, ringv = sysF.build(N, 'vars', 'vars')
        import lpF
        self.names = ring.names
        self.nv = len(self.names)
        self.rnames = list(P)
        self.P = [P[n] for n in self.rnames]
        Wv = [lpF.weight(nm, N) for nm in ringv.names]
        RW = []
        for nm in self.rnames:
            ws = {lpF.mono_weight(m, Wv) for m in Pv[nm]}
            assert len(ws) == 1
            RW.append(ws.pop())
        W = [lpF.weight(nm, N) for nm in self.names]
        self.lay = Layout(self.names, N)
        body_idx = [i for i, nm in enumerate(self.names) if not (nm[0] == 't' and len(nm) == 3)]
        th_idx = [i for i, nm in enumerate(self.names) if nm[0] == 't' and len(nm) == 3]
        mon = {d: lpF.monomials(self.nv, d, body_idx) for d in {DQ, DC}}
        thm = {}
        t0 = time.time()
        seen = {}
        self.colrep = []      # (r, m)
        for r, nm in enumerate(self.rnames):
            deg = DC if nm.startswith('D') else DQ
            mark = res_index(nm)
            for m in mon[deg]:
                wb = [a + b for a, b in zip(lpF.mono_weight(m, W), RW[r])]
                if wb[1] > BT:
                    continue
                hm = wb[0] - sum(wb[2:])
                d = H - hm // 2
                if d < 0:
                    continue
                if d not in thm:
                    thm[d] = lpF.monomials_exact(self.nv, d, th_idx)
                for t in thm[d]:
                    mm = tuple(a + b for a, b in zip(m, t))
                    key = (res_type(nm), self.lay.canon(mm, mark))
                    if key not in seen:
                        seen[key] = len(self.colrep)
                        self.colrep.append((r, mm))
        self.colkeys = list(seen)
        self.gen_time = time.time() - t0

    def build(self):
        t0 = time.time()
        row_index, rows = {}, []
        ri, ci, data = [], [], []
        self.sumcoef = []
        for j, (r, m) in enumerate(self.colrep):
            acc = {}
            sc = 0
            for mp, c in self.P[r].items():
                mm = tuple(a + b for a, b in zip(m, mp))
                key = self.lay.canon(mm)
                acc[key] = acc.get(key, 0) + c
                sc += c
            self.sumcoef.append(sc)
            for key, c in acc.items():
                if c == 0:
                    continue
                i = row_index.get(key)
                if i is None:
                    i = len(rows)
                    row_index[key] = i
                    rows.append(key)
                ri.append(i)
                ci.append(j)
                data.append(c)
        self.rows = rows
        self.Mex = (ri, ci, data)
        self.M = sps.csc_matrix((np.array(data, dtype=float), (ri, ci)), shape=(len(rows), len(self.colrep)))
        self.build_time = time.time() - t0
        return self.M.shape

    def solve(self, solver='simplex', time_limit=600, threads=1, seed=0, tol=1e-9, verbose=False):
        nr, nc = self.M.shape
        nrm = np.array([float(x) for x in self.sumcoef])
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
        lp.col_cost_ = np.zeros(nc)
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
        h = self.h
        nr, nc = self.M.shape
        basis = h.getBasis()
        B = highspy.HighsBasisStatus
        basic_cols = [j for j in range(nc) if basis.col_status[j] == B.kBasic]
        nb_rows = [i for i in range(nr + 1) if basis.row_status[i] != B.kBasic]
        if len(basic_cols) != len(nb_rows):
            print('basis shape mismatch', len(basic_cols), len(nb_rows))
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
                Aex[rowpos[nr], k] = int(self.sumcoef[j])
            rhs[rowpos[nr], 0] = 1
        t0 = time.time()
        Xq = flint.fmpq_mat(Aex).solve(flint.fmpq_mat(rhs))
        self.exact_time = time.time() - t0
        lam = {j: Fraction(int(Xq[k, 0].p), int(Xq[k, 0].q)) for j, k in colpos.items()}
        Q = [Fraction(0)] * nr
        for r_, c_, v_ in zip(ri, ci, data):
            if c_ in lam and lam[c_]:
                Q[r_] += lam[c_] * int(v_)
        return lam, Q

    def expand_multipliers(self, lam):
        """Per-residual multipliers with rational coefficients: lam'_j / |orbit_j| on every member of orbit_j."""
        N = self.N
        pos = {n: i for i, n in enumerate(self.rnames)}
        mult = {n: {} for n in self.rnames}
        perms = list(itertools.permutations(range(N)))
        gs = [(sysF.index_perm_maps(N, self.names, pi), sysF.res_name_map(N, pi)) for pi in perms]
        for j, v in lam.items():
            if v == 0:
                continue
            r, m = self.colrep[j]
            orb = set()
            for g, rm in gs:
                e = [0] * self.nv
                for i, ex in enumerate(m):
                    if ex:
                        e[g[i]] += ex
                orb.add((rm[self.rnames[r]], tuple(e)))
            share = v / len(orb)
            for rn, mm in orb:
                d = mult[rn]
                d[mm] = d.get(mm, 0) + share
        return {n: {m: c for m, c in d.items() if c} for n, d in mult.items()}


def orbit_size(pb, r, m):
    """Number of distinct images of (residual r, monomial m) under S_N (injective maps of the involved indices)."""
    N = pb.N
    nm = pb.rnames[r]
    inv = set()
    if res_index(nm) is not None:
        inv.add(res_index(nm))
    for b, l, i in pb.lay.indexed:
        if m[i]:
            inv.add(l)
    for l, mm, i in pb.lay.theta:
        if m[i]:
            inv.update((l, mm))
    inv = sorted(inv)
    pos = {nm2: i for i, nm2 in enumerate(pb.names)}
    images = set()
    for tgt in itertools.permutations(range(N), len(inv)):
        f = dict(zip(inv, tgt))
        e = [0] * pb.nv
        for i, ex in enumerate(m):
            if ex:
                v = pb.names[i]
                if v in FREE:
                    j = i
                elif v[0] == 't' and len(v) == 3:
                    a_, b_ = sorted((f[int(v[1]) - 1], f[int(v[2]) - 1]))
                    j = pos[f't{a_+1}{b_+1}']
                else:
                    j = pos[v[:-1] + str(f[int(v[-1]) - 1] + 1)]
                e[j] += ex
        rn = nm if res_index(nm) is None else nm[:-1] + str(f[res_index(nm)] + 1)
        images.add((rn, tuple(e)))
    return len(images)


def orbit_certificate(pb, lam, desc):
    """Compressed certificate: one entry [residual, exponent vector, integer c] per column orbit; every member of the orbit
    carries c (verify_F.py expands the orbits)."""
    per = {}
    for j, v in lam.items():
        if v == 0:
            continue
        r, m = pb.colrep[j]
        per[j] = v / orbit_size(pb, r, m)
    den = 1
    for v in per.values():
        den = den * v.denominator // math.gcd(den, v.denominator)
    ints = {j: int(v * den) for j, v in per.items()}
    g = 0
    for v in ints.values():
        g = math.gcd(g, v)
    ints = {j: v // g for j, v in ints.items()}
    entries = [[pb.rnames[pb.colrep[j][0]], list(pb.colrep[j][1]), c] for j, c in sorted(ints.items())]
    return {'description': desc, 'lines': pb.N, 'theta': 'independent variables t_lm (l < m)', 'variables': pb.names,
            'equations': pb.rnames, 'orbit_multipliers': entries}


def integer_multipliers(mult):
    den = 1
    for d in mult.values():
        for v in d.values():
            den = den * v.denominator // math.gcd(den, v.denominator)
    out = {n: {m: int(v * den) for m, v in d.items()} for n, d in mult.items()}
    g = 0
    for d in out.values():
        for v in d.values():
            g = math.gcd(g, v)
    return {n: {m: v // g for m, v in d.items()} for n, d in out.items()}
