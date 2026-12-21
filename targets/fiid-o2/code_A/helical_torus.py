"""Torus check of Lemma T* (constructor_D.md, section 4.5) with the HELICAL transition systems of Theorem H
(constructor_A.md, section 3).  Evidence only.

Finite quotient: (v, n) with v in (Z/L)^2, n in Z/H (12 | H, 2 m0 | L), law (v,n)(w,m) = (v + rho^n w, n + m); this is
Gamma / (L Z^2 x <t^H>), a group because L Z^2 is rho-invariant and t^H is central (6 | H).
S = {a, a^-1, c, c^-1} with c = (w, 2) and a = (w_a, h), h odd.  Columns are the cosets of <c> (cycles of length H/2;
c^(H/2) = t^H = 1 since c^3 = t^6), kappa(v, eps) = (v, eps)<c>, position j at (v, eps) c^j = (v + rho^eps W_j, eps + 2j).
Phases R^(r), r in Z/4, chosen at random per component of {delta <= R} and of B.  Every buffer component uses the
helical transition system of its pair of phases (cases 1-4 of the proof of Theorem H, offsets A0, A1, Delta), with
c_ = D and R = 4D + ell + 2 computed from the torus graph.  Rules (A), (Bfar), (Buf), labels N/F/M from the min/max of
delta over the pair and bridge points, least gadget in [alpha+1, alpha+ell], defects on bridges, passive columns.
The script checks that the result is a perfect matching of the torus graph made of edges of S.

Usage: python3 helical_torus.py <trials> [random|structured] [break]
       (break: holes at the wrong parity, a negative control that must fail)
"""
import random
import sys
from collections import deque
from math import gcd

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


def pi_eps(r, eps):
    return ((r + 1) // 2) % 2 if eps == 0 else (r // 2) % 2


def hole_par(r, eps):
    return (pi_eps(r, eps) + BREAK) % 2


def ext_gcd(x, y):
    if y == 0:
        return (1 if x > 0 else -1), 0
    p, q = ext_gcd(y, x % y)
    return q, p - (x // y) * q


class Torus:
    def __init__(self, group, L, H, c, a):
        assert H % 12 == 0
        self.L, self.H = L, H
        P = [((1, 0), (0, 1))]
        while True:
            Q = mat_mul(P[-1], RHO[group])
            if Q == P[0]:
                break
            P.append(Q)
        self.P, self.o = P, len(P)
        self.c, self.a = c, a
        self.gens = [a, self.inv_el(a), c, self.inv_el(c)]
        self.nv = L * L * H
        self.nbrs = [tuple(self.mul(i, g) for g in self.gens) for i in range(self.nv)]
        w = c[0]
        self.W = [(0, 0)]
        for j in range(1, 3):
            self.W.append(add(self.W[-1], apply(P[(2 * (j - 1)) % self.o], w)))
        # W_3 = 0
        assert add(self.W[2], apply(P[4 % self.o], w)) == (0, 0)

    def R(self, k):
        return self.P[k % self.o]

    def inv_el(self, g):
        (v, n) = g
        u = apply(self.R(-n), v)
        return ((-u[0], -u[1]), -n)

    def idx(self, v, n):
        L = self.L
        return ((n % self.H) * L + (v[1] % L)) * L + (v[0] % L)

    def coords(self, i):
        L = self.L
        return (i % L, (i // L) % L), i // (L * L)

    def mul(self, i, g):
        v, n = self.coords(i)
        (gw, gm) = g
        return self.idx(add(v, apply(self.R(n), gw)), n + gm)

    def Wj(self, j):
        return self.W[j % 3]

    def y(self, v, eps, j):
        return self.idx(add(v, apply(self.R(eps), self.Wj(j))), eps + 2 * j)

    def col_of(self, i):
        x, n = self.coords(i)
        eps = n % 2
        j = (n - eps) // 2
        v = sub(x, apply(self.R(eps), self.Wj(j)))
        return (v[0] % self.L, v[1] % self.L), eps, j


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
    cnum = 0
    for s in range(nv):
        if mask[s] and comp[s] < 0:
            comp[s] = cnum
            dq = deque([s])
            while dq:
                x = dq.popleft()
                for y in nbrs[x]:
                    if mask[y] and comp[y] < 0:
                        comp[y] = cnum
                        dq.append(y)
            cnum += 1
    return comp, cnum


def choose_t(x, pi):
    """t in 3Z with t = x + 1 (mod 2): the least such t > x if x = pi (mod 2), else the largest such t < x."""
    step = 1 if (x - pi) % 2 == 0 else -1
    t = x + step
    while not (t % 3 == 0 and (t - x) % 2 == 1):
        t += step
    return t


class Helical:
    """Transition systems of the proof of Theorem H.  Column references in gadgets: 0 = kappa, 1 = kappa',
    2 = bridge."""

    def __init__(self, T):
        self.T = T
        (wa, h) = T.a
        self.e0, self.e1 = (h - 1) // 2, (h + 1) // 2
        # A0 = w_a - rho W_eta0, A1 = rho w_a - W_eta1 (W extended to all integers by 3-periodicity)
        self.A0 = sub(wa, apply(T.R(1), T.Wj(self.e0)))
        self.A1 = sub(apply(T.R(1), wa), T.Wj(self.e1))
        self.D = add(self.A0, self.A1)
        Dl = (self.D[0] % T.L, self.D[1] % T.L)
        assert Dl != (0, 0), 'Delta = 0 mod L'
        m0 = gcd(abs(self.D[0]), abs(self.D[1]))
        d0 = (self.D[0] // m0, self.D[1] // m0)
        self.lam, self.m0 = ext_gcd(d0[0], d0[1]), m0
        assert T.L % (2 * m0) == 0

    def in_V0(self, v):
        lv = (self.lam[0] * v[0] + self.lam[1] * v[1]) % self.T.L
        return (lv // self.m0) % 2 == 0

    def case(self, p, q):
        dr = (q - p) % 4
        if dr == 2:
            return 1 if (p - self.e0) % 2 == 0 else 2
        m = p if dr == 1 else q
        return 3 if m % 2 == 0 else 4

    def first_of(self, case, v, eps):
        L = self.T.L
        md = lambda x: (x[0] % L, x[1] % L)
        if case == 1:
            return (md(v), 0) if eps == 0 else (md(sub(v, self.A0)), 0)
        if case == 2:
            return (md(v), 1) if eps == 1 else (md(sub(v, self.A1)), 1)
        eA = 0 if case == 3 else 1
        if eps != eA:
            return None
        return (md(v), eA) if self.in_V0(v) else (md(sub(v, self.D)), eA)

    def positions(self, case, v0):
        T = self.T
        if case == 1:
            return (lambda j: T.y(v0, 0, j)), (lambda j: T.y(add(v0, self.A0), 1, j)), []
        if case == 2:
            return (lambda j: T.y(v0, 1, j)), (lambda j: T.y(add(v0, self.A1), 0, j)), []
        if case == 3:
            return ((lambda j: T.y(v0, 0, j)), (lambda j: T.y(add(v0, self.D), 0, j)),
                    [lambda j: T.y(add(v0, self.A0), 1, j)])
        return ((lambda j: T.y(v0, 1, j)), (lambda j: T.y(add(v0, self.D), 1, j)),
                [lambda j: T.y(add(v0, self.A1), 0, j)])

    def gadget(self, case, r_lo, m, lo, hi):
        e0, e1 = self.e0, self.e1
        for s in range(lo, hi + 1):
            if s % 3:
                continue
            if case in (1, 2):
                eps, sh = (0, e0) if case == 1 else (1, e1)
                if s % 2 == hole_par(r_lo, eps) and lo <= s + sh <= hi:
                    return [((0, s), (1, s + sh))], []
                continue
            if case == 3:
                ps, pi, x, sh = hole_par(r_lo, 0), pi_eps(m, 1), s + e0, e1
            else:
                ps, pi, x, sh = hole_par(r_lo, 1), pi_eps(m, 0), s + e1, e0
            if s % 2 != ps:
                continue
            t = choose_t(x, pi)
            pts = [s, x, t, t + sh]
            if min(pts) >= lo and max(pts) <= hi:
                return [((0, s), (2, x)), ((2, t), (1, t + sh))], [(0, min(x, t), max(x, t))]
        return None


def constants(T, S):
    D = 0
    for case in (1, 2, 3, 4):
        Y, Yp, Zs = S.positions(case, (0, 0))
        for j in range(3):
            pts = [Y(j), Yp(j)] + [Z(j) for Z in Zs]
            for k in range(len(pts) - 1):
                dist = bfs_dist(T.nbrs, T.nv, [pts[k]])
                D = max(D, max(dist[q] for q in pts[k + 1:]))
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


def run(group, c, a, L, H, nblobs, rmin, rmax, nslabs, seed):
    rng = random.Random(seed)
    T = Torus(group, L, H, c, a)
    S = Helical(T)
    nbrs, nv, H2 = T.nbrs, T.nv, H // 2
    D, ell = constants(T, S)
    cc = D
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
    LL = L * L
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
    cinv = T.inv_el(c)
    mate = [-1] * nv

    def rung_mate(i, r):
        _, n = T.coords(i)
        return T.mul(i, c) if (n - r) % 4 in (0, 1) else T.mul(i, cinv)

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
    nphase = 0
    for C in range(nC):
        pts = members[C]
        p = pK[compK[pts[0]]]
        q = qL[compL[pts[0]]]
        inC = lambda i: inBuf[i] and compC[i] == C
        if p == q:
            for i in pts:
                setm(i, rung_mate(i, p))
            continue
        nphase += 1
        case = S.case(p, q)
        m = p if (q - p) % 4 == 1 else q
        firsts = set()
        passive = []
        for i in pts:
            v, eps, _ = T.col_of(i)
            f = S.first_of(case, v, eps)
            if f is None:
                passive.append(i)
            else:
                firsts.add(f)
        bridge_hole, defect = {}, set()
        for (v0, _) in firsts:
            Y, Yp, Zs = S.positions(case, v0)
            cols = [Y, Yp] + Zs
            Dmask = [inC(Y(j)) or inC(Yp(j)) for j in range(H2)]
            if not any(Dmask):
                continue

            def label(j):
                ds = [delta[col(j)] for col in cols]
                if min(ds) <= cc:
                    return 'N'
                if max(ds) >= R + 1 - cc:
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
                            ccol, pos = hole[side][j]
                            o = cols[ccol](pos)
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
    print('group=%s c=%s a=%s L=%d H=%d D=%d ell=%d R=%d |A|=%d K=%d Lcomp=%d C=%d phase-changing=%d '
          'switches by case=%s bad=%d' % (group, c, a, L, H, D, ell, R, len(A), nK, nL, nC, nphase, stats, bad),
          flush=True)
    return bad, stats


CONFIGS = {
    'hex': [(((1, 0), 2), ((1, 0), 3)),      # the hexacosm example of sheet item (5)(d)
            (((1, 0), 2), ((0, 0), 3)),      # odd element a power of t (no D'' needed)
            (((0, 1), 2), ((1, 1), -3)),
            (((2, 0), 2), ((0, 0), -1))],
    'tri': [(((1, 0), 2), ((1, 0), 3))],
}

if __name__ == '__main__':
    trials = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    mode = sys.argv[2] if len(sys.argv) > 2 else 'random'
    if len(sys.argv) > 3 and sys.argv[3] == 'break':
        BREAK = True
    tot = 0
    total_stats = {1: 0, 2: 0, 3: 0, 4: 0}
    k = 0
    for t in range(trials):
        for g in ('hex', 'tri'):
            for (c, a) in CONFIGS[g]:
                k += 1
                rng = random.Random(900 + 7 * t + k)
                if mode == 'random':
                    res = run(g, c, a, L=12, H=432, nblobs=rng.randint(4, 10), rmin=3, rmax=9, nslabs=t % 3,
                              seed=31000 + 100 * t + k)
                else:
                    res = run(g, c, a, L=12, H=1440, nblobs=24, rmin=2, rmax=5, nslabs=-1, seed=33000 + 100 * t + k)
                if res is not None:
                    tot += res[0]
                    for kk in total_stats:
                        total_stats[kk] += res[1][kk]
    print('TOTAL bad =', tot, ' switches by case =', total_stats)
