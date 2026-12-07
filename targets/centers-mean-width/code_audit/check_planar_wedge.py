"""Checks of Theorem B2 / Corollary B1' (plane), Lemma B5 (n = 2), Proposition B3 (wedges, d = 3),
and the constants of A2/A3 (D_d, gamma_d, M_d)."""
import os
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np
from scipy.spatial import ConvexHull
import mpmath as mp
from poly3_audit import Poly3

rng = np.random.default_rng(7)


# ---------- plane ----------
def poly2(P):
    h = ConvexHull(P)
    V = P[h.vertices]  # counterclockwise
    m = len(V)
    s = np.zeros(2)
    for i in range(m):
        a, b, c = V[i - 1], V[i], V[(i + 1) % m]
        u, w = a - b, c - b
        ang = np.arccos(np.clip(u @ w / np.linalg.norm(u) / np.linalg.norm(w), -1, 1))
        s += (np.pi - ang) / (2 * np.pi) * b
    A = 0.0
    c = np.zeros(2)
    L = 0.0
    cb = np.zeros(2)
    for i in range(m):
        p, q = V[i], V[(i + 1) % m]
        cr = p[0] * q[1] - q[0] * p[1]
        A += cr / 2
        c += (p + q) * cr / 6
        ln = np.linalg.norm(q - p)
        L += ln
        cb += ln * (p + q) / 2
    return V, s, c / A, cb / L, A


def planar_tests():
    print("Plane: random polygons, random directions; ratios <s-c,u>/w(u), <s-c_b,u>/w(u) (claimed < 1/2)")
    m1 = m2 = -1
    for _ in range(4000):
        n = rng.integers(3, 9)
        P = rng.normal(size=(n, 2)) * np.exp(rng.uniform(-4, 4, size=2))
        V, s, c, cb, A = poly2(P)
        for _ in range(8):
            th = rng.uniform(0, 2 * np.pi)
            u = np.array([np.cos(th), np.sin(th)])
            pr = V @ u
            w = pr.max() - pr.min()
            m1 = max(m1, (s - c) @ u / w)
            m2 = max(m2, (s - cb) @ u / w)
    print("   max ratio (s,c) = %.4f, (s,c_b) = %.4f" % (m1, m2))
    print("Plane: trapezoids T_{H,delta}, H = delta^-2 (claimed -> 1/2 from below)")
    for d in [1e-1, 1e-2, 1e-3, 1e-4]:
        H = d ** -2
        P = np.array([[0, -H], [0, H], [1, -H * (1 + d)], [1, H * (1 + d)]])
        V, s, c, cb, A = poly2(P)
        sx = 0.5 + np.arctan(H * d) / np.pi
        cx = (0.5 + d / 3) / (1 + d / 2)
        cbx = (2 * H * (1 + d) + np.sqrt(1 + H * H * d * d)) / (2 * H * (2 + d) + 2 * np.sqrt(1 + H * H * d * d))
        print("   delta=%g: s_x %.10f (formula %.10f), c_x %.10f (%.10f), c_bx %.10f (%.10f); s-c=%.6f, s-c_b=%.6f"
              % (d, s[0], sx, c[0], cx, cb[0], cbx, s[0] - c[0], s[0] - cb[0]))
    print("Corollary B1' on random polygons: s_x vs 1/2 + (1/2pi) int (arctan G' - arctan g')")
    worst = 0
    for _ in range(200):
        P = rng.normal(size=(rng.integers(3, 9), 2)) * np.exp(rng.uniform(-2, 2, size=2))
        P[:, 0] = (P[:, 0] - P[:, 0].min()) / np.ptp(P[:, 0])
        V, s, c, cb, A = poly2(P)
        # upper and lower chains
        xs = np.unique(V[:, 0])
        tot = 0.0
        for k in range(len(xs) - 1):
            tm = 0.5 * (xs[k] + xs[k + 1])
            eps = 1e-7 * (xs[k + 1] - xs[k])
            def chord(t):
                ys = []
                m = len(V)
                for i in range(m):
                    p, q = V[i], V[(i + 1) % m]
                    if (p[0] - t) * (q[0] - t) <= 0 and p[0] != q[0]:
                        ys.append(p[1] + (t - p[0]) / (q[0] - p[0]) * (q[1] - p[1]))
                return max(ys), min(ys)
            G1, g1 = chord(tm - eps)
            G2, g2 = chord(tm + eps)
            Gp, gp = (G2 - G1) / (2 * eps), (g2 - g1) / (2 * eps)
            tot += (xs[k + 1] - xs[k]) * (np.arctan(Gp) - np.arctan(gp))
        worst = max(worst, abs(0.5 + tot / (2 * np.pi) - s[0]))
    print("   max deviation: %.2e" % worst)


def minkowski_area_test():
    print("Lemma B5 (n=2): min area((1-l)K+lL) / ((1-l) area K) with max_omega w_L/w_K = 1")
    worst = 1e9
    om = np.linspace(0, np.pi, 3600, endpoint=False)
    W = np.stack([np.cos(om), np.sin(om)], 1)
    for _ in range(1500):
        K = rng.normal(size=(rng.integers(3, 8), 2)) * np.exp(rng.uniform(-2, 2, size=2))
        k = rng.integers(2, 6)
        L = rng.normal(size=(k, 2)) * np.exp(rng.uniform(-3, 3, size=2))
        wK = np.ptp(K @ W.T, axis=0)
        wL = np.ptp(L @ W.T, axis=0)
        L = L / (wL / wK).max()
        aK = ConvexHull(K).volume
        for lam in [0.1, 0.3, 0.5, 0.7, 0.9, 0.99]:
            S = ((1 - lam) * K[:, None, :] + lam * L[None, :, :]).reshape(-1, 2)
            worst = min(worst, ConvexHull(S).volume / ((1 - lam) * aK))
    print("   min ratio = %.5f (claimed >= 1)" % worst)


# ---------- wedges, d = 3 ----------
def wedge_closed(L, a, tau):
    th = np.linspace(0, 2 * np.pi, 400001)[:-1]
    g = a * np.abs(np.cos(th)) - tau * np.abs(np.sin(th))
    sx = np.mean(0.5 * (1 + g / np.sqrt(1 + g * g)))
    cx = (2 * L + a) / (6 * L + 2 * a)
    side = 2 * np.sqrt(1 + tau ** 2) * (2 * L + a)
    side_c = (L / 2 + a / 3) / (L + a / 2)
    front = 2 * np.sqrt(1 + a * a) * tau
    cbx = (side * side_c + front / 3) / (4 * L * tau + side + front)
    return sx, cx, cbx


def wedge_poly(L, a, tau):
    P = np.array([[0, sx, sz] for sx in (-L, L) for sz in (-tau, tau)] + [[1, -(L + a), 0], [1, L + a, 0]], float)
    K = Poly3(P)
    s, _ = K.steiner()
    c, _ = K.centroid()
    cb, _ = K.bcentroid()
    return s[0], c[0], cb[0]


def wedge_tests():
    print("Wedges d=3: closed forms vs exact polytope code (k small); limits 2/3 and 3/4")
    for k in [10, 100]:
        for (L, a, tau) in [(k * k, k, 1.0), (k ** 3, k * k, float(k))]:
            print("   (L,a,tau)=(%g,%g,%g): closed %s  poly %s" % (L, a, tau, np.round(wedge_closed(L, a, tau), 9),
                                                                   np.round(wedge_poly(L, a, tau), 9)))
    for k in [10, 100, 1000, 10 ** 4, 10 ** 5, 10 ** 6]:
        sx, cx, _ = wedge_closed(k * k, k, 1.0)
        sx2, _, cbx = wedge_closed(float(k) ** 3, float(k) ** 2, float(k))
        print("   k=%g: s-c = %.7f   s-c_b = %.7f" % (k, sx - cx, sx2 - cbx))


# ---------- constants ----------
def constants():
    mp.mp.dps = 30
    def F(b, n):
        l = lambda t: (1 - t) + b * t
        I = [mp.quad(lambda t: t ** j * l(t) ** (n - 2), [0, 1]) for j in range(3)]
        return I[2] / I[1] - I[1] / I[0]
    def Finf(n):  # l = t
        I = [mp.mpf(1) / (j + n - 1) for j in range(3)]
        return I[2] / I[1] - I[1] / I[0]
    def golden(f, lo, hi, it=120):
        r = (mp.sqrt(5) - 1) / 2
        a, b = mp.mpf(lo), mp.mpf(hi)
        for _ in range(it):
            c, d = b - r * (b - a), a + r * (b - a)
            if f(c) > f(d):
                b = d
            else:
                a = c
        return (a + b) / 2
    print("Constants: D_d, gamma_d, M_d = D_d/gamma_d")
    for n in [2, 3, 4, 10, 50, 100]:
        if n == 2:
            D = mp.mpf(1) / 6
        else:
            xs = [x / 20.0 for x in range(-80, 81)]
            vals = [F(mp.mpf(10) ** x, n) for x in xs]
            i = max(range(len(xs)), key=lambda j: vals[j])
            xo = golden(lambda x: F(mp.mpf(10) ** x, n), xs[max(i - 1, 0)], xs[min(i + 1, len(xs) - 1)])
            D = max(F(mp.mpf(10) ** xo, n), F(mp.mpf(0), n), Finf(n))
        g = mp.gamma(mp.mpf(n) / 2) / (mp.sqrt(mp.pi) * mp.gamma(mp.mpf(n + 1) / 2))
        print("   d=%d: D=%s gamma=%s M=%s M/sqrt(d)=%s" % (n, mp.nstr(D, 12), mp.nstr(g, 12), mp.nstr(D / g, 10),
                                                       mp.nstr(D / g / mp.sqrt(n), 8)))
    def Fexp(lam):
        I = [mp.quad(lambda t: t ** j * mp.exp(lam * t), [0, 1]) for j in range(3)]
        return I[2] / I[1] - I[1] / I[0]
    lam = golden(Fexp, -10, 5)
    print("   D_inf = %s at lambda* = %s; D_inf*sqrt(pi/2) = %s"
          % (mp.nstr(Fexp(lam), 12), mp.nstr(lam, 8), mp.nstr(Fexp(lam) * mp.sqrt(mp.pi / 2), 10)))
    print("   D_3 exact 1-sqrt(2/3) = %s; M_3 = 2-(2/3)sqrt6 = %s; pi/12 = %s"
          % (mp.nstr(1 - mp.sqrt(mp.mpf(2) / 3), 15), mp.nstr(2 - 2 * mp.sqrt(6) / 3, 12), mp.nstr(mp.pi / 12, 10)))


if __name__ == "__main__":
    import sys
    if "constants" in sys.argv:
        constants()
    else:
        planar_tests()
        minkowski_area_test()
        wedge_tests()
        constants()
