"""Exact check of the column groups and switch gadgets of Theorems 1 and 2 of constructor_A.md (evidence only).

Theorem 1: a = (w, 1), b = (u, m') with m' even and b not in <a>; U := u - w_{m'}, so b = (U,0) a^{m'}.
  Columns kappa_v = (v,0)<a>, positions y_v(j) = (v,0) a^j. Group {v, v+U, v+rho U, v+U+rho U}.
  Gadget at a level j = 0 mod k: edges y_v(j) - y_{v+U}(j+m') and y_{v+rho U}(j) - y_{v+rho U+U}(j+m') (both b-edges);
  at j = 1 mod k: y_v(j) - y_{v+rho U}(j+m') and y_{v+U}(j) - y_{v+U+rho U}(j+m').
Theorem 2: a = (w, m), m odd, b = (u, 0). Columns (x, r)<a>, 0 <= r < m, positions (x, r) a^j.
  If rho^m u = +-u: pairs {x, x + rho^r u}, an edge at every position. Otherwise groups {x, x+D0, x+D1, x+D0+D1},
  D0 = rho^r u, D1 = rho^{r+m} u, gadgets at j = 0 and j = 1 mod k.
Checked for each example rho and random (a, b), at many base columns and levels, by exact group multiplication:
  (E) every gadget edge is an edge {g, g s} with s in {a^{+-1}, b^{+-1}};
  (H) every column of the group carries exactly one hole, all holes have chi = h mod 2 equal to the gadget type,
      and the edges form a perfect matching of the holes;
  (W) for every window of ell consecutive positions and each type pi in {0,1} there is a gadget of type pi with all
      holes in the window (ell = k + 1 + |m'| for Theorem 1, k + 1 for quadruples and 2 for pairs in Theorem 2);
  (D) explicit connecting paths y_i(j) -> y_{i'}(j) (along columns to a gadget level, across, back) are valid words,
      giving an upper bound for the constant D of (H2Q a);
  (P) obstruction for plain pairs with S = {t^{+-1}, e^{+-1}}: the levels (mod k) at which two t-columns are joined
      by an edge all have one parity whenever J_e has no odd element (k even).
Negative control (argument 'break'): gadgets are labelled with the wrong type; (H) must then fail.
Usage: nice -n 10 python3 gadget_check.py [break]
"""
import random
import sys

from common import examples, Group, rand_vec, indep2

BREAK = len(sys.argv) > 1 and sys.argv[1] == 'break'


def vadd(*vs):
    return tuple(sum(c) for c in zip(*vs))


def vneg(v):
    return tuple(-c for c in v)


class Checker:
    def __init__(self, G, gens):
        self.G = G
        self.gens = gens  # dict name -> element
        self.bad = 0
        self.ngadgets = 0

    def is_edge(self, g, h):
        G = self.G
        for s in self.gens.values():
            if G.mul(g, s) == h or G.mul(h, s) == g:
                return True
        return False

    def check_gadget(self, holes, edges, typ):
        """holes: dict column-id -> element; edges: list of (element, element)."""
        self.ngadgets += 1
        ok = True
        pts = list(holes.values())
        if len(set(pts)) != len(pts):
            ok = False
        for g in pts:
            if (g[1] % 2) != typ:
                ok = False
        cover = [x for e in edges for x in e]
        if sorted(cover) != sorted(pts):
            ok = False
        for g, h in edges:
            if not self.is_edge(g, h):
                ok = False
        if not ok:
            self.bad += 1
        return ok


def theorem1(G, rng, ntrials, report):
    n, k = G.n, G.k
    for _ in range(ntrials):
        w = rand_vec(rng, n, nonzero=False)
        while True:
            u = rand_vec(rng, n, nonzero=False)
            mp = 2 * rng.randint(-3, 3)
            a = (w, 1)
            b = (u, mp)
            if b != G.power(a, mp):
                break
        amp = G.power(a, mp)
        U = vadd(u, vneg(amp[0]))
        assert G.mul(G.trans(U), amp) == b and any(U)
        rU = G.act(1, U)
        assert indep2(U, rU)
        # use the generating pair; optionally present a^{-1} (h = -1) instead of a
        C = Checker(G, {'a': a, 'A': G.inv(a), 'b': b, 'B': G.inv(b)})

        def y(v, j):
            return G.mul(G.trans(v), G.power(a, j))

        ell = k + 1 + abs(mp)
        for _trial in range(4):
            v = rand_vec(rng, n, nonzero=False)
            cols = {0: v, 1: vadd(v, U), 2: vadd(v, rU), 3: vadd(v, U, rU)}
            gadgets = []
            for j in range(-2 * k - 8, 3 * k + 8):
                if j % k == 0:
                    holes = {0: y(cols[0], j), 1: y(cols[1], j + mp), 2: y(cols[2], j), 3: y(cols[3], j + mp)}
                    edges = [(holes[0], holes[1]), (holes[2], holes[3])]
                elif j % k == 1:
                    holes = {0: y(cols[0], j), 2: y(cols[2], j + mp), 1: y(cols[1], j), 3: y(cols[3], j + mp)}
                    edges = [(holes[0], holes[2]), (holes[1], holes[3])]
                else:
                    continue
                typ = (j % 2) ^ (1 if BREAK else 0)
                C.check_gadget(holes, edges, typ)
                pos = [j, j + mp]
                gadgets.append((min(pos), max(pos), j % 2))
            # (W)
            for alpha in range(-k, k):
                for pi in (0, 1):
                    if not any(lo >= alpha and hi <= alpha + ell - 1 and t == pi for lo, hi, t in gadgets):
                        C.bad += 1
            # (D) explicit paths: column 0 -> column i at the same position j
            Dmax = 0
            for j in range(0, 2 * k):
                for i in (1, 2, 3):
                    L = path_len_T1(G, a, b, cols, i, j, k, mp, y)
                    if L is None:
                        C.bad += 1
                    else:
                        Dmax = max(Dmax, L)
        report['T1'].append((C.ngadgets, C.bad, Dmax, ell))


def path_len_T1(G, a, b, cols, i, j, k, mp, y):
    """Walk from y(cols[0], j) to y(cols[i], j) with an explicit word; return its length or None if invalid."""
    start = y(cols[0], j)
    target = y(cols[i], j)
    word = []
    j0 = j - (j % k)  # level = 0 mod k, <= j
    if i == 1:  # via the b-edge at level j0: y_v(j0) -> y_{v+U}(j0+mp)
        word = ['A'] * (j - j0) + ['b'] + (['a'] * (j - j0 - mp) if j - j0 - mp >= 0 else ['A'] * (mp - j + j0))
    elif i == 2:  # via the b-edge at level j1 = j0+1: y_v(j1) -> y_{v+rhoU}(j1+mp)
        j1 = j0 + 1
        d = j - j1
        word = (['A'] * d if d >= 0 else ['a'] * (-d)) + ['b'] + (['a'] * (d - mp) if d - mp >= 0 else ['A'] * (mp - d))
    else:  # v -> v+U (level j0) -> v+U+rhoU (level j0+1+mp, using the b-edge at the level j0+mp+1 of column v+U)
        # on column v+U we arrive at position j0+mp; go to position j1' = j0 + mp + ... with j1' = 1 mod k
        j1p = j0 + mp + ((1 - (j0 + mp)) % k)
        word = ['A'] * (j - j0) + ['b']
        cur = j0 + mp
        word += ['a'] * (j1p - cur) if j1p >= cur else ['A'] * (cur - j1p)
        word += ['b']
        cur = j1p + mp
        word += ['a'] * (j - cur) if j >= cur else ['A'] * (cur - j)
    gens = {'a': a, 'A': G.inv(a), 'b': b, 'B': G.inv(b)}
    g = start
    for s in word:
        g = G.mul(g, gens[s])
    return len(word) if g == target else None


def theorem2(G, rng, ntrials, report):
    n, k = G.n, G.k
    for _ in range(ntrials):
        m = rng.choice([1, 3, 5, 7, 9, -3, -5])
        w = rand_vec(rng, n, nonzero=False)
        u = rand_vec(rng, n)
        a0 = (w, m)
        b = (u, 0)
        a = a0 if m > 0 else G.inv(a0)
        mm = abs(m)
        C = Checker(G, {'a': a, 'A': G.inv(a), 'b': b, 'B': G.inv(b)})
        rmu = G.act(mm, u)
        pair_case = rmu in (u, vneg(u))
        for _trial in range(3):
            r = rng.randrange(mm)
            x = rand_vec(rng, n, nonzero=False)

            def y(xx, j):
                return G.mul((xx, r), G.power(a, j))

            gadgets = []
            if pair_case:
                D0 = G.act(r, u)
                cols = {0: x, 1: vadd(x, D0)}
                ell = 2
                for j in range(-2 * k, 3 * k):
                    holes = {0: y(cols[0], j), 1: y(cols[1], j)}
                    edges = [(holes[0], holes[1])]
                    typ = ((r + j * mm) % 2) ^ (1 if BREAK else 0)
                    C.check_gadget(holes, edges, typ)
                    gadgets.append((j, j, (r + j * mm) % 2))
            else:
                D0, D1 = G.act(r, u), G.act(r + mm, u)
                assert indep2(D0, D1)
                cols = {0: x, 1: vadd(x, D0), 2: vadd(x, D1), 3: vadd(x, D0, D1)}
                ell = k + 1
                for j in range(-2 * k, 3 * k):
                    if j % k == 0:
                        pairs = [(0, 1), (2, 3)]
                    elif j % k == 1:
                        pairs = [(0, 2), (1, 3)]
                    else:
                        continue
                    holes = {i: y(cols[i], j) for i in range(4)}
                    edges = [(holes[p], holes[q]) for p, q in pairs]
                    typ = ((r + j * mm) % 2) ^ (1 if BREAK else 0)
                    C.check_gadget(holes, edges, typ)
                    gadgets.append((j, j, (r + j * mm) % 2))
            for alpha in range(-k, k):
                for pi in (0, 1):
                    if not any(lo >= alpha and hi <= alpha + ell - 1 and t == pi for lo, hi, t in gadgets):
                        C.bad += 1
        report['T2'].append((C.ngadgets, C.bad, 'pair' if pair_case else 'quad', m))


def pair_obstruction(G):
    """For S = {t^{+-1}, e^{+-1}}, e = e_1: the levels (mod k) where kappa_v and kappa_{v+Delta} are adjacent."""
    n, k = G.n, G.k
    e = tuple(int(i == 0) for i in range(n))
    deltas = {}
    for j in range(k):
        for s in (1, -1):
            D = tuple(s * c for c in G.act(j, e))
            deltas.setdefault(D, set()).add(j)
    one_parity = all(len(set(j % 2 for j in js)) == 1 for js in deltas.values())
    return one_parity, len(deltas)


def main():
    rng = random.Random(7 + (100 if BREAK else 0))
    tot_bad = 0
    tot_g = 0
    print('example | k | T1: gadgets, bad, max explicit path length D, ell | T2: gadgets, bad, cases | '
          'pairs-only obstruction for S={t,e1} (k even and all joining levels of each Delta of one parity)')
    for name, rho in examples().items():
        G = Group(rho)
        report = {'T1': [], 'T2': []}
        theorem1(G, rng, 6, report)
        theorem2(G, rng, 6, report)
        g1 = sum(r[0] for r in report['T1'])
        b1 = sum(r[1] for r in report['T1'])
        D1 = max(r[2] for r in report['T1'])
        ell1 = max(r[3] for r in report['T1'])
        g2 = sum(r[0] for r in report['T2'])
        b2 = sum(r[1] for r in report['T2'])
        cases = sorted(set(r[2] for r in report['T2']))
        one_par, nd = pair_obstruction(G)
        tot_bad += b1 + b2
        tot_g += g1 + g2
        print('%s | %d | %d, %d, %d, %d | %d, %d, %s | %s' % (name, G.k, g1, b1, D1, ell1, g2, b2, '+'.join(cases),
                                                            (G.k % 2 == 0 and one_par)))
    print('TOTAL gadgets %d, bad %d%s' % (tot_g, tot_bad, ' (negative control)' if BREAK else ''))
    return tot_bad


if __name__ == '__main__':
    b = main()
    sys.exit(0 if (b == 0) != BREAK else 1)
