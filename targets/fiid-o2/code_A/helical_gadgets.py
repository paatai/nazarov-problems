"""Local check of the helical transition systems (constructor_A.md, section 3, proof of Theorem H).

Group Gamma (tricosm or hexacosm), S containing c = (w, 2) and an odd a = (w_a, h).  Helical columns
kappa(v, eps) = (v, eps)<c>, positions y_{v,eps}(j) = (v, eps) c^j; phases R^(r) = {{g, gc} : h(g) - r = 0, 1 (mod 4)}.
Offsets A0 = w_a - rho W_eta0, A1 = rho w_a - W_eta1, Delta = A0 + A1 (must be != 0 for cases 3, 4).

For every ordered pair (r_lo, r_hi), r_lo != r_hi, and several base columns, the script builds the gadget of the proof
(cases 1-4), and the resulting matching of the active pair and its bridge on positions -J..J, and checks by group
multiplication that it is a perfect matching (on positions away from the window ends) using only edges of
{a, a^-1, c, c^-1}, equal to R^(r_lo) far below and R^(r_hi) far above on the active columns and to the common phase on
the bridge far from the defect.  It also checks, by evaluating the definition of R^(r) on points, which columns
R^(r_lo) and R^(r_hi) differ on (the pair: active; the bridge: passive), that Z^2 = V0 u (V0 + Delta) on a box, and it
computes the constants D (word length of the pair and bridge offsets, by BFS in Gamma) and ell (window length).

Usage: python3 helical_gadgets.py [break]   (break: holes at the wrong parity, a negative control that must fail)
"""

import sys
from collections import deque

from helical_algebra import Group, add, sub, apply, offsets, in_IplusRho

BREAK = len(sys.argv) > 1 and sys.argv[1] == 'break'


def pi_eps(r, eps):
    return ((r + 1) // 2) % 2 if eps == 0 else (r // 2) % 2


def hole_par(r, eps):
    return (pi_eps(r, eps) + BREAK) % 2


class Helix:
    def __init__(self, G, w, a):
        self.G, self.w, self.a = G, w, a
        self.c = (w, 2)
        self.A0, self.A1, self.D, self.e0, self.e1 = offsets(G, w, a)
        self.gens = [a, G.inv(a), self.c, G.inv(self.c)]
        # V0: Z^2 = V0 u (V0 + Delta); Delta = m0 * Delta0 with Delta0 primitive, lam(Delta0) = 1
        D = self.D
        if D != (0, 0):
            from math import gcd
            m0 = gcd(abs(D[0]), abs(D[1]))
            d0 = (D[0] // m0, D[1] // m0)
            # lam = (p, q) with p d0x + q d0y = 1
            p, q = ext_gcd(d0[0], d0[1])
            self.lam, self.m0 = (p, q), m0
            assert p * d0[0] + q * d0[1] == 1

    def in_V0(self, v):
        lv = self.lam[0] * v[0] + self.lam[1] * v[1]
        return (lv // self.m0) % 2 == 0

    def y(self, v, eps, j):
        G = self.G
        return G.mul((v, eps), G.pow(self.c, j))

    def adjacent(self, g, k):
        return any(self.G.mul(g, s) == k for s in self.gens)


def ext_gcd(x, y):
    """(p, q) with p x + q y = gcd(x, y) (= 1 for primitive (x, y))."""
    if y == 0:
        return (1 if x > 0 else -1), 0
    p, q = ext_gcd(y, x % y)
    return q, p - (x // y) * q


def first(cond, start):
    s = start
    while not cond(s):
        s += 1
    return s


def choose_t(x, pi, resid_ok):
    """t with resid_ok(t) and t = x + 1 (mod 2): the least such t > x if x = pi (mod 2), else the largest such t < x."""
    step = 1 if (x - pi) % 2 == 0 else -1
    t = x + step
    while not (resid_ok(t) and (t - x) % 2 == 1):
        t += step
    return t


def transition(H, r_lo, r_hi, v, s0=0):
    """Return (active columns [(v,eps),(v',eps')], bridge or None, gadget edges [((col, pos), (col, pos))])."""
    e0, e1 = H.e0, H.e1
    dr = (r_hi - r_lo) % 4
    if dr == 2:
        r = r_lo
        if (r - e0) % 2 == 0:   # case 1
            k0, k1 = (v, 0), (add(v, H.A0), 1)
            s = first(lambda s: s % 3 == 0 and s % 2 == hole_par(r_lo, 0), s0)
            return 1, [k0, k1], None, [((k0, s), (k1, s + e0))]
        k0, k1 = (v, 1), (add(v, H.A1), 0)   # case 2
        s = first(lambda s: s % 3 == 0 and s % 2 == hole_par(r_lo, 1), s0)
        return 2, [k0, k1], None, [((k0, s), (k1, s + e1))]
    m = r_lo if dr == 1 else r_hi
    if m % 2 == 0:   # case 3: active type 0
        k0, k1, br = (v, 0), (add(v, H.D), 0), (add(v, H.A0), 1)
        pi = pi_eps(m, 1)
        p0 = hole_par(r_lo, 0)
        s = first(lambda s: s % 3 == 0 and s % 2 == p0, s0)
        x1 = s + e0
        t = choose_t(x1, pi, lambda t: t % 3 == 0)
        return 3, [k0, k1], br, [((k0, s), (br, x1)), ((br, t), (k1, t + e1))]
    k0, k1, br = (v, 1), (add(v, H.D), 1), (add(v, H.A1), 0)   # case 4: active type 1
    pi = pi_eps(m, 0)
    p1 = hole_par(r_lo, 1)
    s = first(lambda s: s % 3 == 0 and s % 2 == p1, s0)
    x1 = s + e1
    t = choose_t(x1, pi, lambda t: t % 3 == 0)
    return 4, [k0, k1], br, [((k0, s), (br, x1)), ((br, t), (k1, t + e0))]


def lower_end(r, g):
    return (g[1] - r) % 4 in (0, 1)


def rung_partner(H, r, g):
    return H.G.mul(g, H.c) if lower_end(r, g) else H.G.mul(g, H.G.inv(H.c))


def check(H, r_lo, r_hi, v, s0=0, J=40):
    case, act, br, edges = transition(H, r_lo, r_hi, v, s0)
    bad = 0
    pts_of = {}
    holes = {}
    for (ka, ja), (kb, jb) in edges:
        ga, gb = H.y(ka[0], ka[1], ja), H.y(kb[0], kb[1], jb)
        if not H.adjacent(ga, gb):
            bad += 1
        holes[ga], holes[gb] = gb, ga
        pts_of.setdefault(ka, []).append(ja)
        pts_of.setdefault(kb, []).append(jb)
    # active / passive by direct evaluation
    for col in act:
        diff = any(lower_end(r_lo, H.y(col[0], col[1], j)) != lower_end(r_hi, H.y(col[0], col[1], j))
                   for j in range(-4, 5))
        bad += not diff
        bad += len(pts_of[col]) != 1
    if br is not None:
        bad += any(lower_end(r_lo, H.y(br[0], br[1], j)) != lower_end(r_hi, H.y(br[0], br[1], j)) for j in range(-4, 5))
        bad += br in act
        bad += len(pts_of[br]) != 2
    M = {}
    for col in act:
        s = pts_of[col][0]
        for j in range(-J, J + 1):
            g = H.y(col[0], col[1], j)
            if j == s:
                M[g] = holes[g]
            else:
                M[g] = rung_partner(H, r_lo if j < s else r_hi, g)
    if br is not None:
        t1, t2 = sorted(pts_of[br])
        other = (r_lo + 2) % 4
        for j in range(-J, J + 1):
            g = H.y(br[0], br[1], j)
            if j in (t1, t2):
                M[g] = holes[g]
            else:
                M[g] = rung_partner(H, other if t1 < j < t2 else r_lo, g)
    for g, k in M.items():
        if abs(g[1]) > 2 * J - 8:
            continue
        if not H.adjacent(g, k) or M.get(k) != g:
            bad += 1
    return bad, case, edges


def bfs_lengths(H, targets, radius=14):
    """word lengths of the given elements in Cay(Gamma, gens), by BFS (None if beyond radius)."""
    G = H.G
    dist = {((0, 0), 0): 0}
    dq = deque([((0, 0), 0)])
    want = set(targets)
    found = {}
    while dq and want:
        x = dq.popleft()
        if x in want:
            found[x] = dist[x]
            want.discard(x)
        if dist[x] >= radius:
            continue
        for s in H.gens:
            y = G.mul(x, s)
            if y not in dist:
                dist[y] = dist[x] + 1
                dq.append(y)
    return [found.get(t) for t in targets]


def constants(H):
    """D: max over cases, j mod 3, and pairs of points of the group element y^-1 y' (word length); ell: window."""
    G = H.G
    elems = []
    v = (0, 0)
    for (r_lo, r_hi) in [(0, 2), (1, 3), (0, 1), (1, 2)]:
        case, act, br, _ = transition(H, r_lo, r_hi, v)
        cols = act + ([br] if br is not None else [])
        for j in range(3):
            ps = [H.y(cc[0], cc[1], j) for cc in cols]
            for i in range(len(ps)):
                for k in range(i + 1, len(ps)):
                    elems.append(G.mul(G.inv(ps[i]), ps[k]))
    lens = bfs_lengths(H, elems)
    D = None if any(x is None for x in lens) else max(lens)
    ell = 0
    for r_lo in range(4):
        for r_hi in range(4):
            if r_lo == r_hi:
                continue
            for s0 in range(6):
                case, act, br, edges = transition(H, r_lo, r_hi, (0, 0), s0)
                pos = [p for e in edges for (_, p) in e]
                ell = max(ell, max(pos) - s0 + 1)
    return D, ell


def main():
    total = 0
    cases_seen = {1: 0, 2: 0, 3: 0, 4: 0}
    configs = {
        # hexacosm, c = (w, 2) with w outside (I + rho) Z^2 (the new case), several odd a including powers of t
        'hex': [((1, 0), ((1, 0), 3)), ((1, 0), ((0, 0), 3)), ((1, 0), ((0, 0), -1)), ((1, 0), ((0, 0), 1)),
                ((1, 0), ((2, -1), -5)), ((0, 1), ((1, 1), 3)), ((0, 1), ((0, 0), 5)), ((2, 0), ((1, 0), -3)),
                ((-1, 0), ((3, 1), 7)),
                # w inside (I + rho) Z^2 with Delta != 0 (also covered by Corollary F; control of the formulas)
                ((1, 2), ((0, 0), -3)), ((2, 1), ((1, -2), 1)), ((1, -1), ((1, 0), 3)), ((0, 0), ((1, 0), 3))],
        'tri': [((1, 0), ((1, 0), 3)), ((0, 1), ((0, 0), 3)), ((1, 1), ((2, 0), -3)), ((0, 0), ((1, 0), 3)),
                ((2, -1), ((0, 1), 5))],
    }
    for name in ('hex', 'tri'):
        G = Group(name)
        for (w, a) in configs[name]:
            H = Helix(G, w, a)
            if H.D == (0, 0):
                print('%s c=(%s,2) a=%s: Delta = 0, skipped' % (name, w, a))
                continue
            # V0 partition on a box
            vb = 0
            for x in range(-12, 13):
                for y in range(-12, 13):
                    v = (x, y)
                    vb += H.in_V0(v) == H.in_V0(add(v, H.D))
            bad_c = vb
            for r_lo in range(4):
                for r_hi in range(4):
                    if r_lo == r_hi:
                        continue
                    for v in [(0, 0), (2, 0), (0, 2), (3, -5), (-4, 7)]:
                        for s0 in (0, 1, 5):
                            b, case, _ = check(H, r_lo, r_hi, v, s0)
                            bad_c += b
                            cases_seen[case] += 1
            D, ell = constants(H)
            outside = '' if name == 'tri' else (' w in (I+rho)Z^2' if in_IplusRho(G, w) else ' w NOT in (I+rho)Z^2')
            print('%s c=(%s,2)%s a=%s: eta0=%d A0=%s A1=%s Delta=%s D=%s ell=%d; 12 transitions x 5 columns x 3 '
                  'windows: bad=%d' % (name, w, outside, a, H.e0, H.A0, H.A1, H.D, D, ell, bad_c))
            total += bad_c
    print('cases exercised:', cases_seen)
    print('TOTAL bad =', total)


if __name__ == '__main__':
    main()
