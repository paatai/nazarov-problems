"""Finite check of Lemma T (constructor_D.md, section 4) for the column system of Theorem B'' with a = t.

Torus group: elements (v, n) with v in (Z/L)^2 and n in Z/H (L even, 6 | H), law (v,n)(w,m) = (v + rho^n w, n + m).
This is the quotient of Gamma by the normal subgroup L Z^2 x <t^H>. The graph is the Cayley graph for
S = {t, t^-1, b, b^-1}, where b = (u, m') has m' even and u is one of the vectors d_k.

Column system: columns are the cosets of <t> (vertical lines kappa_v); pairs {kappa_v, kappa_{v+u}} for v in every second
point of each u-line; positions y(j) = (v, j) and y'(j) = (v, 0) b t^j = (v+u, m'+j). The switch edges, D and ell are
computed from the graph itself, and the constants of Lemma T are taken literally: c = D, R = 4D + ell + 2.

For the hexacosm with b = t^2 e1 = (d_2, 2) the switch edges are skewed (s' = s - 4 for the odd type), so this exercises
the part of Lemma T that switch_torus.py does not.

Usage: python3 switch_general.py <trials> [tri|hex|both] [random|structured] [break]
"""
import random
import sys
from collections import deque

RHO = {'tri': ((0, -1), (1, -1)), 'hex': ((1, -1), (1, 0))}
ORD = {'tri': 3, 'hex': 6}
BREAK = False  # negative control: use switch edges of the wrong type


def mat_pow(M, k):
    R = ((1, 0), (0, 1))
    for _ in range(k):
        R = ((R[0][0] * M[0][0] + R[0][1] * M[1][0], R[0][0] * M[0][1] + R[0][1] * M[1][1]),
             (R[1][0] * M[0][0] + R[1][1] * M[1][0], R[1][0] * M[0][1] + R[1][1] * M[1][1]))
    return R


def apply(M, w):
    return (M[0][0] * w[0] + M[0][1] * w[1], M[1][0] * w[0] + M[1][1] * w[1])


class Torus:
    def __init__(self, group, L, H, b):
        assert L % 2 == 0 and H % 6 == 0
        self.group, self.L, self.H = group, L, H
        o = ORD[group]
        self.pw = [mat_pow(RHO[group], k) for k in range(o)]
        self.o = o
        u, m = b
        binv = (tuple(-c for c in apply(self.pw[(-m) % o], u)), -m)
        self.gens = [((0, 0), 1), ((0, 0), -1), b, binv]
        self.nv = L * L * H
        self.nbrs = [tuple(self.mul(i, g) for g in self.gens) for i in range(self.nv)]

    def idx(self, x, y, n):
        L = self.L
        return ((n % self.H) * L + (y % L)) * L + (x % L)

    def coords(self, i):
        L = self.L
        return i % L, (i // L) % L, i // (L * L)

    def mul(self, i, g):
        x, y, n = self.coords(i)
        (gx, gy), gm = g
        dx, dy = apply(self.pw[n % self.o], (gx, gy))
        return self.idx(x + dx, y + dy, n + gm)


def bfs_dist(nbrs, nv, sources):
    dist = [-1] * nv
    dq = deque()
    for s in sources:
        dist[s] = 0
        dq.append(s)
    while dq:
        x = dq.popleft()
        for w in nbrs[x]:
            if dist[w] < 0:
                dist[w] = dist[x] + 1
                dq.append(w)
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
                for w in nbrs[x]:
                    if mask[w] and comp[w] < 0:
                        comp[w] = c
                        dq.append(w)
            c += 1
    return comp, c


def column_system(T, b):
    """Switch table [(s mod 6, s'-s, type)], D and ell for the pair with v = 0, read off the graph."""
    u, mp = b
    H = T.H
    y = lambda j: T.idx(0, 0, j)
    yp = lambda j: T.idx(u[0], u[1], mp + j)
    table = []
    for s in range(6):
        for g in T.gens:
            if g[1] % 2:
                continue
            w = T.mul(y(s), g)
            sp = s + g[1] - mp
            if w == yp(sp):
                table.append((s, sp - s, s % 2))
    D = 0
    for j in range(6):
        dist = bfs_dist(T.nbrs, T.nv, [y(j)])
        D = max(D, dist[yp(j)])
    ell = 0
    for pi in (0, 1):
        for k in range(6):
            best = None
            for w in range(1, 4 * H):
                ok = any(t == pi and k <= s0 + 6 * q and k <= s0 + 6 * q + dl and
                         max(s0 + 6 * q, s0 + 6 * q + dl) <= k + w - 1
                         for (s0, dl, t) in table for q in range(-2, 4))
                if ok:
                    best = w
                    break
            assert best is not None, 'no switch edge of type %d' % pi
            ell = max(ell, best)
    return table, D, ell


def run(group, L, H, b, nblobs, rmin, rmax, nslabs, seed, verbose=True):
    rng = random.Random(seed)
    T = Torus(group, L, H, b)
    nbrs, nv = T.nbrs, T.nv
    u, mp = b
    table, D, ell = column_system(T, b)
    c = D
    R = 4 * D + ell + 2
    LL = L * L

    inA = [False] * nv
    for _ in range(nblobs):
        cen = T.idx(rng.randrange(L), rng.randrange(L), rng.randrange(H))
        rad = rng.randint(rmin, rmax)
        d = {cen: 0}
        dq = deque([cen])
        while dq:
            x = dq.popleft()
            inA[x] = True
            if d[x] < rad:
                for w in nbrs[x]:
                    if w not in d:
                        d[w] = d[x] + 1
                        dq.append(w)
    if nslabs == -1:
        # structured mode: full slabs at heights 0 and H/2, blobs kept only near H/4 and 3H/4
        for i in range(nv):
            n = i // LL
            if inA[i] and min(abs(n - H // 4), abs(n - 3 * H // 4)) > 2 * rmax + 2:
                inA[i] = False
        for h0 in (0, H // 2):
            for x in range(L):
                for y in range(L):
                    inA[T.idx(x, y, h0)] = True
        nslabs = 0
    for _ in range(nslabs):
        h0 = rng.randrange(H)
        for x in range(L):
            for y in range(L):
                inA[T.idx(x, y, h0)] = True
    A = [i for i in range(nv) if inA[i]]
    if not A:
        return None
    delta = bfs_dist(nbrs, nv, A)
    inBuf = [1 <= delta[i] <= R for i in range(nv)]
    inBfar = [delta[i] > R for i in range(nv)]
    compK, nK = components(nbrs, nv, [delta[i] <= R for i in range(nv)])
    compL, nL = components(nbrs, nv, [not inA[i] for i in range(nv)])
    compC, nC = components(nbrs, nv, inBuf)
    pK = [rng.randrange(2) for _ in range(nK)]
    qL = [rng.randrange(2) for _ in range(nL)]
    offC = [rng.randrange(2) for _ in range(nC)]

    mate = [-1] * nv

    def rung_mate(i, phase):
        n = i // LL
        if n % 2 == phase:
            return i + LL if n < H - 1 else i - (H - 1) * LL
        return i - LL if n > 0 else i + (H - 1) * LL

    def setm(i, j):
        if mate[i] not in (-1, j):
            raise AssertionError('conflict at %d: %d vs %d' % (i, mate[i], j))
        mate[i] = j

    for i in range(nv):
        if inA[i]:
            setm(i, rung_mate(i, pK[compK[i]]))
        elif inBfar[i]:
            setm(i, rung_mate(i, qL[compL[i]]))

    if u[0] != 0:
        kcoord = lambda x, y: (u[0] * x) % L
    else:
        kcoord = lambda x, y: (u[1] * y) % L

    members = [[] for _ in range(nC)]
    for i in range(nv):
        if inBuf[i]:
            members[compC[i]].append(i)
    nswitch = 0
    nskew = 0
    for C in range(nC):
        pts = members[C]
        p = pK[compK[pts[0]]]
        q = qL[compL[pts[0]]]
        off = offC[C]
        firsts = set()
        for i in pts:
            x, y, _ = T.coords(i)
            if (kcoord(x, y) - off) % 2 == 0:
                firsts.add((x, y))
            else:
                firsts.add(((x - u[0]) % L, (y - u[1]) % L))
        for (x, y) in firsts:
            Y = lambda j: T.idx(x, y, j)
            Yp = lambda j: T.idx(x + u[0], y + u[1], mp + j)
            inC = lambda i: inBuf[i] and compC[i] == C
            Dmask = [inC(Y(j)) or inC(Yp(j)) for j in range(H)]
            if not any(Dmask):
                continue

            def label(j):
                d1, d2 = delta[Y(j)], delta[Yp(j)]
                if min(d1, d2) <= c:
                    return 'N'
                if max(d1, d2) >= R + 1 - c:
                    return 'F'
                return 'M'

            if all(Dmask):
                nf = [j for j in range(H) if label(j) != 'M']
                if not nf:
                    for j in range(H):
                        for i in (Y(j), Yp(j)):
                            if inC(i):
                                setm(i, rung_mate(i, p))
                    continue
                runs = [[nf[0] + k for k in range(H + 1)]]
            else:
                start = next(j for j in range(H) if not Dmask[j])
                runs, cur = [], []
                for k in range(H):
                    j = start + 1 + k
                    if Dmask[j % H]:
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
                ph = [[None] * n_, [None] * n_]  # phases on kappa (0) and kappa' (1), by index into run_
                hole = [[None] * n_, [None] * n_]  # index of the other hole
                k = 0
                while k < n_:
                    if lab[k] != 'M':
                        ph[0][k] = ph[1][k] = (p if lab[k] == 'N' else q)
                        k += 1
                        continue
                    a = k
                    while lab[k] == 'M':
                        k += 1
                    bb = k - 1
                    plo = p if lab[a - 1] == 'N' else q
                    phi = p if lab[bb + 1] == 'N' else q
                    if plo == phi:
                        for j in range(a, bb + 1):
                            ph[0][j] = ph[1][j] = plo
                        continue
                    pi = (1 - plo) if BREAK else plo
                    found = None
                    for s in range(a + 1, bb):
                        for (s0, dl, t) in table:
                            sp = s + dl
                            if t == pi and run_[s] % 6 == s0 and a + 1 <= sp <= bb - 1:
                                found = (s, sp)
                                break
                        if found:
                            break
                    assert found is not None, 'middle stretch too short: %d' % (bb - a + 1)
                    s, sp = found
                    for j in range(a, bb + 1):
                        ph[0][j] = plo if j < s else phi
                        ph[1][j] = plo if j < sp else phi
                    hole[0][s] = sp
                    hole[1][sp] = s
                    nswitch += 1
                    nskew += (s != sp)
                for j in range(n_):
                    for side, (col, oth) in enumerate(((Y, Yp), (Yp, Y))):
                        i = col(run_[j])
                        if not inC(i):
                            continue
                        if hole[side][j] is not None:
                            o = oth(run_[hole[side][j]])
                            assert inC(o), 'hole outside the buffer component'
                            assert o in nbrs[i], 'switch edge missing'
                            setm(i, o)
                        else:
                            setm(i, rung_mate(i, ph[side][j]))
    bad = 0
    for i in range(nv):
        j = mate[i]
        if j < 0 or mate[j] != i or j not in nbrs[i]:
            bad += 1
    if verbose:
        print('group=%s b=%s L=%d H=%d D=%d ell=%d R=%d |A|=%d K=%d Lcomp=%d C=%d switches=%d skewed=%d bad=%d'
              % (group, b, L, H, D, ell, R, len(A), nK, nL, nC, nswitch, nskew, bad), flush=True)
    return bad


if __name__ == '__main__':
    trials = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    which = sys.argv[2] if len(sys.argv) > 2 else 'both'
    mode = sys.argv[3] if len(sys.argv) > 3 else 'random'
    if len(sys.argv) > 4 and sys.argv[4] == 'break':
        BREAK = True
    groups = ('tri', 'hex') if which == 'both' else (which,)
    # b = t^2 e1 = (rho^2 e1, 2) = (d_2, 2)
    B = {'tri': ((-1, -1), 2), 'hex': ((0, 1), 2)}
    tot = 0
    for t in range(trials):
        for g in groups:
            rng = random.Random(500 + t)
            if mode == 'random':
                res = run(g, L=24, H=360, b=B[g], nblobs=rng.randint(4, 12), rmin=3, rmax=10,
                          nslabs=t % 3, seed=9000 + 100 * t + (g == 'hex'))
            else:
                res = run(g, L=20, H=600, b=B[g], nblobs=40, rmin=2, rmax=5, nslabs=-1,
                          seed=13000 + 100 * t + (g == 'hex'))
            if res is not None:
                tot += res
    print('TOTAL bad =', tot)
