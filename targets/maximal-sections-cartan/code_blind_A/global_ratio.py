# Curated by Paata Ivanisvili
# Question (b), m = 1 (d = 5): numerical comparison of the two sides of the exact identity (8.1) for invariant bodies far from the ball.
#   LHS = E(P_K - A_K) = kappa_4 E[rho^4 (sqrt(1 + |grad rho|^2/rho^2) - 1)],   RHS = E(D) - l_1(D) = int_0^1 D(s)(1 + 1/s^2) ds,  D = M_K - A_K.
# If P_K - M_K is constant, then LHS = RHS.  K = {g <= 1}, g a gauge that depends only on the eigenvalues (l1 >= l2 >= l3) of x.
# Sections are integrated in polar coordinates of the hyperplane around the point t u (quadrature on S^3).  D is a small difference of two
# volumes and is divided by s^2, so coarse grids are not reliable; the default grid has 20 x 20 x 40 nodes (floating point, no error bounds).
import math, sys
import numpy as np


def eig3(M):
    """eigenvalues (descending) of symmetric traceless-or-not 3x3 matrices given as (a11,a22,a33,a12,a13,a23)"""
    a, b, c, d, e, f = M
    q = (a + b + c) / 3
    p2 = (a - q) ** 2 + (b - q) ** 2 + (c - q) ** 2 + 2 * (d * d + e * e + f * f)
    p = np.sqrt(np.maximum(p2 / 6, 1e-300))
    A, B, C, D, E, F = (a - q) / p, (b - q) / p, (c - q) / p, d / p, e / p, f / p
    det = A * (B * C - F * F) - D * (D * C - F * E) + E * (D * F - B * E)
    phi = np.arccos(np.clip(det / 2, -1, 1)) / 3
    l1 = q + 2 * p * np.cos(phi)
    l3 = q + 2 * p * np.cos(phi + 2 * math.pi / 3)
    return l1, 3 * q - l1 - l3, l3


def sphere3(na, nb, nc):
    """quadrature on S^3: w = (cos a, sin a cos b, sin a sin b cos c, sin a sin b sin c); total weight 2 pi^2"""
    x, wx = np.polynomial.legendre.leggauss(na)
    a, wa = (x + 1) * math.pi / 2, wx * math.pi / 2
    y, wy = np.polynomial.legendre.leggauss(nb)
    c = (np.arange(nc) + 0.5) * 2 * math.pi / nc
    A, Y, Cc = np.meshgrid(a, y, c, indexing='ij')
    W = wa[:, None, None] * np.sin(A) ** 2 * wy[None, :, None] * (2 * math.pi / nc)
    sb = np.sqrt(1 - Y * Y)
    return np.array([np.cos(A), np.sin(A) * Y, np.sin(A) * sb * np.cos(Cc), np.sin(A) * sb * np.sin(Cc)]).reshape(4, -1), W.ravel()


R2 = math.sqrt(2)


class Body:
    def __init__(self, gauge, grad2, nodes):
        self.g, self.grad2, (self.w, self.W) = gauge, grad2, nodes       # grad2 = |grad g|^2 at eigenvalues (Euclidean gradient in J_0)

    def lhs(self):
        x, wx = np.polynomial.legendre.leggauss(400)
        psi = (x + 1) * math.pi / 6                                       # psi in (0, pi/3), s = cos 3 psi, density of s uniform
        wt = wx * math.pi / 6 * np.sin(3 * psi) * 1.5
        l = [math.sqrt(2 / 3) * np.cos(psi + k * 2 * math.pi / 3) for k in (0, -1, 1)]
        l = -np.sort(-np.array(l), axis=0)
        g = self.g(*l)
        return math.pi ** 2 / 2 * (wt * g ** -4.0 * (np.sqrt(self.grad2(*l)) / g - 1)).sum()

    def section(self, psi, t):
        """vol_4(K cap (u^perp + t u)), u = unit diagonal matrix at the angle psi"""
        lam = np.array([math.cos(psi), math.cos(psi - 2 * math.pi / 3), math.cos(psi + 2 * math.pi / 3)]) * math.sqrt(2 / 3)
        lap = np.array([-math.sin(psi), -math.sin(psi - 2 * math.pi / 3), -math.sin(psi + 2 * math.pi / 3)]) * math.sqrt(2 / 3)
        w = self.w
        base = (t * lam[0], t * lam[1], t * lam[2])
        dirs = (lap[0] * w[0], lap[1] * w[0], lap[2] * w[0], w[1] / R2, w[2] / R2, w[3] / R2)
        f = lambda r: self.g(*eig3((base[0] + r * dirs[0], base[1] + r * dirs[1], base[2] + r * dirs[2], r * dirs[3], r * dirs[4], r * dirs[5])))
        lo, hi = np.zeros(w.shape[1]), np.full(w.shape[1], 4.0)
        for _ in range(32):
            mid = (lo + hi) / 2
            ins = f(mid) < 1
            lo, hi = np.where(ins, mid, lo), np.where(ins, hi, mid)
        return (self.W * ((lo + hi) / 2) ** 4).sum() / 4

    def D(self, s):
        psi = math.acos(s) / 3
        S0 = self.section(psi, 0.0)
        gr = (math.sqrt(5) - 1) / 2
        best = None
        for sg in (1, -1):
            lam = np.sort(np.array([math.cos(psi), math.cos(psi - 2 * math.pi / 3), math.cos(psi + 2 * math.pi / 3)]) * math.sqrt(2 / 3) * sg)[::-1]
            T = 0.98 / float(self.g(*[np.array(v) for v in lam]))
            a, b = 0.0, T
            c, d = b - gr * (b - a), a + gr * (b - a)
            fc, fd = self.section(psi, sg * c), self.section(psi, sg * d)
            for _ in range(12):
                if fc > fd:
                    b, d, fd = d, c, fc
                    c = b - gr * (b - a)
                    fc = self.section(psi, sg * c)
                else:
                    a, c, fc = c, d, fd
                    d = a + gr * (b - a)
                    fd = self.section(psi, sg * d)
            m = max(fc, fd, S0)
            best = m if best is None else max(best, m)
        return best - S0, S0

    def rhs(self, ns):
        x, wx = np.polynomial.legendre.leggauss(ns)
        s = (x + 1) / 2
        d = np.array([self.D(v) for v in s])
        return (wx / 2 * d[:, 0] * (1 + 1 / s ** 2)).sum(), s, d


def report(name, body, ns=7):
    L = body.lhs()
    R, s, d = body.rhs(ns)
    print('%-34s LHS %.6f  RHS %.6f  RHS/LHS %.4f   D/A at the nodes: %s' % (name, L, R, R / L, ' '.join('%.4f' % v for v in d[:, 0] / d[:, 1])), flush=True)
    return R / L


if __name__ == '__main__':
    k = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    nodes = sphere3(k, k, 2 * k)
    F = lambda a, b, c: math.sqrt(6) * (a ** 3 + b ** 3 + c ** 3)
    N = lambda a, b, c: np.sqrt(a * a + b * b + c * c)
    # smooth bodies: g = |x| (1 + eps F(x/|x|)); |grad g|^2 = g^2 + |grad_S g|^2, |grad_S F|^2 = 9 (1 - F^2)
    for eps in (0.02, 0.06, 0.11):
        g = lambda a, b, c, e=eps: N(a, b, c) * (1 + e * F(a, b, c) / N(a, b, c) ** 3)
        g2 = lambda a, b, c, e=eps: (1 + e * F(a, b, c)) ** 2 + e * e * 9 * (1 - F(a, b, c) ** 2)
        report('g = |x|(1 + %.2f F)' % eps, Body(g, g2, nodes))
    # polyhedral section: lambda_min >= -1 (the convex hull of a Veronese surface), and truncations lambda_max <= c
    for c0 in (2.0, 1.6, 1.25):
        g = lambda a, b, c, q=c0: np.maximum(-c, a / q)
        g2 = lambda a, b, c, q=c0: np.where(-c > a / q, 2 / 3, 2 / 3 / q ** 2)
        report('lambda_min >= -1, lambda_max <= %.2f' % c0, Body(g, g2, nodes))
