"""Why small random rationals make the square-free zonotope test of zono_exact.py fail, and that large ones do not.

Part 1 (n = 4, atoms e_3 and p_1 = e_1, p_2 = e_2, p_3 = (3/5, 4/5, 0), pieces with numerators <= 9): for every pair of
generators of K, compare the class of the Pi K generator v = g x g' predicted by the TYPES of g, g' (Lemma 4.1 of constructor C)
with the class read off from the DIRECTION of v. Every mismatch is an accidental exact coplanarity (e.g. a piece of Z and a
piece of D_2 whose span contains e_1), not a structural one.

Part 2: rerun the checks of zono_exact.py with numerators up to 10**6 and a second seed (more pieces than in zono_exact.py).
"""
import sys
import os
import random
from fractions import Fraction as F
from itertools import combinations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zono_exact as Z  # noqa: E402

E = Z.E
e3 = E[2]
ps = [E[0], E[1], (F(3, 5), F(4, 5), F(0))]
Jp = [Z.cross(e3, p) for p in ps]


def part1(ntrials=40, seed=5):
    rng = random.Random(seed)

    def rs():
        v = F(rng.randint(1, 9), rng.randint(1, 7))
        return v if rng.random() < .5 else -v

    def expected(t1, t2):
        S = {t1, t2}
        if S <= {'C0', 'p1', 'p2', 'p3'}:
            return 'atom e3'
        for l in range(1, 4):
            if S <= {'D%d' % l, 'q', 'p%d' % l}:
                return 'atom Jp%d' % l
        if 'q' in S and (S - {'q'}) <= {'Z', 'C0'}:
            return 'line E3'
        for l in range(1, 4):
            if 'p%d' % l in S and len(S) == 2:
                o = list(S - {'p%d' % l})[0]
                if o == 'Z' or (o.startswith('D') and o != 'D%d' % l):
                    return 'line p%d^perp' % l
        return 'diffuse'

    def actual(v):
        if Z.parallel(v, e3):
            return 'atom e3'
        for l in range(3):
            if Z.parallel(v, Jp[l]):
                return 'atom Jp%d' % (l + 1)
        if Z.dot(v, e3) == 0:
            return 'line E3'
        for l in range(3):
            if Z.dot(v, ps[l]) == 0:
                return 'line p%d^perp' % (l + 1)
        return 'diffuse'

    found = 0
    trials_hit = set()
    for trial in range(ntrials):
        gens = []
        for _ in range(3):
            while True:
                g = (rs(), rs(), rs())
                if all(Z.dot(g, u) != 0 for u in E + ps + Jp):
                    break
            gens.append((g, 'Z'))
        for _ in range(2):
            while True:
                g = Z.add(Z.scal(rs(), E[0]), Z.scal(rs(), E[1]))
                if all(Z.dot(g, u) != 0 for u in ps + Jp):
                    break
            gens.append((g, 'C0'))
        for l in range(3):
            for _ in range(2):
                gens.append((Z.add(Z.scal(rs(), e3), Z.scal(rs(), ps[l])), 'D%d' % (l + 1)))
        gens.append((e3, 'q'))
        for l in range(3):
            gens.append((ps[l], 'p%d' % (l + 1)))
        for (g1, t1), (g2, t2) in combinations(gens, 2):
            v = Z.cross(g1, g2)
            if Z.iszero(v):
                continue
            ex, ac = expected(t1, t2), actual(v)
            if ex != ac:
                found += 1
                trials_hit.add(trial)
                if found <= 6:
                    print('trial %d: pair (%s, %s): types give %s, direction gives %s; g1=%s g2=%s'
                          % (trial, t1, t2, ex, ac, [str(x) for x in g1], [str(x) for x in g2]))
    print('part 1: %d mismatches in %d of %d small-range draws (all accidental coplanarities)'
          % (found, len(trials_hit), ntrials))


def part2(seed=424242):
    Z.rng = random.Random(seed)
    Z.report.clear()
    Z.allok = True
    for t in range(3):
        Z.test_p3(200 + t, nz=4, nc=3)
    for t in range(4):
        Z.test_pn(300 + t, [E[0], E[1], (F(3, 5), F(4, 5), F(0))])
    Z.test_pn(400, [E[0], E[1], (F(3, 5), F(4, 5), F(0)), (F(-5, 13), F(12, 13), F(0))], nz=3, nc=2, nd=1)
    nfail = sum('FAIL' in r for r in Z.report)
    print('part 2: large range (numerators up to 10**6), seed %d: checks %d, failures %d' % (seed, len(Z.report), nfail))
    return nfail


if __name__ == '__main__':
    part1()
    sys.exit(1 if part2() else 0)
