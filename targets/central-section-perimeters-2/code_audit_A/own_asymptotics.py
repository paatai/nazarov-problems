"""Own check of Sections 6-9 of constructor_A.md (evidence only).

Mode 4 equation for the profile G (surface rho G(z/rho) = 1), written with v = P sin(phi):
    int_0^{pi/2} k_G(P^2 cos^2 phi; P sin phi) cos(4 phi) a(P sin phi) dphi = 0  for all P,
    k_G(r;v) = (N + r G'') / (G^2 + r (N^2 + G'^2))^{3/2},  N = G - v G'.
a is represented by Legendre polynomials on geometric panels, the equation is solved by collocation and least squares with
given data a(0) = al0, a''(0)/2 = al1.

(A) infinite cylinder G = 1: integrals m of the two basic solutions, decay, the solution A_* with integral 0, its sign change,
    int v^2 A_* (the value -8/pi^2 follows from the differential equation (6.7)).
(B) Lemma 8.1: the two orthogonality relations for a spherical end, tested with arbitrary functions a.
(C) Lemma 9.2: c^2 D_i for long bodies with exact spherical ends against the limit I_{2i} L(A) + I_{2i+2} m(A).
"""
import numpy as np
from numpy.polynomial import legendre as Lg

GX, GW = Lg.leggauss(40)


def panels(edges, n=40):
    x, w = Lg.leggauss(n)
    e = np.asarray(edges, float)
    X = ((e[:-1] + e[1:]) / 2)[:, None] + ((e[1:] - e[:-1]) / 2)[:, None] * x
    W = ((e[1:] - e[:-1]) / 2)[:, None] * w
    return X.ravel(), W.ravel()


class Pw:
    """piecewise Legendre expansions on panels"""
    def __init__(self, edges, deg):
        self.e = np.asarray(edges, float)
        self.deg = deg
        self.n = (len(edges) - 1) * (deg + 1)

    def matrix(self, v):
        v = np.atleast_1d(v)
        i = np.clip(np.searchsorted(self.e, v, side='right') - 1, 0, len(self.e) - 2)
        s = 2 * (v - self.e[i]) / (self.e[i + 1] - self.e[i]) - 1
        V = Lg.legvander(s, self.deg)
        M = np.zeros((len(v), self.n))
        for k in range(self.deg + 1):
            M[np.arange(len(v)), i * (self.deg + 1) + k] = V[:, k]
        return M

    def second_at_zero(self):
        h = self.e[1] - self.e[0]
        r = np.zeros(self.n)
        for k in range(self.deg + 1):
            c = np.zeros(k + 1); c[k] = 1
            r[k] = Lg.legval(-1.0, Lg.legder(c, 2)) * (2 / h) ** 2 if k >= 2 else 0
        return r

    def first_at_zero(self):
        h = self.e[1] - self.e[0]
        r = np.zeros(self.n)
        for k in range(1, self.deg + 1):
            c = np.zeros(k + 1); c[k] = 1
            r[k] = Lg.legval(-1.0, Lg.legder(c, 1)) * (2 / h)
        return r


def kG(prof, r, v):
    G, G1, G2 = prof(v)
    N = G - v * G1
    return (N + r * G2) / (G * G + r * (N * N + G1 * G1)) ** 1.5


def solve(prof, edges, deg=11, ncol=18):
    """solutions with data (1,0) and (0,1): returns Pw and coefficient matrix (n,2)"""
    pw = Pw(edges, deg)
    x, _ = Lg.leggauss(ncol)
    rows, rhs = [], []
    for i in range(len(edges) - 1):
        for s in x:
            P = (edges[i] + edges[i + 1]) / 2 + (edges[i + 1] - edges[i]) / 2 * s
            # break points of phi: panels of v, and refinement near phi = pi/2 on the scale 1/P
            br = [0.0] + [np.arcsin(b / P) for b in edges[1:] if b < P]
            g = np.pi / 2 - np.geomspace(min(0.5, 0.5 / P), 1.2, 8)
            br = np.unique(np.r_[br, g[g > 0], np.pi / 2])
            br = br[np.r_[True, np.diff(br) > 1e-13]]
            ph, w = panels(br, 14)
            v = P * np.sin(ph)
            ker = kG(prof, (P * np.cos(ph)) ** 2, v) * np.cos(4 * ph) * w
            r = ker @ pw.matrix(v)
            rows.append(r * (1 + P ** 2)); rhs.append([0.0, 0.0])
    A = np.array(rows)
    A /= np.abs(A).max(axis=1)[:, None]
    big = 1e4
    C = [pw.matrix(0.0)[0], pw.second_at_zero() / 2, pw.first_at_zero()]
    B = [[1.0, 0.0], [0.0, 1.0], [0.0, 0.0]]
    for b in edges[1:-1]:                        # continuity of a and a'
        h = 1e-9 * b
        C.append(pw.matrix(b - 1e-12 * b)[0] - pw.matrix(b)[0]); B.append([0.0, 0.0])
    A = np.vstack([A, big * np.array(C)]); R = np.vstack([np.array(rhs), big * np.array(B)])
    sol, *_ = np.linalg.lstsq(A, R, rcond=1e-15)
    return pw, sol, np.abs(A @ sol - R).max()


def part_A():
    one = lambda v: (np.ones_like(v), np.zeros_like(v), np.zeros_like(v))
    for top in (64, 256):
        edges = np.r_[0, 0.5, 1, 1.5, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128, 192, 256]
        edges = edges[edges <= top]
        pw, S, res = solve(one, edges)
        V, W = panels(edges, 20)
        a = pw.matrix(V) @ S
        m = W @ a
        As = m[1] * a[:, 0] - m[0] * a[:, 1]
        i = np.where(np.sign(As[1:]) != np.sign(As[:-1]))[0]
        dec = [np.abs(pw.matrix(x) @ S).max() * x ** 3 for x in (10, 20, 40, 60)]
        print(f"(A) [0,{top}] residual {res:.1e}: m(A_10) = {m[0]:.5f}, m(A_01) = {m[1]:.5f}; A_*(0) = {m[1]:.4f}, sign changes at "
              f"{[round(float(V[k]), 2) for k in i if abs(As[k]) > 1e-6]}, int v^2 A_* = {(W * V ** 2) @ As:.4f} (-8/pi^2 = {-8 / np.pi ** 2:.4f}), "
              f"v^3 max|a| at v=10,20,40,60: {[round(float(d), 2) for d in dec]}")
    return pw, S


# ------------------------------------------------------------ bodies with spherical ends
class Body:
    def __init__(self, c, w, Z=3.0):
        self.c, self.Z = c, Z
        V, W = panels(np.linspace(0, Z, 7), 40)
        self.psi = lambda v: np.where(v < Z, np.maximum(1 - (v / Z) ** 2, 0) ** 8 * ((1 - w) + w * v ** 2), 0.0)
        self.p0, self.p1 = W @ self.psi(V), W @ (V * self.psi(V))
        # tabulated moments int_0^v psi, int_0^v s psi by Legendre antiderivatives
        self.grid = np.linspace(0, Z, 13)
        self.tab = []
        A = B = 0.0
        x = Lg.leggauss(30)[0]
        for lo, hi in zip(self.grid[:-1], self.grid[1:]):
            t = (lo + hi) / 2 + (hi - lo) / 2 * x
            c0 = Lg.legint(Lg.legfit(x, self.psi(t), 29), lbnd=-1) * (hi - lo) / 2
            c1 = Lg.legint(Lg.legfit(x, t * self.psi(t), 29), lbnd=-1) * (hi - lo) / 2
            self.tab.append((c0, c1, A, B)); A += Lg.legval(1.0, c0); B += Lg.legval(1.0, c1)
        nu, th = 1 - self.p1 / c ** 2, self.p0 / c ** 2
        self.nu, self.th = nu, th
        s = np.hypot(nu, th)
        self.R = (1 - th * c) / s
        self.vc = (c + self.R * th / s) / (self.R * nu / s)
        self.B = np.sqrt((c / self.R) ** 2 - 1)

    def moments(self, v):
        a0, a1 = np.full(v.shape, self.p0), np.full(v.shape, self.p1)
        for (lo, hi), (c0, c1, A, B) in zip(zip(self.grid[:-1], self.grid[1:]), self.tab):
            k = (v >= lo) & (v < hi)
            s = 2 * (v[k] - lo) / (hi - lo) - 1
            a0[k], a1[k] = A + Lg.legval(s, c0), B + Lg.legval(s, c1)
        return a0, a1

    def side(self, v):
        """G, G', G'' for v < vc"""
        v = np.asarray(v, float)
        a0, a1 = self.moments(v)
        c2 = self.c ** -2
        return 1 + c2 * (v * a0 - a1), c2 * a0, c2 * self.psi(v)

    def cap(self, v):
        """G, G', G'' for v > vc: sphere rho^2 + (z-c)^2 = R^2 at rho = 1/G, z = v/G"""
        c, R = self.c, self.R
        q = c * c - R * R
        # (1 + v^2)/G^2 - 2 c v/G + q = 0; outer point: 1/G = (c v + disc)/(1+v^2), that is G = (c v - disc)/q
        disc = np.sqrt(R * R * v * v - q)
        G = (1 + v * v) / (c * v + disc)
        d1 = R * R * v / disc
        d2 = R * R * (-q) / disc ** 3
        return G, (c - d1) / q, -d2 / q


def part_B():
    b = Body(9.0, 0.5)
    print(f"(B) c = 9: R_c = {b.R:.5f}, v_c = {b.vc:.5f}, B = {b.B:.5f}; continuity of G, G' at v_c: "
          f"{[float((x - y)[0]) for x, y in zip(b.side(np.array([b.vc]))[:2], b.cap(np.array([b.vc]))[:2])]}")
    for vs in (b.vc, b.vc + 1.5):
        fun = (("exp(-(v-v#)/3)", lambda v: np.exp(-(v - vs) / 3)), ("cos(v)exp(-(v-v#)/5)", lambda v: np.cos(v) * np.exp(-(v - vs) / 5)),
               ("1+v", lambda v: 1 + v), ("1/(v-9)", lambda v: 1 / (v - 9)))
        for name, a in fun:
            top = b.B / vs
            x, wx = panels(np.unique(np.r_[0, top * np.geomspace(1e-7, 0.5, 30), top * (1 - np.geomspace(0.5, 1e-9, 26)), top]), 12)
            T = np.zeros_like(x)
            for i, xx in enumerate(x):
                P = b.B / xx
                f0 = np.arcsin(min(1.0, vs / P))
                br = [f0] + [np.arcsin(v / P) for v in vs + np.r_[np.arange(0.5, 30, 1.0), np.geomspace(30, 1e10, 60)] if v < 0.8 * P]
                br = np.unique(np.r_[br, np.pi / 2 - (np.pi / 2 - br[-1]) * np.r_[np.geomspace(1, 1e-3, 8)[1:] , 0]])
                ph, w = panels(br, 12)
                v = P * np.sin(ph)
                T[i] = (1 + P * P) * np.sum(w * kG(b.cap, (P * np.cos(ph)) ** 2, v) * np.cos(4 * ph) * a(v))
            wi = [x ** (2 * i) * np.sqrt(1 - x * x) * b.B ** 2 / (x * x + b.B ** 2) for i in range(3)]
            print(f"     v_# = {vs:.3f}, a = {name}: relations i=0,1,2 relative to the absolute integral: "
                  + " ".join(f"{(wx * w * T).sum() / (wx * w * np.abs(T)).sum():+.1e}" for w in wi), flush=True)


def part_C(pw0, S0):
    I = {0: np.pi / 4, 2: np.pi / 16, 4: np.pi / 32}
    V, W = panels(pw0.e, 20)
    A = pw0.matrix(V) @ S0
    for w in (0.0, 0.5, 1.0):
        lim = None
        for c in (10.0, 20.0, 40.0, 80.0):
            b = Body(c, w)
            if lim is None:
                m, L = W @ A, (W * b.psi(V)) @ A
                lim = np.array([I[0] * L + I[2] * m, I[2] * L + I[4] * m])
            ed = [0, 0.5, 1, 1.5, 2, 2.5, 3]
            while ed[-1] * 1.4 < b.vc:
                ed.append(ed[-1] * 1.4)
            ed = np.r_[ed[:-1] if b.vc / ed[-1] < 1.15 else ed, b.vc]
            pw, S, res = solve(b.side, ed)
            x, wx = panels(np.r_[0, (b.B / b.vc) * (1 - np.geomspace(1, 1e-8, 26))[1:], b.B / b.vc], 12)
            Lam = np.zeros((len(x), 2))
            for i, xx in enumerate(x):
                P = b.B / xx
                br = [0.0] + [np.arcsin(min(1.0, e / P)) for e in ed[1:]]
                last = br[-1]
                if last > 0.7:
                    g = last - np.geomspace(1e-9 + (np.pi / 2 - last) * 0.3, last * 0.8, 14)
                    br = np.unique(np.r_[br, g])
                ph, wp = panels(np.unique(br), 10)
                v = P * np.sin(ph)
                Lam[i] = (1 + P * P) * (wp * kG(b.side, (P * np.cos(ph)) ** 2, v) * np.cos(4 * ph)) @ (pw.matrix(v) @ S)
            D = np.array([[(wx * x ** (2 * i) * np.sqrt(1 - x * x) * b.B ** 2 / (x * x + b.B ** 2)) @ Lam[:, k] for k in (0, 1)] for i in (0, 1)])
            print(f"(C) w={w} c={c:4.0f}: c^2 D = {np.round(c * c * D, 4).tolist()}  c^4 det = {c ** 4 * np.linalg.det(D):+.5f}   residual {res:.0e}")
        print(f"        limit of Lemma 9.2: {np.round(lim, 4).tolist()}  det = {np.linalg.det(lim):+.5f} = (pi^2/256)*{np.linalg.det(lim) * 256 / np.pi ** 2:+.4f}")


if __name__ == "__main__":
    pw, S = part_A()
    part_B()
    part_C(pw, S)
