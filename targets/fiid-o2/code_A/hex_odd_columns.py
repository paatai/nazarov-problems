"""Exact checks for the second system for S0 (Example after Corollary Z in section 11 of constructor_A.md; hexacosm,
S0 = {a^{+-1}, b^{+-1}}, a = e1 t^5, b = (1,1) t^6), found by search with column generator a itself.

Column generator a (q = h(a) = 5, a^6 = t^30 central): columns kappa(v, eps) = (v, eps)<a>, eps in {0, ..., 4},
positions y_{v,eps}(j) = (v, eps) a^j.  Phases P_r, r in Z/10: rungs {g, ga} with (h(g) - r) mod 10 < 5 (Lemma O.1).

1. search: all routes b^5 and b^-5 from a hole of kappa(0,0), all exit residues mod 3 (the parity of an exit is forced),
   for both orientations of (P_0, P_1); the sets of displacements Delta; the pairs (forward route, reverse route) with
   the same Delta = e1 whose bridges of equal type differ by vectors of odd coordinate sum.  The most compact pair is
   the system of Theorem O.
2. the system: for v in a box of V0 = {v1 + v2 even} and shifts by t^{30k}, the gadgets (translated by (v,0) and
   t^{30k}) are evaluated on points: holes for the right orientation on the two active columns, defects for the right
   matching on passive bridges, every edge in S0, k+1 edges matching the 2k+2 points, Delta = e1; every column lies in
   G_pi for at most one pair (box); Z^2 = V0 u (V0 + e1) (box).
3. Lemma S+ assembly: for (P, Q) = (P_0, P_1) and (P_1, P_0), a (Q,P)-gadget low and a (P,Q)-gadget high on the columns
   of G_pi; the result must be a perfect matching of these columns (away from the window ends) by edges of S0.
4. transport: for r = 1, ..., 9 the gadgets left-multiplied by t^r satisfy the hole/defect conditions for
   (P_r, P_{r+1}) and (P_{r+1}, P_r).
Negative control (argument 'break'): V0 = {v1 even} instead; then some column lies in G_pi for two pairs.

Usage: python3 hex_odd_columns.py [break]
"""

import sys
from itertools import product

from helical_algebra import Group, add, sub, apply

BREAK = len(sys.argv) > 1 and sys.argv[1] == 'break'
G = Group('hex')
A_EL = ((1, 0), 5)
B_EL = ((1, 1), 6)
B_INV = G.inv(B_EL)
S0 = [A_EL, G.inv(A_EL), B_EL, B_INV]
Q = 5
T30 = ((0, 0), 30)


def A(j):
    return G.pow(A_EL, j)[0]


def y(v, eps, j):
    return (add(v, apply(G.R(eps), A(j))), eps + Q * j)


def col_of(g):
    (x, n) = g
    eps = n % Q
    j = (n - eps) // Q
    return (sub(x, apply(G.R(eps), A(j))), eps), j


def lower(r, g):
    return (g[1] - r) % (2 * Q) < Q


def pi(r, eps):
    return 0 if (eps - r) % (2 * Q) < Q else 1


def rung_partner(r, g):
    return G.mul(g, A_EL) if lower(r, g) else G.mul(g, G.inv(A_EL))


def adjacent(g, k):
    return any(G.mul(g, s) == k for s in S0)


def in_V0(v):
    return (v[0] % 2 == 0) if BREAK else ((v[0] + v[1]) % 2 == 0)


def run_route(steps, req, r_lo):
    """Route from a hole of kappa(0,0) for (P_{r_lo}, .): returns the list of points (hole, entry/exit pairs, hole)."""
    p = pi(r_lo, 0)
    s = 0
    while not (s % 2 == p and s % 3 == req[0]):
        s += 1
    pts = [y((0, 0), 0, s)]
    pt = pts[0]
    for i, g in enumerate(steps):
        nxt = G.mul(pt, g)
        col, x = col_of(nxt)
        pts.append(nxt)
        if i == len(steps) - 1:
            break
        step = 1 if (x - pi(r_lo, col[1])) % 2 == 0 else -1
        t = x + step
        while not ((t - x) % 2 == 1 and t % 3 == req[i + 1]):
            t += step
        pt = y(col[0], col[1], t)
        pts.append(pt)
    return pts


def summary(pts):
    """(Delta, final type, bridge columns by type, positions) of a route given by its points."""
    cols = [col_of(p) for p in pts]
    final = cols[-1][0]
    bridges = {}
    for i in range(1, len(pts) - 1, 2):
        bridges[cols[i][0][1]] = cols[i][0][0]
    return final[0], final[1], bridges, [c[1] for c in cols]


def search():
    routes = (('b^5', [B_EL] * 5), ('b^-5', [B_INV] * 5))
    found = {0: [], 1: []}
    for o, r_lo in ((0, 0), (1, 1)):
        for name, steps in routes:
            for req in product(range(3), repeat=5):
                pts = run_route(steps, req, r_lo)
                D, eps, brs, pos = summary(pts)
                if eps != 0 or D == (0, 0) or 0 in brs or len(brs) != 4:
                    continue
                if not lower(r_lo, pts[-1]):
                    continue
                found[o].append((D, name, req, pts, brs, max(pos) - min(pos)))
    Df = {f[0] for f in found[0]}
    Dr = {f[0] for f in found[1]}
    best, ncomp = None, 0
    for f in found[0]:
        if f[0] != (1, 0):
            continue
        for rv in found[1]:
            if rv[0] != (1, 0):
                continue
            diffs = [sub(rv[4][e], f[4][e]) for e in f[4] if rv[4][e] != f[4][e]]
            if all((d[0] + d[1]) % 2 == 1 for d in diffs):
                ncomp += 1
                key = (f[5] + rv[5], f[1], f[2], rv[1], rv[2])
                if best is None or key < best[0]:
                    best = (key, f, rv)
    return Df, Dr, ncomp, best


def gadget_ok(pts, r_lo, r_hi):
    """Evaluate a gadget (points: hole, (entry, exit) per bridge, hole) for (P_{r_lo}, P_{r_hi}) on points."""
    bad = 0
    cols = [col_of(p) for p in pts]
    k0, k1 = cols[0][0], cols[-1][0]
    for p in (pts[0], pts[-1]):
        c, j = col_of(p)
        bad += not lower(r_lo, p)
        for i in range(j - 3, j + 4):
            g = y(c[0], c[1], i)
            bad += lower(r_lo, g) == lower(r_hi, g)
    for i in range(0, len(pts) - 1, 2):
        bad += not adjacent(pts[i], pts[i + 1])
    seen = {k0, k1}
    for i in range(1, len(pts) - 1, 2):
        (c, x), (c2, t) = cols[i], cols[i + 1]
        bad += c != c2 or c in seen or (t - x) % 2 != 1
        seen.add(c)
        lo, hi = min(x, t), max(x, t)
        bad += not lower(r_lo, y(c[0], c[1], lo)) or lower(r_lo, y(c[0], c[1], hi))
        for j in range(lo - 3, hi + 4):
            g = y(c[0], c[1], j)
            bad += lower(r_lo, g) != lower(r_hi, g)
    bad += len(set(p for p in pts)) != len(pts)
    return bad


def translate(pts, v, k):
    return [G.mul(G.mul((v, 0), p), G.pow(T30, k)) for p in pts]


def system_checks(fwd, rev, B=5):
    bad, n = 0, 0
    for vx in range(-B, B + 1):
        for vy in range(-B, B + 1):
            v = (vx, vy)
            for k in (-2, 0, 3):
                f, r = translate(fwd, v, k), translate(rev, v, k)
                bad += gadget_ok(f, 0, 1) + gadget_ok(r, 1, 0)
                for pts in (f, r):
                    D = sub(col_of(pts[-1])[0][0], col_of(pts[0])[0][0])
                    bad += D != (1, 0) or col_of(pts[0])[0] != (v, 0)
                n += 1
    owner = {}
    for vx in range(-B, B + 1):
        for vy in range(-B, B + 1):
            v = (vx, vy)
            bad += in_V0(v) == in_V0(sub(v, (1, 0)))
            if not in_V0(v):
                continue
            f, r = translate(fwd, v, 0), translate(rev, v, 0)
            cols = {col_of(p)[0] for p in f + r}
            for c in cols:
                if c in owner and owner[c] != v:
                    bad += 1
                owner[c] = v
    return bad, n


def assembly(fwd, rev, W=60):
    """Lemma S+ for one pair: (Q,P)-gadget low, (P,Q)-gadget high."""
    bad = 0
    for (P, Qm) in ((0, 1), (1, 0)):
        low = translate(rev if P == 0 else fwd, (0, 0), -1)
        high = translate(fwd if P == 0 else rev, (0, 0), 4)
        partner = {}
        for pts in (low, high):
            for i in range(0, len(pts) - 1, 2):
                g, h = pts[i], pts[i + 1]
                if g in partner or h in partner:
                    bad += 1
                partner[g], partner[h] = h, g
        act = {}
        for pts in (low, high):
            for p in (pts[0], pts[-1]):
                c, j = col_of(p)
                act.setdefault(c, []).append(j)
        defects = {}
        for pts in (low, high):
            for i in range(1, len(pts) - 1, 2):
                (c, x), (_, t) = col_of(pts[i]), col_of(pts[i + 1])
                defects.setdefault(c, []).append((min(x, t), max(x, t)))
        M = {}
        for c, hs in act.items():
            if len(hs) != 2:
                return bad + 1
            sa, sb = sorted(hs)
            for j in range(-W, W + 1):
                g = y(c[0], c[1], j)
                if j in (sa, sb):
                    M[g] = partner[g]
                else:
                    M[g] = rung_partner(P if sa < j < sb else Qm, g)
        for c, ds in defects.items():
            for j in range(-W, W + 1):
                g = y(c[0], c[1], j)
                if any(j in d for d in ds):
                    M[g] = partner[g]
                elif any(d[0] < j < d[1] for d in ds):
                    M[g] = rung_partner(P + Q, g)
                else:
                    M[g] = rung_partner(P, g)
        for c in list(act) + list(defects):
            for j in range(-W + 3, W - 2):
                g = y(c[0], c[1], j)
                k = M[g]
                if not adjacent(g, k) or M.get(k) != g:
                    bad += 1
    return bad


def transport(fwd, rev):
    bad = 0
    for r in range(1, 10):
        tr = ((0, 0), r)
        f = [G.mul(tr, p) for p in fwd]
        rv = [G.mul(tr, p) for p in rev]
        bad += gadget_ok(f, r, r + 1) + gadget_ok(rv, r + 1, r)
    return bad


def show(name, pts):
    print('  %s gadget (point, column (v, eps), position, h mod 10):' % name)
    for p in pts:
        c, j = col_of(p)
        print('     %-22s %-18s %4d %3d' % (p, c, j, p[1] % 10))


def main():
    total = 0
    assert G.pow(A_EL, 6) == T30 and G.mul(B_EL, G.inv(A_EL)) == ((0, 0), 1)
    print('A_j for j = 0..5:', [A(j) for j in range(6)])
    Df, Dr, ncomp, best = search()
    print('== search over routes b^5, b^-5 (all exit residues), r = 0')
    print('  |Delta set| forward = %d, reverse = %d, equal: %s, symmetric: %s'
          % (len(Df), len(Dr), Df == Dr, Df == {(-d[0], -d[1]) for d in Df}))
    print('  compatible (forward, reverse) pairs with Delta = e1 and odd bridge differences: %d' % ncomp)
    (key, f, rv) = best
    fwd, rev = f[3], rv[3]
    print('  chosen: forward %s req %s, reverse %s req %s, total spread %d' % (f[1], f[2], rv[1], rv[2], key[0]))
    show('forward (P0,P1)', fwd)
    show('reverse (P1,P0)', rev)
    for e in sorted(f[4]):
        print('  type %d: forward bridge offset %s, reverse %s, difference %s' % (e, f[4][e], rv[4][e], sub(rv[4][e], f[4][e])))
    bad, n = system_checks(fwd, rev)
    print('== system checks (%d translated pairs, gadget conditions, Delta, V0 partition, G_pi disjointness): bad=%d' % (n, bad))
    total += bad
    bad = assembly(fwd, rev)
    print('== Lemma S+ assembly (both directions): bad=%d' % bad)
    total += bad
    bad = transport(fwd, rev)
    print('== transport by t^r, r = 1..9: bad=%d' % bad)
    total += bad
    print('TOTAL bad =', total)


if __name__ == '__main__':
    main()
