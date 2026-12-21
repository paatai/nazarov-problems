"""Local check of the transition systems of Theorem D' (constructor_D.md, section 6.5).

Tricosm or hexacosm, S containing c = t^2 = (0, 2) and an odd element a = (w, h) with w != 0; law
(v,n)(w,m) = (v + rho^n w, n + m).  Columns kappa(v, eps) = {(v, eps + 2j)}, position j; phases R^(r), r in Z/4, match
(v,n) with (v,n+2) when n - r = 0 or 1 (mod 4).  With eta0 = (h-1)/2, eta1 = (h+1)/2 the edges used are
  (E) (v, 2j)   ~ position j + eta0 of kappa(v + w, 1)        for j in 3Z,
  (O) (u, 2j+1) ~ position j + eta1 of kappa(u + rho w, 0)    for j in 3Z.
For every ordered pair (r_lo, r_hi), r_lo != r_hi, and several base columns, the script builds the gadget of the proof
and the matching of the active pair (and its bridge) on a window of positions, and checks that it is a perfect matching
using only edges of {a, a^-1, c, c^-1} (by group multiplication), with phase r_lo far below and r_hi far above.

Usage: python3 gadget_check_general.py [break]   (break: wrong hole parity, a negative control that must fail)
"""

import sys

RHOS = {'tri': ((0, -1), (1, -1)), 'hex': ((1, -1), (1, 0))}
BREAK = len(sys.argv) > 1 and sys.argv[1] == 'break'


def mat_mul(M, N):
    return ((M[0][0] * N[0][0] + M[0][1] * N[1][0], M[0][0] * N[0][1] + M[0][1] * N[1][1]),
            (M[1][0] * N[0][0] + M[1][1] * N[1][0], M[1][0] * N[0][1] + M[1][1] * N[1][1]))


def powers(rho):
    P = [((1, 0), (0, 1))]
    while True:
        Q = mat_mul(P[-1], rho)
        if Q == P[0]:
            return P
        P.append(Q)


def apply(M, v):
    return (M[0][0] * v[0] + M[0][1] * v[1], M[1][0] * v[0] + M[1][1] * v[1])


def add(v, w):
    return (v[0] + w[0], v[1] + w[1])


class Group:
    def __init__(self, name):
        self.P = powers(RHOS[name])
        self.o = len(self.P)

    def mul(self, g, k):
        (v, n), (w, m) = g, k
        return (add(v, apply(self.P[n % self.o], w)), n + m)

    def inv(self, g):
        (v, n) = g
        u = apply(self.P[(-n) % self.o], v)
        return ((-u[0], -u[1]), -n)


def pt(v, eps, j):
    return (v, eps + 2 * j)


def phase_parity(r, eps):
    for j in range(2):
        if (eps + 2 * j - r) % 4 in (0, 1):
            return j
    raise AssertionError


def hole_parity(r, eps):
    return (phase_parity(r, eps) + BREAK) % 2


def rung(par, j):
    return j + 1 if (j - par) % 2 == 0 else j - 1


def first(cond, start):
    s = start
    while not cond(s):
        s += 1
    return s


def last_below(cond, bound):
    s = bound - 1
    while not cond(s):
        s -= 1
    return s


def transition_system(G, a, r_lo, r_hi, v):
    w, h = a
    e0, e1 = (h - 1) // 2, (h + 1) // 2
    rw = apply(G.P[1], w)
    delta = add(w, rw)
    dr = (r_hi - r_lo) % 4
    if dr == 2:
        if (r_lo - e0) % 2 == 0:
            k0, k1 = (v, 0), (add(v, w), 1)
            s = first(lambda s: s % 3 == 0 and s % 2 == hole_parity(r_lo, 0), 0)
            return [k0, k1], None, [((k0, s), (k1, s + e0))]
        k0, k1 = (v, 1), (add(v, rw), 0)
        s = first(lambda s: s % 3 == 0 and s % 2 == hole_parity(r_lo, 1), 0)
        return [k0, k1], None, [((k0, s), (k1, s + e1))]
    m = r_lo if dr == 1 else r_hi
    if m % 2 == 0:
        k0, k1, br = (v, 0), (add(v, delta), 0), (add(v, w), 1)
        pi = phase_parity(m, 1)
        assert pi == phase_parity(m + 1, 1)
        p0 = hole_parity(r_lo, 0)
        s = first(lambda s: s % 3 == 0 and s % 2 == p0, 0)
        x1 = s + e0
        ok = lambda t: t % 3 == 0 and (t + e1 - p0) % 2 == 0
        t = first(lambda t: ok(t), x1 + 1) if (x1 - pi) % 2 == 0 else last_below(ok, x1)
        return [k0, k1], br, [((k0, s), (br, x1)), ((br, t), (k1, t + e1))]
    k0, k1, br = (v, 1), (add(v, delta), 1), (add(v, rw), 0)
    pi = phase_parity(m, 0)
    assert pi == phase_parity(m + 1, 0)
    p1 = hole_parity(r_lo, 1)
    s = first(lambda s: s % 3 == 0 and s % 2 == p1, 0)
    x1 = s + e1
    ok = lambda t: t % 3 == 0 and (t + e0 - p1) % 2 == 0
    t = first(lambda t: ok(t), x1 + 1) if (x1 - pi) % 2 == 0 else last_below(ok, x1)
    return [k0, k1], br, [((k0, s), (br, x1)), ((br, t), (k1, t + e0))]


def check(G, a, r_lo, r_hi, v, J=60):
    gens = [a, G.inv(a), ((0, 0), 2), ((0, 0), -2)]
    adjacent = lambda g, k: any(G.mul(g, s) == k for s in gens)
    act, br, edges = transition_system(G, a, r_lo, r_hi, v)
    holes = {}
    for (ka, ja), (kb, jb) in edges:
        ga, gb = pt(ka[0], ka[1], ja), pt(kb[0], kb[1], jb)
        if not adjacent(ga, gb):
            return 10 ** 6, act, br
        holes[ga], holes[gb] = gb, ga
    ends = [e[0] for e in edges] + [e[1] for e in edges]
    M = {}
    for col in act:
        (u, eps) = col
        hs = [j for (k, j) in ends if k == col]
        assert len(hs) == 1
        s = hs[0]
        plo, phi = phase_parity(r_lo, eps), phase_parity(r_hi, eps)
        assert plo != phi
        for j in range(-J, J + 1):
            g = pt(u, eps, j)
            M[g] = holes[g] if j == s else pt(u, eps, rung(plo if j < s else phi, j))
    if br is not None:
        (u, eps) = br
        b = phase_parity(r_lo, eps)
        assert b == phase_parity(r_hi, eps)
        t1, t2 = sorted(j for (k, j) in ends if k == br)
        for j in range(-J, J + 1):
            g = pt(u, eps, j)
            M[g] = holes[g] if j in (t1, t2) else pt(u, eps, rung(1 - b if t1 < j < t2 else b, j))
    bad = 0
    for g, k in M.items():
        if abs(g[1]) > 2 * J - 8:
            continue
        if not adjacent(g, k) or M.get(k) != g:
            bad += 1
    for (u, eps) in act:
        for j in (-J + 5, -J + 6):
            bad += M[pt(u, eps, j)] != pt(u, eps, rung(phase_parity(r_lo, eps), j))
        for j in (J - 6, J - 5):
            bad += M[pt(u, eps, j)] != pt(u, eps, rung(phase_parity(r_hi, eps), j))
    return bad, act, br


def main():
    elements = [((1, 0), 3), ((1, 0), -3), ((0, 1), 5), ((1, 1), 3), ((2, 0), 3), ((1, -2), -5), ((1, 0), 1),
                ((3, 1), 7), ((0, 2), -1)]
    total = 0
    for name in ('tri', 'hex'):
        G = Group(name)
        for a in elements:
            bad_a = 0
            for r_lo in range(4):
                for r_hi in range(4):
                    if r_lo == r_hi:
                        continue
                    for v in [(0, 0), (2, 0), (0, 2), (3, -5), (-4, 7)]:
                        bad, _, _ = check(G, a, r_lo, r_hi, v)
                        bad_a += bad
            total += bad_a
            print('%s a=%s: 12 ordered transitions x 5 base columns, bad=%d' % (name, a, bad_a))
    print('TOTAL bad = %d' % total)


if __name__ == '__main__':
    main()
