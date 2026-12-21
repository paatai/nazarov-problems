"""Audit A: independent implementation of the construction of Lemma TQ (constructor_A.md section 4.3) on finite quotients.

G = Gamma_rho / (L Z^n x H Z) acts on itself; the Schreier graph is the right Cayley graph g ~ g s (s in S), and the transport
phi_b is left multiplication by b. Column systems (Theorem 1 groups, Theorem 2 case P / case Q groups, and, as a negative
control, pairs) are written from sections 5.1 and 5.3 of the constructor's file. A and B are chosen so that buffer components
meet one group with M-runs of both orientations (bubbles of B of radius slightly above R, and small islands of A).

Every instance checks: Claims 3(a)-(d) and 4 on every run; that every gadget lies in its window, has holes of the right
relative parity, holes in C, and edges in the graph; and that the rules give a perfect matching (partner of partner is
itself, partner is a neighbour, no point unmatched).

Run:  nice -n 10 python3 torus_tq.py [quick] > logs/torus_tq.log
"""
import random
import sys
import time
from collections import deque
from itertools import product

from gamma import Gamma, cyclotomic_companion, block_diag, matvec, word_length_ball


class Torus:
    def __init__(self, rho, L, H, S):
        self.G = Gamma(rho)
        self.n, self.k = self.G.n, self.G.k
        assert H % self.k == 0 and H % 2 == 0
        self.L, self.H = L, H
        self.S = S
        self.F = L ** self.n
        self.N = self.F * H
        self.powmod = [[[x % L for x in row] for row in self.G.P(j)] for j in range(self.k)]
        self.nbr = [None] * self.N
        for idx in range(self.N):
            g = self.dec(idx)
            self.nbr[idx] = [self.enc(self.mul(g, s)) for s in S]

    def enc(self, g):
        v, h = g
        c = 0
        for i in reversed(range(self.n)):
            c = c * self.L + (v[i] % self.L)
        return (h % self.H) * self.F + c

    def dec(self, idx):
        h, c = divmod(idx, self.F)
        v = []
        for _ in range(self.n):
            c, r = divmod(c, self.L)
            v.append(r)
        return (tuple(v), h)

    def act(self, j, v):
        P = self.powmod[j % self.k]
        return tuple(sum(a * b for a, b in zip(row, v)) % self.L for row in P)

    def mul(self, g, h):
        (v, m), (w, mm) = g, h
        rw = self.act(m, w)
        return (tuple((a + b) % self.L for a, b in zip(v, rw)), (m + mm) % self.H)

    def inv(self, g):
        v, m = g
        rv = self.act(-m, v)
        return (tuple((-a) % self.L for a in rv), (-m) % self.H)

    def bfs(self, sources):
        dist = [-1] * self.N
        dq = deque()
        for s in sources:
            dist[s] = 0
            dq.append(s)
        while dq:
            x = dq.popleft()
            dx = dist[x] + 1
            for y in self.nbr[x]:
                if dist[y] < 0:
                    dist[y] = dx
                    dq.append(y)
        return dist

    def components(self, mask):
        comp = [-1] * self.N
        nc = 0
        for s in range(self.N):
            if mask[s] and comp[s] < 0:
                comp[s] = nc
                dq = deque([s])
                while dq:
                    x = dq.popleft()
                    for y in self.nbr[x]:
                        if mask[y] and comp[y] < 0:
                            comp[y] = nc
                            dq.append(y)
                nc += 1
        return comp, nc


def mod2_functionals(n, vecs, targets, L):
    """Find F2-linear functionals phi_1..phi_r on Z^n with phi_i(vecs[j]) = targets[i][j] mod 2."""
    out = []
    for tgt in targets:
        found = None
        for phi in product([0, 1], repeat=n):
            if all(sum(p * x for p, x in zip(phi, v)) % 2 == t for v, t in zip(vecs, tgt)):
                found = phi
                break
        if found is None:
            return None
        out.append(found)
    return out


def ev(phi, v):
    return sum(p * x for p, x in zip(phi, v)) % 2


class Thm1System:
    """Theorem 1: a = (w, 1), b = (u, m') even, columns kappa_v, groups {c, c+U, c+rhoU, c+U+rhoU} (mod-2 corners)."""

    def __init__(self, T: Torus, a, b):
        G = T.G
        self.T = T
        assert a[1] == 1 and b[1] % 2 == 0
        self.a, self.b = a, b
        self.mp = b[1]
        L, n = T.L, T.n
        self.colLen = T.H
        apm = G.power(a, self.mp)
        self.U = tuple(x - y for x, y in zip(b[0], apm[0]))
        self.rU = G.act(1, self.U)
        f = mod2_functionals(n, [self.U, self.rU], [(1, 0), (0, 1)], L)
        assert f is not None, 'U, rho U dependent mod 2'
        self.f = f
        self.wj = []
        acc = (tuple([0] * n), 0)
        for j in range(T.H):
            self.wj.append(tuple(x % L for x in acc[0]))
            acc = G.mul(acc, a)
        assert all(x % L == 0 for x in acc[0]), 'a^H not in N'
        self.offsets = [tuple(s1 * x + s2 * y for x, y in zip(self.U, self.rU)) for s1, s2 in [(0, 0), (1, 0), (0, 1), (1, 1)]]
        self.nslots = 4
        k = T.k
        self.ell = k + 1 + abs(self.mp)
        self.name = 'Thm1 a=%s b=%s m\'=%d' % (a, b, self.mp)

    def decompose(self, g):
        v, h = g
        L = self.T.L
        x = tuple((p - q) % L for p, q in zip(v, self.wj[h]))
        s1, s2 = ev(self.f[0], x), ev(self.f[1], x)
        c = tuple((p - s1 * u - s2 * r) % L for p, u, r in zip(x, self.U, self.rU))
        return c, [(0, 0), (1, 0), (0, 1), (1, 1)].index((s1, s2)), h

    def point(self, key, slot, j):
        L, H = self.T.L, self.T.H
        jj = j % H
        v = tuple((c + o + w) % L for c, o, w in zip(key, self.offsets[slot], self.wj[jj]))
        return (v, jj)

    def chi(self, key, slot, j):
        return j % 2

    def gadget(self, key, pi, start):
        k, mp = self.T.k, self.mp
        lo_win, hi_win = start, start + self.ell - 1
        for j in range(start - abs(mp), hi_win + 1):
            if j % 2 != pi:
                continue
            if min(j, j + mp) < lo_win or max(j, j + mp) > hi_win:
                continue
            if j % k == 0:
                holes = {0: j, 1: j + mp, 2: j, 3: j + mp}
                return holes, [(0, 1), (2, 3)]
            if j % k == 1:
                holes = {0: j, 2: j + mp, 1: j, 3: j + mp}
                return holes, [(0, 2), (1, 3)]
        return None


class Thm2System:
    """Theorem 2: a = (w, m), m odd >= 1, b = (u, 0); columns (x, r) <a>; case P pairs or case Q groups of four."""

    def __init__(self, T: Torus, a, b):
        G = T.G
        self.T = T
        L, n, k = T.L, T.n, T.k
        assert a[1] % 2 == 1 and a[1] > 0 and b[1] == 0
        self.a, self.b, self.m = a, b, a[1]
        m = self.m
        assert T.H % m == 0
        self.colLen = T.H // m
        u = b[0]
        self.u = u
        rmu = G.act(m, u)
        from gamma import rank_Q
        self.case = 'P' if rank_Q([list(u), list(rmu)]) == 1 else 'Q'
        self.Wj = []
        acc = (tuple([0] * n), 0)
        for j in range(self.colLen):
            self.Wj.append(tuple(x % L for x in acc[0]))
            acc = G.mul(acc, a)
        assert all(x % L == 0 for x in acc[0]) and acc[1] == T.H, 'a^(H/m) not in N'
        self.per_r = []
        for r in range(m):
            if self.case == 'Q':
                D0, D1 = G.act(r, u), G.act(r + m, u)
                f = mod2_functionals(n, [D0, D1], [(1, 0), (0, 1)], L)
                assert f is not None, 'Delta0, Delta1 dependent mod 2'
                offs = [tuple(s1 * x + s2 * y for x, y in zip(D0, D1)) for s1, s2 in [(0, 0), (1, 0), (0, 1), (1, 1)]]
                self.per_r.append((f, offs, D0, D1))
            else:
                d = G.act(r, u)
                f = mod2_functionals(n, [d], [(1,)], L)
                assert f is not None, 'd_r = 0 mod 2'
                self.per_r.append((f, [tuple([0] * n), d], d, None))
        self.nslots = 4 if self.case == 'Q' else 2
        self.ell = k + 1 if self.case == 'Q' else 2
        self.name = 'Thm2-%s a=%s b=%s' % (self.case, a, b)

    def decompose(self, g):
        v, h = g
        L, m = self.T.L, self.m
        r = h % m
        j = (h - r) // m
        x = tuple((p - q) % L for p, q in zip(v, self.T.act(r, self.Wj[j])))
        f, offs, D0, D1 = self.per_r[r]
        if self.case == 'Q':
            s1, s2 = ev(f[0], x), ev(f[1], x)
            c = tuple((p - s1 * a - s2 * bb) % L for p, a, bb in zip(x, D0, D1))
            return (c, r), [(0, 0), (1, 0), (0, 1), (1, 1)].index((s1, s2)), j
        s = ev(f[0], x)
        c = tuple((p - s * a) % L for p, a in zip(x, D0))
        return (c, r), s, j

    def point(self, key, slot, j):
        c, r = key
        L, m = self.T.L, self.m
        jj = j % self.colLen
        f, offs, D0, D1 = self.per_r[r]
        x = tuple((p + o) % L for p, o in zip(c, offs[slot]))
        v = tuple((p + q) % L for p, q in zip(x, self.T.act(r, self.Wj[jj])))
        return (v, (r + jj * m) % self.T.H)

    def chi(self, key, slot, j):
        return (key[1] + j * self.m) % 2

    def gadget(self, key, pi, start):
        k = self.T.k
        r = key[1]
        for j in range(start, start + self.ell):
            if (r + j) % 2 != pi:
                continue
            if self.case == 'P':
                return {0: j, 1: j}, [(0, 1)]
            if j % k == 0:
                return {0: j, 1: j, 2: j, 3: j}, [(0, 1), (2, 3)]
            if j % k == 1:
                return {0: j, 1: j, 2: j, 3: j}, [(0, 2), (1, 3)]
        return None


class PairSystem:
    """Negative control: Lemma T pairs {kappa_v, kappa_{v+e}} for a = t, b = e (only b-edges at J_e as switches)."""

    def __init__(self, T: Torus, e):
        G = T.G
        self.T = T
        self.e = e
        self.colLen = T.H
        f = mod2_functionals(T.n, [e], [(1,)], T.L)
        self.f = f
        self.nslots = 2
        self.Je = [j for j in range(T.k) if G.act(j, e) in (e, tuple(-x for x in e))]
        self.ell = T.k + 1
        self.name = 'PAIRS (control) e=%s J_e mod k=%s' % (e, self.Je)

    def decompose(self, g):
        v, h = g
        s = ev(self.f[0], v)
        c = tuple((p - s * q) % self.T.L for p, q in zip(v, self.e))
        return c, s, h

    def point(self, key, slot, j):
        jj = j % self.T.H
        return (tuple((p + slot * q) % self.T.L for p, q in zip(key, self.e)), jj)

    def chi(self, key, slot, j):
        return j % 2

    def gadget(self, key, pi, start):
        k = self.T.k
        for j in range(start, start + self.ell):
            if j % 2 == pi and (j % k) in self.Je:
                return {0: j, 1: j}, [(0, 1)]
        return None


def exact_D(T: Torus, system, S_gamma):
    """Max over groups/positions of d(y_kappa(j), y_kappa'(j)): torus value (BFS from identity) and Gamma value (BFS)."""
    G = T.G
    idx0 = T.enc((tuple([0] * T.n), 0))
    dist0 = T.bfs([idx0])
    elems_torus, elems_gamma = set(), set()
    key0 = None
    k = T.k
    if isinstance(system, Thm1System):
        keys = [tuple([0] * T.n)]
    elif isinstance(system, Thm2System):
        keys = [(tuple([0] * T.n), r) for r in range(system.m)]
    else:
        keys = [tuple([0] * T.n)]
    for key in keys:
        for j in range(2 * k):
            for s1 in range(system.nslots):
                for s2 in range(system.nslots):
                    if s1 == s2:
                        continue
                    p, q = system.point(key, s1, j), system.point(key, s2, j)
                    elems_torus.add(T.enc(T.mul(T.inv(p), q)))
    Dt = max(dist0[x] for x in elems_torus)
    return Dt


def run_instance(T, system, A_mask, prio, D, mode='normal', forced=None):
    """Construct the matching of Lemma TQ; return (ok, stats, messages)."""
    N = T.N
    c = D
    ell = system.ell
    R = 4 * D + ell + 2
    msgs = []
    stats = {'C': 0, 'C_change': 0, 'switch': 0, 'switch_N_below': 0, 'switch_F_below': 0, 'CQ_both': 0,
             'skew': 0, 'type0': 0, 'type1': 0, 'missing_gadget': 0, 'wrap': 0, 'claim_fail': 0}
    stats['bad_vertices'] = -1
    A = [z for z in range(N) if A_mask[z]]
    if not A:
        return False, stats, ['A empty']
    delta = T.bfs(A)
    if min(delta) < 0:
        return False, stats, ['graph disconnected']
    Bfar = [delta[z] > R for z in range(N)]
    Buf = [1 <= delta[z] <= R for z in range(N)]
    notBfar = [not x for x in Bfar]
    Bmask = [not x for x in A_mask]
    Kc, nK = T.components(notBfar)
    Lc, nL = T.components(Bmask)
    Cc, nC = T.components(Buf)
    stats['C'] = nC
    # least points
    oK = [None] * nK
    oL = [None] * nL
    bC = [None] * nC
    for z in range(N):
        if Kc[z] >= 0 and (oK[Kc[z]] is None or prio[z] < prio[oK[Kc[z]]]):
            oK[Kc[z]] = z
        if Lc[z] >= 0 and (oL[Lc[z]] is None or prio[z] < prio[oL[Lc[z]]]):
            oL[Lc[z]] = z
        if Cc[z] >= 0 and (bC[Cc[z]] is None or prio[z] < prio[bC[Cc[z]]]):
            bC[Cc[z]] = z
    chi = lambda z: (z // T.F) % 2
    pK = [chi(o) for o in oK]  # phase bit: z matched to z a iff chi(z) = bit  (a = the column generator)
    qL = [chi(o) for o in oL]
    if forced is not None:
        pK, qL = forced(pK, qL, Kc, Lc, Cc, nK, nL, nC)
    a_gen = system.a if hasattr(system, 'a') else ((tuple([0] * T.n)), 1)
    if isinstance(system, PairSystem):
        a_gen = (tuple([0] * T.n), 1)
    ia = T.S.index(a_gen)
    iai = T.S.index(T.G.inv(a_gen))

    def rung_partner(z, bit):
        # rung matching phi_o(R_0) with chi(o) = bit: {z, z a} if chi(z) = bit, else {z, z a^-1}
        return T.nbr[z][ia] if chi(z) == bit else T.nbr[z][iai]

    partner = [-1] * N
    # Rule (A), Rule (Bfar)
    for z in range(N):
        if A_mask[z]:
            partner[z] = rung_partner(z, pK[Kc[z]])
        elif Bfar[z]:
            partner[z] = rung_partner(z, qL[Lc[z]])
    members = [[] for _ in range(nC)]
    for z in range(N):
        if Cc[z] >= 0:
            members[Cc[z]].append(z)
    colLen = system.colLen
    ok = True
    for C in range(nC):
        b = bC[C]
        bg = T.dec(b)
        binv = T.inv(bg)
        chib = chi(b)
        K = Kc[b]
        Lb = Lc[b]
        p, q = pK[K], qL[Lb]
        if p != q:
            stats['C_change'] += 1
        groups = {}
        for z in members[C]:
            g = T.mul(binv, T.dec(z))
            key, slot, j = system.decompose(g)
            groups.setdefault(key, {}).setdefault(j, set()).add(slot)

        def zpt(key, slot, j):
            return T.enc(T.mul(bg, system.point(key, slot, j)))

        for key, posmap in groups.items():
            pos = sorted(posmap)
            if len(pos) == colLen:
                stats['wrap'] += 1
                msgs.append('wrap: C=%d key=%s' % (C, key))
                ok = False
                continue
            # cyclic runs
            S_pos = set(pos)
            starts = [j for j in pos if (j - 1) % colLen not in S_pos]
            orient_seen = set()
            for st in starts:
                run = [st]
                while (run[-1] + 1) % colLen in S_pos:
                    run.append(run[-1] + 1)
                # labels
                lab = []
                for j in run:
                    ds = [delta[zpt(key, s, j)] for s in range(system.nslots)]
                    dmin, dmax = min(ds), max(ds)
                    if dmax - dmin > D:
                        msgs.append('HQ(a) fails: spread %d > D' % (dmax - dmin))
                        stats['claim_fail'] += 1
                        ok = False
                    isN, isF = dmin <= c, dmax >= R + 1 - c
                    if isN and isF:
                        msgs.append('Claim 3(a) fails (N and F)')
                        stats['claim_fail'] += 1
                        ok = False
                    lab.append('N' if isN else ('F' if isF else 'M'))
                    if lab[-1] == 'M':
                        for s in range(system.nslots):
                            if Cc[zpt(key, s, j)] != C:
                                msgs.append('Claim 3(b) fails')
                                stats['claim_fail'] += 1
                                ok = False
                for i in range(len(run) - 1):
                    if {lab[i], lab[i + 1]} == {'N', 'F'}:
                        msgs.append('Claim 3(a) fails (N next to F)')
                        stats['claim_fail'] += 1
                        ok = False
                if lab[0] == 'M' or lab[-1] == 'M':
                    msgs.append('Claim 3(c)/(d) fails (run end is M)')
                    stats['claim_fail'] += 1
                    ok = False
                    continue
                # phases per slot along the run
                phase = {s: {} for s in range(system.nslots)}
                holes_here = {}
                i = 0
                while i < len(run):
                    if lab[i] != 'M':
                        bit = p if lab[i] == 'N' else q
                        for s in range(system.nslots):
                            phase[s][run[i]] = bit
                        i += 1
                        continue
                    i0 = i
                    while lab[i] == 'M':
                        i += 1
                    al, be = run[i0], run[i - 1]
                    lo_lab, hi_lab = lab[i0 - 1], lab[i]
                    lo_bit = p if lo_lab == 'N' else q
                    hi_bit = p if hi_lab == 'N' else q
                    if lo_bit == hi_bit:
                        for jj in range(al, be + 1):
                            for s in range(system.nslots):
                                phase[s][jj] = lo_bit
                        continue
                    # switch
                    stats['switch'] += 1
                    orient = 'N_below' if lo_lab == 'N' else 'F_below'
                    stats['switch_' + orient] += 1
                    orient_seen.add(orient)
                    if be - al + 1 < ell + 2:
                        msgs.append('Claim 4 fails: M-run length %d < ell + 2' % (be - al + 1))
                        stats['claim_fail'] += 1
                        ok = False
                    pi_rel = (lo_bit + chib) % 2
                    if mode == 'absolute_parity':
                        pi_rel = lo_bit
                    if mode == 'wrong_type':
                        pi_rel = (pi_rel + 1) % 2
                    gad = system.gadget(key, pi_rel, al + 1)
                    if gad is None:
                        stats['missing_gadget'] += 1
                        msgs.append('no gadget of type %d in [%d, %d]' % (pi_rel, al + 1, al + ell))
                        ok = False
                        for jj in range(al, be + 1):
                            for s in range(system.nslots):
                                phase[s][jj] = lo_bit
                        continue
                    holes, edges = gad
                    stats['type%d' % pi_rel] += 1
                    if len(set(holes.values())) > 1:
                        stats['skew'] += 1
                    # independent verification of the gadget
                    for s, js in holes.items():
                        if not (al + 1 <= js <= al + ell):
                            msgs.append('gadget outside window')
                            ok = False
                        if system.chi(key, s, js) != pi_rel:
                            msgs.append('gadget hole has wrong relative parity')
                            ok = False
                    hp = {s: zpt(key, s, js) for s, js in holes.items()}
                    for s, zz in hp.items():
                        if Cc[zz] != C:
                            msgs.append('gadget hole not in C')
                            ok = False
                        if chi(zz) != lo_bit:
                            msgs.append('transported hole parity differs from the low phase')
                            ok = False
                    for s1, s2 in edges:
                        if hp[s2] not in T.nbr[hp[s1]]:
                            msgs.append('gadget edge not an edge')
                            ok = False
                    if sorted(s for e in edges for s in e) != list(range(system.nslots)):
                        msgs.append('gadget edges are not a perfect matching of the holes')
                        ok = False
                    for s1, s2 in edges:
                        holes_here[hp[s1]] = hp[s2]
                        holes_here[hp[s2]] = hp[s1]
                    for s in range(system.nslots):
                        for jj in range(al, be + 1):
                            if jj < holes[s]:
                                phase[s][jj] = lo_bit
                            elif jj > holes[s]:
                                phase[s][jj] = hi_bit
                # Rule (Buf) on this run
                for s in range(system.nslots):
                    for jj in run:
                        z = zpt(key, s, jj)
                        if Cc[z] != C:
                            continue
                        if z in holes_here:
                            partner[z] = holes_here[z]
                        else:
                            partner[z] = rung_partner(z, phase[s][jj])
            if len(orient_seen) == 2:
                stats['CQ_both'] += 1
    # verification
    nbad = 0
    for z in range(N):
        w = partner[z]
        if w < 0 or w == z or w not in T.nbr[z] or partner[w] != z:
            nbad += 1
    if nbad:
        ok = False
        msgs.append('matching not perfect at %d vertices' % nbad)
    stats['bad_vertices'] = nbad
    return ok, stats, msgs


def ball(T, center, radius):
    dist = {center: 0}
    dq = deque([center])
    while dq:
        x = dq.popleft()
        if dist[x] == radius:
            continue
        for y in T.nbr[x]:
            if y not in dist:
                dist[y] = dist[x] + 1
                dq.append(y)
    return dist.keys()


def height_span(T, radius):
    """Number of heights met by a graph ball of the given radius."""
    hs = set(z // T.F for z in ball(T, T.enc((tuple([0] * T.n), 0)), radius))
    return len(hs)


def make_A(T, R, family, rng):
    N = T.N
    if family == 'bubbles':
        A_mask = [True] * N
        nb = max(1, T.H // (height_span(T, R + 5) + 20))
        for i in range(nb):
            h = (i * T.H) // nb + rng.randrange(10)
            v = tuple(rng.randrange(T.L) for _ in range(T.n))
            center = T.enc((v, h))
            r = R + 1 + rng.randrange(5)
            for z in ball(T, center, r):
                A_mask[z] = False
        return A_mask
    if family == 'islands':
        A_mask = [False] * N
        ni = max(2, T.H // (height_span(T, R + 3) + 30))
        for i in range(ni):
            h = (i * T.H) // ni + rng.randrange(10)
            v = tuple(rng.randrange(T.L) for _ in range(T.n))
            for z in ball(T, T.enc((v, h)), rng.randrange(4)):
                A_mask[z] = True
        return A_mask
    if family == 'mixed':
        A_mask = [False] * N
        # a slab of A with random pits/bumps, plus islands, plus a bubble of B inside the slab region
        top = {}
        for idx in range(T.F):
            top[idx] = 10 + (rng.randrange(25) if rng.random() < 0.15 else 0) - (10 if rng.random() < 0.05 else 0)
        for z in range(N):
            h, c = divmod(z, T.F)
            if h < top[c]:
                A_mask[z] = True
        for i in range(4):
            h = T.H // 2 + rng.randrange(-T.H // 6, T.H // 6)
            v = tuple(rng.randrange(T.L) for _ in range(T.n))
            for z in ball(T, T.enc((v, h)), rng.randrange(3)):
                A_mask[z] = True
        return A_mask
    raise ValueError(family)


def comp(m):
    return cyclotomic_companion(m)


def main(quick=False, only=None):
    rng = random.Random(7300 + (1 if quick else 0))
    L = 4
    configs = []
    # (label, rho, S (gamma elements), system builder, H)
    def tr(G, v):
        return (tuple(v), 0)

    rho12 = comp(12)
    G12 = Gamma(rho12)
    e = lambda i, n: tuple(int(j == i) for j in range(n))
    inv12 = G12.inv
    t = (tuple([0] * 4), 1)
    # 1. Corollary 1a setting: comp(Phi12), S = {t, e1}^{+-}
    S1 = [t, inv12(t), (e(0, 4), 0), inv12((e(0, 4), 0))]
    configs.append(('Phi12 S={t,e1}', rho12, S1, lambda T: Thm1System(T, t, (e(0, 4), 0)), 576))
    # 2. comp(Phi12), a = e2 t, b = e1 t^-2 (m' < 0), extra generator e3 t^2
    a2 = (e(1, 4), 1)
    b2 = (e(0, 4), -2)
    x2 = (e(2, 4), 2)
    S2 = [a2, inv12(a2), b2, inv12(b2), x2, inv12(x2)]
    configs.append(('Phi12 a=e2t b=e1t^-2 +e3t^2', rho12, S2, lambda T: Thm1System(T, a2, b2), 576))
    # 3. comp(Phi12), a = t^-1 given as (e2, -1) normalised; b = (e1 + e3) t^2 (m' = 2)
    a3n = (e(1, 4), -1)
    b3 = ((1, 0, 1, 0), 2)
    x3 = (tuple([0] * 4), 4)
    S3 = [a3n, inv12(a3n), b3, inv12(b3), x3, inv12(x3)]
    configs.append(('Phi12 a=(e2,-1) b=(e1+e3)t^2 +t^4', rho12, S3, lambda T: Thm1System(T, inv12(a3n), b3), 576))
    # 4. Phi3 + Phi6 (k = 6), a = t, b = (e1 + e3), extra (e2, 2)
    rho36 = block_diag(comp(3), comp(6))
    G36 = Gamma(rho36)
    b4 = ((1, 0, 1, 0), 0)
    x4 = (e(1, 4), 2)
    S4 = [t, G36.inv(t), b4, G36.inv(b4), x4, G36.inv(x4)]
    configs.append(('Phi3+Phi6 a=t b=e1+e3 +e2t^2', rho36, S4, lambda T: Thm1System(T, t, b4), 480))
    # 5. Theorem 2 case Q: comp(Phi12), a = (e2, 3), b = e1, plus t^2 (so that S generates; no element of exponent +-1)
    a5 = (e(1, 4), 3)
    b5 = (e(0, 4), 0)
    x5 = (tuple([0] * 4), 2)
    S5 = [a5, inv12(a5), b5, inv12(b5), x5, inv12(x5)]
    configs.append(('Phi12 Thm2-Q a=e2t^3 b=e1 +t^2', rho12, S5, lambda T: Thm2System(T, a5, b5), 1152))
    # 6. Theorem 2 case P: Phi3+Phi6, a = (e2, 3) [rho^3 = I + (-I)], b = e3 (eps = -1), plus t^2
    a6 = (e(1, 4), 3)
    b6 = (e(2, 4), 0)
    x6 = (tuple([0] * 4), 2)
    S6 = [a6, G36.inv(a6), b6, G36.inv(b6), x6, G36.inv(x6)]
    configs.append(('Phi3+Phi6 Thm2-P a=e2t^3 b=e3 +t^2', rho36, S6, lambda T: Thm2System(T, a6, b6), 1152))
    # 7. Theorem 2 case P with eps = +1: Phi3+Phi6, b = e1, plus t^2 and e3
    b7 = (e(0, 4), 0)
    x7 = (e(2, 4), 0)
    S7 = [a6, G36.inv(a6), b7, G36.inv(b7), x6, G36.inv(x6), x7, G36.inv(x7)]
    configs.append(('Phi3+Phi6 Thm2-P(eps=+1) a=e2t^3 b=e1 +t^2,e3', rho36, S7, lambda T: Thm2System(T, a6, b7), 1152))
    # 8. Corollary 1a setting comp(Phi5)
    rho5 = comp(5)
    G5 = Gamma(rho5)
    S8 = [t, G5.inv(t), (e(0, 4), 0), G5.inv((e(0, 4), 0))]
    configs.append(('Phi5 S={t,e1}', rho5, S8, lambda T: Thm1System(T, t, (e(0, 4), 0)), 400))
    # negative controls
    controls = [('CONTROL pairs Phi12 S={t,e1}', rho12, S1, lambda T: PairSystem(T, e(0, 4)), 576, 'normal'),
                ('CONTROL wrong gadget type, Phi12 S={t,e1}', rho12, S1, lambda T: Thm1System(T, t, (e(0, 4), 0)), 576, 'wrong_type'),
                ('CONTROL absolute instead of relative parity, Phi12 a=e2t b=e1t^-2', rho12, S2, lambda T: Thm1System(T, a2, b2), 576, 'absolute_parity')]
    if only == 'config3big':
        # config 3 again with H = 1152: at H = 576 the island buffers of the t^4 generator wrap around the torus
        configs = [('Phi12 a=(e2,-1) b=(e1+e3)t^2 +t^4 [H=1152 rerun]', rho12, S3,
                    lambda T: Thm1System(T, inv12(a3n), b3), 1152)]
        controls = []
    families = ['bubbles', 'islands', 'mixed']
    seeds = 2 if quick else 4
    total = {'inst': 0, 'ok': 0, 'vertices': 0, 'switch': 0, 'N_below': 0, 'F_below': 0, 'CQ_both': 0, 'skew': 0,
             'C_change': 0, 'type0': 0, 'type1': 0}
    t0 = time.time()
    for label, rho, S, build, H in configs:
        T = Torus(rho, L, H, S)
        system = build(T)
        D = exact_D(T, system, S)
        R = 4 * D + system.ell + 2
        print('## %s | %s | n=%d k=%d L=%d H=%d |V|=%d | D(torus)=%d ell=%d c=%d R=%d N=%d' %
              (label, system.name, T.n, T.k, L, H, T.N, D, system.ell, D, R, 2 * R + 2))
        sys.stdout.flush()
        for fam in families:
            for sd in range(seeds):
                A_mask = make_A(T, R, fam, rng)
                prio = list(range(T.N))
                rng.shuffle(prio)
                ok, st, msgs = run_instance(T, system, A_mask, prio, D)
                total['inst'] += 1
                total['ok'] += ok
                total['vertices'] += T.N
                total['switch'] += st['switch']
                total['N_below'] += st['switch_N_below']
                total['F_below'] += st['switch_F_below']
                total['CQ_both'] += st['CQ_both']
                total['skew'] += st['skew']
                total['C_change'] += st['C_change']
                total['type0'] += st['type0']
                total['type1'] += st['type1']
                print('  %-8s seed %d: ok=%s |C|=%d phase-changing C=%d switches=%d (N below %d, F below %d; skewed %d;'
                      ' types %d/%d) groups with both orientations in one C=%d wrap=%d bad=%d %s' %
                      (fam, sd, ok, st['C'], st['C_change'], st['switch'], st['switch_N_below'], st['switch_F_below'],
                       st['skew'], st['type0'], st['type1'], st['CQ_both'], st['wrap'], st['bad_vertices'],
                       ('; '.join(sorted(set(msgs)))[:200] if msgs else '')))
                sys.stdout.flush()
    print('== TOTAL positive runs:', total, 'time %.0fs' % (time.time() - t0))
    for label, rho, S, build, H, mode in controls:
        T = Torus(rho, L, H, S)
        system = build(T)
        D = exact_D(T, system, S)
        R = 4 * D + system.ell + 2
        print('## %s | %s | D(torus)=%d ell=%d R=%d' % (label, system.name, D, system.ell, R))
        nfail = 0
        nrun = 0
        for fam in families:
            for sd in range(seeds):
                A_mask = make_A(T, R, fam, rng)
                prio = list(range(T.N))
                rng.shuffle(prio)
                ok, st, msgs = run_instance(T, system, A_mask, prio, D, mode=mode)
                nrun += 1
                nfail += (not ok)
                print('  %-8s seed %d: ok=%s switches=%d missing gadgets=%d bad vertices=%d %s' %
                      (fam, sd, ok, st['switch'], st['missing_gadget'], st['bad_vertices'],
                       ('; '.join(sorted(set(msgs)))[:160] if msgs else '')))
                sys.stdout.flush()
        print('  -> control detected failure in %d of %d runs' % (nfail, nrun))


if __name__ == '__main__':
    arg = sys.argv[1] if len(sys.argv) > 1 else ''
    main(quick=(arg == 'quick'), only=(arg if arg == 'config3big' else None))
