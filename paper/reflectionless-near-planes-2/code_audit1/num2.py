# Curated by Paata Ivanisvili
# N045K2, paper audit 1: independent numerical test of (4.4), (4.5), (5.3), (5.5) and (5.8).
# Toy case k = 1, 0 < s < 1 (measures on R^k that depend only on x_1 reduce to it: s -> s-(k-1)).
# The identities are the same: a = s-1, alpha = 2-s in (1,2), kernel -|x|^{1-s} (sign: (1-s) < 0 replaced),
# U = -sum w_p |X-p|^{1-s} (renormalized), -div(|y|^a grad U) = c0 lambda, c0 > 0.
# Measure: 2R-periodic, atoms of weight 1 at +-h/2 and of weight w at R (mod 2R);
# h is chosen such that the force vanishes at every atom.  V is NOT constant on the support.
import numpy as np
from scipy.special import zeta, gamma
from scipy.optimize import brentq

def setup(s, Rr, w):
    """force on the atom at h/2: kernel sign(x)|x|^{-s}, renormalized sums = Hurwitz zeta."""
    P = 2.0 * Rr
    def S(t):            # sum_n sign(t+nP)|t+nP|^{-s}, 0<t<P, renormalized (odd in t about P/2)
        u = t / P
        return P ** (-s) * (hz(s, u) - hz(s, 1 - u))
    def force(h):        # force on +h/2 (repulsive, positive = to the right)
        return S(h) + w * (-S(Rr - h / 2))
    h = brentq(force, 1e-3 * Rr, 0.999 * Rr)
    return P, h

def hz(s, q):
    """Hurwitz zeta for 0<s<1 by Euler-Maclaurin."""
    N = 40
    n = np.arange(N)
    out = np.sum((np.asarray(q)[..., None] + n) ** (-s), axis=-1)
    x = np.asarray(q) + N
    out = out + x ** (1 - s) / (s - 1) + 0.5 * x ** (-s) + s / 12 * x ** (-s - 1) \
        - s * (s + 1) * (s + 2) / 720 * x ** (-s - 3)
    return out

class Config:
    def __init__(self, s, Rr, w):
        self.s, self.R, self.w = s, Rr, w
        self.P, self.h = setup(s, Rr, w)
        self.a = s - 1.0
        self.al = 2.0 - s
        self.pts = [(-self.h / 2, 1.0), (self.h / 2, 1.0), (Rr, w)]
        self.c0 = None

    def grid(self, lo, hi):
        out = []
        n0, n1 = int(np.floor(lo / self.P)) - 1, int(np.ceil(hi / self.P)) + 1
        for n in range(n0, n1 + 1):
            for p, wt in self.pts:
                q = p + n * self.P
                if lo <= q <= hi:
                    out.append((q, wt))
        return out

    def U_grad(self, x, y, Nper=60):
        """U and grad U: images |n|<=Nper exactly, the rest by the expansion in 1/n (even terms)."""
        s, P = self.s, self.P
        U = np.zeros_like(x); Ux = np.zeros_like(x); Uy = np.zeros_like(x)
        e = 1.0 - s
        n = np.arange(-Nper, Nper + 1)
        for p, wt in self.pts:
            d = x[..., None] - (p + n * P)
            r2 = d * d + (y * y)[..., None]
            U += -wt * np.sum(r2 ** (e / 2) - (np.abs(n) * P * 1.0 + (n == 0)) ** e * (n != 0), axis=-1)
            with np.errstate(divide='ignore', invalid='ignore'):
                g = np.where(r2 > 0, -wt * e * r2 ** (e / 2 - 1), 0.0)
            Ux += np.sum(g * d, axis=-1)
            Uy += np.sum(g, axis=-1) * y
            # tail n>Nper and n<-Nper: |nP - t|^e + |nP + t|^e - 2|nP|^e, t = x-p (complex point t+iy)
            t = x - p
            Z = P ** (e - 2) * float(hz2(2 - e, Nper + 1))
            Z4 = P ** (e - 4) * float(hz2(4 - e, Nper + 1))
            # second order: |X-w|^e ~ |w|^e + e/2 |w|^{e-2} [ |X|^2 + (e-2)(X.t)^2 ]
            q2 = e / 2 * ((e - 1) * t * t + y * y)
            U += -wt * 2 * q2 * Z
            Ux += -wt * 2 * e / 2 * 2 * (e - 1) * t * Z
            Uy += -wt * 2 * e / 2 * 2 * y * Z
            # fourth order (Gegenbauer): coefficient of |w|^{e-4}
            f = e / 2.0
            # (1 - 2 x/w + r^2/w^2)^f, r^2 = t^2+y^2, order w^{-4}
            r2t = t * t + y * y
            c4 = f * (f - 1) / 2 * r2t ** 2 + f * (f - 1) * (f - 2) / 6 * 3 * r2t * 4 * t * t \
                + f * (f - 1) * (f - 2) * (f - 3) / 24 * 16 * t ** 4
            dc4x = f * (f - 1) / 2 * 4 * r2t * t + 2 * f * (f - 1) * (f - 2) * (2 * t * t * t + 2 * r2t * t) \
                + f * (f - 1) * (f - 2) * (f - 3) / 24 * 64 * t ** 3
            dc4y = f * (f - 1) / 2 * 4 * r2t * y + 2 * f * (f - 1) * (f - 2) * 2 * y * t * t
            U += -wt * 2 * c4 * Z4; Ux += -wt * 2 * dc4x * Z4; Uy += -wt * 2 * dc4y * Z4
        return U, Ux, Uy

def hz2(s, q):
    from scipy.special import zeta as z
    return z(s, q)

def theta_nodes(a, breaks, n=80, lev=10):
    """nodes on (0,pi) graded towards 0, pi and the angles in breaks; weight |sin|^a is put in later."""
    xs, ws = np.polynomial.legendre.leggauss(n)
    B = sorted(set([0.0, np.pi / 2, np.pi] + [b for b in breaks if 0 < b < np.pi]))
    T, W = [], []
    for l, r in zip(B[:-1], B[1:]):
        mid = (l + r) / 2
        for (A, C) in ((l, mid), (r, mid)):
            L = C - A
            # substitution th = A + L u^q, q large enough to remove |sin|^a and the singularities
            q = 6
            u = (xs + 1) / 2
            T.append(A + L * u ** q)
            W.append(np.abs(L) * q * u ** (q - 1) * ws / 2)
    return np.concatenate(T), np.concatenate(W)

def quantities(cf, z, r):
    """H, T, P on the sphere, M in the ball (upper half circle, doubled)."""
    th, w = theta_nodes(cf.a, [])
    x, y = z + r * np.cos(th), r * np.sin(th)
    U, Ux, Uy = cf.U_grad(x, y)
    Vz = cf.U_grad(np.array([z]), np.array([0.0]))[0][0]
    wt = 2 * w * r * np.abs(y) ** cf.a
    Ur = Ux * np.cos(th) + Uy * np.sin(th)
    H = np.sum(wt * (U - Vz) ** 2)
    T = np.sum(wt * (U - Vz) * Ur)
    Pp = np.sum(wt * Ur ** 2)
    M = 0.0
    for p, wp in cf.grid(z - r, z + r):
        if abs(p - z) > 1e-12:
            M += wp * (cf.U_grad(np.array([p]), np.array([0.0]))[0][0] - Vz)
    flux = np.sum(wt * Ur)
    return H, T, Pp, M, flux

if __name__ == "__main__":
    for s, Rr, w in ((0.5, 1.0, 1.7), (0.4, 1.0, 2.5), (0.7, 1.0, 1.3)):
        cf = Config(s, Rr, w)
        V = [cf.U_grad(np.array([p]), np.array([0.0]))[0][0] for p, _ in cf.pts]
        g = [cf.U_grad(np.array([p + 0.0]), np.array([1e-9]))[1][0] for p, _ in cf.pts]
        H, T, Pp, M, fl = quantities(cf, cf.pts[2][0], 0.3 * cf.h)
        c0 = -fl / w
        cf.c0 = c0
        print("s=%.1f alpha=%.1f w=%.1f: h=%.6f, V(light)=%.6f, V(heavy)=%.6f, c0=%.6f" % (s, cf.al, w, cf.h, V[0], V[2], c0))
        # (4.5) and (4.4): E = T + c0 M; E' = (s-1)/r E + 2P
        for z in (cf.pts[1][0], cf.pts[2][0]):
            for r in (0.31, 0.83, 1.57, 2.9):
                d = 1e-4
                Es = []
                for rr in (r - d, r + d, r):
                    q = quantities(cf, z, rr); Es.append(q[1] + c0 * q[3])
                q = quantities(cf, z, r)
                lhs = (Es[1] - Es[0]) / (2 * d); rhs = (s - 1) / r * Es[2] + 2 * q[2]
                print("   z=%.3f r=%.2f  E'=%.7f  (s-1)E/r+2P=%.7f   M=%.4f  N(z,r)=%.4f" % (z, r, lhs, rhs, q[3], r * Es[2] / q[0]))
        # (5.8): W' = Z - 2 alpha c0 r^{-k-alpha-1} M, k = 1
        def WZ(z, r):
            H, T, Pp, M, _ = quantities(cf, z, r); E = T + c0 * M; al = cf.al
            W = r ** (-1 - al) * (E - al / r * H)
            Z = 2 * r ** (-1 - al) * (Pp - 2 * al / r * T + al * al / r ** 2 * H)
            return W, Z, M
        for z in (cf.pts[1][0], cf.pts[2][0]):
            for r in (0.83, 2.9):
                d = 1e-4; W1 = WZ(z, r - d)[0]; W2 = WZ(z, r + d)[0]; _, Z, M = WZ(z, r)
                print("   (5.8) z=%.3f r=%.2f  W'=%.7f  right side=%.7f  (Z=%.4f)" % (z, r, (W2 - W1) / (2 * d), Z - 2 * cf.al * c0 * r ** (-2 - cf.al) * M, Z))
        # averaged frequency with phi = 1 over one period
        rs = np.geomspace(0.02, 20, 46)
        Nav, sing = [], []
        for r in rs:
            Eb = Hb = 0.0
            for (z, wt) in cf.pts:
                q = quantities(cf, z, r)
                Eb += wt * (q[1] + c0 * q[3]); Hb += wt * q[0]
            q = quantities(cf, cf.pts[1][0], r)
            sing.append(r * (q[1] + c0 * q[3]) / q[0])
            Nav.append(r * Eb / Hb)
        Nav, sing = np.array(Nav), np.array(sing)
        print("   averaged N: from %.4f (alpha-1=%.1f) to %.4f (alpha=%.1f); smallest increment %.2e; centre at a light atom: smallest increment %.2e, max %.4f"
              % (Nav[0], cf.al - 1, Nav[-1], cf.al, np.min(np.diff(Nav)), np.min(np.diff(sing)), np.max(sing)))
