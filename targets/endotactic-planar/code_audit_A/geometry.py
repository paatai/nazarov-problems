# Curated by Paata Ivanisvili
"""Independent implementation (hostile audit A) of the objects in constructor_A.md, Sections 3-7.

Exact rational arithmetic for the geometry of the class and for all exponents; mpmath only for powers.
A network is a list of reactions (P, (alpha, beta)): source P in Q^d and reaction vector alpha*a+beta*b,
where a, b in Q^d is a fixed basis of S.  A class is x0 + S with x0 in Q^d, x0 > 0.
Nothing is imported from the constructor's code.
"""
from fractions import Fraction as F
import itertools, random
import numpy as np
from scipy.optimize import linprog
import mpmath as mp


def dot(u, v):
    return sum(x * y for x, y in zip(u, v))


# ---------------------------------------------------------------- endotacticity (all w in R^d)
def half_turn(q):
    return 0 if (q[1] > 0 or (q[1] == 0 and q[0] > 0)) else 1


def angle_sort(dirs):
    import functools

    def cmp(u, v):
        hu, hv = half_turn(u), half_turn(v)
        if hu != hv:
            return hu - hv
        c = u[0] * v[1] - u[1] * v[0]
        return -1 if c > 0 else (1 if c < 0 else 0)
    out = []
    for u in sorted(dirs, key=functools.cmp_to_key(cmp)):
        if not out or cmp(out[-1], u) != 0:
            out.append(u)
    return out


def is_endotactic(net, a, b):
    """Exact cell decomposition of S*; one linear program for each cell and each candidate reaction."""
    d = len(a)
    rays = []
    for P, (al, be) in net:
        rays += [(-be, al), (be, -al)]
    rays = angle_sort(rays)
    cells = [(r, None) for r in rays] + [(rays[i], rays[(i + 1) % len(rays)]) for i in range(len(rays))]
    for r1, r2 in cells:
        mid = r1 if r2 is None else (r1[0] + r2[0], r1[1] + r2[1])
        if mid == (0, 0):          # opposite rays: half plane, all reaction vectors parallel
            mid = (-r1[1], r1[0])
        val = [al * mid[0] + be * mid[1] for P, (al, be) in net]
        ess = [i for i, x in enumerate(val) if x != 0]
        for i in ess:
            if val[i] >= 0:
                continue
            # look for w with w|_S in the cell and <w,P_j-P_i> >= 0 for all essential j
            nv = d + (0 if r2 is None else 2)
            Aeq, beq, Aub, bub = [], [], [], []
            if r2 is None:
                Aeq += [list(map(float, a)), list(map(float, b))]
                beq += [float(r1[0]), float(r1[1])]
            else:
                Aeq += [list(map(float, a)) + [-float(r1[0]), -float(r2[0])],
                        list(map(float, b)) + [-float(r1[1]), -float(r2[1])]]
                beq += [0.0, 0.0]
            for j in ess:
                if net[j][0] == net[i][0]:
                    continue
                row = [float(net[i][0][k] - net[j][0][k]) for k in range(d)] + [0.0] * (nv - d)
                Aub.append(row)
                bub.append(0.0)
            bounds = [(None, None)] * d + ([] if r2 is None else [(1, None), (1, None)])
            res = linprog(np.zeros(nv), A_ub=np.array(Aub) if Aub else None, b_ub=np.array(bub) if bub else None,
                          A_eq=np.array(Aeq), b_eq=np.array(beq), bounds=bounds, method="highs")
            if res.status == 0:
                return False
    return True


# ---------------------------------------------------------------- geometry of the class
class Polygon:
    """C = closure of the class, in the coordinates y: x = x0 + y1 a + y2 b."""

    def __init__(self, x0, a, b):
        self.x0, self.a, self.b, self.d = x0, a, b, len(a)
        d = self.d
        act = [i for i in range(d) if (a[i], b[i]) != (0, 0)]
        self.act = act
        verts = []
        for i, j in itertools.combinations(act, 2):
            D = a[i] * b[j] - a[j] * b[i]
            if D == 0:
                continue
            y1 = (-x0[i] * b[j] + x0[j] * b[i]) / D
            y2 = (-a[i] * x0[j] + a[j] * x0[i]) / D
            if all(self.x(k, (y1, y2)) >= 0 for k in act) and (y1, y2) not in verts:
                verts.append((y1, y2))
        self.verts = verts
        rays = []
        for i in act:
            for s in (1, -1):
                r = (-s * b[i], s * a[i])
                if all(a[k] * r[0] + b[k] * r[1] >= 0 for k in act):
                    m = max(abs(r[0]), abs(r[1]))
                    r = (r[0] / m, r[1] / m)
                    if r not in rays:
                        rays.append(r)
        self.rays = rays
        edges = {}
        for i in act:
            vs = tuple(k for k, z in enumerate(verts) if self.x(i, z) == 0)
            rs = tuple(k for k, r in enumerate(rays) if a[i] * r[0] + b[i] * r[1] == 0)
            if len(vs) == 2:
                key = ("b", vs)
            elif len(vs) == 1 and rs:
                key = ("u", vs + rs)
            else:
                continue
            edges.setdefault(key, []).append(i)
        self.edges = [(k, z) for k, z in edges.items()]
        assert len(self.verts) >= 1, "a class contains no line"

    def x(self, i, y):
        return self.x0[i] + self.a[i] * y[0] + self.b[i] * y[1]

    def dx(self, i, r):
        return self.a[i] * r[0] + self.b[i] * r[1]

    def shape(self):
        return f"{len(self.verts)}v" + ("" if not self.rays else ("+strip" if len(self.rays) == 1 else "+cone"))


class HalfCorner:
    """x_i = c_i + p_i xi + q_i zeta;  zeta = theta^iota, xi = theta^rho, x_i ~ theta^{w_i(rho)}."""

    def __init__(self, poly, net, kind, origin, dxi, dze, ZE, edge_index):
        self.poly, self.net, self.kind, self.edge = poly, net, kind, edge_index
        self.origin, self.dxi, self.dze = origin, dxi, dze          # y = origin + xi*dxi + zeta*dze
        d = poly.d
        self.c = [poly.x(i, origin) for i in range(d)]
        self.p = [poly.dx(i, dxi) for i in range(d)]
        self.q = [poly.dx(i, dze) for i in range(d)]
        self.iota = 1 if kind == "vertex" else -1
        self.rho_min = {"vertex": F(1), "cone": F(-1), "strip": F(0)}[kind]
        w0, w1, k0, k1 = [], [], [], []      # w_i = w0+w1*rho right of the kink, k0+k1*rho left of the kink
        for i in range(d):
            c, p, q = self.c[i], self.p[i], self.q[i]
            if kind == "vertex":
                if c > 0:
                    t = (0, 0, 0, 0)
                elif q == 0:
                    t = (0, 1, 0, 1)
                else:
                    t = (1, 0, 1, 0)
            else:
                if q > 0:
                    t = (-1, 0, -1, 0)
                elif i in ZE:
                    t = (0, 1, 0, 1)
                elif p == 0 or kind == "strip":
                    t = (0, 0, 0, 0)
                else:
                    assert c > 0 and p > 0
                    t = (0, 0, 0, 1)        # min(rho,0)
            w0.append(F(t[0])); w1.append(F(t[1])); k0.append(F(t[2])); k1.append(F(t[3]))
        self.right, self.left = (w0, w1), (k0, k1)
        self.kink = F(0) if (kind == "cone" and (w0, w1) != (k0, k1)) else None
        # reaction vectors in the coordinates (xi, zeta)
        det = dxi[0] * dze[1] - dxi[1] * dze[0]
        self.vv = []
        for P, (al, be) in net:
            self.vv.append(((al * dze[1] - be * dze[0]) / det, (-al * dxi[1] + be * dxi[0]) / det))
        self.B = sum(self.w(self.rho_min)[i] * self.q[i] for i in range(d))
        assert self.B * self.iota > 0
        self.critical()

    def w(self, rho):
        w0, w1 = self.left if (self.kink is not None and rho < self.kink) else self.right
        return [u + v * rho for u, v in zip(w0, w1)]

    def A(self, rho):
        return dot(self.w(rho), self.p)

    def Bat(self, rho):
        return dot(self.w(rho), self.q)

    def critical(self):
        crit = {self.rho_min}
        pieces = [(self.rho_min, None, self.right)]
        if self.kink is not None:
            crit.add(self.kink)
            pieces = [(self.rho_min, self.kink, self.left), (self.kink, None, self.right)]
        src = list({P for P, v in self.net})
        for lo, hi, (w0, w1) in pieces:
            for P, Q in itertools.combinations(src, 2):
                D = [s - t for s, t in zip(P, Q)]
                g0, g1 = dot(w0, D), dot(w1, D)
                if g1 != 0:
                    z = -g0 / g1
                    if z > lo and (hi is None or z < hi):
                        crit.add(z)
        self.crit = sorted(crit)
        assert all(self.Bat(r) == self.B for r in self.crit)

    # choice of nu_j, m_j, sigma_i as in Section 4
    def choose(self, rng=None):
        net, crit, n = self.net, self.crit, len(self.crit) - 1
        nus, gaps = [], []
        for j, r0 in enumerate(crit):
            w0 = self.w(r0)
            lev = [dot(w0, P) for P, v in net]
            lin = [self.A(r0) * v[0] + self.B * v[1] for v in self.vv]
            ess = [i for i in range(len(net)) if lin[i] != 0]
            m = min(lev[i] for i in ess)
            N0 = [i for i in ess if lev[i] == m]
            assert all(lin[i] > 0 for i in N0), "network not endotactic at a critical covector"
            nu = F(1)
            for i in ess:
                if lev[i] == m:
                    continue
                gaps.append((lev[i] - m) / 2)
                for k in N0:
                    D = [s - t for s, t in zip(net[i][0], net[k][0])]
                    for (_, w1) in (self.left, self.right):
                        g1 = dot(w1, D)
                        if g1 != 0:
                            nu = min(nu, (lev[i] - m) / (2 * abs(g1)))
            nus.append(nu)
        mu, sig = [], [None]
        for j in range(n + 1):
            r0 = crit[j]
            gap = (crit[j + 1] - r0) if j < n else F(3)
            up = min(nus[j], gap / 3)
            t = F(1, 2) if rng is None else F(rng.randint(1, 19), 20)
            mu += [r0, r0 + t * gap]
            sig.append(r0 + up * F(9, 10))
            if j < n:
                sig.append(crit[j + 1] - min(nus[j + 1], gap / 3) * F(9, 10))
        self.mu, self.sig = mu, sig            # sig[1..N], mu[0..N]
        self.N = len(mu) - 1
        assert self.N == 2 * n + 1 and all(sig[i] < sig[i + 1] for i in range(1, self.N))
        # gaps for the odd sides (Lemma 2(B)), and check of the claim <w(rho),v_r> > 0 on the open interval
        for j in range(n + 1):
            lo, hi = crit[j], (crit[j + 1] if j < n else None)
            m = mu[2 * j + 1]
            lev = [dot(self.w(m), P) for P, v in net]
            T = [i for i in range(len(net)) if lev[i] == min(lev)]
            for i in T:
                v = self.vv[i]
                assert self.A(m) * v[0] + self.B * v[1] > 0, "Lemma 2(B) claim violated"
                eps = F(1, 10**9)
                for r in (lo + eps * ((hi - lo) if hi is not None else 1), (hi - eps * (hi - lo)) if hi is not None else F(10**9)):
                    assert self.A(r) * v[0] + self.B * v[1] > 0, "Lemma 2(B) claim violated near an end point"
            s1 = sig[2 * j + 1]
            s2 = sig[2 * j + 2] if 2 * j + 2 <= self.N else None
            for i in range(len(net)):
                if i in T:
                    continue
                for s in (s1, s2):
                    if s is not None:
                        g = dot(self.w(s), net[i][0]) - dot(self.w(s), net[T[0]][0])
                        assert g > 0
                        gaps.append(g)
        self.gap = min(gaps) if gaps else F(1)


def build_corners(poly, net):
    """List of corners; each is (kind, [half-corner for E, half-corner for E'])."""
    corners = []
    for k, z in enumerate(poly.verts):
        inc = []
        for e, (key, ZE) in enumerate(poly.edges):
            if key[0] == "b" and k in key[1]:
                o = poly.verts[key[1][0] if key[1][1] == k else key[1][1]]
                inc.append((e, (o[0] - z[0], o[1] - z[1]), ZE))
            elif key[0] == "u" and key[1][0] == k:
                inc.append((e, poly.rays[key[1][1]], ZE))
        assert len(inc) == 2, (k, inc)
        (e1, b1, Z1), (e2, b2, Z2) = inc
        corners.append(("vertex", [HalfCorner(poly, net, "vertex", z, b2, b1, Z1, e1),
                                   HalfCorner(poly, net, "vertex", z, b1, b2, Z2, e2)]))
    if poly.rays:
        ub = [(e, key, ZE) for e, (key, ZE) in enumerate(poly.edges) if key[0] == "u"]
        assert len(ub) == 2, ub
        (e1, k1, Z1), (e2, k2, Z2) = ub
        z1, z2 = poly.verts[k1[1][0]], poly.verts[k2[1][0]]
        r1, r2 = poly.rays[k1[1][1]], poly.rays[k2[1][1]]
        if r1 != r2:
            D = r1[0] * (-r2[1]) + r2[0] * r1[1]
            u = (z2[0] - z1[0], z2[1] - z1[1])
            s = (u[0] * (-r2[1]) + r2[0] * u[1]) / D
            o = (z1[0] + s * r1[0], z1[1] + s * r1[1])
            corners.append(("cone", [HalfCorner(poly, net, "cone", o, r2, r1, Z1, e1),
                                     HalfCorner(poly, net, "cone", o, r1, r2, Z2, e2)]))
        else:
            bb = (z2[0] - z1[0], z2[1] - z1[1])
            corners.append(("strip", [HalfCorner(poly, net, "strip", z1, bb, r1, Z1, e1),
                                      HalfCorner(poly, net, "strip", z2, (-bb[0], -bb[1]), r1, Z2, e2)]))
    return corners


# ---------------------------------------------------------------- velocity along a conormal, worst case
def worst_velocity(net, x, lin, eta):
    """min over kappa in [eta,1/eta]^N of sum kappa_r x^{P_r} lin_r, divided by the sum of the absolute values."""
    s, t = mp.mpf(0), mp.mpf(0)
    logx = [mp.log(u) for u in x]
    ex = [mp.fsum(mp.mpf(p.numerator) / p.denominator * l for p, l in zip(P, logx)) for P, v in net]
    m = max(ex)
    for e, l in zip(ex, lin):
        g = mp.exp(e - m) * mp.mpf(l.numerator) / l.denominator
        s += g * (eta if g > 0 else 1 / eta)
        t += abs(g)
    return s / t if t else mp.mpf(0)


# ---------------------------------------------------------------- random networks
def rand_frac(rng, lo, hi, den):
    return F(rng.randint(lo * den, hi * den), den)


def random_basis(rng, d, mode):
    while True:
        a = [F(rng.randint(-2, 2)) for _ in range(d)]
        b = [F(rng.randint(-2, 2)) for _ in range(d)]
        if mode == "sparse":
            for u in (a, b):
                for i in range(d):
                    if rng.random() < 0.4:
                        u[i] = F(0)
        if mode == "positive":
            a, b = [abs(u) for u in a], [abs(u) for u in b]
        if any(a[i] * b[j] - a[j] * b[i] != 0 for i, j in itertools.combinations(range(d), 2)):
            return a, b


def weakly_reversible(rng, d, a, b, den, lo, hi):
    net = []
    for _ in range(rng.randint(1, 3)):
        base = [rand_frac(rng, lo, hi, den) for _ in range(d)]
        pts = set()
        while len(pts) < rng.randint(2, 4):
            pts.add((rng.randint(-2, 2), rng.randint(-2, 2)))
        pts = list(pts)
        rng.shuffle(pts)
        cyc = list(zip(pts, pts[1:] + pts[:1]))
        if rng.random() < 0.3:
            u, v = rng.sample(pts, 2)
            cyc.append((u, v))
        for u, v in cyc:
            P = tuple(base[i] + u[0] * a[i] + u[1] * b[i] for i in range(d))
            net.append((P, (F(v[0] - u[0]), F(v[1] - u[1]))))
    return list(dict.fromkeys(net))


def endotactic_not_wr(rng, d, a, b, den, lo, hi, tries=60):
    """Random sources in several cosets, reaction vectors towards other sources plus perturbation; accepted by is_endotactic."""
    for _ in range(tries):
        srcs = []
        for _ in range(rng.randint(1, 3)):
            base = [rand_frac(rng, lo, hi, den) for _ in range(d)]
            for _ in range(rng.randint(2, 4)):
                u = (rng.randint(-2, 2), rng.randint(-2, 2))
                srcs.append((tuple(base[i] + u[0] * a[i] + u[1] * b[i] for i in range(d)), u))
        net = []
        for P, u in srcs:
            for _ in range(rng.choice([1, 1, 2])):
                _, t = rng.choice(srcs)
                v = (F(t[0] - u[0]) + F(rng.randint(-1, 1), 2), F(t[1] - u[1]) + F(rng.randint(-1, 1), 2))
                if v != (0, 0):
                    net.append((P, v))
        net = list(dict.fromkeys(net))
        if len(net) < 2 or not spans(net):
            continue
        if is_endotactic(net, a, b):
            return net
    return None


def spans(net):
    return any(u[0] * v[1] - u[1] * v[0] != 0 for (_, u), (_, v) in itertools.combinations(net, 2))


def is_weakly_reversible(net, a, b):
    d = len(a)
    arcs = [(P, tuple(P[i] + v[0] * a[i] + v[1] * b[i] for i in range(d))) for P, v in net]
    adj = {}
    for s, t in arcs:
        adj.setdefault(s, set()).add(t)

    def reach(s):
        seen, st = {s}, [s]
        while st:
            u = st.pop()
            for t in adj.get(u, ()):
                if t not in seen:
                    seen.add(t); st.append(t)
        return seen
    return all(s in reach(t) for s, t in arcs)
