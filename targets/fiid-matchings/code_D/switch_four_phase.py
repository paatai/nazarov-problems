"""Torus check of Lemma T* (constructor_D.md, section 4.5) with the transition systems of Theorems D' and D''
(section 6.5).

Torus group: (v, n) with v in (Z/L)^2, n in Z/H (L even, 12 | H), law (v,n)(w,m) = (v + rho^n w, n + m).  Columns
kappa(v, eps) are the cosets of <t^2> (heights of parity eps), with position j at height eps + 2j; the phases are R^(r),
r in Z/4.
  dprime:  S = {a, t^2 and inverses}, a = (w, h) with h odd and w != 0 (proof of Theorem D').
  dsecond: S = {a, b, t^2 and inverses}, a = t^h with h odd, b = (w_b, h_b) with h_b even and w_b != 0 (proof of
           Theorem D''); cases 3 and 4 use two bridges per pair.
A is a random union of graph balls (random mode: optionally with slabs; structured mode: slabs at heights 0 and H/2 and
blobs near H/4, 3H/4).  Phases are random per component of {delta <= R} and of B.  Every buffer component uses the
transition system of its pair of phases, with c = D and R = 4D + ell + 2 computed from the graph.  The script checks
that the result is a perfect matching of the torus graph.

Usage: python3 switch_four_phase.py <trials> [tri|hex|both] [random|structured] [dprime|dsecond] [break]
       (break: holes at the wrong parity, a negative control that must fail)
"""
import random
import sys
from collections import deque

RHO = {'tri': ((0, -1), (1, -1)), 'hex': ((1, -1), (1, 0))}
BREAK = False


def mat_mul(M, N):
    return ((M[0][0] * N[0][0] + M[0][1] * N[1][0], M[0][0] * N[0][1] + M[0][1] * N[1][1]),
            (M[1][0] * N[0][0] + M[1][1] * N[1][0], M[1][0] * N[0][1] + M[1][1] * N[1][1]))


def apply(M, v):
    return (M[0][0] * v[0] + M[0][1] * v[1], M[1][0] * v[0] + M[1][1] * v[1])


def add(v, w):
    return (v[0] + w[0], v[1] + w[1])


def sub(v, w):
    return (v[0] - w[0], v[1] - w[1])


def phase_parity(r, eps):
    for j in range(2):
        if (eps + 2 * j - r) % 4 in (0, 1):
            return j
    raise AssertionError


def hole_parity(r, eps):
    return (phase_parity(r, eps) + BREAK) % 2


def odd_form(delta):
    return next(l for l in ((1, 0), (0, 1), (1, 1), (1, -1)) if (l[0] * delta[0] + l[1] * delta[1]) % 2 == 1)


class Torus:
    def __init__(self, group, L, H, elems):
        assert L % 2 == 0 and H % 12 == 0
        self.L, self.H = L, H
        P = [((1, 0), (0, 1))]
        while True:
            Q = mat_mul(P[-1], RHO[group])
            if Q == P[0]:
                break
            P.append(Q)
        self.P, self.o = P, len(P)
        self.gens = []
        for (w, h) in elems:
            u = apply(P[(-h) % self.o], w)
            self.gens += [(w, h), ((-u[0], -u[1]), -h)]
        self.nv = L * L * H
        self.nbrs = [tuple(self.mul(i, g) for g in self.gens) for i in range(self.nv)]

    def idx(self, v, n):
        L = self.L
        return ((n % self.H) * L + (v[1] % L)) * L + (v[0] % L)

    def coords(self, i):
        L = self.L
        return (i % L, (i // L) % L), i // (L * L)

    def mul(self, i, g):
        v, n = self.coords(i)
        (gw, gm) = g
        return self.idx(add(v, apply(self.P[n % self.o], gw)), n + gm)


def bfs_dist(nbrs, nv, sources):
    dist = [-1] * nv
    dq = deque(sources)
    for s in sources:
        dist[s] = 0
    while dq:
        x = dq.popleft()
        for y in nbrs[x]:
            if dist[y] < 0:
                dist[y] = dist[x] + 1
                dq.append(y)
    return dist


def components(nbrs, nv, mask):
    comp = [-1] * nv
    c = 0
    for s in range(nv):
        if mask[s] and comp[s] < 0:
            comp[s] = c
            dq = deque([s])
            while dq:
                x = dq.popleft()
                for y in nbrs[x]:
                    if mask[y] and comp[y] < 0:
                        comp[y] = c
                        dq.append(y)
            c += 1
    return comp, c


def choose_t(x, pi):
    """t in 3Z with t = x+1 (mod 2): the least such t > x if x = pi (mod 2), else the largest such t < x."""
    ok = lambda t: t % 3 == 0 and (t - x) % 2 == 1
    step = 1 if (x - pi) % 2 == 0 else -1
    t = x + step
    while not ok(t):
        t += step
    return t


class System:
    """Common part: cases, pairs and positions are given by the subclasses.  Column references in gadgets:
    0 = kappa (positions y), 1 = kappa' (positions y'), 2 + i = bridge i (positions z^i)."""

    def case(self, p, q):
        dr = (q - p) % 4
        if dr == 2:
            return 1 if (p - self.e0) % 2 == 0 else 2
        m = p if dr == 1 else q
        return 3 if m % 2 == 0 else 4


class DPrime(System):
    """Transition systems of the proof of Theorem D' for a = (w, h)."""

    def __init__(self, T, a):
        self.T = T
        (w, h) = a
        self.w, self.e0, self.e1 = w, (h - 1) // 2, (h + 1) // 2
        self.rw = apply(T.P[1], w)
        self.delta = add(w, self.rw)
        assert self.delta != (0, 0)
        self.lam = odd_form(self.delta)
        self.elems = [a, ((0, 0), 2)]

    def in_V0(self, v):
        return (self.lam[0] * v[0] + self.lam[1] * v[1]) % 2 == 0

    def first_of(self, case, v, eps):
        if case == 1:
            return (v, 0) if eps == 0 else (sub(v, self.w), 0)
        if case == 2:
            return (v, 1) if eps == 1 else (sub(v, self.rw), 1)
        eA = 0 if case == 3 else 1
        if eps != eA:
            return None
        return (v, eA) if self.in_V0(v) else (sub(v, self.delta), eA)

    def positions(self, case, v0):
        T = self.T
        if case == 1:
            return (lambda j: T.idx(v0, 2 * j)), (lambda j: T.idx(add(v0, self.w), 2 * j + 1)), []
        if case == 2:
            return (lambda j: T.idx(v0, 2 * j + 1)), (lambda j: T.idx(add(v0, self.rw), 2 * j)), []
        if case == 3:
            return ((lambda j: T.idx(v0, 2 * j)), (lambda j: T.idx(add(v0, self.delta), 2 * j)),
                    [lambda j: T.idx(add(v0, self.w), 2 * j + 1)])
        return ((lambda j: T.idx(v0, 2 * j + 1)), (lambda j: T.idx(add(v0, self.delta), 2 * j + 1)),
                [lambda j: T.idx(add(v0, self.rw), 2 * j)])

    def gadget(self, case, r_lo, m, lo, hi):
        e0, e1 = self.e0, self.e1
        for s in range(lo, hi + 1):
            if s % 3:
                continue
            if case in (1, 2):
                eps, sh = (0, e0) if case == 1 else (1, e1)
                if s % 2 == hole_parity(r_lo, eps) and lo <= s + sh <= hi:
                    return [((0, s), (1, s + sh))], []
                continue
            if case == 3:
                ps, pi, x, sh = hole_parity(r_lo, 0), phase_parity(m, 1), s + e0, e1
            else:
                ps, pi, x, sh = hole_parity(r_lo, 1), phase_parity(m, 0), s + e1, e0
            if s % 2 != ps:
                continue
            t = choose_t(x, pi)
            pts = [s, x, t, t + sh]
            if min(pts) >= lo and max(pts) <= hi:
                return [((0, s), (2, x)), ((2, t), (1, t + sh))], [(0, min(x, t), max(x, t))]
        return None


class DSecond(System):
    """Transition systems of the proof of Theorem D'' for a = t^h and b = (w_b, h_b)."""

    def __init__(self, T, h, b):
        self.T = T
        (wb, hb) = b
        self.e0, self.e1, self.kb = (h - 1) // 2, (h + 1) // 2, hb // 2
        self.d3 = apply(T.P[1], wb)
        self.d4 = wb
        self.lam3, self.lam4 = odd_form(self.d3), odd_form(self.d4)
        self.elems = [((0, 0), h), b, ((0, 0), 2)]

    def first_of(self, case, v, eps):
        if case == 1:
            return (v, 0)
        if case == 2:
            return (v, 1)
        eA, d, lam = (0, self.d3, self.lam3) if case == 3 else (1, self.d4, self.lam4)
        if eps != eA:
            return None
        return (v, eA) if (lam[0] * v[0] + lam[1] * v[1]) % 2 == 0 else (sub(v, d), eA)

    def positions(self, case, v0):
        T = self.T
        if case == 1:
            return (lambda j: T.idx(v0, 2 * j)), (lambda j: T.idx(v0, 2 * j + 1)), []
        if case == 2:
            return (lambda j: T.idx(v0, 2 * j + 1)), (lambda j: T.idx(v0, 2 * j)), []
        eA, d = (0, self.d3) if case == 3 else (1, self.d4)
        v1 = add(v0, d)
        return ((lambda j: T.idx(v0, eA + 2 * j)), (lambda j: T.idx(v1, eA + 2 * j)),
                [lambda j: T.idx(v0, 1 - eA + 2 * j), lambda j: T.idx(v1, 1 - eA + 2 * j)])

    def gadget(self, case, r_lo, m, lo, hi):
        e0, e1, kb = self.e0, self.e1, self.kb
        for s in range(lo, hi + 1):
            if case in (1, 2):
                eps, sh = (0, e0) if case == 1 else (1, e1)
                if s % 2 == hole_parity(r_lo, eps) and lo <= s + sh <= hi:
                    return [((0, s), (1, s + sh))], []
                continue
            if case == 3:
                ps, pi, x = hole_parity(r_lo, 0), phase_parity(m, 1), s + e0
                back = (lambda u2: u2 - e0) if kb % 2 == 0 else (lambda u2: u2 + e1)
            else:
                ps, pi, x = hole_parity(r_lo, 1), phase_parity(m, 0), s + e1
                back = (lambda u2: u2 - e1) if kb % 2 == 0 else (lambda u2: u2 + e0)
            if s % 2 != ps:
                continue
            t = choose_t(x, pi)
            u = t + kb
            u2 = u + 1 if (u - pi) % 2 == 0 else u - 1
            sp = back(u2)
            pts = [s, x, t, u, u2, sp]
            if min(pts) >= lo and max(pts) <= hi:
                return ([((0, s), (2, x)), ((2, t), (3, u)), ((3, u2), (1, sp))],
                        [(0, min(x, t), max(x, t)), (1, min(u, u2), max(u, u2))])
        return None


def constants(T, S):
    D = 0
    for case in (1, 2, 3, 4):
        Y, Yp, Zs = S.positions(case, (0, 0))
        for j in range(3):
            pts = [Y(j), Yp(j)] + [Z(j) for Z in Zs]
            for k in range(len(pts)):
                dist = bfs_dist(T.nbrs, T.nv, [pts[k]])
                D = max(D, max(dist[q] for q in pts[k + 1:]) if k + 1 < len(pts) else 0)
    ell = 0
    for p in range(4):
        for q in range(4):
            if p == q:
                continue
            case = S.case(p, q)
            m = p if (q - p) % 4 == 1 else q
            for lo in range(6):
                hi = lo
                while S.gadget(case, p, m, lo, hi) is None:
                    hi += 1
                ell = max(ell, hi - lo + 1)
    return D, ell


def run(group, kind, params, L, H, nblobs, rmin, rmax, nslabs, seed):
    rng = random.Random(seed)
    if kind == 'dprime':
        elems = [params[0], ((0, 0), 2)]
    else:
        elems = [((0, 0), params[0]), params[1], ((0, 0), 2)]
    T = Torus(group, L, H, elems)
    S = DPrime(T, params[0]) if kind == 'dprime' else DSecond(T, params[0], params[1])
    nbrs, nv, LL, H2 = T.nbrs, T.nv, L * L, H // 2
    D, ell = constants(T, S)
    c = D
    R = 4 * D + ell + 2

    inA = [False] * nv
    for _ in range(nblobs):
        cen = T.idx((rng.randrange(L), rng.randrange(L)), rng.randrange(H))
        rad = rng.randint(rmin, rmax)
        d = {cen: 0}
        dq = deque([cen])
        while dq:
            x = dq.popleft()
            inA[x] = True
            if d[x] < rad:
                for y in nbrs[x]:
                    if y not in d:
                        d[y] = d[x] + 1
                        dq.append(y)
    if nslabs == -1:
        for i in range(nv):
            n = i // LL
            if inA[i] and min(abs(n - H // 4), abs(n - 3 * H // 4)) > 2 * rmax + 2:
                inA[i] = False
        slabs = (0, H // 2)
    else:
        slabs = [rng.randrange(H) for _ in range(nslabs)]
    for h0 in slabs:
        for x in range(L):
            for y in range(L):
                for dh in (0, 1):
                    inA[T.idx((x, y), h0 + dh)] = True
    A = [i for i in range(nv) if inA[i]]
    if not A:
        return None
    delta = bfs_dist(nbrs, nv, A)
    delta = [d if d >= 0 else 10 ** 9 for d in delta]
    inBuf = [1 <= delta[i] <= R for i in range(nv)]
    inBfar = [delta[i] > R for i in range(nv)]
    compK, nK = components(nbrs, nv, [delta[i] <= R for i in range(nv)])
    compL, nL = components(nbrs, nv, [not inA[i] for i in range(nv)])
    compC, nC = components(nbrs, nv, inBuf)
    pK = [rng.randrange(4) for _ in range(nK)]
    qL = [rng.randrange(4) for _ in range(nL)]

    mate = [-1] * nv

    def rung_mate(i, r):
        v, n = T.coords(i)
        return T.idx(v, n + 2) if (n - r) % 4 in (0, 1) else T.idx(v, n - 2)

    def setm(i, j):
        if mate[i] not in (-1, j):
            raise AssertionError('conflict at %d: %d vs %d' % (i, mate[i], j))
        mate[i] = j

    for i in range(nv):
        if inA[i]:
            setm(i, rung_mate(i, pK[compK[i]]))
        elif inBfar[i]:
            setm(i, rung_mate(i, qL[compL[i]]))

    members = [[] for _ in range(nC)]
    for i in range(nv):
        if inBuf[i]:
            members[compC[i]].append(i)
    stats = {1: 0, 2: 0, 3: 0, 4: 0}
    for C in range(nC):
        pts = members[C]
        p = pK[compK[pts[0]]]
        q = qL[compL[pts[0]]]
        inC = lambda i: inBuf[i] and compC[i] == C
        if p == q:
            for i in pts:
                setm(i, rung_mate(i, p))
            continue
        case = S.case(p, q)
        m = p if (q - p) % 4 == 1 else q
        firsts = set()
        passive = []
        for i in pts:
            v, n = T.coords(i)
            f = S.first_of(case, v, n % 2)
            if f is None:
                passive.append(i)
            else:
                firsts.add(((f[0][0] % L, f[0][1] % L), f[1]))
        bridge_hole, defect = {}, set()
        for (v0, _) in firsts:
            Y, Yp, Zs = S.positions(case, v0)
            cols = [Y, Yp] + Zs
            Dmask = [inC(Y(j)) or inC(Yp(j)) for j in range(H2)]
            if not any(Dmask):
                continue

            def label(j):
                ds = [delta[col(j)] for col in cols]
                if min(ds) <= c:
                    return 'N'
                if max(ds) >= R + 1 - c:
                    return 'F'
                return 'M'

            if all(Dmask):
                nf = [j for j in range(H2) if label(j) != 'M']
                if not nf:
                    for j in range(H2):
                        for i in (Y(j), Yp(j)):
                            if inC(i):
                                setm(i, rung_mate(i, p))
                    continue
                runs = [[nf[0] + k for k in range(H2 + 1)]]
            else:
                start = next(j for j in range(H2) if not Dmask[j])
                runs, cur = [], []
                for k in range(H2):
                    j = start + 1 + k
                    if Dmask[j % H2]:
                        cur.append(j)
                    elif cur:
                        runs.append(cur)
                        cur = []
                if cur:
                    runs.append(cur)
            for run_ in runs:
                lab = [label(j) for j in run_]
                assert lab[0] != 'M' and lab[-1] != 'M'
                n_ = len(run_)
                ph = [[None] * n_, [None] * n_]
                hole = [[None] * n_, [None] * n_]
                k = 0
                while k < n_:
                    if lab[k] != 'M':
                        ph[0][k] = ph[1][k] = (p if lab[k] == 'N' else q)
                        k += 1
                        continue
                    a0 = k
                    while lab[k] == 'M':
                        k += 1
                    b0 = k - 1
                    plo = p if lab[a0 - 1] == 'N' else q
                    phi = p if lab[b0 + 1] == 'N' else q
                    if plo == phi:
                        for j in range(a0, b0 + 1):
                            ph[0][j] = ph[1][j] = plo
                        continue
                    lo = run_[a0 + 1]
                    assert lo + ell - 1 <= run_[b0 - 1], 'Claim 4 fails: M-run of length %d' % (b0 - a0 + 1)
                    g = S.gadget(case, plo, m, lo, lo + ell - 1)
                    assert g is not None
                    edges, defects = g
                    stats[case] += 1
                    end = {}
                    for (e1_, e2_) in edges:
                        for (x_, y_) in ((e1_, e2_), (e2_, e1_)):
                            assert x_ not in end, 'gadget edges not disjoint'
                            end[x_] = y_
                    (s,) = [pos for (col, pos) in end if col == 0]
                    (sp,) = [pos for (col, pos) in end if col == 1]
                    ks, ksp = s - run_[0], sp - run_[0]
                    for j in range(a0, b0 + 1):
                        ph[0][j] = plo if j < ks else phi
                        ph[1][j] = plo if j < ksp else phi
                    hole[0][ks] = end[(0, s)]
                    hole[1][ksp] = end[(1, sp)]
                    for (bi, t1, t2) in defects:
                        Z = Zs[bi]
                        assert (2 + bi, t1) in end and (2 + bi, t2) in end, 'defect endpoints are not holes'
                        used = [Z(jj) for jj in range(t1, t2 + 1)]
                        assert all(inC(z) for z in used), 'bridge position outside the buffer component'
                        assert not any(z in bridge_hole or z in defect for z in used), 'bridge position reused'
                        for tt in (t1, t2):
                            col, pos = end[(2 + bi, tt)]
                            bridge_hole[Z(tt)] = cols[col](pos)
                        for z in used[1:-1]:
                            defect.add(z)
                for j in range(n_):
                    for side, col in enumerate((Y, Yp)):
                        i = col(run_[j])
                        if not inC(i):
                            continue
                        if hole[side][j] is not None:
                            cc, pos = hole[side][j]
                            o = cols[cc](pos)
                            assert inC(o), 'hole outside the buffer component'
                            assert o in nbrs[i], 'gadget edge missing'
                            setm(i, o)
                        else:
                            setm(i, rung_mate(i, ph[side][j]))
        for i in passive:
            if i in bridge_hole:
                o = bridge_hole[i]
                assert o in nbrs[i], 'gadget edge missing'
                setm(i, o)
            elif i in defect:
                setm(i, rung_mate(i, (p + 2) % 4))
            else:
                setm(i, rung_mate(i, p))
    bad = 0
    for i in range(nv):
        j = mate[i]
        if j < 0 or mate[j] != i or j not in nbrs[i]:
            bad += 1
    print('group=%s %s %s L=%d H=%d D=%d ell=%d R=%d |A|=%d K=%d Lcomp=%d C=%d switches by case=%s bad=%d'
          % (group, kind, params, L, H, D, ell, R, len(A), nK, nL, nC, stats, bad), flush=True)
    return bad, stats


if __name__ == '__main__':
    trials = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    which = sys.argv[2] if len(sys.argv) > 2 else 'both'
    mode = sys.argv[3] if len(sys.argv) > 3 else 'random'
    kind = sys.argv[4] if len(sys.argv) > 4 else 'dprime'
    if len(sys.argv) > 5 and sys.argv[5] == 'break':
        BREAK = True
    groups = ('tri', 'hex') if which == 'both' else (which,)
    PARAMS = {
        'dprime': {'tri': [(((1, 0), 3),), (((0, 1), -5),)], 'hex': [(((1, 0), 3),), (((1, 1), -3),)]},
        'dsecond': {'tri': [(3, ((1, 0), 2)), (-5, ((0, 1), 4)), (3, ((1, -1), 0))],
                    'hex': [(3, ((1, 0), 2)), (-3, ((1, 1), 4)), (5, ((0, 1), -2))]},
    }[kind]
    tot = 0
    total_stats = {1: 0, 2: 0, 3: 0, 4: 0}
    for t in range(trials):
        for g in groups:
            params = PARAMS[g][t % len(PARAMS[g])]
            rng = random.Random(700 + t)
            if mode == 'random':
                res = run(g, kind, params, L=12, H=432, nblobs=rng.randint(4, 10), rmin=3, rmax=9, nslabs=t % 3,
                          seed=17000 + 100 * t + (g == 'hex'))
            else:
                res = run(g, kind, params, L=12, H=1440, nblobs=24, rmin=2, rmax=5, nslabs=-1,
                          seed=19000 + 100 * t + (g == 'hex'))
            if res is not None:
                tot += res[0]
                for k in total_stats:
                    total_stats[k] += res[1][k]
    print('TOTAL bad =', tot, ' switches by case =', total_stats)
