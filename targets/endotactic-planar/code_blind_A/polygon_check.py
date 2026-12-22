# Curated by Paata Ivanisvili
"""Test of the invariant polygons Q_M of Theorem 1 (planar stoichiometric subspace).

The geometry (vertices, edges, corners, directions, critical numbers) is computed
in exact rational arithmetic.  The faces of Q_M are then computed directly from the
list of defining half-planes, i.e. WITHOUT using the location of the faces that the
proof predicts, and on sample points of every face the inward speed is evaluated for
the worst admissible rates (eta for helpful, 1/eta for harmful reactions).

margin(M) = min over all faces and sample points of
            log(helpful part) - log(harmful part);
the proof predicts margin(M) > 0 for M >= M_0 and linear growth in M.
"""
import itertools
import random
import sys
from fractions import Fraction as Fr

import mpmath as mp
import numpy as np
from scipy.optimize import linprog

INF = "inf"


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def rank(rows):
    rows = [list(map(Fr, r)) for r in rows]
    rk, col = 0, 0
    ncol = len(rows[0]) if rows else 0
    while rk < len(rows) and col < ncol:
        piv = next((i for i in range(rk, len(rows)) if rows[i][col] != 0), None)
        if piv is None:
            col += 1
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        for i in range(rk + 1, len(rows)):
            f = rows[i][col] / rows[rk][col]
            if f:
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[rk])]
        rk += 1
        col += 1
    return rk


def basis2(vs):
    for a, b in itertools.combinations(vs, 2):
        if rank([a, b]) == 2:
            return a, b
    raise ValueError("dim S < 2")


# ---------------------------------------------------------------- endotactic test
def is_endotactic(net, tol=1e-9):
    """net = list of (P, v).  For dim S = 2 the flats of {v_r} are: empty, one line."""
    d = len(net[0][0])
    vs = [v for _, v in net]
    lines = []
    for v in vs:
        if not any(rank([v, u]) == 1 for u in lines):
            lines.append(v)
    flats = [None] + lines
    for r, (P, v) in enumerate(net):
        for f in flats:
            if f is not None and rank([v, f]) == 1:
                continue
            A_ub, b_ub, A_eq, b_eq = [], [], [list(map(float, v))], [-1.0]
            for s, (Q, u) in enumerate(net):
                if f is not None and rank([u, f]) == 1:
                    A_eq.append(list(map(float, u)))
                    b_eq.append(0.0)
                else:
                    A_ub.append([float(p - q) for p, q in zip(P, Q)])
                    b_ub.append(0.0)
            res = linprog(np.zeros(d), A_ub=np.array(A_ub) if A_ub else None,
                          b_ub=b_ub if A_ub else None, A_eq=np.array(A_eq), b_eq=b_eq,
                          bounds=[(None, None)] * d, method="highs")
            if res.status == 0:
                return False
    return True


# ---------------------------------------------------------------- planar geometry
class Plane:
    """The class (x0 + S) cap R^d_{>0} with its vertices, edges and corners."""

    def __init__(self, x0, s1, s2):
        self.d = len(x0)
        self.x0, self.s1, self.s2 = [list(map(Fr, z)) for z in (x0, s1, s2)]
        self.lam = [(self.s1[i], self.s2[i]) for i in range(self.d)]
        self._vertices()
        self._edges()

    def pt(self, q):
        return [self.x0[i] + q[0] * self.lam[i][0] + q[1] * self.lam[i][1] for i in range(self.d)]

    def vec(self, u):
        return [u[0] * l[0] + u[1] * l[1] for l in self.lam]

    def _vertices(self):
        V = {}
        for i, j in itertools.combinations(range(self.d), 2):
            a, b = self.lam[i], self.lam[j]
            det = a[0] * b[1] - a[1] * b[0]
            if det == 0:
                continue
            q = ((-self.x0[i] * b[1] + self.x0[j] * a[1]) / det,
                 (-self.x0[j] * a[0] + self.x0[i] * b[0]) / det)
            x = self.pt(q)
            if min(x) >= 0:
                V[q] = frozenset(k for k in range(self.d) if x[k] == 0)
        self.V = V

    def _edges(self):
        """edges: Z_e -> dict(ends=[corner, corner], tau=direction or None)"""
        E = {}
        for q, Z in self.V.items():
            for i in Z:
                for sg in (1, -1):
                    t = (sg * self.lam[i][1], -sg * self.lam[i][0])
                    if t == (0, 0):
                        continue
                    tv = self.vec(t)
                    if any(tv[k] < 0 for k in Z):
                        continue
                    Ze = frozenset(k for k in Z if tv[k] == 0)
                    e = E.setdefault(Ze, dict(ends=[], tau=None))
                    if q not in e["ends"]:
                        e["ends"].append(q)
                    if min(tv) >= 0:
                        e["tau"] = t
        for Ze, e in E.items():
            if e["tau"] is not None:
                e["ends"].append(INF)
            assert len(e["ends"]) == 2, (Ze, e)
        self.E = E
        self.corners = {}
        for Ze, e in E.items():
            for o in e["ends"]:
                self.corners.setdefault(o, []).append(Ze)
        for o, es in self.corners.items():
            assert len(es) == 2, (o, es)
        self.type = {}
        for o, es in self.corners.items():
            if o != INF:
                self.type[o] = "F"
            else:
                t1, t2 = E[es[0]]["tau"], E[es[1]]["tau"]
                self.type[o] = "S" if t1[0] * t2[1] - t1[1] * t2[0] == 0 else "W"

    # direction vectors ---------------------------------------------------------
    def ind(self, Z, c=1):
        return [Fr(c) if i in Z else Fr(0) for i in range(self.d)]

    def path_pieces(self, o, Ze):
        """list of (beta_start, beta_end, g, h): w(beta) = g + (beta-beta_start) h"""
        h_e = self.ind(Ze)
        ty = self.type[o]
        if ty == "F":
            return [(Fr(0), None, self.ind(self.V[o]), h_e)]
        tv = self.vec(self.E[Ze]["tau"])
        At = frozenset(i for i in range(self.d) if tv[i] > 0)
        if ty == "S":
            return [(Fr(0), None, self.ind(At, -1), h_e)]
        A = frozenset(i for i in range(self.d) if self.lam[i] != (0, 0))
        Bt = A - At
        return [(Fr(0), Fr(1), self.ind(A, -1), self.ind(Bt)),
                (Fr(1), None, self.ind(At, -1), h_e)]

    def w(self, o, Ze, beta):
        for b0, b1, g, h in self.path_pieces(o, Ze):
            if b1 is None or beta <= b1:
                return [gi + (beta - b0) * hi for gi, hi in zip(g, h)]


def critical_numbers(net, plane):
    B = {Fr(0), Fr(1)}
    for o, es in plane.corners.items():
        for Ze in es:
            for b0, b1, g, h in plane.path_pieces(o, Ze):
                for (P, _), (Q, _) in itertools.combinations(net, 2):
                    dPQ = [p - q for p, q in zip(P, Q)]
                    a, b = dot(g, dPQ), dot(h, dPQ)
                    if b != 0:
                        beta = b0 - a / b
                        if beta > b0 and (b1 is None or beta < b1):
                            B.add(beta)
    return sorted(B, reverse=True)


NU = {"F": 1, "S": 0, "W": -1}


class Polygon:
    """Half-planes <w, x> >= c + (constant); stored as (w, (n1, n2), rhs) in plane coordinates."""

    def __init__(self, net, plane, M, betas=None, eps=None):
        self.net, self.plane, self.M = net, plane, M
        self.betas = betas or critical_numbers(net, plane)
        bt = self.betas
        self.k = len(bt)
        self.theta = [(bt[j] + bt[j + 1]) / 2 for j in range(self.k - 1)]
        self.eps = eps or Fr(1, 1) / (2 * (1 + bt[0]))
        self.cons = []
        self._build()

    def aff(self, Z):
        """affine function sum_{i in Z} x_i as (const, n1, n2)"""
        p = self.plane
        return (sum((p.x0[i] for i in Z), Fr(0)), sum((p.lam[i][0] for i in Z), Fr(0)),
                sum((p.lam[i][1] for i in Z), Fr(0)))

    def _build(self):
        p, N = self.plane, self.eps * self.M
        NN = mp.mpf(N.numerator) / N.denominator
        for Ze in p.E:
            self.cons.append(dict(kind="E", e=Ze, w=p.ind(Ze), a=self.aff(Ze),
                                  c=mp.exp(-self.M)))
        for o, es in p.corners.items():
            ty = p.type[o]
            nu = NU[ty]
            for Ze in es:
                w0 = p.w(o, Ze, Fr(0))
                supp = [i for i in range(p.d) if w0[i] != 0]
                sgn = 1 if ty == "F" else -1
                L = tuple(sgn * z for z in self.aff(supp))
                B = self.aff(Ze)
                # phi(beta): coefficient of B_e in <w(beta), .> on the plane
                phi = []
                for beta in self.betas:
                    ww = p.w(o, Ze, beta)
                    n1 = sum(ww[i] * p.lam[i][0] for i in range(p.d))
                    n2 = sum(ww[i] * p.lam[i][1] for i in range(p.d))
                    j = 1 if B[1] != 0 else 2
                    f = ((n1, n2)[j - 1] - L[j]) / B[j]
                    assert (n1, n2) == (L[1] + f * B[1], L[2] + f * B[2])
                    phi.append(f)
                assert all(phi[j] > phi[j + 1] for j in range(self.k - 1)) and phi[-1] == 0
                ck = mp.exp(-NN) if ty == "F" else -mp.exp(NN)
                b = [mp.exp(-(self._f(th) + nu) * NN) for th in self.theta]
                for j in range(self.k):
                    c = ck + mp.fsum(self._f(phi[i] - phi[i + 1]) * b[i] for i in range(j, self.k - 1))
                    a = tuple(L[t] + phi[j] * B[t] for t in range(3))
                    self.cons.append(dict(kind="C", o=o, e=Ze, j=j, w=p.w(o, Ze, self.betas[j]),
                                          a=a, c=c))

    @staticmethod
    def _f(q):
        return mp.mpf(q.numerator) / q.denominator

    def faces(self):
        """for every constraint the segment {equality} cap Q_M in plane coordinates (or None)"""
        out = []
        A = [(self._f(c["a"][1]), self._f(c["a"][2]), c["c"] - self._f(c["a"][0])) for c in self.cons]
        for i, (n1, n2, r) in enumerate(A):
            nn = n1 * n1 + n2 * n2
            q0 = (n1 * r / nn, n2 * r / nn)
            t = (-n2, n1)
            lo, hi, empty = -mp.inf, mp.inf, False
            for l, (m1, m2, rr) in enumerate(A):
                if l == i:
                    continue
                num = rr - m1 * q0[0] - m2 * q0[1]
                den = m1 * t[0] + m2 * t[1]
                ci, cl = self.cons[i]["a"], self.cons[l]["a"]
                if ci[1] * cl[2] - ci[2] * cl[1] == 0:      # exactly parallel
                    # keep the face if the two lines coincide (same constraint listed twice)
                    if num > abs(rr) * mp.mpf(10) ** (-mp.mp.dps // 2):
                        empty = True
                    continue
                s = num / den
                if den > 0:
                    lo = max(lo, s)
                else:
                    hi = min(hi, s)
            out.append(None if empty or lo > hi else (q0, t, lo, hi))
        return out


def sample_params(lo, hi, n=40):
    L = hi - lo
    pts = [lo, hi, (lo + hi) / 2]
    if L > 0:
        top = mp.log10(L)
        for i in range(1, n + 1):
            pts += [lo + L * mp.mpf(i) / (n + 1)]
        depth = mp.mp.dps * mp.mpf("0.6")
        for i in range(4 * n):
            s = L * mp.mpf(10) ** (-depth * (i + 1) / (4 * n))
            pts += [lo + s, hi - s]
    return pts


def margin(net, poly, eta=Fr(1, 10), verbose=False):
    """min over faces of log(helpful) - log(harmful) for the worst rates"""
    p = poly.plane
    leta = mp.log(mp.mpf(eta.numerator) / eta.denominator)
    best, where, nonempty = mp.inf, None, 0
    for con, fc in zip(poly.cons, poly.faces()):
        if fc is None:
            continue
        nonempty += 1
        q0, t, lo, hi = fc
        sp = [dot(con["w"], v) for _, v in net]
        assert any(s != 0 for s in sp)
        for s in sample_params(lo, hi):
            q = (q0[0] + s * t[0], q0[1] + s * t[1])
            X = []
            for i in range(p.d):
                xi = Polygon._f(p.x0[i]) + Polygon._f(p.lam[i][0]) * q[0] + Polygon._f(p.lam[i][1]) * q[1]
                assert xi > 0, "face point outside the positive orthant"
                X.append(mp.log(xi))
            ex = [mp.fsum(X[i] * Polygon._f(P[i]) for i in range(p.d)) for P, _ in net]
            top = max(ex[r] for r in range(len(net)) if sp[r] != 0)
            good = mp.fsum(mp.exp(ex[r] - top) * Polygon._f(sp[r]) for r in range(len(net)) if sp[r] > 0)
            bad = mp.fsum(-mp.exp(ex[r] - top) * Polygon._f(sp[r]) for r in range(len(net)) if sp[r] < 0)
            if bad == 0:
                continue
            if good == 0:
                m = -mp.inf
            else:
                m = mp.log(good) + leta - (mp.log(bad) - leta)
            if m < best:
                best, where = m, (con["kind"], con.get("o"), sorted(con["e"]), con.get("j"), con["w"])
    return best, where, nonempty


def run(name, net, x0, Ms=(40, 80, 160, 320), eta=Fr(1, 10), quiet=False):
    net = [(list(map(Fr, P)), list(map(Fr, v))) for P, v in net]
    s1, s2 = basis2([v for _, v in net])
    assert all(rank([s1, s2, v]) == 2 for _, v in net), "dim S != 2"
    endo = is_endotactic(net)
    plane = Plane(x0, s1, s2)
    betas = critical_numbers(net, plane)
    scale = 2 * (1 + betas[0])                 # M = scale * M' so that eps*M = M'
    res = []
    for Mp in Ms:
        M = scale * Mp
        mp.mp.dps = int(float(M) / 2.3 * 2) + 60
        poly = Polygon(net, plane, M, betas)
        m, where, ne = margin(net, poly, eta)
        res.append(m)
    types = "".join(sorted(plane.type.values()))
    if not quiet:
        mm = ["%.1f" % float(m) if mp.isfinite(m) else str(m) for m in res]
        print(f"{name:38s} d={plane.d} endotactic={endo} corners={types:6s} k={len(betas):2d} "
              f"beta_max={float(betas[0]):6.2f}  margins {mm}")
        sys.stdout.flush()
    return endo, res, plane, betas, where


def rx(P, Q):
    return (P, [Fr(b) - Fr(a) for a, b in zip(P, Q)])


if __name__ == "__main__":
    F = Fr
    print("worst-case margins for eps*M = 40, 80, 160, 320, eta = 1/10\n")
    # 1. two species, reversible, the full quadrant (W corner at infinity)
    run("two species, reversible", [rx([2, 0], [0, 1]), rx([0, 1], [2, 0]), rx([0, 0], [1, 1]),
                                    rx([1, 1], [0, 0])], [1, 1])
    # 2. two species, negative and fractional exponents (S-system of the 2013 paper, sqrt5 ~ 2236/1000)
    run("S-system with negative exponents", [([F(-1), F(3, 2)], [2, F(-2236, 1000)]),
                                             ([0, F(4, 5)], [-1, 0]), ([0, -2], [0, 1])], [1, 1])
    # 3. three species, bounded triangle
    run("triangle A->B->C->A", [rx([1, 0, 0], [0, 1, 0]), rx([0, 1, 0], [0, 0, 1]),
                                rx([0, 0, 1], [1, 0, 0])], [1, 1, 1])
    # 4. nonlinear on a triangle, two linkage classes, same source used twice
    run("triangle, 2 linkage classes", [rx([2, 0, 0], [0, 2, 0]), rx([0, 2, 0], [2, 0, 0]),
                                        rx([1, 0, 1], [0, 1, 1]), rx([0, 1, 1], [0, 0, 2]),
                                        rx([0, 0, 2], [1, 0, 1]), rx([0, 0, 2], [0, 1, 1]),
                                        rx([0, 1, 1], [1, 0, 1])], [1, 2, 3])
    # 5. half strip: A<->B, 0<->C, plus catalyst D and a coupled reaction
    run("half strip", [rx([1, 0, 0, 0], [0, 1, 0, 0]), rx([0, 1, 1, 0], [1, 0, 1, 0]),
                       rx([1, 0, 1, 0], [0, 1, 1, 0]), rx([0, 1, 0, 0], [1, 0, 0, 0]),
                       rx([0, 0, 0, 1], [0, 0, 1, 1]), rx([0, 0, 1, 1], [0, 0, 0, 1]),
                       rx([1, 0, 2, 0], [0, 1, 3, 0]), rx([0, 1, 3, 0], [1, 0, 2, 0])], [1, 1, 1, 1])
    # 6. wedge with four coordinates vanishing at the vertex, catalyst x5
    a, b = [1, 0, 1, 2, 0], [0, 1, 1, 1, 0]
    P0 = [0, 0, 0, 0, 1]
    pa = [x + y for x, y in zip(P0, a)]
    pb = [x + y for x, y in zip(P0, b)]
    pab = [x + y for x, y in zip(pa, b)]
    run("4 coordinates vanish at one vertex", [rx(P0, pa), rx(pa, pab), rx(pab, pb), rx(pb, P0),
                                               rx(pb, pa)], [1, 1, 2, 3, 1])
    # 7. same class, sources with negative exponents
    sh = [-2, 0, -1, F(1, 2), -3]
    run("same, shifted by negative exponents", [rx([p + s for p, s in zip(P, sh)], [q + s for q, s in zip(Q, sh)])
                                               for P, Q in [(P0, pa), (pa, pab), (pab, pb), (pb, P0), (pb, pa)]],
        [1, 1, 2, 3, 1])
