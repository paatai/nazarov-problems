"""Combinatorial sanity check of the counting step of H2 (blind reconstruction).

Model of Z(g) for nonsingular g near Y_{n,m}: L-pieces L[i][j] (latitude i=1..n-m, between meridians j, j+1),
M-pieces M[i][j] (meridian j, between latitudes i and i+1, i=0..n-m; i=0 / i=n-m are polar).  Each box (crossing)
is resolved by one of the two planar pairings {pN-pE, pS-pW} or {pN-pW, pS-pE}; each cap by a non-crossing perfect
matching of its 2m ports.  Option --allow-cross also allows the non-planar box pairing {pN-pS, pW-pE} (excluded by
Lemma P) to show that planarity is really used.

Counts loops N and checks N <= m(n-m+1), no loop without L-pieces, and N1 (loops with one L-piece) <= 2m.
"""
import itertools
import random
import sys


def noncrossing_matchings(pts):
    if not pts:
        yield []
        return
    a = pts[0]
    for k in range(1, len(pts), 2):
        inside, outside = pts[1:k], pts[k + 1:]
        for mi in noncrossing_matchings(inside):
            for mo in noncrossing_matchings(outside):
                yield [(a, pts[k])] + mi + mo


class Model:
    def __init__(self, n, m, allow_cross=False):
        self.n, self.m = n, m
        J = 2 * m
        h = n - m
        arcs = []
        self.Lid = {}
        self.Mid = {}
        for i in range(1, h + 1):
            for j in range(J):
                self.Lid[i, j] = len(arcs)
                arcs.append(('L', i, j))
        for i in range(0, h + 1):
            for j in range(J):
                self.Mid[i, j] = len(arcs)
                arcs.append(('M', i, j))
        self.arcs = arcs
        self.isL = [a[0] == 'L' for a in arcs]
        self.polar = [a[0] == 'M' and (a[1] == 0 or a[1] == h) for a in arcs]
        # port = 2*arc + end
        P = lambda a, e: 2 * a + e
        self.boxes = []
        for i in range(1, h + 1):
            for j in range(J):
                pN = P(self.Mid[i - 1, j], 1)
                pS = P(self.Mid[i, j], 0)
                pW = P(self.Lid[i, (j - 1) % J], 1)
                pE = P(self.Lid[i, j], 0)
                opts = [((pN, pE), (pS, pW)), ((pN, pW), (pS, pE))]
                if allow_cross:
                    opts.append(((pN, pS), (pW, pE)))
                self.boxes.append(opts)
        north = [P(self.Mid[0, j], 0) for j in range(J)]
        south = [P(self.Mid[h, j], 1) for j in range(J)]
        self.capN = list(noncrossing_matchings(north))
        self.capS = list(noncrossing_matchings(south))

    def loops(self, box_choice, mN, mS):
        nA = len(self.arcs)
        partner = [-1] * (2 * nA)
        for b, c in zip(self.boxes, box_choice):
            for (p, q) in b[c]:
                partner[p] = q
                partner[q] = p
        for (p, q) in mN + mS:
            partner[p] = q
            partner[q] = p
        seen = [False] * nA
        res = []
        for a0 in range(nA):
            if seen[a0]:
                continue
            cnt_L = 0
            cnt_polar = 0
            a, e = a0, 0
            while True:
                seen[a] = True
                cnt_L += self.isL[a]
                cnt_polar += self.polar[a]
                q = partner[2 * a + (1 - e)]
                a, e = q // 2, q % 2
                if a == a0:
                    break
            res.append((cnt_L, cnt_polar))
        return res


def run(n, m, allow_cross=False, samples=None, seed=0):
    M = Model(n, m, allow_cross)
    bound = m * (n - m + 1)
    nb = len(M.boxes)
    nopt = 3 if allow_cross else 2
    best = -1
    n_best = 0
    viol = 0
    zeroL = 0
    maxN1 = 0
    total = 0
    rng = random.Random(seed)

    def configs():
        if samples is None:
            for bc in itertools.product(range(nopt), repeat=nb):
                for mN in M.capN:
                    for mS in M.capS:
                        yield bc, mN, mS
        else:
            for _ in range(samples):
                bc = tuple(rng.randrange(nopt) for _ in range(nb))
                yield bc, rng.choice(M.capN), rng.choice(M.capS)

    for bc, mN, mS in configs():
        total += 1
        lp = M.loops(bc, mN, mS)
        N = len(lp)
        N1 = sum(1 for (l, p) in lp if l == 1)
        if any(l == 0 for (l, p) in lp):
            zeroL += 1
        maxN1 = max(maxN1, N1)
        if N > bound:
            viol += 1
        if N > best:
            best, n_best = N, 1
        elif N == best:
            n_best += 1
    return dict(n=n, m=m, cross=allow_cross, configs=total, exhaustive=samples is None, bound=bound,
                maxN=best, n_attaining=n_best, violations=viol, configs_with_l0_loop=zeroL, maxN1=maxN1)


if __name__ == '__main__':
    cases = [(1, 1), (2, 1), (2, 2), (3, 1), (3, 2), (3, 3), (4, 1), (4, 2), (4, 3), (4, 4), (5, 1), (5, 2), (5, 3),
             (5, 4), (5, 5), (6, 1), (6, 2), (6, 5), (6, 6), (7, 1)]
    for (n, m) in cases:
        print(run(n, m), flush=True)
    for (n, m) in [(6, 3), (6, 4), (7, 3), (7, 4), (7, 6), (8, 4)]:
        print(run(n, m, samples=200000, seed=n * 10 + m), flush=True)
    print('--- allowing the non-planar box pairing (excluded by Lemma P) ---')
    for (n, m) in [(2, 1), (3, 1), (3, 2), (4, 2)]:
        print(run(n, m, allow_cross=True), flush=True)
    sys.exit(0)
