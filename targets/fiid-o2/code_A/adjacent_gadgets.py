"""Exact checks for part (b) of constructor_A.md: Theorem K (section 8), Theorem K'' (section 9), Proposition 7.3.

Column generator c = (w, 2m), 3 not dividing m: columns kappa(v, eps) = (v, eps)<c>, eps in {0, ..., 2m-1}, positions
y_{v,eps}(j) = (v, eps) c^j.  Phases P_r, r in Z/4m: rungs {g, gc} with (h(g) - r) mod 4m < 2m.

For every adjacent pair (P_r, P_{r+1}) and both orientations (M, M'), the script runs the route of the proof by group
multiplication (it does not use the formulas of Lemma 7.2 to place the points): it starts at a hole y(s) of the active
column kappa(v, eps0), applies the route's elements of S, reads off the column and position of each end point, and
chooses the exit position on each bridge by the defect rule.  It checks:
  * the route ends on a column of type eps0 with displacement Delta != 0, the same for all v, s and both orientations;
    for Theorem K also equal to the Delta of Lemma 7.2 (and the bridges equal to kappa(v + U_i, eps_i));
  * the end points are holes for M, each bridge carries a defect for M, the pair's columns are active and the bridges
    passive (by evaluating the definitions of P_r, P_{r+1} on points);
  * the bridges are distinct, and on a box of pairs v in V0 no column is a bridge of two pairs or a column of a pair;
  * Z^2 = V0 u (V0 + Delta) on a box;
  * the Lemma S assembly for one pair: a (Q,P)-gadget, then a (P,Q)-gadget higher up; Q outside, P between the holes on
    the active columns, P on the bridges except inside the defects (other perfect matching there).  The result must be a
    perfect matching of the points of these columns (away from the window ends) using edges of S.
Theorem K: random c and odd a with ac != ca, m in {1, 2, 4, 5}, both groups (for ac = ca it checks Delta(sigma) = 0 for
all sigma, Lemma 7.2(iv)).  Theorem K'': c = t^4, a = t^h, b = (w_b, h_b) with w_b != 0 in all classes h_b mod 8.
Proposition 7.3: brute force over a box: hole-to-hole a-edges for (P_r, P_{r+4}) only join types r and r+3 (mod 4).
Route table: for each class of h_b mod 8, the shortest parity-consistent route over {t^h, t^-h, b, b^-1} (types only;
expected lengths 1, 2, 5, 2 for h_b = 0, 2, 4, 6 mod 8: Case A is a single edge, Case B needs five edges, and for
h_b = 2 mod 4 the route (b, b) also works besides the route (b, t^{sigma h}, t^{sigma h}) of Case C).

Usage: python3 adjacent_gadgets.py [break]   (break: start holes at the wrong parity; a negative control that must fail)
"""

import sys
import random
from itertools import product
from math import gcd

from helical_algebra import Group, add, sub, apply

BREAK = len(sys.argv) > 1 and sys.argv[1] == 'break'


class Cols:
    def __init__(self, G, w, m, gens):
        self.G, self.w, self.m = G, w, m
        self.c = (w, 2 * m)
        self.q = 4 * m
        self.Wp = [G.pow(self.c, j)[0] for j in range(3)]
        assert G.pow(self.c, 3)[0] == (0, 0)
        self.gens = list(gens) + [self.c, G.inv(self.c)]

    def W(self, j):
        return self.Wp[j % 3]

    def y(self, v, eps, j):
        return (add(v, apply(self.G.R(eps), self.W(j))), eps + 2 * self.m * j)

    def col_of(self, g):
        (x, n) = g
        eps = n % (2 * self.m)
        j = (n - eps) // (2 * self.m)
        return (sub(x, apply(self.G.R(eps), self.W(j))), eps), j

    def lower(self, r, g):
        return (g[1] - r) % self.q < 2 * self.m

    def partner(self, r, g):
        G = self.G
        return G.mul(g, self.c) if self.lower(r, g) else G.mul(g, G.inv(self.c))

    def pi(self, r, eps):
        return 0 if (eps - r) % self.q < 2 * self.m else 1

    def adjacent(self, g, k):
        return any(self.G.mul(g, s) == k for s in self.gens)


def lam_partition(D):
    """(lam, m0) with lam(D0) = 1 for D = m0 D0, D0 primitive; V0 = {floor(lam(v)/m0) even}."""
    m0 = gcd(abs(D[0]), abs(D[1]))
    d0 = (D[0] // m0, D[1] // m0)
    p, q = ext_gcd(d0[0], d0[1])
    assert p * d0[0] + q * d0[1] == 1
    return (p, q), m0


def ext_gcd(x, y):
    if y == 0:
        return (1 if x > 0 else -1), 0
    p, q = ext_gcd(y, x % y)
    return q, p - (x // y) * q


def in_V0(lam, m0, v):
    return ((lam[0] * v[0] + lam[1] * v[1]) // m0) % 2 == 0


def run_route(C, steps, req, v, eps0, r_lo, s0, brk=False):
    """Route from a hole of kappa(v, eps0).  steps: elements of S; req[i]: residue mod 3 required for the exit position
    on the column before step i (i = 0: the start s), or None.  Returns s, bridges [(col, x, t)], final (col, pos),
    edges [(point, point)]."""
    G = C.G
    p = C.pi(r_lo, eps0) ^ brk
    s = s0
    while not (s % 2 == p and (req[0] is None or s % 3 == req[0])):
        s += 1
    pt = C.y(v, eps0, s)
    bridges, edges = [], []
    final = None
    for i, g in enumerate(steps):
        nxt = G.mul(pt, g)
        col, x = C.col_of(nxt)
        assert C.y(col[0], col[1], x) == nxt
        edges.append((pt, nxt))
        if i == len(steps) - 1:
            final = (col, x)
            break
        pi_b = C.pi(r_lo, col[1])
        rq = req[i + 1]
        step = 1 if (x - pi_b) % 2 == 0 else -1
        t = x + step
        while not ((t - x) % 2 == 1 and (rq is None or t % 3 == rq)):
            t += step
        bridges.append((col, x, t))
        pt = C.y(col[0], col[1], t)
    return s, bridges, final, edges


def check_pair(C, r, steps, req, v, s0):
    """Local checks for one pair (r, r+1), base column v, start window s0; returns (bad, Delta, bridge columns)."""
    bad = 0
    eps0 = r % (2 * C.m)
    Ds, brs = set(), set()
    for (r_lo, r_hi) in ((r, r + 1), (r + 1, r)):
        s, bridges, final, edges = run_route(C, steps, req, v, eps0, r_lo, s0, BREAK)
        (fcol, s1) = final
        Delta = sub(fcol[0], v)
        bad += fcol[1] != eps0 or Delta == (0, 0)
        Ds.add(Delta)
        brs.add(tuple(b[0] for b in bridges))
        bad += not C.lower(r_lo, C.y(v, eps0, s))
        bad += not C.lower(r_lo, C.y(fcol[0], eps0, s1))
        for (col, x, t) in bridges:
            lo, hi = min(x, t), max(x, t)
            bad += col[1] == eps0
            bad += not C.lower(r_lo, C.y(col[0], col[1], lo)) or (hi - lo) % 2 != 1
        for j in range(-3, 4):
            for col in ((v, eps0), (fcol[0], eps0)):
                g = C.y(col[0], col[1], j)
                bad += C.lower(r, g) == C.lower(r + 1, g)
            for (col, _, _) in bridges:
                g = C.y(col[0], col[1], j)
                bad += C.lower(r, g) != C.lower(r + 1, g)
        cols = [(v, eps0), (fcol[0], eps0)] + [b[0] for b in bridges]
        bad += len(set(cols)) != len(cols)
    bad += len(Ds) != 1 or len(brs) != 1
    return bad, Ds.pop(), brs.pop()


def lemma_S_assembly(C, r, steps, req, v, eps0, W=150):
    """Lemma S for one pair: (Q,P)-gadget low, (P,Q)-gadget high, for (P,Q) = (P_r, P_{r+1}) and (P_{r+1}, P_r);
    check that the assembled matching is a perfect matching of the points of the pair and its bridges."""
    bad = 0
    for (P, Q) in ((r, r + 1), (r + 1, r)):
        s_a, br_a, fin_a, ed_a = run_route(C, steps, req, v, eps0, Q, -W, BREAK)
        s_b, br_b, fin_b, ed_b = run_route(C, steps, req, v, eps0, P, W, BREAK)
        if fin_a[0] != fin_b[0]:
            return bad + 1
        k0, k1 = (v, eps0), fin_a[0]
        partner = {}
        for (g, k) in ed_a + ed_b:
            if g in partner or k in partner:
                bad += 1
            partner[g], partner[k] = k, g
        holes = {k0: (s_a, s_b), k1: (fin_a[1], fin_b[1])}
        defects = {}
        for (col, x, t) in br_a + br_b:
            defects.setdefault(col, []).append((min(x, t), max(x, t)))
        allpos = [p for hs in holes.values() for p in hs] + [p for ds in defects.values() for d in ds for p in d]
        span = max(abs(p) for p in allpos) + 12
        M = {}
        for col, (sa, sb) in holes.items():
            if not sa < sb:
                return bad + 1
            for j in range(-span, span + 1):
                g = C.y(col[0], col[1], j)
                if j in (sa, sb):
                    M[g] = partner[g]
                else:
                    M[g] = C.partner(P if sa < j < sb else Q, g)
        other = P + 2 * C.m
        for col, ds in defects.items():
            for j in range(-span, span + 1):
                g = C.y(col[0], col[1], j)
                if any(j in d for d in ds):
                    M[g] = partner[g]
                elif any(d[0] < j < d[1] for d in ds):
                    M[g] = C.partner(other, g)
                else:
                    M[g] = C.partner(P, g)
        for col in list(holes) + list(defects):
            for j in range(-span + 4, span - 3):
                g = C.y(col[0], col[1], j)
                k = M[g]
                if not C.adjacent(g, k) or M.get(k) != g:
                    bad += 1
    return bad


def lemma72_delta(C, a, eps0, sigma):
    """Delta_{eps0}(sigma), U_i and types eps_i by the formulas of Lemma 7.2."""
    G, m2 = C.G, 2 * C.m
    ha = a[1]
    L = m2 // gcd(m2, ha)
    xs = [G.mul(G.mul(G.pow(C.c, j), a), G.pow(C.c, -j))[0] for j in range(3)]
    eps, U, Us, types = eps0, (0, 0), [], []
    for i in range(L):
        ep = (eps + ha) % m2
        k = (eps + ha - ep) // m2
        A = sub(apply(G.R(eps), xs[sigma[i] % 3]), apply(G.R(ep), C.W(k)))
        U = add(U, A)
        eps = ep
        if i < L - 1:
            Us.append(U)
            types.append(eps)
    return U, Us, types, L


def theorem_K(G, name, w, m, a, vs, s0s):
    C = Cols(G, w, m, [a, G.inv(a)])
    for j in range(-4, 5):
        assert C.y((1, 2), 1, j) == G.mul(((1, 2), 1), G.pow(C.c, j))
    comm = G.mul(a, C.c) == G.mul(C.c, a)
    L = (2 * m) // gcd(2 * m, a[1])
    if comm:
        sigmas = list(product(range(3), repeat=L)) if L <= 6 else \
            [tuple(random.randrange(3) for _ in range(L)) for _ in range(300)]
        nz = sum(lemma72_delta(C, a, e0, sig)[0] != (0, 0) for e0 in range(2 * m) for sig in sigmas)
        return 'commuting: Delta(sigma) != 0 for %d of %d (eps0, sigma); expected 0' % (nz, 2 * m * len(sigmas)), nz, 0
    bad, n = 0, 0
    for r in range(4 * m):
        eps0 = r % (2 * m)
        sigma = [0] * L
        D, Us, types, _ = lemma72_delta(C, a, eps0, sigma)
        if D == (0, 0):
            sigma[0] = 1
            D, Us, types, _ = lemma72_delta(C, a, eps0, sigma)
        bad += D == (0, 0)
        steps, req = [a] * L, list(sigma)
        lam, m0 = lam_partition(D)
        for v in vs:
            for s0 in s0s:
                b, Dsim, brs = check_pair(C, r, steps, req, v, s0)
                bad += b
                bad += Dsim != D
                bad += list(brs) != [(add(v, U), t) for (U, t) in zip(Us, types)]
                n += 1
        bad += lemma_S_assembly(C, r, steps, req, vs[1], eps0)
        bad += box_checks(C, r, steps, req, eps0, D, lam, m0)
    return 'm=%d L=%d' % (m, L), bad, n


def box_checks(C, r, steps, req, eps0, D, lam, m0, B=6):
    """Z^2 = V0 u (V0 + D) on a box; no column is a bridge of two pairs or a pair column (pairs v in V0 in a box)."""
    bad = 0
    for x in range(-B, B + 1):
        for yv in range(-B, B + 1):
            u = (x, yv)
            bad += in_V0(lam, m0, u) == in_V0(lam, m0, sub(u, D))
    seen = {}
    for x in range(-B, B + 1):
        for yv in range(-B, B + 1):
            v = (x, yv)
            if not in_V0(lam, m0, v):
                continue
            _, bridges, final, _ = run_route(C, steps, req, v, eps0, r, 0)
            for col in [(v, eps0), final[0]] + [b[0] for b in bridges]:
                if col in seen:
                    bad += 1
                seen[col] = v
    return bad


def theorem_K2(G, h, wb, hb, vs, s0s):
    """Theorem K'': c = t^4, a = t^h, b = (wb, hb); routes A, B, C by hb mod 8."""
    b = (wb, hb)
    a = ((0, 0), h)
    C = Cols(G, (0, 0), 2, [a, G.inv(a), b, G.inv(b)])
    cls = hb % 8
    bad, n = 0, 0
    for r in range(8):
        eps0 = r % 4
        if cls == 0:
            case, steps, req = 'A', [b], [0]
            D = apply(G.R(eps0), wb)
        elif cls == 4:
            case, steps, req = 'B', [a, a, b, a, a], [None, None, 0, None, None]
            D = apply(G.R((eps0 + 2 * h) % 4), wb)
        else:
            sg = 1 if (hb + 2 * h) % 8 == 0 else -1
            assert (hb + 2 * sg * h) % 8 == 0
            g = ((0, 0), sg * h)
            case, steps, req = 'C', [b, g, g], [0, None, None]
            D = apply(G.R(eps0), wb)
        lam, m0 = lam_partition(D)
        for v in vs:
            for s0 in s0s:
                bb, Dsim, brs = check_pair(C, r, steps, req, v, s0)
                bad += bb + (Dsim != D)
                n += 1
        bad += lemma_S_assembly(C, r, steps, req, vs[1], eps0)
        bad += box_checks(C, r, steps, req, eps0, D, lam, m0)
    return case, bad, n


def prop73(G, w, a, B=4, J=6):
    """Hole-to-hole a-edges for (P_r, P_{r+4}), m = 2: record the column types (mod 4) relative to r."""
    C = Cols(G, w, 2, [a, G.inv(a)])
    found = set()
    for r in range(8):
        for r_lo in (r, r + 4):
            for x in range(-B, B + 1):
                for yv in range(-B, B + 1):
                    for eps in range(4):
                        for j in range(-J, J + 1):
                            g = C.y((x, yv), eps, j)
                            if not C.lower(r_lo, g):
                                continue
                            for s in (a, G.inv(a)):
                                k = G.mul(g, s)
                                if C.lower(r_lo, k):
                                    found.add(((g[1] - r) % 4, (k[1] - r) % 4))
    return found


def route_table():
    """Shortest closed routes over {t^h, t^-h, b, b^-1} from type eps0 through passive types back to eps0, with at least
    one b-step, satisfying the parity condition sum(h)/4 + (#edges - 1) = 0 mod 2.  Types only (offsets ignored)."""
    out = {}
    for h in (1, 3, 5, 7):
        for cls in range(8):
            hb = cls if cls % 2 == 0 else None
            if hb is None:
                continue
            best = None
            for n in range(1, 6):
                for seq in product((h, -h, hb + 8, -(hb + 8)), repeat=n):
                    if not any(abs(e) == hb + 8 for e in seq):
                        continue
                    eps, ok = 0, True
                    for i, e in enumerate(seq):
                        eps = (eps + e) % 4
                        if i < n - 1 and eps == 0:
                            ok = False
                    if not ok or eps != 0:
                        continue
                    if (sum(seq) // 4 + n - 1) % 2 == 0:
                        best = n
                        break
                if best:
                    break
            out[(h, cls)] = best
    return out


def main():
    random.seed(20261221)
    total = 0
    vs = [(0, 0), (3, -2), (-5, 4)]
    s0s = [0, 1, 5]
    print('== Theorem K (adjacent phases of c = (w, 2m), odd a with ac != ca)')
    for name in ('tri', 'hex'):
        G = Group(name)
        configs = [((0, 0), 2, ((1, 0), 3))] if name == 'tri' else [((1, 0), 1, ((1, 0), 3))]
        for m in (1, 2, 4, 5):
            for _ in range(4):
                w = (random.randint(-2, 2), random.randint(-2, 2))
                ha = random.choice([-7, -5, -3, -1, 1, 3, 5, 7, 9])
                wa = (random.randint(-2, 2), random.randint(-2, 2))
                configs.append((w, m, (wa, ha)))
        configs.append(((0, 0), 2, ((0, 0), 3)))
        for (w, m, a) in configs:
            G2 = G
            info, bad, n = theorem_K(G2, name, w, m, a, vs, s0s)
            total += bad
            print('  %s c=(%s,%d) a=%s: %s; pair checks=%d bad=%d' % (name, w, 2 * m, a, info, n, bad))
    print("== Theorem K'' (c = t^4, a = t^h, b = (w_b, h_b), w_b != 0)")
    for name in ('tri', 'hex'):
        G = Group(name)
        for hb in (0, 2, 4, 6, 8, -2, -4, 10, 12, -6):
            for h in (3, -5, 1, 7):
                wb = (random.randint(-2, 2), random.randint(-2, 2))
                if wb == (0, 0):
                    wb = (1, 0)
                case, bad, n = theorem_K2(G, h, wb, hb, vs, s0s)
                total += bad
                print('  %s h=%d b=(%s,%d): case %s; pair checks=%d bad=%d' % (name, h, wb, hb, case, n, bad))
    print('== Proposition 7.3 (m = 2, h(a) = +-3 mod 8): types (mod 4, relative to r) joined by hole-to-hole a-edges')
    for name in ('tri', 'hex'):
        G = Group(name)
        for (w, a) in [((0, 0), ((1, 0), 3)), ((1, 0), ((0, 1), -3)), ((1, -1), ((2, 1), 5)), ((0, 2), ((0, 0), 11))]:
            f = prop73(G, w, a)
            ok = f <= {(0, 3), (3, 0)}
            total += not ok
            print('  %s c=(%s,4) a=%s: %s -> %s' % (name, w, a, sorted(f), 'only types r, r+3' if ok else 'VIOLATION'))
    print('== Route table: shortest parity-consistent closed route, by (h mod 8 class rep, h_b mod 8)')
    tab = route_table()
    for k in sorted(tab):
        print('  h=%d h_b=%d mod 8: %s' % (k[0], k[1], tab[k]))
    exp = {0: 1, 2: 2, 4: 5, 6: 2}
    total += sum(tab[k] != exp[k[1]] for k in tab)
    print('TOTAL bad =', total)


if __name__ == '__main__':
    main()
