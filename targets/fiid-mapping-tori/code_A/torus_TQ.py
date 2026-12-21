"""Torus implementation of the construction of Lemma TQ (constructor_A.md §4) with the groups and gadgets of Theorem 1.

Evidence only.  The finite quotient G = Gamma_rho / N, N = L Z^n x <t^H> (L even, 2k | H), is a normal quotient; the
Cayley graph Cay(G, S) (right multiplication) plays the role of one orbit of a free action: transport by a base point
b in G is g -> b * pi(g), which is well defined because the column system of Theorem 1 used here is invariant under
left multiplication by N (the grouping below is 2Z^n-periodic and a^H = t^H).  Everything is exact integer arithmetic.

Grouping: f : Z^n -> (Z/2)^2 linear with f(U) = (1,0), f(rho U) = (0,1) (exists when U, rho U are independent mod 2;
true for U = e1 and companion matrices); the group of v is c + {0, U, rho U, U + rho U} with c = v - f1(v) U - f2(v) rho U.

Construction: delta = distance to A; B_far = {delta > R}; Buf = {1 <= delta <= R}; components K, L, C; least points by
a random priority (the Borel linear order); phases p_K, q_L = rung matchings of parity chi(o_K), chi(o_L); for each
buffer component C and each group (transported by b_C): labels N/F/M from min/max of delta over the 4 group points,
maximal runs, M-runs, least gadget of the required type in [alpha+1, alpha+ell], holes, phases per column.
Checks: Claim 3(d) (run ends are N or F), Claim 4 (N-F runs have length >= ell+2), holes lie in C, gadget edges are
edges, group distances <= D (sampled), and finally that the rules give a perfect matching (each partner is a neighbour
and the matching is symmetric).  Negative control 'break': the gadget of the wrong type is used.

Usage: nice -n 10 python3 torus_TQ.py [break]
"""
import random
import sys
from collections import deque

from common import Group, examples, mat_vec

BREAK = len(sys.argv) > 1 and sys.argv[1] == 'break'


class Torus:
    def __init__(self, rho, L, H, S):
        self.G = Group(rho)
        self.n, self.k, self.L, self.H = self.G.n, self.G.k, L, H
        assert L % 2 == 0 and H % (2 * self.k) == 0
        self.rp = [self.G.rpow(j) for j in range(self.k)]
        self.NC = L ** self.n
        self.NV = self.NC * H
        self.S = [self.red(s) for s in S]
        self.nbr = [None] * self.NV
        for i in range(self.NV):
            z = self.elem(i)
            self.nbr[i] = [self.idx(self.mul(z, s)) for s in self.S]

    def red(self, g):
        v, m = g
        return (tuple(x % self.L for x in v), m % self.H)

    def mul(self, g, h):
        (v, m), (w, mm) = g, h
        rw = mat_vec(self.rp[m % self.k], w)
        return (tuple((x + y) % self.L for x, y in zip(v, rw)), (m + mm) % self.H)

    def inv(self, g):
        v, m = g
        rv = mat_vec(self.rp[(-m) % self.k], v)
        return (tuple((-x) % self.L for x in rv), (-m) % self.H)

    def vid(self, v):
        r = 0
        for x in v:
            r = r * self.L + x
        return r

    def idx(self, g):
        return self.vid(g[0]) * self.H + g[1]

    def elem(self, i):
        m = i % self.H
        c = i // self.H
        v = []
        for _ in range(self.n):
            v.append(c % self.L)
            c //= self.L
        return (tuple(reversed(v)), m)


def bfs_dist(T, sources):
    dist = [-1] * T.NV
    dq = deque()
    for s in sources:
        dist[s] = 0
        dq.append(s)
    while dq:
        x = dq.popleft()
        for y in T.nbr[x]:
            if dist[y] < 0:
                dist[y] = dist[x] + 1
                dq.append(y)
    return dist


def components(T, mask):
    comp = [-1] * T.NV
    ncomp = 0
    for s in range(T.NV):
        if mask[s] and comp[s] < 0:
            comp[s] = ncomp
            dq = deque([s])
            while dq:
                x = dq.popleft()
                for y in T.nbr[x]:
                    if mask[y] and comp[y] < 0:
                        comp[y] = ncomp
                        dq.append(y)
            ncomp += 1
    return comp, ncomp


def run_instance(T, rho, a, b, D, ell, seed, forced, stats):
    """a = (w,1), b even with b = (U,0) a^{m'}; S = {a^{+-1}, b^{+-1}} (T built with this S).

    forced: the least points are chosen adversarially (allowed: the construction works for any Borel linear order):
    the least point of the K containing a random point x of A is x, the least point of the L containing a random point
    y of B_far is y, with chi(x) != chi(y); this makes the main buffer component phase-changing."""
    rng = random.Random(seed)
    G0 = Group(rho)
    n, k, L, H = T.n, T.k, T.L, T.H
    mp = b[1]
    amp = G0.power(a, mp)
    U = tuple(x - y for x, y in zip(b[0], amp[0]))
    # b = (U,0) a^{m'}  <=>  U = u - w_{m'}
    assert G0.mul((U, 0), amp) == b
    rU = G0.act(1, U)
    # linear functionals mod 2 separating U and rho U
    phis = []
    for target in ((1, 0), (0, 1)):
        ok = None
        for bits in range(1, 2 ** n):
            phi = [(bits >> i) & 1 for i in range(n)]
            if (sum(p * x for p, x in zip(phi, U)) % 2, sum(p * x for p, x in zip(phi, rU)) % 2) == target:
                ok = phi
                break
        assert ok is not None, 'U, rho U dependent mod 2'
        phis.append(ok)
    c, R = D, 4 * D + ell + 2
    aT = T.red(a)
    apow = [T.red(G0.one())]
    for j in range(1, H + 1):
        apow.append(T.mul(apow[-1], aT))
    assert apow[H] == T.red(G0.one())  # a^H = t^H is in N
    ainvpow = [T.inv(x) for x in apow[:H]]
    Ured = tuple(x % L for x in U)
    rUred = tuple(x % L for x in rU)

    def slot_vec(cv, s):
        v = cv
        if s & 1:
            v = tuple((x + y) % L for x, y in zip(v, Ured))
        if s & 2:
            v = tuple((x + y) % L for x, y in zip(v, rUred))
        return v

    def group_of(v):
        e1 = sum(p * x for p, x in zip(phis[0], v)) % 2
        e2 = sum(p * x for p, x in zip(phis[1], v)) % 2
        cv = v
        if e1:
            cv = tuple((x - y) % L for x, y in zip(cv, Ured))
        if e2:
            cv = tuple((x - y) % L for x, y in zip(cv, rUred))
        return cv, e1 + 2 * e2

    def point(bel, v, j):
        return T.idx(T.mul(bel, T.mul((v, 0), apow[j % H])))

    # ---- the set A: slab with pits and bumps, plus islands ----
    w0 = 12
    inA = [False] * T.NV
    for cidx in range(T.NC):
        r = rng.random()
        if r < 0.04:
            top = 0  # pit through the slab
        elif r < 0.16:
            top = w0 + rng.randint(0, 29)  # bump
        else:
            top = w0
        for m in range(top):
            inA[cidx * H + m] = True
    for _ in range(3):
        cidx = rng.randrange(T.NC)
        h0 = H // 2 + rng.randint(-25, 25)
        for m in range(h0, h0 + rng.randint(1, 4)):
            inA[cidx * H + m] = True
    delta = bfs_dist(T, [i for i in range(T.NV) if inA[i]])
    assert min(delta) >= 0
    # harness requirement (not part of the construction): B_far meets every column, so no run wraps around the torus
    for cidx in range(T.NC):
        assert any(delta[cidx * H + m] > 4 * D + ell + 2 for m in range(H)), 'H too small'
    bfar = [d > R for d in delta]
    buf = [1 <= d <= R for d in delta]
    compK, _ = components(T, [d <= R for d in delta])
    compL, _ = components(T, [d >= 1 for d in delta])
    compC, nC = components(T, buf)
    prio = list(range(T.NV))
    rng.shuffle(prio)
    if forced:
        Apts = [i for i in range(T.NV) if inA[i]]
        Fpts = [i for i in range(T.NV) if bfar[i]]
        x = rng.choice(Apts)
        y = rng.choice([i for i in Fpts if (i % H) % 2 != (x % H) % 2])
        prio[x], prio[y] = -2, -1
    least = {}
    for lab, comp in (('K', compK), ('L', compL), ('C', compC)):
        for i in range(T.NV):
            ci = comp[i]
            if ci >= 0 and ((lab, ci) not in least or prio[i] < prio[least[(lab, ci)]]):
                least[(lab, ci)] = i
    chi = [i % H % 2 for i in range(T.NV)]  # h mod 2 (H even)
    ainv_i = 1  # index of a^{-1} in S
    mate = [-1] * T.NV
    bad = 0

    def rung_partner(i, par):
        return T.nbr[i][0] if chi[i] == par else T.nbr[i][ainv_i]

    # sampled check of (HQ)(a) on the torus: group points at one position are within distance D
    for _ in range(4):
        bel = T.elem(rng.randrange(T.NV))
        cv, _s = group_of(T.elem(rng.randrange(T.NV))[0])
        j = rng.randrange(H)
        pts = [point(bel, slot_vec(cv, s), j) for s in range(4)]
        dist = {pts[0]: 0}
        dq = deque([pts[0]])
        while dq:
            x = dq.popleft()
            if dist[x] == D:
                continue
            for y in T.nbr[x]:
                if y not in dist:
                    dist[y] = dist[x] + 1
                    dq.append(y)
        if not all(p in dist for p in pts):
            bad += 1
            stats['dist_fail'] += 1

    # Rules (A) and (Bfar)
    for i in range(T.NV):
        if inA[i]:
            mate[i] = rung_partner(i, chi[least[('K', compK[i])]])
        elif bfar[i]:
            mate[i] = rung_partner(i, chi[least[('L', compL[i])]])
    # Rule (Buf), component by component
    members = {}
    for i in range(T.NV):
        if compC[i] >= 0:
            members.setdefault(compC[i], []).append(i)
    for ci, pts_c in members.items():
        bC = least[('C', ci)]
        bel = T.elem(bC)
        binv = T.inv(bel)
        pK = chi[least[('K', compK[bC])]]
        qL = chi[least[('L', compL[bC])]]
        if pK != qL:
            stats['phase_changing_C'] += 1
        inC = set(pts_c)
        rel = {}
        groups = {}
        for i in pts_c:
            g1 = T.mul(binv, T.elem(i))
            j = g1[1]
            v = T.mul(g1, ainvpow[j])[0]
            cv, s = group_of(v)
            rel[i] = (cv, s, j)
            groups.setdefault(cv, set()).add(j)
        assign = {}  # point -> ('hole', partner) or ('rung', parity)
        for cv, Dset in groups.items():
            cols = [slot_vec(cv, s) for s in range(4)]
            j0 = next((j for j in range(H) if j not in Dset), None)
            if j0 is None:
                stats['unrollable'] += 1
                bad += 1
                continue
            us = sorted(j0 + ((j - j0) % H) for j in Dset)
            lab = {}
            for u in us:
                ds = [delta[point(bel, cols[s], u)] for s in range(4)]
                lab[u] = 'N' if min(ds) <= c else ('F' if max(ds) >= R + 1 - c else 'M')
            runs = []
            start = us[0]
            for x, y in zip(us, us[1:] + [None]):
                if y is None or y != x + 1:
                    runs.append((start, x))
                    if y is not None:
                        start = y
            for (ua, ub) in runs:
                if lab[ua] == 'M' or lab[ub] == 'M':
                    stats['claim3d_fail'] += 1
                    bad += 1
                    continue
                lam = {u: (pK if lab[u] == 'N' else qL) for u in range(ua, ub + 1) if lab[u] != 'M'}
                phase = [dict() for _ in range(4)]
                for u, p in lam.items():
                    for s in range(4):
                        phase[s][u] = p
                u = ua
                while u <= ub:
                    if lab[u] != 'M':
                        u += 1
                        continue
                    al = u
                    while lab[u + 1] == 'M':
                        u += 1
                    be = u
                    u += 1
                    lo, hi = lam[al - 1], lam[be + 1]
                    if lo == hi:
                        for uu in range(al, be + 1):
                            for s in range(4):
                                phase[s][uu] = lo
                        continue
                    if be - al + 1 < ell + 2:
                        stats['claim4_fail'] += 1
                        bad += 1
                    stats['switch_N_below' if lab[al - 1] == 'N' else 'switch_F_below'] += 1
                    want = (lo - chi[bC]) % 2  # relative type of the holes
                    if BREAK:
                        want ^= 1
                    I = (al + 1, al + ell)
                    gad = None
                    for jj in range(I[0] - abs(mp), I[1] + 1):
                        if jj % k not in (0, 1) or jj % 2 != want:
                            continue
                        if min(jj, jj + mp) >= I[0] and max(jj, jj + mp) <= I[1]:
                            gad = jj
                            break
                    if gad is None:
                        stats['no_gadget'] += 1
                        bad += 1
                        continue
                    kind = gad % k
                    stats['gadget_kind_%d' % kind] += 1
                    if mp:
                        stats['skew'] += 1
                    if kind == 0:
                        spos = {0: gad, 1: gad + mp, 2: gad, 3: gad + mp}
                        epairs = [(0, 1), (2, 3)]
                    else:
                        spos = {0: gad, 2: gad + mp, 1: gad, 3: gad + mp}
                        epairs = [(0, 2), (1, 3)]
                    hp = {s: point(bel, cols[s], spos[s]) for s in range(4)}
                    for s in range(4):
                        if hp[s] not in inC:
                            stats['hole_outside_C'] += 1
                            bad += 1
                    for p_, q_ in epairs:
                        x, y = hp[p_], hp[q_]
                        if y not in T.nbr[x]:
                            stats['gadget_not_edge'] += 1
                            bad += 1
                        assign[x] = ('hole', y)
                        assign[y] = ('hole', x)
                    for s in range(4):
                        for uu in range(al, be + 1):
                            if uu < spos[s]:
                                phase[s][uu] = lo
                            elif uu > spos[s]:
                                phase[s][uu] = hi
                for s in range(4):
                    for uu, p in phase[s].items():
                        x = point(bel, cols[s], uu)
                        if x in inC and x not in assign:
                            assign[x] = ('rung', p)
        for i in pts_c:
            if i not in assign:
                stats['unassigned'] += 1
                bad += 1
                continue
            kind, val = assign[i]
            mate[i] = val if kind == 'hole' else rung_partner(i, val)
    # final check: perfect matching
    for i in range(T.NV):
        j = mate[i]
        if j < 0 or j not in T.nbr[i] or mate[j] != i:
            stats['asym'] += 1
            bad += 1
    stats['instances'] += 1
    stats['vertices'] += T.NV
    stats['buffer_components'] += nC
    stats['bad'] += bad
    return bad, (D, ell, R, T.NV, sum(inA), sum(bfar), nC)


def main():
    from collections import Counter
    ex = examples()
    configs = []
    z4 = (0, 0, 0, 0)
    e1, e2 = (1, 0, 0, 0), (0, 1, 0, 0)
    # (name, rho, a, b, D, ell, s); D from the explicit words of constructor_A.md §5.2 (valid upper bounds);
    # s = max |h| of a generator (distance to A is at least (height difference)/s)
    configs.append(('Phi12, S={t,e1}', ex['Phi12'], (z4, 1), (e1, 0), 16, 13, 1))
    configs.append(('Phi12, S={t,e1 t^2} (skewed)', ex['Phi12'], (z4, 1), (e1, 2), 18, 15, 2))
    configs.append(('Phi12, S={e2 t,e1} (a != t)', ex['Phi12'], (e2, 1), (e1, 0), 16, 13, 1))
    configs.append(('Phi5, S={t,e1}', ex['Phi5'], (z4, 1), (e1, 0), 8, 6, 1))
    configs.append(('comp(Phi3*Phi6), S={t,e1}', ex['comp(Phi3*Phi6)'], (z4, 1), (e1, 0), 10, 7, 1))
    stats = Counter()
    tot = 0
    L = 4
    for name, rho, a, b, D, ell, s in configs:
        G0 = Group(rho)
        R = 4 * D + ell + 2
        H = 2 * (80 + 2 * s * R)
        H += (-H) % (2 * G0.k)
        T = Torus(rho, L, H, [a, G0.inv(a), b, G0.inv(b)])
        for seed in range(3):
            for forced in (False, True):
                b_, info = run_instance(T, rho, a, b, D, ell, 1000 * seed + 17 + (7 if BREAK else 0), forced, stats)
                tot += b_
                print('%s seed %d %s: D=%d ell=%d R=%d |V|=%d (H=%d) |A|=%d |B_far|=%d buffer comps=%d -> bad %d'
                      % ((name, seed, 'forced' if forced else 'random') + info[:4] + (H,) + info[4:] + (b_,)),
                      flush=True)
    print('totals:', dict(sorted(stats.items())))
    print('TOTAL bad', tot, '(negative control)' if BREAK else '')
    return tot


if __name__ == '__main__':
    t = main()
    sys.exit(0 if (t == 0) != BREAK else 1)
