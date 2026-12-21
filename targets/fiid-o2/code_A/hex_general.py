"""Exact checks for Theorem O, Lemma O.2 and Corollary O1 of constructor_A.md (hexacosm group).

Theorem O: S contains t^q (q odd) and b = (w, 6k) with k != 0 and w != 0.  Column generator a = t^q, phases P_r,
r in Z/2q (Lemma O.1).  System for (P_0, P_1): pairs {kappa(v,0), kappa(v+w,0)}, v in V0; the forward gadget starts
at the hole (v, 0) and follows b, b, ..., b (L = q / gcd(q, 6k) edges), the reverse gadget starts at the hole (v, 3q)
and follows b^-1 (L edges); on every bridge the route moves 3 positions (up from a lower rung end, down otherwise).

1. For (q, w, k) in a list and v in a box, shifted by the central t^{6qm}: hole conditions (active column, lower end
   for the right orientation), defects (passive column, lower end first, odd length), every edge in S, points
   distinct, end point on kappa(v+w, 0); bridges of equal type differ by +-w; every column lies in G_pi for at most
   one pair; Z^2 = V0 u (V0 + w).  All conditions are evaluated on group elements, with rungs read off from h.
2. Lemma S+ assembly for one pair (both directions): a (Q,P)-gadget low and a (P,Q)-gadget high; the resulting M
   must be a perfect matching of the columns of G_pi by edges of S (away from the window ends).
3. Transport: the gadgets left-multiplied by t^r satisfy the conditions for (P_r, P_{r+1}) and (P_{r+1}, P_r).
4. Lemma O.2: for a = (u, q) with 3 not dividing q (or u in 2Z^2), U := (I - rho^q)^-1 u is integral, a = (U,0) t^q
   (U,0)^-1 and (U,0) b (U,0)^-1 = b; the gadgets of 1 mapped by g -> (U,0) g (U,0)^-1 are checked against a-rungs.
5. Corollary O1: random generating sets S in the class of (5)(d) (no translation, no t-exponent +-1, <S_odd> of
   infinite index): either Theorem K applies (some c in S with h(c) = 2, 4 mod 6 and an odd a in S with ac != ca), or
   some odd a in S satisfies Lemma O.2 and S contains b with h(b) in 6Z - {0}, b not central (Theorem O).
Negative control (argument 'break'): the reverse gadget starts at (v, q) instead of (v, 3q).

Usage: python3 hex_general.py [break]
"""

import random
import sys
from math import gcd

from helical_algebra import Group, add, sub, apply, neg

BREAK = len(sys.argv) > 1 and sys.argv[1] == 'break'
G = Group('hex')
ONE = ((0, 0), 0)


def lower(q, r, g):
    return (g[1] - r) % (2 * q) < q


def rep(a, q, g):
    """the element of g<a> with t-exponent in [0, q)"""
    return G.mul(g, G.pow(a, -(g[1] // q)))


def route(a, q, b, start, r_lo, L):
    pts, g = [start], start
    for i in range(L):
        g = G.mul(g, b)
        pts.append(g)
        if i == L - 1:
            break
        g = G.mul(g, G.pow(a, 3 if lower(q, r_lo, g) else -3))
        pts.append(g)
    return pts


def gadget_bad(a, q, S, pts, r_lo, r_hi):
    bad = 0
    for p in (pts[0], pts[-1]):
        bad += not lower(q, r_lo, p)
        for i in range(-3, 4):
            g = G.mul(p, G.pow(a, i))
            bad += lower(q, r_lo, g) == lower(q, r_hi, g)
    for i in range(0, len(pts) - 1, 2):
        bad += not any(G.mul(pts[i], s) == pts[i + 1] for s in S)
    cols = [rep(a, q, pts[0]), rep(a, q, pts[-1])]
    bad += cols[0] == cols[1]
    for i in range(1, len(pts) - 1, 2):
        e, x = pts[i], pts[i + 1]
        c = rep(a, q, e)
        bad += c != rep(a, q, x) or c in cols
        cols.append(c)
        if (x[1] - e[1]) % q:
            bad += 1
            continue
        d = (x[1] - e[1]) // q
        bad += d % 2 == 0 or G.mul(e, G.pow(a, d)) != x
        lo, hi = (e, x) if d > 0 else (x, e)
        bad += not lower(q, r_lo, lo) or lower(q, r_lo, hi)
        for j in range(-2, abs(d) + 3):
            g = G.mul(lo, G.pow(a, j))
            bad += lower(q, r_lo, g) != lower(q, r_hi, g)
    bad += len(set(pts)) != len(pts)
    return bad


def lam(D):
    """(lambda, m0) with lambda(D) = m0 = gcd of the coordinates of D (extended Euclid)."""
    x, y = D
    m0 = gcd(abs(x), abs(y))
    x0, y0 = x // m0, y // m0
    a0, a1, b0, b1, r0, r1 = 1, 0, 0, 1, x0, y0
    while r1:
        qq = r0 // r1
        a0, a1, b0, b1, r0, r1 = a1, a0 - qq * a1, b1, b0 - qq * b1, r1, r0 - qq * r1
    if r0 < 0:
        a0, b0 = -a0, -b0
    assert a0 * x0 + b0 * y0 == 1
    return (a0, b0), m0


def make_V0(D):
    (l1, l2), m0 = lam(D)
    return lambda v: ((l1 * v[0] + l2 * v[1]) // m0) % 2 == 0


def conj(U, g):
    return G.mul(G.mul((U, 0), g), (neg(U), 0))


def system(q, w, k):
    a, b = ((0, 0), q), (w, 6 * k)
    L = q // gcd(q, 6 * k)
    fwd = route(a, q, b, ONE, 0, L)
    rev = route(a, q, G.inv(b), ((0, 0), (1 if BREAK else 3) * q), 1, L)
    return a, b, L, fwd, rev


def translate(pts, v, q, m):
    return [G.mul(G.mul((v, 0), p), ((0, 0), 6 * q * m)) for p in pts]


def check_system(q, w, k, B=4, U=None):
    """items 1 and 3 (and 4 if U is given)."""
    a0, b, L, fwd0, rev0 = system(q, w, k)
    a = a0 if U is None else conj(U, a0)
    if U is not None:
        assert conj(U, b) == b
        fwd0 = [conj(U, p) for p in fwd0]
        rev0 = [conj(U, p) for p in rev0]
    S = [a, G.inv(a), b, G.inv(b)]
    in_V0 = make_V0(w)
    bad, owner = 0, {}
    for vx in range(-B, B + 1):
        for vy in range(-B, B + 1):
            v = (vx, vy)
            bad += in_V0(v) == in_V0(sub(v, w))
            vv = (v, 0) if U is None else conj(U, (v, 0))
            for m in (-1, 0, 2):
                tr = lambda p: G.mul(G.mul(vv, p), G.pow(a, 6 * m))
                f, r = [tr(p) for p in fwd0], [tr(p) for p in rev0]
                bad += gadget_bad(a, q, S, f, 0, 1) + gadget_bad(a, q, S, r, 1, 0)
                start = rep(a, q, vv)
                end = rep(a, q, G.mul(vv, (w, 0)) if U is None else conj(U, (add(v, w), 0)))
                for pts in (f, r):
                    bad += rep(a, q, pts[0]) != start or rep(a, q, pts[-1]) != end
            if in_V0(v):
                f = [G.mul(vv, p) for p in fwd0]
                r = [G.mul(vv, p) for p in rev0]
                for c in {rep(a, q, p) for p in f + r}:
                    bad += c in owner and owner[c] != v
                    owner[c] = v
    if U is None:
        bf = {rep(a, q, p)[1]: rep(a, q, p)[0] for p in fwd0[1:-1]}
        br = {rep(a, q, p)[1]: rep(a, q, p)[0] for p in rev0[1:-1]}
        bad += set(bf) != set(br) or 0 in bf
        for e in bf:
            bad += sub(br[e], bf[e]) not in (w, neg(w))
    for r in range(1, 2 * q):
        tr = ((0, 0), r) if U is None else conj(U, ((0, 0), r))
        f = [G.mul(tr, p) for p in fwd0]
        rv = [G.mul(tr, p) for p in rev0]
        bad += gadget_bad(a, q, S, f, r, r + 1) + gadget_bad(a, q, S, rv, r + 1, r)
    return bad, L, assembly(a, q, S, fwd0, rev0)


def assembly(a, q, S, fwd, rev, W=None):
    span = lambda pts: [(p[1] - rep(a, q, p)[1]) // q for p in pts]
    lo_f, hi_f = min(span(fwd)), max(span(fwd))
    lo_r, hi_r = min(span(rev)), max(span(rev))
    bad = 0
    for (P, Qp) in ((0, 1), (1, 0)):
        low, high = (rev, fwd) if P == 0 else (fwd, rev)
        lo_hi = hi_r if P == 0 else hi_f
        hi_lo = lo_f if P == 0 else lo_r
        m = 0
        while 6 * m + hi_lo <= lo_hi + 2:
            m += 1
        high = [G.mul(p, G.pow(a, 6 * m)) for p in high]
        Wd = 6 * m + 40
        partner = {}
        for pts in (low, high):
            for i in range(0, len(pts) - 1, 2):
                g, k2 = pts[i], pts[i + 1]
                bad += g in partner or k2 in partner
                partner[g], partner[k2] = k2, g
        act, defects = {}, {}
        for pts in (low, high):
            for p in (pts[0], pts[-1]):
                c = rep(a, q, p)
                act.setdefault(c, []).append((p[1] - c[1]) // q)
            for i in range(1, len(pts) - 1, 2):
                c = rep(a, q, pts[i])
                x, t = ((pts[i][1] - c[1]) // q, (pts[i + 1][1] - c[1]) // q)
                defects.setdefault(c, []).append((min(x, t), max(x, t)))
        rung = lambda r, g: G.mul(g, a) if lower(q, r, g) else G.mul(g, G.inv(a))
        M = {}
        for c, hs in act.items():
            if len(hs) != 2:
                return bad + 1
            sa, sb = sorted(hs)
            for j in range(-Wd, Wd + 1):
                g = G.mul(c, G.pow(a, j))
                M[g] = partner[g] if j in (sa, sb) else rung(P if sa < j < sb else Qp, g)
        for c, ds in defects.items():
            for j in range(-Wd, Wd + 1):
                g = G.mul(c, G.pow(a, j))
                if any(j in d for d in ds):
                    M[g] = partner[g]
                elif any(d[0] < j < d[1] for d in ds):
                    M[g] = rung(P + q, g)
                else:
                    M[g] = rung(P, g)
        for c in list(act) + list(defects):
            for j in range(-Wd + 3, Wd - 2):
                g = G.mul(c, G.pow(a, j))
                k2 = M[g]
                bad += not any(G.mul(g, s) == k2 for s in S) or M.get(k2) != g
    return bad


def solve_U(u, q):
    """U with (I - rho^q) U = u, or None."""
    R = G.R(q)
    M = ((1 - R[0][0], -R[0][1]), (-R[1][0], 1 - R[1][1]))
    det = M[0][0] * M[1][1] - M[0][1] * M[1][0]
    x = M[1][1] * u[0] - M[0][1] * u[1]
    y = -M[1][0] * u[0] + M[0][0] * u[1]
    if x % det or y % det:
        return None
    return (x // det, y // det)


def minors_gcd(vecs):
    g = 0
    for i in range(len(vecs)):
        for j in range(i + 1, len(vecs)):
            g = gcd(g, abs(vecs[i][0] * vecs[j][1] - vecs[i][1] * vecs[j][0]))
    return g


def word_with_h(elts, target):
    """an element of <elts> with t-exponent target = gcd of the t-exponents (extended Euclid on a list)."""
    cur, hcur = ONE, 0
    for s in elts:
        g = gcd(hcur, s[1])
        if g == hcur and hcur != 0:
            continue
        # find x, y with x*hcur + y*h(s) = g
        x0, y0, r0, x1, y1, r1 = 1, 0, hcur, 0, 1, s[1]
        while r1:
            qq = r0 // r1
            x0, x1, y0, y1, r0, r1 = x1, x0 - qq * x1, y1, y0 - qq * y1, r1, r0 - qq * r1
        if r0 < 0:
            x0, y0, r0 = -x0, -y0, -r0
        cur, hcur = G.mul(G.pow(cur, x0), G.pow(s, y0)) if hcur else G.pow(s, y0), r0
    assert hcur == target
    return cur


def translation_lattice(elts):
    """vectors spanning <elts> cap Z^2 (as a group: rho^{g i} tau_s)."""
    g = 0
    for s in elts:
        g = gcd(g, s[1])
    T = word_with_h(elts, g)
    vecs = []
    for s in elts:
        tau = G.mul(s, G.pow(T, -(s[1] // g)))[0]
        for i in range(6):
            vecs.append(apply(G.R(g * i), tau))
    return g, vecs


def classify(S):
    odd = [s for s in S if s[1] % 2]
    for c in S:
        if c[1] % 6 in (2, 4):
            for a in odd:
                if G.mul(a, c) != G.mul(c, a):
                    return 'K'
    straight = [b for b in S if b[1] % 6 == 0 and b[1] != 0 and b[0] != (0, 0)]
    for a in odd:
        if a[1] < 0:
            continue
        U = solve_U(a[0], a[1])
        if U is not None and straight:
            assert conj(neg(U), a) == ((0, 0), a[1])
            return 'O'
    return None


def random_class_member(rng):
    while True:
        base = []
        for _ in range(rng.randint(1, 2)):
            base.append(((rng.randint(-2, 2), rng.randint(-2, 2)), rng.choice([3, 5, 7, 9, -3, -5, -9, 15])))
        for _ in range(rng.randint(1, 3)):
            base.append(((rng.randint(-2, 2), rng.randint(-2, 2)),
                         rng.choice([2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 24, -6, -8, -10, -12])))
        S = sorted(set(base + [G.inv(s) for s in base]))
        g, vecs = translation_lattice(S)
        if g != 1 or minors_gcd(vecs) != 1:
            continue
        odd = [s for s in S if s[1] % 2]
        go, vo = translation_lattice(odd)
        if minors_gcd(vo) != 0:
            continue
        return S


def commuting_class_member(rng):
    """Targeted sampler: one odd a, even elements with h = 2, 4 mod 6 commuting with a, and elements with h in 6Z
    (central or not).  Sets outside the class of (5)(d) are rejected as in random_class_member."""
    while True:
        q = rng.choice([3, 5, 7, 9, 11, 15])
        u = (rng.randint(-3, 3), rng.randint(-3, 3))
        a = (u, q)
        base = [a]
        for _ in range(rng.randint(1, 2)):
            m2 = rng.choice([2, 4, 8, 10, 14, 16, -8, -10])
            R2 = G.R(m2)
            x = apply(((1 - R2[0][0], -R2[0][1]), (-R2[1][0], 1 - R2[1][1])), u)
            Rq = G.R(q)
            Mq = ((1 - Rq[0][0], -Rq[0][1]), (-Rq[1][0], 1 - Rq[1][1]))
            det = Mq[0][0] * Mq[1][1] - Mq[0][1] * Mq[1][0]
            y0 = Mq[1][1] * x[0] - Mq[0][1] * x[1]
            y1 = -Mq[1][0] * x[0] + Mq[0][0] * x[1]
            if y0 % det or y1 % det:
                continue
            c = ((y0 // det, y1 // det), m2)
            assert G.mul(a, c) == G.mul(c, a)
            base.append(c)
        for _ in range(rng.randint(0, 2)):
            z = (rng.randint(-2, 2), rng.randint(-2, 2)) if rng.random() < 0.6 else (0, 0)
            base.append((z, rng.choice([6, 12, 18, -6, 24])))
        S = sorted(set(base + [G.inv(s) for s in base]))
        if any(s[1] == 0 for s in S):
            continue
        g, vecs = translation_lattice(S)
        if g != 1 or minors_gcd(vecs) != 1:
            continue
        odd = [s for s in S if s[1] % 2]
        go, vo = translation_lattice(odd)
        if minors_gcd(vo) != 0:
            continue
        return S


def main():
    total = 0
    cases = [(5, (1, 1), 1), (5, (0, 1), 1), (5, (1, 0), 2), (7, (1, 0), 1), (7, (2, -1), 3), (11, (1, 1), 1),
             (3, (1, 0), 1), (9, (1, 2), 1), (15, (1, 0), 1), (5, (2, 0), 5), (9, (1, 1), 3), (13, (0, 1), 2),
             (1, (1, 0), 1)]
    print('== Theorem O systems (a = t^q, b = (w, 6k)): gadgets, pairs, G_pi, bridges +-w, transport, assembly')
    for (q, w, k) in cases:
        bad, L, bad_as = check_system(q, w, k)
        print('  q=%2d w=%-8s k=%d: L=%2d  system/transport bad=%d  assembly bad=%d' % (q, w, k, L, bad, bad_as))
        total += bad + bad_as
    print('== Lemma O.2 (conjugated column generators a = (U,0) t^q (U,0)^-1)')
    rng = random.Random(7)
    nconj, badc = 0, 0
    for _ in range(12):
        q = rng.choice([5, 7, 11, 3, 9])
        u = (rng.randint(-3, 3), rng.randint(-3, 3))
        if q % 3 == 0:
            u = (2 * u[0], 2 * u[1])
        U = solve_U(u, q)
        assert U is not None and conj(U, ((0, 0), q)) == (u, q)
        w = (rng.randint(-2, 2), rng.randint(-2, 2))
        if w == (0, 0):
            w = (1, 0)
        k = rng.choice([1, 2, -1])
        bad, L, bad_as = check_system(q, w, k, B=3, U=U)
        nconj += 1
        badc += bad + bad_as
    print('  %d random (u, q, w, k): bad=%d' % (nconj, badc))
    total += badc
    nonint = sum(solve_U((1, 0), q) is None for q in (3, 9, 15)) + sum(solve_U((1, 0), q) is not None for q in (5, 7, 11))
    print('  (I - rho^q)^-1 e1 integral exactly for 3 not dividing q (q in 3,9,15 / 5,7,11): %s' % (nonint == 6))
    total += nonint != 6
    print('== Corollary O1: random hexacosm generating sets in the class of (5)(d)')
    counts = {'K': 0, 'O': 0, None: 0}
    rng = random.Random(11)
    for _ in range(400):
        S = random_class_member(rng)
        counts[classify(S)] += 1
    print('  400 sets: Theorem K %d, Theorem O %d, neither %d' % (counts['K'], counts['O'], counts[None]))
    total += counts[None]
    counts = {'K': 0, 'O': 0, None: 0}
    for _ in range(200):
        S = commuting_class_member(rng)
        counts[classify(S)] += 1
    print('  200 targeted sets (even elements of t-exponent 2, 4 mod 6 commute with the odd one): '
          'Theorem K %d, Theorem O %d, neither %d' % (counts['K'], counts['O'], counts[None]))
    total += counts[None]
    print('TOTAL bad =', total)


if __name__ == '__main__':
    main()
