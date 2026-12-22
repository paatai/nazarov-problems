"""More numerical checks for blind_reconstruction_C.md (evidence only, no proof).

T6  Homothety is essential: the outer billiard tables of Bialy-Mironov-Shalom, L: e^{it} + eps e^{int}, n = 5 (centrally symmetric).
    K: L + r L' with r = tan(xi), tan(n xi) = n tan(xi), is origin-symmetric, not an ellipse, K_delta = L, but L is not a multiple of K.
T7  Attempt to refute the theorem: Levenberg-Marquardt for K_delta = lambda K from random origin-symmetric bodies that are far
    from ellipses.  Every run that reaches residual ~ 0 must end at an ellipse (h^2 has only the harmonics 0 and 2).
T8  Core of Lemmas 7 and 8: for a strictly unimodal 1-periodic f and random increasing alpha, beta commuting with t -> t+1,
    0 < beta - alpha < 1, the function f(beta(t)) - f(alpha(t)) has at most two sign changes per period.  For f with two maxima
    this fails (comparison).
"""
import numpy as np
from scipy.optimize import least_squares, brentq

rng = np.random.default_rng(2026)
GL_x, GL_w = np.polynomial.legendre.leggauss(80)


def T6(n=5, eps=0.006):
    xi = brentq(lambda s: np.sin(n * s) * np.cos(s) - n * np.sin(s) * np.cos(n * s), 0.7, 1.2, xtol=1e-15)
    r = np.tan(xi)
    t = np.linspace(0, 2 * np.pi, 200001)[:-1]
    L = np.exp(1j * t) + eps * np.exp(1j * n * t)
    dL = 1j * np.exp(1j * t) + 1j * n * eps * np.exp(1j * n * t)
    K = L + r * dL
    e = np.diff(np.r_[K, K[0]])
    turn = np.imag(np.conj(e) * np.roll(e, -1)).min()
    # the other end L - r L' of the chord is on the same curve: compare with K at parameter t - 2 xi
    f = lambda s: np.exp(1j * s) * (1 + 1j * r) + eps * np.exp(1j * n * s) * (1 + 1j * n * r)
    err = np.abs(L - r * dL - f(t - 2 * xi)).max()
    sym = np.abs(f(t + np.pi) + f(t)).max()
    hK = lambda u: np.max(np.real(np.conj(np.exp(1j * u)) * K))
    hL = lambda u: np.max(np.real(np.conj(np.exp(1j * u)) * L))
    ratio = np.array([hL(u) / hK(u) for u in np.linspace(0, np.pi, 60)])
    print("T6  xi=%.6f r=%.6f: K convex: %s, |K+(-K)| = %.1e, both chord ends on K: err %.1e" % (xi, r, turn > 0, sym, err))
    # area cut off by the chords
    A = []
    for k in np.linspace(0, len(t), 13)[:-1].astype(int):
        s = t[k] + xi * (GL_x) - xi
        z, dz = f(s), 1j * np.exp(1j * s) * (1 + 1j * r) + 1j * n * eps * np.exp(1j * n * s) * (1 + 1j * n * r)
        sector = xi * np.sum(GL_w * 0.5 * np.imag(np.conj(z) * dz))
        p, q = f(t[k] - 2 * xi), f(t[k])
        A.append(sector - 0.5 * np.imag(np.conj(p) * q))
    print("    oscillation of the area cut off by lines tangent to L: %.1e;  h_L/h_K varies in [%.5f, %.5f]: not homothetic"
          % (np.ptp(A), ratio.min(), ratio.max()))


class Sym:
    """h = 1 + sum_{k=2,4,..,2M} a_k cos kt + b_k sin kt"""
    def __init__(self, M):
        self.k = 2 * np.arange(1, M + 1)

    def H(self, z, t):
        M = len(self.k)
        a, b = z[:M], z[M:]
        C, S = np.cos(t[..., None] * self.k), np.sin(t[..., None] * self.k)
        h = 1 + C @ a + S @ b
        h1 = -S @ (a * self.k) + C @ (b * self.k)
        h2 = -C @ (a * self.k ** 2) - S @ (b * self.k ** 2)
        return h, h1, h2

    def cap(self, z, th, lam):
        h0, _, _ = self.H(z, th)

        def level(t):
            h, h1, _ = self.H(z, t)
            return h * np.cos(t - th) - h1 * np.sin(t - th) - lam * h0
        ends = []
        for sgn in (-1, 1):
            lo, hi = np.zeros_like(th), np.full_like(th, np.pi)   # level > 0 at 0, < 0 at pi
            for _ in range(52):
                mid = 0.5 * (lo + hi)
                pos = level(th + sgn * mid) > 0
                lo, hi = np.where(pos, mid, lo), np.where(pos, hi, mid)
            ends.append(th + sgn * 0.5 * (lo + hi))
        a, b = ends
        s = 0.5 * (b - a)[:, None] * GL_x + 0.5 * (a + b)[:, None]
        h, _, h2 = self.H(z, s)
        sector = 0.5 * (b - a) * ((0.5 * h * (h + h2)) @ GL_w)

        def pt(t):
            h, h1, _ = self.H(z, t)
            return h * np.cos(t) - h1 * np.sin(t), h * np.sin(t) + h1 * np.cos(t)
        p, q = pt(a), pt(b)
        return sector - 0.5 * (p[0] * q[1] - p[1] * q[0])


def T7(M=6, starts=30, nfev=400):
    B = Sym(M)
    th = (np.arange(40) + 0.2) * np.pi / 40
    fine = np.linspace(0, np.pi, 721)[:-1]

    def nonell(z):
        w = B.H(z, fine)[0] ** 2
        c = np.fft.rfft(w) / len(w)
        return 2 * np.abs(c[2:]).max() / abs(c[0])      # harmonics 4,6,... of h^2
    rows = []
    for lam in (0.05, 0.15, 0.4, 0.7, 0.9):
        for _ in range(starts // 5):
            while True:
                z0 = rng.normal(size=2 * M) * np.r_[(1.0 / np.arange(1, M + 1) ** 2.0), (1.0 / np.arange(1, M + 1) ** 2.0)] * 0.12
                h, _, h2 = B.H(z0, fine)
                if (h + h2).min() > 0.05:
                    break

            def res(z):
                h, _, h2 = B.H(z, fine)
                if (h + h2).min() <= 1e-3:
                    return np.full(len(th), 1.0)
                v = B.cap(z, th, lam)
                return v / v.mean() - 1
            sol = least_squares(res, z0, method="trf", xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=nfev)
            rows.append((lam, nonell(z0), np.abs(res(z0)).max(), np.abs(sol.fun).max(), nonell(sol.x)))
    print("T7  lambda | non-ellipticity at start | residual at start | final residual | final non-ellipticity")
    for r in rows:
        print("    %.2f   %.2e   %.2e   %.2e   %.2e" % r)
    conv = [r for r in rows if r[3] < 1e-7]
    print("    converged runs: %d of %d; largest final non-ellipticity among them: %.2e"
          % (len(conv), len(rows), max([r[4] for r in conv] or [0])))


def T8(trials=20000, n=60, N=1500):
    t = np.arange(N) / N

    def homeo():
        """random piecewise linear increasing map with g(t+1) = g(t)+1, g(0) = 0"""
        k = np.sort(np.r_[0, rng.uniform(0, 1, n), 1])
        v = np.r_[0, np.cumsum(rng.exponential(size=n + 1) ** 2)]
        return k, v / v[-1]

    def ev(g, x):
        m = np.floor(x)
        return m + np.interp(x - m, *g)

    def changes(d):
        d = d[np.abs(d) > 1e-12]
        return int(np.sum(d * np.roll(d, -1) < 0))
    best = {1: 0, 2: 0}
    for i in range(trials):
        ga, gb = homeo(), homeo()
        al, be = ev(ga, t), ev(gb, t)
        gap = be - al
        lo, hi = -gap.min(), 1 - gap.max()
        if hi <= lo:
            continue
        be = be + rng.uniform(lo, hi)
        kind = 1 + (i % 2)
        g, b = homeo(), rng.uniform(0.05, 0.95)

        def f(x):
            y = ev(g, x) * kind
            y = y - np.floor(y)
            return np.where(y < b, y / b, (1 - y) / (1 - b))
        best[kind] = max(best[kind], changes(f(be) - f(al)))
    print("T8  max number of sign changes of f(beta)-f(alpha): unimodal f:", best[1], "; f with two maxima:", best[2])


if __name__ == "__main__":
    T6()
    T8()
    T7()
