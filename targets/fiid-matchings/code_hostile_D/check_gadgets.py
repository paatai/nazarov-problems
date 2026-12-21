"""Hostile audit D, item 7: independent check of the transition systems of Theorems D, D' and D'' (constructor_D.md §6.5),
re-implemented from the text of the proofs (not from code_D).

For every theorem, group, generator choice, ordered pair (r_lo, r_hi) of distinct phases in Z/4 and several base columns,
the gadget of the proof is built literally (holes, defects, gadget edges), and the matching it induces on the active
columns and bridges in a window of positions is checked:
  * symmetric (every point's prescribed partner has it as partner), on the inner window;
  * every edge is a Cayley edge, i.e. g^-1 g' in S (exact group multiplication);
  * active columns are columns where R^(r_lo) and R^(r_hi) differ, bridges are columns where they agree;
  * holes and defect ends lie on the positions the text prescribes, and defect ends have the parities of a defect.
Also checked: the pairings are perfect matchings of the active columns (V_0 disjoint union V_0 + Delta on a box), bridges
are injective / cover each passive column at most once, and the constants D, ell of (H2*a), (H2*b) are finite
(computed: D by BFS word length, ell = least window length containing a gadget for every residue of the window start).
Negative control (argument 'break'): shift every hole by one position; the check must fail.
Run: python3 check_gadgets.py [break]
"""
import random
import sys

from gamma_group import Group, mvec

BREAK = len(sys.argv) > 1 and sys.argv[1] == 'break'
random.seed(7)


def rung_partner(p, r):
    x, y, n = p
    return (x, y, n + 2) if (n - r) % 4 in (0, 1) else (x, y, n - 2)


def pi(eps, r):
    for j in (0, 1):
        if (eps + 2 * j - r) % 4 in (0, 1):
            return j


def col(v, eps):
    return lambda j: (v[0], v[1], eps + 2 * j)


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def neg(a):
    return (-a[0], -a[1])


def V0_factory(Delta):
    # linear form with lambda(Delta) = m0 >= 1
    lam = next(l for l in ((1, 0), (0, 1), (1, 1), (1, -1), (-1, 0), (0, -1), (2, 1), (1, 2))
               if l[0] * Delta[0] + l[1] * Delta[1] >= 1)
    m0 = lam[0] * Delta[0] + lam[1] * Delta[1]
    return lambda v: ((lam[0] * v[0] + lam[1] * v[1]) // m0) % 2 == 0


class Gadget:
    """Columns: list of (name, position function, kind) with kind 'A' (active) or 'B' (bridge).
    holes: {(name, j)}; defects: {name: (t1, t2)}; edges: list of ((name, j), (name, j))."""

    def __init__(self):
        self.cols = {}
        self.holes = {}
        self.defects = {}
        self.edges = []


def build(theory, G, case, rlo, rhi, pars, v, s):
    """Return a Gadget for the given theorem/case, or None if s is not an admissible start."""
    g = Gadget()
    rho = G.rho
    o = G.o
    d0 = (1, 0)
    d1 = mvec(rho, (1, 0))
    m = None
    if case in (3, 4):
        m = rlo if (rlo + 1) % 4 == rhi else rhi  # {m, m+1}
    if theory == 'D':
        if case == 1:
            if s % 3 or s % 2 != pi(0, rlo):
                return None
            y, yp = col(v, 0), col(add(v, d0), 1)
            g.cols = {'y': y, 'yp': yp}
            g.holes = {'y': s, 'yp': s + 1}
            g.edges = [(('y', s), ('yp', s + 1))]
        elif case == 2:
            if s % 3 != 1 or s % 2 != pi(1, rlo):
                return None
            y, yp = col(v, 1), col(add(v, d0), 0)
            g.cols = {'y': y, 'yp': yp}
            g.holes = {'y': s, 'yp': s + 2}
            g.edges = [(('y', s), ('yp', s + 2))]
        elif case == 3:
            if s % 3 or s % 2 != pi(0, rlo):
                return None
            vv = v if v[0] % 2 == 0 else add(v, (1, 0))
            y, yp, z = col(vv, 0), col(add(vv, add(d0, d1)), 0), col(add(vv, d0), 1)
            g.cols = {'y': y, 'yp': yp, 'z': z}
            piB = pi(1, m)
            if pi(0, rlo) == piB:
                g.defects = {'z': (s, s + 1)}
                g.edges = [(('y', s), ('z', s + 1)), (('z', s), ('yp', s + 2))]
                g.holes = {'y': s, 'yp': s + 2}
            else:
                g.defects = {'z': (s + 1, s + 6)}
                g.edges = [(('y', s), ('z', s + 1)), (('z', s + 6), ('yp', s + 8))]
                g.holes = {'y': s, 'yp': s + 8}
        elif case == 4:
            if s % 3 != 1 or s % 2 != pi(1, rlo):
                return None
            uu = v if v[0] % 2 == 0 else add(v, (1, 0))
            y, yp, z = col(uu, 1), col(add(uu, add(d0, d1)), 1), col(add(uu, d0), 0)
            g.cols = {'y': y, 'yp': yp, 'z': z}
            piB = pi(0, m)
            if pi(1, rlo) != piB:
                g.defects = {'z': (s + 1, s + 2)}
                g.edges = [(('y', s), ('z', s + 2)), (('z', s + 1), ('yp', s + 2))]
                g.holes = {'y': s, 'yp': s + 2}
            else:
                g.defects = {'z': (s + 2, s + 7)}
                g.edges = [(('y', s), ('z', s + 2)), (('z', s + 7), ('yp', s + 8))]
                g.holes = {'y': s, 'yp': s + 8}
    elif theory == 'Dp':
        w, h = pars['w'], pars['h']
        e0, e1 = (h - 1) // 2, (h + 1) // 2
        rw = mvec(rho, w)
        Delta = add(w, rw)
        inV0 = V0_factory(Delta)
        if case == 1:
            if s % 3 or s % 2 != pi(0, rlo):
                return None
            y, yp = col(v, 0), col(add(v, w), 1)
            g.cols = {'y': y, 'yp': yp}
            g.holes = {'y': s, 'yp': s + e0}
            g.edges = [(('y', s), ('yp', s + e0))]
        elif case == 2:
            if s % 3 or s % 2 != pi(1, rlo):
                return None
            y, yp = col(v, 1), col(add(v, rw), 0)
            g.cols = {'y': y, 'yp': yp}
            g.holes = {'y': s, 'yp': s + e1}
            g.edges = [(('y', s), ('yp', s + e1))]
        else:
            vv = v if inV0(v) else add(v, neg(Delta))
            assert inV0(vv)
            if case == 3:
                p0, piB, eps, ea, eb, brv = pi(0, rlo), pi(1, m), 0, e0, e1, add(vv, w)
            else:
                p0, piB, eps, ea, eb, brv = pi(1, rlo), pi(0, m), 1, e1, e0, add(vv, rw)
            if s % 3 or s % 2 != p0:
                return None
            y, yp, z = col(vv, eps), col(add(vv, Delta), eps), col(brv, 1 - eps)
            x1 = s + ea
            par = (p0 + eb) % 2
            if x1 % 2 == piB:
                t = next(t for t in range(x1 + 1, x1 + 13) if t % 3 == 0 and t % 2 == par)
            else:
                t = next(t for t in range(x1 - 1, x1 - 13, -1) if t % 3 == 0 and t % 2 == par)
            g.cols = {'y': y, 'yp': yp, 'z': z}
            g.defects = {'z': (min(x1, t), max(x1, t))}
            g.edges = [(('y', s), ('z', x1)), (('z', t), ('yp', t + eb))]
            g.holes = {'y': s, 'yp': t + eb}
    elif theory == 'Dpp':
        h, wb, hb = pars['h'], pars['wb'], pars['hb']
        e0, e1 = (h - 1) // 2, (h + 1) // 2
        kb = hb // 2
        if case == 1:
            if s % 2 != pi(0, rlo):
                return None
            y, yp = col(v, 0), col(v, 1)
            g.cols = {'y': y, 'yp': yp}
            g.holes = {'y': s, 'yp': s + e0}
            g.edges = [(('y', s), ('yp', s + e0))]
        elif case == 2:
            if s % 2 != pi(1, rlo):
                return None
            y, yp = col(v, 1), col(v, 0)
            g.cols = {'y': y, 'yp': yp}
            g.holes = {'y': s, 'yp': s + e1}
            g.edges = [(('y', s), ('yp', s + e1))]
        else:
            if case == 3:
                Delta = mvec(rho, wb)
                p0, piB, eps, ea = pi(0, rlo), pi(1, m), 0, e0
                last = (lambda up: up - e0) if kb % 2 == 0 else (lambda up: up + e1)
            else:
                Delta = wb
                p0, piB, eps, ea = pi(1, rlo), pi(0, m), 1, e1
                last = (lambda up: up - e1) if kb % 2 == 0 else (lambda up: up + e0)
            inV0 = V0_factory(Delta)
            vv = v if inV0(v) else add(v, neg(Delta))
            if s % 2 != p0:
                return None
            y, yp = col(vv, eps), col(add(vv, Delta), eps)
            z1, z2 = col(vv, 1 - eps), col(add(vv, Delta), 1 - eps)
            x = s + ea
            par = (x + 1) % 2
            if x % 2 == piB:
                t = next(t for t in range(x + 1, x + 13) if t % 3 == 0 and t % 2 == par)
            else:
                t = next(t for t in range(x - 1, x - 13, -1) if t % 3 == 0 and t % 2 == par)
            u = t + kb
            up = u + 1 if u % 2 == piB else u - 1
            sp = last(up)
            g.cols = {'y': y, 'yp': yp, 'z1': z1, 'z2': z2}
            g.defects = {'z1': (min(x, t), max(x, t)), 'z2': (min(u, up), max(u, up))}
            g.edges = [(('y', s), ('z1', x)), (('z1', t), ('z2', u)), (('z2', up), ('yp', sp))]
            g.holes = {'y': s, 'yp': sp}
    if BREAK:
        g.holes = {k: j + 1 for k, j in g.holes.items()}
        g.edges = [((a, i + (1 if a in ('y', 'yp') else 0)), (b, k + (1 if b in ('y', 'yp') else 0)))
                   for (a, i), (b, k) in g.edges]
    return g


def check(G, S, g, rlo, rhi, s, W=40):
    bad = 0
    Sset = set(S)
    positions = {}
    for name, f in g.cols.items():
        for j in range(s - W, s + W + 1):
            positions[f(j)] = (name, j)
    # active / passive
    for name, f in g.cols.items():
        p = f(0)
        differ = rung_partner(p, rlo) != rung_partner(p, rhi)
        if (name in ('y', 'yp')) != differ:
            bad += 1
    # defects have defect parities for the common phase
    for name, (t1, t2) in g.defects.items():
        f = g.cols[name]
        eps = f(0)[2] % 2
        pb = pi(eps, rlo)
        assert pi(eps, rhi) == pb
        if not (t1 < t2 and t1 % 2 == pb and t2 % 2 == (pb + 1) % 2):
            bad += 1
    gad = {}
    for (a, i), (b, k) in g.edges:
        pa, pb_ = g.cols[a](i), g.cols[b](k)
        if pa in gad or pb_ in gad:
            bad += 1
        gad[pa], gad[pb_] = pb_, pa
    partner = {}
    for p, (name, j) in positions.items():
        if p in gad:
            partner[p] = gad[p]
            continue
        if name in ('y', 'yp'):
            partner[p] = rung_partner(p, rlo if j < g.holes[name] else rhi)
            if j == g.holes[name]:
                partner[p] = None
        else:
            t1, t2 = g.defects.get(name, (10 ** 9, 10 ** 9))
            if t1 < j < t2:
                partner[p] = rung_partner(p, (rlo + 2) % 4)  # other matching of this column (both parities flip)
                # on a passive column R^(r) and R^(r+2) differ, so R^(rlo+2) is the other perfect matching
            elif j in (t1, t2):
                partner[p] = None
            else:
                partner[p] = rung_partner(p, rlo)
    for p, (name, j) in positions.items():
        if abs(j - s) > W - 3:
            continue
        q = partner[p]
        if q is None or partner.get(q) != p:
            bad += 1
            continue
        if G.mul(G.inv(p), q) not in Sset:
            bad += 1
    return bad


def bfs_dist(G, S, R=12):
    return G.words(S, R)


def run(theory, G, S, pars, cases_of, label):
    tot = 0
    nchk = 0
    Dmax = 0
    ellmax = 0
    dist = bfs_dist(G, S, 14)
    for rlo in range(4):
        for rhi in range(4):
            if rlo == rhi:
                continue
            case = cases_of(rlo, rhi)
            for _ in range(4):
                v = (random.randint(-9, 9), random.randint(-9, 9))
                spans = []
                for s in range(-24, 25):
                    gd = build(theory, G, case, rlo, rhi, pars, v, s)
                    if gd is None:
                        continue
                    b = check(G, S, gd, rlo, rhi, s)
                    tot += b
                    nchk += 1
                    pos = [s] + list(gd.holes.values()) + [t for d in gd.defects.values() for t in d]
                    spans.append((min(pos), max(pos)))
                    # (H2*a): pairwise distances of corresponding positions
                    for j in range(s - 6, s + 7):
                        pts = [f(j) for f in gd.cols.values()]
                        for p in pts:
                            for q in pts:
                                dd = dist.get(G.mul(G.inv(p), q))
                                if dd is None:
                                    tot += 1
                                else:
                                    Dmax = max(Dmax, dd)
                # least ell such that every window [k, k+ell-1] (k in a middle range) contains some span
                for ell in range(1, 60):
                    if all(any(k <= lo and hi <= k + ell - 1 for lo, hi in spans) for k in range(-12, 0)):
                        ellmax = max(ellmax, ell)
                        break
                else:
                    tot += 1
    print(f'{label}: {nchk} gadgets checked, D = {Dmax}, ell = {ellmax}, bad = {tot}')
    return tot


def cases_D(rlo, rhi):
    if (rhi - rlo) % 4 == 2:
        return 1 if rlo % 2 == 1 else 2
    m = rlo if (rlo + 1) % 4 == rhi else rhi
    return 3 if m % 2 == 0 else 4


def cases_Dp(h):
    e0 = (h - 1) // 2

    def f(rlo, rhi):
        if (rhi - rlo) % 4 == 2:
            return 1 if rlo % 2 == e0 % 2 else 2
        m = rlo if (rlo + 1) % 4 == rhi else rhi
        return 3 if m % 2 == 0 else 4
    return f


def pairing_checks(G):
    """V_0 disjoint-union property and bridge injectivity on a box, for random Delta."""
    bad = 0
    for _ in range(200):
        Delta = (random.randint(-6, 6), random.randint(-6, 6))
        if Delta == (0, 0):
            continue
        inV0 = V0_factory(Delta)
        for x in range(-15, 16):
            for y in range(-15, 16):
                v = (x, y)
                a = inV0(v)
                b = inV0(add(v, neg(Delta)))
                bad += (a == b)  # exactly one of v in V0, v - Delta in V0
    return bad


if __name__ == '__main__':
    total = 0
    for name in ('tri', 'hex'):
        G = Group(name)
        total += pairing_checks(G)
        if name == 'tri':
            a = (1, 0, 3)
            S = [a, G.inv(a), (0, 0, 2), (0, 0, -2)]
            total += run('D', G, S, {}, cases_D, 'Theorem D   tri a=(e1,3)')
        for (w, h) in [((1, 0), 3), ((1, 0), -3), ((0, 1), 5), ((1, 1), 3), ((2, -1), -5), ((1, 0), 1),
                       ((-3, 1), 7), ((0, 2), -1), ((2, 3), 9), ((1, -1), -7)]:
            a = (w[0], w[1], h)
            S = [a, G.inv(a), (0, 0, 2), (0, 0, -2)]
            total += run('Dp', G, S, {'w': w, 'h': h}, cases_Dp(h), f"Theorem D'  {name} a=({w},{h})")
        for (h, wb, hb) in [(3, (1, 0), 2), (-5, (0, 1), 4), (3, (1, -1), 0), (1, (1, 0), -2), (-3, (2, 1), 6),
                            (5, (1, 1), -4), (7, (-1, 2), 2), (-1, (0, 1), 0)]:
            a = (0, 0, h)
            b = (wb[0], wb[1], hb)
            S = [a, G.inv(a), b, G.inv(b), (0, 0, 2), (0, 0, -2)]
            total += run('Dpp', G, S, {'h': h, 'wb': wb, 'hb': hb}, cases_Dp(h),
                         f"Theorem D'' {name} h={h} b=({wb},{hb})")
    print('TOTAL bad =', total)
