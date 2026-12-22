# Independent numerical construction of pairs of bodies with equal perimeters of all central sections (illustration of Theorem 1; not a proof).
# Family of bodies of revolution (different from the one in the text):
#     Gamma_a(x) = sqrt(rho^2 + e^2 z^2) + sqrt(z^2/L^2 + a^2 rho^2)          (sum of two ellipsoidal norms: smooth, even, positive curvature).
# Coordinates: y = (x_1, x_2, eta x_3) with eta < 1. A function of degree 1 in x is a function of degree 1 in y; the plane u^perp becomes w^perp,
# w ~ (u_1, u_2, u_3/eta). Perturbations: g(x) = |y| sum c_{jl} P_l^j(y_3/|y|) cos(j chi), l even (normalized Legendre functions).
# Perimeter: length of s -> X(s) = x(s)/Gamma(x(s)), where y(s) runs over the unit circle of w^perp (trapezoidal rule).
# Usage: pairs_B.py scan | eig L e a_from a_to | pair a|b L e a0 eps lmax jmax
import sys
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import gammaln, eval_legendre
from scipy.optimize import brentq

ETA = 0.35


def nleg(j, lmax, x):
    """normalized P_l^j(x), even l from j to lmax (int_{-1}^1 P^2 = 1), and d/d(polar angle)"""
    s = np.sqrt(1 - x * x)
    P = {j - 1: 0 * x, j: np.exp(0.5 * (np.log((2 * j + 1) / 2) + gammaln(2 * j + 1)) - gammaln(j + 1) - j * np.log(2)) * s ** j}
    for l in range(j + 1, lmax + 1):
        P[l] = np.sqrt((4 * l * l - 1) / (l * l - j * j)) * (x * P[l - 1] - np.sqrt(((l - 1) ** 2 - j * j) / (4 * (l - 1) ** 2 - 1) if l > 1 else 0) * P[l - 2])
    Ls = list(range(j, lmax + 1, 2))
    return Ls, np.array([P[l] for l in Ls]), np.array([(l * x * P[l] - (np.sqrt((2 * l + 1) / (2 * l - 1) * (l * l - j * j)) * P[l - 1] if l > j else 0)) / s for l in Ls])


class Problem:
    def __init__(self, L, e, modes, lmax, nz=None, M=None, single=False):
        self.L, self.e, self.modes, self.lmax = L, e, modes, lmax
        nz, M = nz or lmax // 2 + 16, M or 6 * lmax + 160
        x, wx = leggauss(2 * nz)
        x, wx = x[nz:], wx[nz:]
        nb = 1 if single else max(modes) // 4 + 3
        be = np.zeros(1) if single else (np.arange(nb) + 0.5) * np.pi / 4 / nb
        X, Bt = [q.ravel() for q in np.meshgrid(x, be, indexing='ij')]
        W = np.repeat(wx, nb) / nb
        r = np.sqrt(1 - X * X)
        w = np.stack([r * np.cos(Bt), r * np.sin(Bt), X], -1)
        self.idx = [(j, l) for j in modes for l in range(j, lmax + 1, 2)]
        self.fe = np.array([2 * np.pi * eval_legendre(l, 0.0) for _, l in self.idx])
        self.an = np.concatenate([nleg(j, lmax, X)[1] * np.cos(j * Bt) * W * (2 if j == 0 else 4) for j in modes]) / self.fe[:, None]
        # circles y(s) in w^perp, half circle
        ez = np.array([0, 0, 1.0])
        f = np.cross(ez, w)                                                  # horizontal direction
        nf = np.linalg.norm(f, axis=1)[:, None]
        f = f / nf
        k = np.cross(w, f)
        s = 2 * np.pi * (np.arange(M // 2) + 0.31) / M
        self.h = 4 * np.pi / M
        y = f[:, None] * np.cos(s)[None, :, None] + k[:, None] * np.sin(s)[None, :, None]
        dy = -f[:, None] * np.sin(s)[None, :, None] + k[:, None] * np.cos(s)[None, :, None]
        self.rho, self.y3 = np.hypot(y[..., 0], y[..., 1]), y[..., 2]
        self.chi = np.arctan2(y[..., 1], y[..., 0])
        self.dr = (y[..., 0] * dy[..., 0] + y[..., 1] * dy[..., 1]) / self.rho
        self.dchi = (y[..., 0] * dy[..., 1] - y[..., 1] * dy[..., 0]) / self.rho ** 2
        self.dy3 = dy[..., 2]
        z, dz = self.y3 / ETA, self.dy3 / ETA
        self.al = self.dr ** 2 + (self.rho * self.dchi) ** 2 + dz ** 2
        self.be = self.rho * self.dr + z * dz
        self.ga = self.rho ** 2 + z ** 2
        self.nu, self.nt = self.rho.shape

    def gamma(self, a):
        z, dz, r, dr = self.y3 / ETA, self.dy3 / ETA, self.rho, self.dr
        p, q = np.sqrt(r * r + (self.e * z) ** 2), np.sqrt((z / self.L) ** 2 + (a * r) ** 2)
        return p + q, (r * dr + self.e ** 2 * z * dz) / p + (z * dz / self.L ** 2 + a * a * r * dr) / q

    def basis(self, sl):
        V, D = [], []
        x, dth = self.y3[sl], (self.dr * self.y3 - self.dy3 * self.rho)[sl]
        for j in self.modes:
            _, P, Q = nleg(j, self.lmax, x)
            c, s = np.cos(j * self.chi[sl]), np.sin(j * self.chi[sl])
            V.append(P * c)
            D.append(Q * dth * c - j * P * s * self.dchi[sl])
        return np.concatenate(V), np.concatenate(D)

    def chunks(self):
        n = max(1, int(4e6 / (len(self.idx) * self.nt)))
        return [slice(i, min(i + n, self.nu)) for i in range(0, self.nu, n)]

    def fields(self, c):
        g, gs = np.zeros((self.nu, self.nt)), np.zeros((self.nu, self.nt))
        for sl in self.chunks():
            V, D = self.basis(sl)
            g[sl], gs[sl] = np.tensordot(c, V, 1), np.tensordot(c, D, 1)
        return g, gs

    def Q(self, G, Gs):
        return self.al / G ** 2 - 2 * self.be * Gs / G ** 3 + self.ga * Gs ** 2 / G ** 4

    def length(self, G, Gs):
        return self.h * np.sum(np.sqrt(self.Q(G, Gs)), 1)

    def partials(self, G, Gs):
        r = 2 * np.sqrt(self.Q(G, Gs))
        return (-2 * self.al / G ** 3 + 6 * self.be * Gs / G ** 4 - 4 * self.ga * Gs ** 2 / G ** 5) / r, (-2 * self.be / G ** 3 + 2 * self.ga * Gs / G ** 4) / r

    def apply(self, A, B):
        """matrix of  c -> analysis( int (A g + B g_s) ds )"""
        out = np.zeros((self.nu, len(self.idx)))
        for sl in self.chunks():
            V, D = self.basis(sl)
            out[sl] = self.h * (np.einsum('nut,ut->un', V, A[sl]) + np.einsum('nut,ut->un', D, B[sl]))
        return self.an @ out

    def linear(self, a):
        return -self.apply(*self.partials(*self.gamma(a)))


def eigs(L, e, a, j, lmax=60):
    v = np.linalg.eigvals(Problem(L, e, [j], lmax, single=True).linear(a))
    return v[np.argsort(v.real)]


def critical(L, e, lo, hi, lmax=60, j=4):
    P = Problem(L, e, [j], lmax, single=True)
    f = lambda a: (lambda v: v[np.argsort(v.real)][0].real)(np.linalg.eigvals(P.linear(a)))
    return brentq(f, lo, hi, xtol=1e-12, rtol=1e-13)


def newton(kind, L, e, a0, eps, lmax, modes, verbose=True):
    P = Problem(L, e, modes, lmax)
    A = P.linear(a0)
    U, S, Vt = np.linalg.svd(A)
    ker = Vt[-1]
    ker = ker * np.sign(ker[np.argmax(np.abs(ker))])
    if verbose:
        print('    unknowns %d, normals %d, points per half circle %d; two smallest singular values at a0: %.2e %.2e' % (len(ker), P.nu, P.nt, S[-1], S[-2]))
    c, a = eps * ker, a0
    for it in range(8):
        G, Gs = P.gamma(a)
        g, gs = P.fields(c)
        h = 1e-5
        (Gp, Gsp), (Gm, Gsm) = P.gamma(a + h), P.gamma(a - h)
        dG, dGs = (Gp - Gm) / (2 * h), (Gsp - Gsm) / (2 * h)
        A1, B1 = P.partials(G + g, Gs + gs)
        if kind == 'b':
            A2, B2 = P.partials(G, Gs)
            r = P.length(G + g, Gs + gs) - P.length(G, Gs)
            J = P.apply(A1, B1)
        else:
            A2, B2 = P.partials(G - g, Gs - gs)
            r = P.length(G + g, Gs + gs) - P.length(G - g, Gs - gs)
            J = P.apply(A1 + A2, B1 + B2)
        Ja = P.an @ (P.h * np.sum((A1 - A2) * dG + (B1 - B2) * dGs, 1))
        F = np.concatenate([P.an @ r, [ker @ c - eps]])
        if verbose:
            print('    it %d  a = %.12f  max over the grid |difference of perimeters| = %.3e, projected residual %.2e' % (it, a, np.max(np.abs(r)), np.max(np.abs(F))), flush=True)
        if np.max(np.abs(F)) < 1e-13:
            break
        d = np.linalg.solve(np.block([[J, Ja[:, None]], [ker[None], np.zeros((1, 1))]]), -F)
        c, a = c + d[:-1], a + d[-1]
    return P, c, a


# ---------------------------------------------------------------- independent evaluation in the original coordinates
def gauge(x, L, e, a, idx, c):
    """x: array (3, n)"""
    from scipy.special import lpmv
    rho, z = np.hypot(x[0], x[1]), x[2]
    G0 = np.sqrt(rho ** 2 + e * e * z * z) + np.sqrt(z * z / L ** 2 + a * a * rho * rho)
    ny = np.sqrt(rho ** 2 + (ETA * z) ** 2)
    t, chi = ETA * z / ny, np.arctan2(x[1], x[0])
    g = 0
    for (j, l), q in zip(idx, c):
        g = g + q * (-1) ** j * np.exp(0.5 * (np.log((2 * l + 1) / 2) + gammaln(l - j + 1) - gammaln(l + j + 1))) * lpmv(j, l, t) * np.cos(j * chi)
    return G0, ny * g


def plane(u, n):
    q = np.linalg.qr(np.column_stack([u, np.eye(3)[:, np.argsort(np.abs(u))[:2]]]))[0]
    t = 2 * np.pi * np.arange(n) / n
    return np.outer(q[:, 1], np.cos(t)) + np.outer(q[:, 2], np.sin(t))


def perimeter(th, G):
    """(spectral derivative, chord lengths with Richardson extrapolation), curvature minimum of the section"""
    n = len(G)
    k = np.fft.fftfreq(n, 1 / n)
    d1 = np.real(np.fft.ifft(1j * k * np.fft.fft(G)))
    d2 = np.real(np.fft.ifft(-k * k * np.fft.fft(G)))
    L1 = 2 * np.pi * np.mean(np.sqrt(G * G + d1 * d1) / G ** 2)
    X = th / G
    ch = lambda m: np.sum(np.linalg.norm(np.roll(X[:, ::m], -1, 1) - X[:, ::m], axis=0))
    a, b, cc, dd = ch(1), ch(2), ch(4), ch(8)
    r1, r2, r3 = (4 * a - b) / 3, (4 * b - cc) / 3, (4 * cc - dd) / 3
    s1, s2 = (16 * r1 - r2) / 15, (16 * r2 - r3) / 15
    return L1, (64 * s1 - s2) / 63, np.min(G ** 3 * (G + d2) / (G * G + d1 * d1) ** 1.5)


def test(kind, L, e, a, idx, c, ntest=40, n=4096, seed=11):
    rng = np.random.default_rng(seed)
    U = rng.standard_normal((ntest, 3))
    U[:ntest // 2, 2] *= 0.15                                                # half of the normals close to the equator (long sections)
    U /= np.linalg.norm(U, axis=1)[:, None]
    out = []
    for u in U:
        th = plane(u, n)
        G0, g = gauge(th, L, e, a, idx, c)
        p1, q1, k1 = perimeter(th, G0 + g)
        p2, q2, k2 = perimeter(th, G0 if kind == 'b' else G0 - g)
        out.append((p1, p1 - p2, q1 - q2, min(k1, k2), np.max(np.abs(g / G0))))
    out = np.array(out)
    print('    test with %d random planes: perimeters from %.3f to %.3f; max |difference| %.2e (spectral), %.2e (chords); min curvature of the sections %.3f; max |g|/Gamma %.2e'
          % (ntest, out[:, 0].min(), out[:, 0].max(), np.abs(out[:, 1]).max(), np.abs(out[:, 2]).max(), out[:, 3].min(), out[:, 4].max()))


if __name__ == '__main__':
    if sys.argv[1] == 'scan':
        for L, e in ((3., .05), (4., .05), (5., .06), (6., .08), (8., .1)):
            for a in (.4, .25, .15, .1, .07):
                print('L=%.0f e=%.2f a=%.2f' % (L, e, a), {j: ['%.4f' % q.real + ('%+.4fi' % q.imag if abs(q.imag) > 1e-9 else '') for q in eigs(L, e, a, j)[:2]] for j in (4, 8, 12)}, flush=True)
    if sys.argv[1] == 'eig':
        L, e, lo, hi = map(float, sys.argv[2:6])
        for lmax in (40, 60, 80, 100, 120):
            print('L=%g e=%g lmax=%d: critical a = %.12f' % (L, e, lmax, critical(L, e, lo, hi, lmax)), flush=True)
    if sys.argv[1] == 'pair':
        kind, (L, e, a0, eps) = sys.argv[2], map(float, sys.argv[3:7])
        lmax, J = int(sys.argv[7]), int(sys.argv[8])
        modes = list(range(4, J + 1, 8)) if kind == 'a' else list(range(0, J + 1, 4))
        print('type %s, L=%g e=%g eps=%g lmax=%d modes %s' % (kind, L, e, eps, lmax, modes), flush=True)
        P, c, a = newton(kind, L, e, a0, eps, lmax, modes)
        idx = P.idx
        for j in modes:
            print('    mode %2d: norm of the coefficients %.2e, last coefficient %.1e' % (j, np.linalg.norm([q for (i, l), q in zip(idx, c) if i == j]), [q for (i, l), q in zip(idx, c) if i == j][-1]))
        test(kind, L, e, a, idx, c)
        V = eps * np.linalg.svd(P.linear(a0))[2][-1]
        print('  for comparison the first-order perturbation at a0:')
        test(kind, L, e, a0, idx, V)
