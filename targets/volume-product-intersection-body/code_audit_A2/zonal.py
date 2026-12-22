"""Bodies of revolution in R^n: Santalo deficit D(K) = log(kappa_n^2/(|K||K^o|)) and D(IK), double precision.
phi = log rho as a function of the angle t from the axis: phi(t) = sum c_k P_k(cos t), k even (P_k: Legendre polynomial of dimension n, P_k(1) = 1).
Own code of the audit; no file of the constructor is used."""
import numpy as np
from numpy.polynomial import polynomial as Po
from scipy.special import roots_jacobi


def legendre_n(n, kmax):
    """monomial coefficients of P_k^{(n)}, k = 0..kmax"""
    P = [np.array([1.0]), np.array([0.0, 1.0])]
    for k in range(1, kmax):
        # (k+n-2) P_{k+1} = (2k+n-2) z P_k - k P_{k-1}
        P.append(Po.polysub((2 * k + n - 2) / (k + n - 2) * Po.polymulx(P[k]), k / (k + n - 2) * P[k - 1]))
    return P


class Zonal:
    def __init__(self, n, N=160):
        self.n = n
        z, w = roots_jacobi(N, (n - 3) / 2, (n - 3) / 2)      # measure of the sphere in the variable z = cos t
        self.z, self.w = z[z > 0], w[z > 0] / w[z > 0].sum()
        self.t = np.arccos(self.z)
        s, ws = roots_jacobi(N, (n - 4) / 2, (n - 4) / 2)     # section by u^perp: z = sin(alpha) s
        self.s, self.ws = s[s > 0], ws[s > 0] / ws[s > 0].sum()
        self.P = legendre_n(n, 24)

    def E(self, f):
        return float(self.w @ f)

    def poly(self, c):
        q = np.zeros(1)
        for k, v in c.items():
            q = Po.polyadd(q, v * self.P[k])
        return q

    def deficit(self, f, df, d2f, ret=False):
        """f(t), f'(t), f''(t): log of the radial function.  Newton for the support function."""
        b = self.t
        # the normal angle at the boundary point with angle th is th - arctan(f'(th)), increasing in th for a convex body: bisection, then Newton
        lo, hi = b - np.pi / 2, b + np.pi / 2
        for _ in range(30):
            m = (lo + hi) / 2; up = m - np.arctan(df(m)) < b
            lo = np.where(up, m, lo); hi = np.where(up, hi, m)
        th = (lo + hi) / 2
        for _ in range(4):
            st = (df(th) - np.tan(th - b)) / (d2f(th) - 1 / np.cos(th - b) ** 2)
            th = th - np.clip(st, -1e-6, 1e-6)
        psi = f(th) + np.log(np.cos(th - b))
        n = self.n
        phi = f(b)
        m1, m2 = self.E(phi), self.E(psi)
        D = -np.log1p(self.E(np.expm1(n * (phi - m1)))) - np.log1p(self.E(np.expm1(-n * (psi - m2)))) + n * (m2 - m1)
        return (D, phi, psi) if ret else D

    def functions(self, q):
        """phi(t) = q(cos t) and two derivatives in t"""
        q1, q2 = Po.polyder(q), Po.polyder(q, 2)
        f = lambda t: Po.polyval(np.cos(t), q)
        df = lambda t: -np.sin(t) * Po.polyval(np.cos(t), q1)
        d2f = lambda t: np.sin(t) ** 2 * Po.polyval(np.cos(t), q2) - np.cos(t) * Po.polyval(np.cos(t), q1)
        return f, df, d2f

    def section(self, q):
        """a(alpha) = log of the mean of exp((n-1)phi) over the great subsphere orthogonal to u(alpha), two derivatives"""
        n, s, ws = self.n, self.s, self.ws
        q1, q2 = Po.polyder(q), Po.polyder(q, 2)

        def all3(al):
            z = np.sin(al)[:, None] * s
            G = (n - 1) * Po.polyval(z, q)
            G1 = (n - 1) * Po.polyval(z, q1)
            G2 = (n - 1) * Po.polyval(z, q2)
            e = np.exp(G)
            z1 = np.cos(al)[:, None] * s
            A, A1, A2 = e @ ws, (e * G1 * z1) @ ws, (e * ((G1 ** 2 + G2) * z1 ** 2 - G1 * z)) @ ws
            return np.log(A), A1 / A, A2 / A - (A1 / A) ** 2
        return (lambda x: all3(x)[0]), (lambda x: all3(x)[1]), (lambda x: all3(x)[2])

    def both(self, c):
        q = self.poly(c)
        return self.deficit(*self.functions(q)), self.deficit(*self.section(q))

    def convex(self, c, M=2000):
        """1/rho convex: y'' + y > 0 for y = exp(-phi)"""
        f, df, d2f = self.functions(self.poly(c))
        t = np.linspace(0, np.pi / 2, M)
        return float(np.min(1 - d2f(t) + df(t) ** 2))
