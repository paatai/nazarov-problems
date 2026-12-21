"""Exact checks for Theorem K+ of constructor_A.md: the route of Theorem K with the odd element a replaced by any g in S
with gc != cg, where c = (w, 2m), 3 not dividing m.

The parity of the end hole is right iff nu_2(h(g)) != nu_2(2m).  For random c and g (both groups, g even and odd) the
script runs theorem_K of adjacent_gadgets.py (route by group multiplication, holes, defects, passive bridges, distinct
bridges, Delta != 0 independent of v, s and orientation, no column a bridge of two pairs, the Lemma S assembly).
Expected: bad = 0 when nu_2(h(g)) != nu_2(2m), and bad > 0 (the end point is not a hole) when nu_2(h(g)) = nu_2(2m),
which is the negative control.

Usage: python3 k_plus_checks.py
"""

import random
from itertools import product

from helical_algebra import Group
from adjacent_gadgets import theorem_K, Cols, check_pair, lemma_S_assembly, box_checks, lam_partition


def route_system(G, c, m, gens, steps, vs, s0s, rs=None):
    """Theorem K+ with a general route: find exit residues with Delta != 0 (all r), then the checks of Theorem K."""
    C = Cols(G, c[0], m, gens)
    bad, n, Ds = 0, 0, set()
    for r in (range(4 * m) if rs is None else rs):
        eps0 = r % (2 * m)
        found = None
        for req in product(range(3), repeat=len(steps)):
            b, D, brs = check_pair(C, r, steps, list(req), vs[0], s0s[0])
            if b == 0 and D != (0, 0):
                found = (list(req), D)
                break
        if found is None:
            bad += 1
            continue
        req, D = found
        Ds.add(D)
        lam, m0 = lam_partition(D)
        for v in vs:
            for s0 in s0s:
                b, D2, _ = check_pair(C, r, steps, req, v, s0)
                bad += b + (D2 != D)
                n += 1
        bad += lemma_S_assembly(C, r, steps, req, vs[1], eps0)
        bad += box_checks(C, r, steps, req, eps0, D, lam, m0)
    return bad, n, sorted(Ds)[:4]


def nu2(n):
    if n == 0:
        return 99
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def main():
    random.seed(1712)
    vs = [(0, 0), (3, -2), (-5, 4)]
    s0s = [0, 1, 5]
    total, n_ok, n_ctrl = 0, 0, 0
    for name in ('tri', 'hex'):
        G = Group(name)
        cfgs = []
        while len(cfgs) < 24:
            m = random.choice([1, 2, 4, 5])
            w = (random.randint(-2, 2), random.randint(-2, 2))
            hg = random.choice([-12, -8, -6, -4, -2, 2, 4, 6, 8, 10, 12, 16, 3, -5])
            g = ((random.randint(-2, 2), random.randint(-2, 2)), hg)
            c = (w, 2 * m)
            if G.mul(g, c) != G.mul(c, g):
                cfgs.append((w, m, g))
        for (w, m, g) in cfgs:
            good = nu2(g[1]) != nu2(2 * m)
            info, bad, n = theorem_K(G, name, w, m, g, vs, s0s)
            if good:
                total += bad
                n_ok += 1
            else:
                total += bad == 0
                n_ctrl += 1
            print('  %s c=(%s,%d) g=%s nu2 %s: %s; pair checks=%d bad=%d (%s)'
                  % (name, w, 2 * m, g, 'differ' if good else 'equal', info, n, bad, 'expected 0' if good else 'control, expected > 0'))
    print('configurations: %d with nu_2 different, %d controls' % (n_ok, n_ctrl))
    G = Group('hex')
    g0 = ((1, 0), 1)
    a, c, b = G.pow(g0, 3), G.pow(g0, 10), ((0, 1), 6)
    ai, bi = G.inv(a), G.inv(b)
    print('== general route, hexacosm S = {(e1 t)^{+-3}, (e1 t)^{+-10}, (e2 t^6)^{+-1}}: c = %s, route a a a b a a a b' % (c,))
    bad, n, Ds = route_system(G, c, 5, [a, ai, b, bi], [a, a, a, b, a, a, a, b], vs, s0s)
    total += bad
    print('  pair checks=%d bad=%d, Delta (sample) %s' % (n, bad, Ds))
    print('  control, route a a a a b a a a a (closed, H/2m + n - 1 = 3 + 8 odd), r = 0: ', end='')
    bad, n, Ds = route_system(G, c, 5, [a, ai, b, bi], [a] * 4 + [b] + [a] * 4, vs[:1], s0s[:1], rs=[0])
    total += bad == 0
    print('bad=%d (expected > 0)' % bad)
    for name in ('tri', 'hex'):
        G = Group(name)
        t6 = ((0, 0), 6)
        for g in (((1, 0), 12), ((1, -1), 24), ((2, 1), -12)):
            print('== central c = t^6 (%s), route g with g = %s (nu_2(h(g)) = 2 != 1): ' % (name, g), end='')
            bad, n, Ds = route_system(G, t6, 3, [g, G.inv(g)], [g], vs, s0s)
            total += bad
            print('pair checks=%d bad=%d, Delta %s' % (n, bad, Ds))
        g = ((1, 0), 18)
        print('  control, g = %s (nu_2 = 1 = nu_2(6)): ' % (g,), end='')
        bad, n, Ds = route_system(G, t6, 3, [g, G.inv(g)], [g], vs[:1], s0s[:1])
        total += bad == 0
        print('bad=%d (expected > 0)' % bad)
    print('TOTAL bad =', total)


if __name__ == '__main__':
    main()
