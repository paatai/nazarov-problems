"""Numerical evidence for the paper "The Steiner point, the centroid and the boundary centroid
of a convex body: sharp width bounds" (Section 8).  Evidence only; nothing in the paper depends on it.

Run:  OMP_NUM_THREADS=1 python3 numerics.py [seed]      (single-threaded, about one minute)

Parts
  1. The constants D_d (and the limit of the weight e^{ct}), gamma_d and D_d/gamma_d.
  2. The wedges W_n and V_n in R^3: closed forms (30 digits) and a check against the polytope code.
  3. Random polygons: Corollary 3.2, Proposition 3.4, Proposition 4.3 and b_1 >= T/2 (Theorem 1.2(i)).
  4. Random polytopes in R^3: Theorem 3.1 against the vertex formula, Propositions 3.4 and 4.3.
  5. Problem 6.4 in R^3: random bodies with T = 1 and a local search over prismatoids.
"""
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
import mpmath as mp
from scipy.optimize import minimize, minimize_scalar
from scipy.spatial import ConvexHull
from scipy.special import gammaln

GLX, GLW = np.polynomial.legendre.leggauss(400)
GLX, GLW = 0.5 * (GLX + 1.0), 0.5 * GLW  # nodes and weights on [0, 1]


# ---------------------------------------------------------------- 1. constants
def f_weight(w):
    i0, i1, i2 = (np.sum(GLW * GLX ** j * w) for j in range(3))
    return i2 / i1 - i1 / i0


def D(d):
    """max over lambda in [0,1] of f_d(l_lambda), l_lambda(t) = (1-lam)(1-t) + lam t."""
    f = lambda lam: -f_weight(((1 - lam) * (1 - GLX) + lam * GLX) ** (d - 2))
    grid = np.linspace(0, 1, 2001)
    k = int(np.argmin([f(g) for g in grid]))
    lo, hi = grid[max(k - 1, 0)], grid[min(k + 1, len(grid) - 1)]
    r = minimize_scalar(f, bounds=(lo, hi), method="bounded", options={"xatol": 1e-13})
    return -r.fun, r.x


def D_limit():
    f = lambda c: -f_weight(np.exp(c * GLX - max(c, 0.0)))
    r = minimize_scalar(f, bounds=(-60, 60), method="bounded", options={"xatol": 1e-12})
    return -r.fun, r.x


def gamma_d(d):
    return float(np.exp(gammaln(d / 2) - gammaln((d + 1) / 2)) / np.sqrt(np.pi))


# ---------------------------------------------------------------- polytopes in R^3
def normalize(P):
    P = np.asarray(P, float)
    lo, hi = P[:, 0].min(), P[:, 0].max()
    Q = (P - np.array([lo] + [0.0] * (P.shape[1] - 1))) / (hi - lo)
    return Q


class Poly3:
    def __init__(self, P):
        self.P = np.asarray(P, float)
        self.h = ConvexHull(self.P)
        self.simp = self.h.simplices
        self.eq = self.h.equations
        E = set()
        for tri in self.simp:
            for i in range(3):
                a, b = tri[i], tri[(i + 1) % 3]
                E.add((min(a, b), max(a, b)))
        self.edges = sorted(E)

    def steiner(self):
        """Vertex formula: s = sum_v sigma(N(P,v)) v, normal cones from the incident facet normals."""
        inc = {}
        for f, tri in enumerate(self.simp):
            for v in tri:
                inc.setdefault(v, []).append(self.eq[f, :3] / np.linalg.norm(self.eq[f, :3]))
        s, tot = np.zeros(3), 0.0
        for v, ns in inc.items():
            U = []
            for n in ns:
                if not any(np.dot(n, u) > 1 - 1e-12 for u in U):
                    U.append(n)
            U = np.array(U)
            m = U.sum(0)
            m /= np.linalg.norm(m)
            a = np.cross(m, [1.0, 0, 0]) if abs(m[0]) < 0.9 else np.cross(m, [0, 1.0, 0])
            a /= np.linalg.norm(a)
            b = np.cross(m, a)
            U = U[np.argsort(np.arctan2(U @ b, U @ a))]
            om = 0.0
            for i in range(1, len(U) - 1):
                x, y = U[i], U[i + 1]
                om += 2 * np.arctan2(abs(np.dot(U[0], np.cross(x, y))), 1 + U[0] @ x + x @ y + y @ U[0])
            s += om / (4 * np.pi) * self.P[v]
            tot += om / (4 * np.pi)
        return s, tot

    def centroid(self):
        p0 = self.P[self.h.vertices].mean(0)
        vol, c = 0.0, np.zeros(3)
        for tri in self.simp:
            a, b, e = self.P[tri]
            v = abs(np.dot(a - p0, np.cross(b - p0, e - p0))) / 6
            vol += v
            c += v * (a + b + e + p0) / 4
        return c / vol

    def bcentroid(self):
        A, c = 0.0, np.zeros(3)
        for tri in self.simp:
            a, b, e = self.P[tri]
            ar = 0.5 * np.linalg.norm(np.cross(b - a, e - a))
            A += ar
            c += ar * (a + b + e) / 3
        return c / A

    def levels(self):
        return np.unique(np.round(self.P[self.h.vertices, 0], 12))

    def section(self, t, vel=False):
        out, vv = [], []
        for i, j in self.edges:
            a, b = self.P[i], self.P[j]
            if a[0] > b[0]:
                a, b = b, a
            if b[0] - a[0] > 1e-14 and a[0] - 1e-12 <= t <= b[0] + 1e-12:
                lam = (t - a[0]) / (b[0] - a[0])
                out.append((a + lam * (b - a))[1:])
                vv.append((b - a)[1:] / (b[0] - a[0]))
        for v in self.h.vertices:
            if abs(self.P[v, 0] - t) < 1e-12:
                out.append(self.P[v, 1:])
                vv.append([np.nan, np.nan])
        return (np.array(out), np.array(vv)) if vel else np.array(out)

    def rhs_section_formula(self):
        """Right-hand side of Theorem 3.1 (d = 3), slab by slab, arc integrals in closed form."""
        lev = self.levels()
        tot = 0.0
        for k in range(len(lev) - 1):
            t0, t1 = lev[k], lev[k + 1]
            Q, V = self.section(0.5 * (t0 + t1), vel=True)
            ok = ~np.isnan(V[:, 0])
            Q, V = Q[ok], V[ok]
            idx = ConvexHull(Q).vertices
            m = len(idx)
            integ = 0.0
            for r in range(m):
                p, c, n = Q[idx[r - 1]], Q[idx[r]], Q[idx[(r + 1) % m]]
                ea, eb = c - p, n - c
                tha, thb = np.arctan2(-ea[0], ea[1]), np.arctan2(-eb[0], eb[1])
                while thb < tha:
                    thb += 2 * np.pi
                v = V[idx[r]]
                rr = np.hypot(v[0], v[1])
                thv = np.arctan2(v[1], v[0])
                q = rr / np.sqrt(1 + rr * rr)
                F = lambda th: th / 2 + np.arcsin(np.clip(q * np.sin(th - thv), -1, 1)) / 2
                integ += (F(thb) - F(tha)) / (2 * np.pi)
            tot += (t1 - t0) * integ
        return tot

    def peak_times(self, rtol=1e-10):
        """T and T^+ for e_1: the widths are linear in t on each slab between vertex levels."""
        lev = self.levels()
        secs = [self.section(t) for t in lev]
        scale = max(np.ptp(S[:, 0]) + np.ptp(S[:, 1]) for S in secs)
        T = Tp = 0.0
        for k in range(len(lev) - 1):
            g = max_width_increase(secs[k + 1], secs[k])
            if g > rtol * scale:
                T = lev[k + 1]
            if g >= -rtol * scale:
                Tp = lev[k + 1]
        return T, Tp


def width(Q, th):
    pr = Q @ np.vstack([np.cos(th), np.sin(th)])
    return pr.max(0) - pr.min(0)


def breakpoints(Q):
    if len(Q) < 3 or np.linalg.matrix_rank(Q - Q.mean(0), tol=1e-12) < 2:
        d = Q.max(0) - Q.min(0) if len(Q) > 1 else np.array([1.0, 0.0])
        a = np.arctan2(d[1], d[0]) + np.pi / 2
        return np.array([a, a + np.pi])
    H = ConvexHull(Q)
    eqs = H.equations[:, :2]
    a = np.arctan2(eqs[:, 1], eqs[:, 0])
    return np.concatenate([a, a + np.pi])


def max_width_increase(Q1, Q0):
    """Exact max over directions of w_{Q1} - w_{Q0} (polygons, segments or points)."""
    b = np.sort(np.mod(np.concatenate([breakpoints(Q1), breakpoints(Q0)]), 2 * np.pi))
    b = np.concatenate([b, [b[0] + 2 * np.pi]])
    mids = 0.5 * (b[:-1] + b[1:])
    cand = [b[:-1]]
    for th in mids:
        u = np.array([np.cos(th), np.sin(th)])
        p1, p0 = Q1 @ u, Q0 @ u
        v = (Q1[np.argmax(p1)] - Q1[np.argmin(p1)]) - (Q0[np.argmax(p0)] - Q0[np.argmin(p0)])
        if np.linalg.norm(v) > 0:
            cand.append([np.arctan2(v[1], v[0])])
    th = np.concatenate(cand)
    return float(np.max(width(Q1, th) - width(Q0, th)))


def random_rotation(rng):
    q, r = np.linalg.qr(rng.normal(size=(3, 3)))
    return q * np.sign(np.diag(r))


# ---------------------------------------------------------------- 2. wedges
def wedges():
    mp.mp.dps = 30
    rows = []
    for k in range(1, 7):
        n = mp.mpf(10) ** k
        R = mp.sqrt(2 + n * n)
        sW = mp.mpf(1) / 2 + (mp.asin(n / R) - mp.asin(1 / R)) / mp.pi
        cW = (2 * n + 1) / (6 * n + 2)
        R2 = mp.sqrt(1 + n * n + n ** 4)
        sV = mp.mpf(1) / 2 + (mp.asin(n * n / R2) - mp.asin(n / R2)) / mp.pi
        num = 2 * mp.sqrt(1 + n * n) * (n ** 3 + 2 * n * n / 3) + 2 * n * mp.sqrt(1 + n ** 4) / 3
        den = 4 * n ** 4 + 2 * mp.sqrt(1 + n * n) * (2 * n ** 3 + n * n) + 2 * n * mp.sqrt(1 + n ** 4)
        bV = num / den
        rows.append((k, sW, cW, sW - cW, sV, bV, sV - bV))
    return rows


def wedge_polytopes(n):
    W = [(0, s1, s2 * n * n) for s1 in (-1, 1) for s2 in (-1, 1)] + [(1, 0, s * (n * n + n)) for s in (-1, 1)]
    V = [(0, s1 * n, s2 * n ** 3) for s1 in (-1, 1) for s2 in (-1, 1)] + [(1, 0, s * (n ** 3 + n * n)) for s in (-1, 1)]
    return np.array(W, float), np.array(V, float)


def wedge_closed(n):
    R = np.sqrt(2 + n * n)
    sW = 0.5 + (np.arcsin(n / R) - np.arcsin(1 / R)) / np.pi
    R2 = np.sqrt(1 + n * n + n ** 4)
    sV = 0.5 + (np.arcsin(n * n / R2) - np.arcsin(n / R2)) / np.pi
    num = 2 * np.sqrt(1 + n * n) * (n ** 3 + 2 * n * n / 3) + 2 * n * np.sqrt(1 + n ** 4) / 3
    den = 4 * n ** 4 + 2 * np.sqrt(1 + n * n) * (2 * n ** 3 + n * n) + 2 * n * np.sqrt(1 + n ** 4)
    return sW, (2 * n + 1) / (6 * n + 2), sV, num / den


# ---------------------------------------------------------------- 3. polygons
def polygon_quantities(P):
    P = normalize(P)
    H = ConvexHull(P)
    V = P[H.vertices]  # counterclockwise
    m = len(V)
    s = np.zeros(2)
    for i in range(m):
        ea, eb = V[i] - V[i - 1], V[(i + 1) % m] - V[i]
        ext = np.arctan2(ea[0] * eb[1] - ea[1] * eb[0], ea @ eb)
        s += ext / (2 * np.pi) * V[i]
    A = 0.5 * np.sum(V[:, 0] * np.roll(V[:, 1], -1) - np.roll(V[:, 0], -1) * V[:, 1])
    cx = np.sum((V[:, 0] + np.roll(V[:, 0], -1)) * (V[:, 0] * np.roll(V[:, 1], -1) - np.roll(V[:, 0], -1) * V[:, 1])) / (6 * A)
    L = np.linalg.norm(np.roll(V, -1, 0) - V, axis=1)
    bx = np.sum(L * 0.5 * (V[:, 0] + np.roll(V[:, 0], -1))) / L.sum()
    lev = np.unique(np.round(V[:, 0], 12))

    def chord(t):
        ys = []
        for i in range(m):
            a, b = V[i], V[(i + 1) % m]
            if (a[0] - t) * (b[0] - t) <= 0 and abs(b[0] - a[0]) > 1e-14:
                ys.append(a[1] + (t - a[0]) / (b[0] - a[0]) * (b[1] - a[1]))
            elif abs(a[0] - t) < 1e-12:
                ys.append(a[1])
        return min(ys), max(ys)

    secs = [chord(t) for t in lev]
    f = np.array([u - l for l, u in secs])
    T = 0.0
    rhs = 0.5
    for k in range(len(lev) - 1):
        if f[k + 1] > f[k] + 1e-10 * f.max():
            T = lev[k + 1]
        dt = lev[k + 1] - lev[k]
        Gp = (secs[k + 1][1] - secs[k][1]) / dt
        gp = (secs[k + 1][0] - secs[k][0]) / dt
        rhs += dt * (np.arctan(Gp) - np.arctan(gp)) / (2 * np.pi)
    return s[0], cx, bx, T, rhs


def random_multiscale(rng, npts, dim):
    X = rng.normal(size=(npts, dim)) * np.exp(rng.uniform(-3, 3, size=dim))
    if dim == 3:
        X = X @ random_rotation(rng).T
    else:
        a = rng.uniform(0, 2 * np.pi)
        X = X @ np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]]).T
    return X


# ---------------------------------------------------------------- 5. Problem 6.4
def prismatoid(params):
    """conv(R0 x {0} u R1 x {1}); R_i rectangles with log half-sides and rotation angles; R1 offset."""
    a0, b0, a1, b1, th0, th1, ox, oy = params
    def rect(a, b, th):
        c, s = np.cos(th), np.sin(th)
        pts = np.array([[x, y] for x in (-np.exp(a), np.exp(a)) for y in (-np.exp(b), np.exp(b))])
        return pts @ np.array([[c, -s], [s, c]]).T
    R0, R1 = rect(a0, b0, th0), rect(a1, b1, th1) + np.array([ox, oy])
    return np.vstack([np.hstack([np.zeros((4, 1)), R0]), np.hstack([np.ones((4, 1)), R1])])


def mlb_objective(params):
    try:
        K = Poly3(prismatoid(params))
        if max_width_increase(K.section(1.0), K.section(0.0)) <= 1e-9:
            return 1.0  # T < 1: outside the hypothesis of Problem 6.4
        return K.bcentroid()[0]
    except Exception:
        return 1.0


def main(seed=2026):
    rng = np.random.default_rng(seed)
    out = []
    pr = lambda *a: (print(*a), out.append(" ".join(str(x) for x in a)))

    pr("== 1. constants ==")
    for d in (2, 3, 4, 5, 6, 10, 20, 50, 100, 200):
        Dd, lam = D(d)
        pr("d=%3d  D_d=%.9f  (lambda*=%.6f)  gamma_d=%.9f  D_d/gamma_d=%.7f  D_d/(gamma_d sqrt d)=%.6f"
           % (d, Dd, lam, gamma_d(d), Dd / gamma_d(d), Dd / gamma_d(d) / np.sqrt(d)))
    pr("closed forms: 1-sqrt(2/3)=%.9f  2-2sqrt(2/3)=%.9f  pi/12=%.9f  5/3-sqrt(2/3)=%.9f"
       % (1 - np.sqrt(2 / 3), 2 - 2 * np.sqrt(2 / 3), np.pi / 12, 5 / 3 - np.sqrt(2 / 3)))
    Dinf, c = D_limit()
    pr("weight e^{ct}: max_c f = %.9f at c=%.5f;  sqrt(pi/2)*max = %.7f" % (Dinf, c, np.sqrt(np.pi / 2) * Dinf))

    pr("== 2. wedges in R^3 (closed forms, 30 digits) ==")
    for k, sW, cW, dW, sV, bV, dV in wedges():
        pr("n=1e%d  s(W)=%s c(W)=%s s-c=%s | s(V)=%s b(V)=%s s-b=%s"
           % (k, mp.nstr(sW, 10), mp.nstr(cW, 10), mp.nstr(dW, 8), mp.nstr(sV, 10), mp.nstr(bV, 10), mp.nstr(dV, 8)))
    err = 0.0
    for n in (1, 2, 3, 5, 10, 30):
        PW, PV = wedge_polytopes(n)
        KW, KV = Poly3(PW), Poly3(PV)
        sW, cW, sV, bV = wedge_closed(n)
        err = max(err, abs(KW.steiner()[0][0] - sW), abs(KW.centroid()[0] - cW), abs(KV.steiner()[0][0] - sV),
                  abs(KV.bcentroid()[0] - bV), abs(KW.rhs_section_formula() - sW), abs(KV.rhs_section_formula() - sV))
    pr("closed forms vs polytope code (vertex formula, Theorem 3.1, centroids), n in {1,2,3,5,10,30}: max error %.2e" % err)

    pr("== 3. random polygons ==")
    N2 = 3000
    m_rhs = m_s = m_c = m_b = 1.0
    m_rhs = 0.0
    mx_sc = mx_sb = 0.0
    for _ in range(N2):
        X = random_multiscale(rng, int(rng.integers(3, 12)), 2)
        s1, c1, b1, T, rhs = polygon_quantities(X)
        m_rhs = max(m_rhs, abs(rhs - s1))
        m_s, m_c, m_b = min(m_s, (1 + T) / 2 - s1), min(m_c, c1 - T / 2), min(m_b, b1 - T / 2)
        mx_sc, mx_sb = max(mx_sc, s1 - c1), max(mx_sb, s1 - b1)
    pr("%d polygons: max|Cor 3.2 - vertex formula|=%.1e  min((1+T)/2-s1)=%.4f  min(c1-T/2)=%.4f  min(b1-T/2)=%.4f"
       "  max(s1-c1)=%.4f  max(s1-b1)=%.4f" % (N2, m_rhs, m_s, m_c, m_b, mx_sc, mx_sb))

    pr("== 4. random polytopes in R^3 ==")
    N3 = 400
    e_rhs = e_tot = 0.0
    m_s = m_c = m_c2 = 1.0
    mx_sc = 0.0
    Ts = []
    for _ in range(N3):
        X = random_multiscale(rng, int(rng.integers(5, 13)), 3)
        K = Poly3(normalize(X))
        s, tot = K.steiner()
        c = K.centroid()
        T, Tp = K.peak_times()
        rhs = K.rhs_section_formula()
        e_rhs, e_tot = max(e_rhs, abs(rhs - s[0])), max(e_tot, abs(tot - 1))
        m_s, m_c, m_c2 = min(m_s, (1 + T) / 2 - s[0]), min(m_c, c[0] - Tp / 3), min(m_c2, c[0] - 0.25)
        mx_sc = max(mx_sc, s[0] - c[0])
        Ts.append(T)
    pr("%d polytopes: max|Thm 3.1 - vertex formula|=%.1e (sum of normal-cone measures - 1: %.1e)"
       % (N3, e_rhs, e_tot))
    pr("   min((1+T)/2-s1)=%.4f  min(c1-T+/3)=%.4f  max(s1-c1)=%.4f  (T ranges over [%.3f, %.3f])"
       % (m_s, m_c, mx_sc, min(Ts), max(Ts)))

    pr("== 5. Problem 6.4 in R^3 (bodies with T = 1) ==")
    nb, mb = 0, 1.0
    for _ in range(1500):
        kind = rng.integers(3)
        if kind == 0:   # prismatoid of two random polygons/segments
            P0 = random_multiscale(rng, int(rng.integers(2, 7)), 2)
            P1 = random_multiscale(rng, int(rng.integers(2, 7)), 2)
            X = np.vstack([np.hstack([np.zeros((len(P0), 1)), P0]), np.hstack([np.ones((len(P1), 1)), P1])])
        else:           # several levels, top level with at least two points
            m = int(rng.integers(5, 12))
            t = np.concatenate([[0.0], rng.uniform(0, 1, m - 3), [1.0, 1.0]])
            Y = random_multiscale(rng, m, 2)
            X = np.hstack([t[:, None], Y])
        try:
            K = Poly3(normalize(X))
            T, _ = K.peak_times()
        except Exception:
            continue
        if T == 1.0:
            nb += 1
            mb = min(mb, K.bcentroid()[0])
    pr("random bodies with T=1: %d, min b1 = %.4f (Problem 6.4 asks b1 >= 1/4)" % (nb, mb))
    best = 1.0
    for _ in range(12):
        x0 = np.concatenate([rng.uniform(-3, 3, 4), rng.uniform(0, np.pi, 2), rng.normal(size=2)])
        r = minimize(mlb_objective, x0, method="Nelder-Mead", options={"maxiter": 3000, "xatol": 1e-8, "fatol": 1e-10})
        best = min(best, r.fun)
    pr("local search over prismatoids of two rectangles with T=1: min b1 = %.6f" % best)
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "numerics_output.txt"), "w") as fh:
        fh.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 2026)
