# Curated by Paata Ivanisvili
r"""Hostile audit A of constructor_A.md (N118): independent tests on non-ellipsoidal bodies WITHOUT symmetry.

Class: f(theta) = polynomial or exp(polynomial) in the first three coordinates x1,x2,x3 of theta in S^{n-1} (even).
Integrals over S^{n-1} of functions of (x1,x2,x3) are integrals over the unit ball of R^3 with weight (1-|x|^2)^{(n-5)/2};
Gauss-Jacobi (radius) x Gauss-Legendre x trapezoid gives them exactly for polynomials.
T_k is diagonal on spherical harmonics: degree 2j has the multiplier
    lam_j = (-1)^j pi^{n/2-k} Gamma(j+k/2)/Gamma(j+(n-k)/2)     (transform with exp(-2 pi i x.xi)).
Harmonics of degree 2j in this class = even polynomials of degree <= 2j in (x1,x2,x3) orthogonal to those of degree <= 2j-2.

Part A: the definition |L n H|_k = |K n H^perp|_{n-k} with rho_L^k = (k/(n-k)) T_k rho_K^{n-k}, random H, non-ellipsoidal K.
Part B: Q(f) = ||(T_k f)_+||_{n/k} / (lam_0 ||f||_{n/(n-k)}), random f and a power iteration that increases Q.  Claim: Q <= 1.
Part C: the multilinear inequality of Theorem A for l = 3 different functions and different k_i.
Part D: remark of the audit: rho_{I_3K}(xi)^3 = -(3/(8 pi^2)) A''(0), A(t) = |K n {x.xi = t}|, for a non-ellipsoidal K in R^7.
"""
import sys
import numpy as np
from scipy.special import roots_jacobi, gammaln

rng = np.random.default_rng(20261221)


def lam(n, k, j):
    return (-1.0) ** j * np.pi ** (n / 2 - k) * np.exp(gammaln(j + k / 2) - gammaln(j + (n - k) / 2))


class Cls:
    def __init__(self, n, D=12, nr=18, nt=20, nph=36):
        self.n = n
        t, wt = roots_jacobi(nr, (n - 5) / 2, 0.5)          # t = r^2 in (0,1): weight t^{1/2}(1-t)^{(n-5)/2}
        t = (1 + t) / 2
        c, wc = np.polynomial.legendre.leggauss(nt)
        ph = 2 * np.pi * (np.arange(nph) + 0.37) / nph
        T, C, P = np.meshgrid(t, c, ph, indexing="ij")
        W = wt[:, None, None] * wc[None, :, None] * np.ones(nph)[None, None, :]
        r, s = np.sqrt(T), np.sqrt(1 - C ** 2)
        self.X = np.stack([(r * s * np.cos(P)).ravel(), (r * s * np.sin(P)).ravel(), (r * C).ravel()], 1)
        self.w = W.ravel() / W.sum()
        self.expo, deg = [], []
        for d in range(0, D + 1, 2):
            for a in range(d + 1):
                for b in range(d + 1 - a):
                    self.expo.append((a, b, d - a - b))
                    deg.append(d // 2)
        self.deg = np.array(deg)
        V = self.mono(self.X)
        Q, R = np.linalg.qr(V * np.sqrt(self.w)[:, None])
        sg = np.sign(np.diag(R))                            # so that the first basis function is +1
        Q, R = Q * sg, sg[:, None] * R
        self.R = R
        self.B = Q / np.sqrt(self.w)[:, None]               # orthonormal basis, graded by degree

    def mono(self, X):
        pw = [np.stack([X[:, i] ** e for e in range(13)], 1) for i in range(3)]
        return np.stack([pw[0][:, a] * pw[1][:, b] * pw[2][:, c] for a, b, c in self.expo], 1)

    def basis_at(self, X):
        return np.linalg.solve(self.R.T, self.mono(X).T).T

    def coef(self, f):
        return self.B.T @ (self.w * f)

    def norm(self, f, p):
        return (self.w @ np.abs(f) ** p) ** (1 / p)


def sphere_rule(d, deg=10):
    """product quadrature on S^{d-1}, exact for polynomials of degree <= 2*deg-1"""
    pts, wts = np.array([[1.0], [-1.0]]), np.array([1.0, 1.0])
    for dd in range(2, d + 1):
        if dd == 2:
            a = 2 * np.pi * np.arange(4 * deg) / (4 * deg)
            pts, wts = np.stack([np.cos(a), np.sin(a)], 1), np.full(4 * deg, 2 * np.pi / (4 * deg))
        else:
            u, wu = roots_jacobi(deg, (dd - 3) / 2, (dd - 3) / 2)
            pts = np.concatenate([np.concatenate([np.sqrt(1 - x * x) * pts, np.full((len(pts), 1), x)], 1) for x in u])
            wts = np.concatenate([wts * y for y in wu])
    return pts, wts


def body(n, k):
    S = Cls(n)
    ff = lambda X: (1 + 0.10 * X[:, 0] ** 2 + 0.25 * X[:, 1] ** 4 - 0.3 * X[:, 0] ** 2 * X[:, 1] ** 2 + 0.35 * X[:, 0] * X[:, 1] * X[:, 2] ** 2
                    + 0.12 * X[:, 2] ** 6)
    f = ff(S.X)
    c = S.coef(f)
    lm = lam(n, k, S.deg)
    h = S.B @ (lm * c)
    hh = lambda th: S.basis_at(th[:, :3]) @ (lm * c)
    return S, f, h / lm[0], ff, hh


def part_A(n, k):
    S, f, h, ff, hh = body(n, k)
    print("Part A  n=%d k=%d: min f %.4f, min T_k f / lam_0 %.4f (so I_kK exists)" % (n, k, f.min(), h.min()))
    worst = 0
    for rep in range(4):
        Q = np.linalg.qr(rng.normal(size=(n, n)))[0]
        vals = []
        for E, g in ((Q[:, :k], hh), (Q[:, k:], ff)):
            pts, wts = sphere_rule(E.shape[1])
            vals.append(sum(wts[i:i + 200000] @ g(pts[i:i + 200000] @ E.T) for i in range(0, len(wts), 200000)))
        # |L n H|_k = (1/k) int rho_L^k = (1/(n-k)) int T_k f ;  |K n H^perp|_{n-k} = (1/(n-k)) int f
        a, b = vals[0] / (n - k), vals[1] / (n - k)
        worst = max(worst, abs(a / b - 1))
    print("        |L n H|_k = %.12f   |K n H^perp|_{n-k} = %.12f   worst relative error over 4 random H: %.1e" % (a, b, worst))


def part_D(n=7, k=3, h=0.05):
    S, f, _, ff, hh = body(n, k)
    pts, wts = sphere_rule(n - 1, 7)
    rho = lambda x: ff(x / np.linalg.norm(x, axis=1)[:, None]) ** (1 / (n - k))
    for rep in range(3):
        Q = np.linalg.qr(rng.normal(size=(n, n)))[0]
        xi, om = Q[:, 0], pts @ Q[:, 1:].T
        A = []
        for t in (0, h, 2 * h, 3 * h):
            r = np.ones(len(om))
            for _ in range(12):
                r = np.sqrt(rho(t * xi + r[:, None] * om) ** 2 - t * t)
            A.append(wts @ r ** (n - 1) / (n - 1))
        d2 = (-490 * A[0] / 180 + 2 * (270 * A[1] - 27 * A[2] + 2 * A[3]) / 180) / h ** 2      # sixth order, A even
        print("Part D  n=%d k=%d: -(3/(8 pi^2)) A''(0) = %.7f   (k/(n-k)) T_k f(xi) = %.7f" % (n, k, -3 / (8 * np.pi ** 2) * d2, k / (n - k) * hh(xi[None, :])[0]))


def part_B(n, k, trials=200, asc=5, it=120):
    S = Cls(n)
    q, p = n / k, n / (n - k)
    lm = lam(n, k, S.deg) / lam(n, k, 0)

    def quotient(c, full=False):
        f = S.B @ c
        h = S.B @ (lm * c)
        r = S.norm(np.maximum(h, 0), q) / S.norm(f, p)
        return (r, f.min(), h.min()) if full else r

    A = np.linalg.inv(np.diag([1.0, 1.25, 0.85]) + 0.1)
    ell = (1 + np.einsum("ij,jk,ik->i", S.X, A - np.eye(3), S.X)) ** (-(n - k) / 2)
    best, bestpos = (0, 0), 0
    for t in range(trials):
        c = np.zeros(len(S.deg))
        top = rng.integers(2, 7)
        ok = S.deg <= top
        c[ok] = rng.normal(size=ok.sum()) / (1.0 + S.deg[ok]) ** rng.uniform(0, 2)
        c[0] = 0
        g = S.B @ c
        if t % 2:
            f = np.exp(rng.uniform(0.2, 2.5) * g / np.abs(g).max())
            c = S.coef(f)                                      # projection to degree <= 12; test function = the polynomial
        else:
            c = c / np.abs(g).max() * rng.uniform(0.2, 0.98)
            c[0] = 1
        r, mf, mh = quotient(c, True)
        if mf > 0:
            if r > best[0]:
                best = (r, S.norm(S.B @ (c * (S.deg > 1)), 2))
            if mh > 0:
                bestpos = max(bestpos, r)
    fin = []
    for t in range(asc):
        c = np.zeros(len(S.deg))
        c[:] = rng.normal(size=len(c)) / (1 + S.deg) ** 1.5
        g = S.B @ c
        f = np.exp(1.5 * g / np.abs(g).max())
        for _ in range(it):                                    # f -> T( (Tf)_+^{q-1} )_+^{1/(p-1)}, projected
            h = np.maximum(S.B @ (lm * S.coef(f)), 0) ** (q - 1)
            v = np.maximum(S.B @ (lm * S.coef(h)), 0)
            f = (v / v.max()) ** (1 / (p - 1))
        c = S.coef(f)
        fin.append((quotient(c), S.norm(S.B @ c - f, 2)))
    print("Part B  n=%2d k=%-4g n/k=%.3f: ellipsoid %.9f; random f>0: max Q = %.6f (non-quadratic part %.2e), with T_kf>0: %.6f; "
          "power iteration: Q in [%.7f, %.7f]" % (n, k, n / k, quotient(S.coef(ell)), best[0], best[1], bestpos,
                                                   min(a for a, _ in fin), max(a for a, _ in fin)))


def part_C(n, ks, trials=300):
    S = Cls(n)
    assert sum(ks) == n
    best = 0
    lms = [lam(n, k, S.deg) for k in ks]
    rhs0 = np.prod([lm[0] for lm in lms])
    # equality case: dilates of one ellipsoid
    A = np.diag([1.2, 0.9, 1.05])
    qf = 1 + np.einsum("ij,jk,ik->i", S.X, A - np.eye(3), S.X)
    e = np.prod([S.B @ (lm * S.coef(qf ** (-(n - k) / 2))) for lm, k in zip(lms, ks)], axis=0) @ S.w
    e /= rhs0 * np.prod([S.norm(qf ** (-(n - k) / 2), n / (n - k)) for k in ks])
    for t in range(trials):
        num, den = 1.0, rhs0
        for lm, k in zip(lms, ks):
            c = np.zeros(len(S.deg))
            ok = S.deg <= 4
            c[ok] = rng.normal(size=ok.sum()) / (1.0 + S.deg[ok]) ** 1.5
            c[0] = 0
            g = S.B @ c
            c *= rng.uniform(0.05, 0.98) / np.abs(g).max()
            c[0] = 1
            num = num * (S.B @ (lm * c))
            den *= S.norm(S.B @ c, n / (n - k))
        best = max(best, (S.w @ num) / den)
    print("Part C  n=%d (k_i)=%s: common ellipsoid %.9f; %d random triples: max quotient %.6f" % (n, ks, e, trials, best))


if __name__ == "__main__":
    part_A(6, 2)
    part_A(5, 2)
    part_A(7, 3)
    for n, k in [(3, 1), (6, 2), (9, 3), (8, 2), (12, 3), (12, 4), (5, 2), (7, 2), (7, 3), (8, 3)]:
        if n >= 5:
            part_B(n, k)
    part_C(6, (1, 2, 3))
    part_C(6, (2, 2, 2))
    part_C(9, (1, 3, 5))
    part_C(7, (2, 2, 3))
    part_D()
