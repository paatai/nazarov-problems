# Curated by Paata Ivanisvili
"""Independent numerical checks of the printed statements (floating point, evidence only).
Zonal even functions f(theta) = g(x), x = theta_1, on S^{n-1}; even Gegenbauer polynomials up to degree 2J; Gauss-Jacobi quadrature.
T_k acts on degree 2j by lambda_k m_j(k), m_j(k) = (-1)^j prod_{i<j} (2i+k)/(2i+n-k); the kernel |<.,.>|^beta has the multipliers kappa m_j(-beta)."""
import numpy as np
from scipy.special import roots_jacobi, gammaln

rng = np.random.default_rng(3)
J, Q = 160, 700


class Zonal:
    def __init__(self, n):
        self.n = n; a = (n - 3) / 2
        x, w = roots_jacobi(Q, a, a); self.x, self.w = x, w / w.sum()
        P = np.zeros((2 * J + 2, Q)); P[0] = 1; P[1] = x           # Legendre polynomials in dimension n, P_l(1) = 1
        for l in range(1, 2 * J + 1): P[l + 1] = ((2 * l + n - 2) * x * P[l] - l * P[l - 1]) / (l + n - 2)
        self.P = P[0:2 * J + 1:2]; self.N = (self.P ** 2 @ self.w)

    def mult(self, k):
        i = np.arange(J); return np.concatenate([[1], np.cumprod(-(2 * i + k) / (2 * i + self.n - k))])

    def op(self, f, m): return (m * ((self.P * f) @ self.w) / self.N) @ self.P

    def mean(self, f): return f @ self.w

    def R(self, f, k): q, p = self.n / k, self.n / (self.n - k); return self.mean(abs(self.op(f, self.mult(k))) ** q) ** (1 / q) / self.mean(abs(f) ** p) ** (1 / p)


def bodies(Z, count):
    x = Z.x
    for _ in range(count):
        g = np.ones(Q)
        for _ in range(rng.integers(1, 4)):
            c, h, s = rng.random(), rng.exponential(2.0), rng.uniform(0.08, 0.6); g = g + h * (np.exp(-((x - c) / s) ** 2) + np.exp(-((x + c) / s) ** 2))
        yield g


def dist_volume(Z, rho):                      # min over ellipsoids of revolution of |K triangle E| / |K|
    from scipy.optimize import minimize
    n, x = Z.n, Z.x; v = Z.mean(rho ** n)
    F = lambda p: Z.mean(abs(rho ** n - (np.exp(p[0]) * x ** 2 + np.exp(p[1]) * (1 - x ** 2)) ** (-n / 2))) / v
    return min(minimize(F, [a, b], method='Nelder-Mead').fun for a in (-1, 1) for b in (-1, 1))


if __name__ == '__main__':
    for n, k in [(3, 1), (5, 2), (7, 3), (4, 1.5), (6, 2.3)]:
        Z = Zonal(n); b = n - 2 * k; w1 = w2 = w4 = w6 = -9; q = n / k
        for g in bodies(Z, 150):
            rho = g / Z.mean(g ** n) ** (1 / n); f = rho ** (n - k); r = Z.R(f, k)                # |K| = |B|
            if b < 2:
                G = Z.op(rho ** (n + b), Z.mult(-b)); w1 = max(w1, r ** (2 * k * q) * Z.mean(G ** (-n / b)) ** b)       # Theorem 1: <= 1
            t = np.exp(np.linspace(-3, 3, 241))                                                        # Theorem 2, diagonal A of determinant 1
            M = min(Z.mean(rho ** (n + b) * (s ** (2 * (n - 1)) * Z.x ** 2 + s ** -2 * (1 - Z.x ** 2)) ** (b / 2)) for s in t ** (1 / n))
            w2 = max(w2, r ** 2 / M)
            T = lambda f: (lambda u: abs(u) ** (q - 2) * u)(Z.op(f, Z.mult(k)))
            w6 = max(w6, r - Z.R(T(f), k))                                                              # Theorem 6(a): <= 0
            a1, a2 = Z.mean(rho ** (n + 2) * Z.x ** 2) * n, Z.mean(rho ** (n + 2) * (1 - Z.x ** 2)) * n / (n - 1)
            L2 = (a1 * a2 ** (n - 1)) ** (1 / n)
            if _ := (L2 < 1.6): w4 = max(w4, dist_volume(Z, rho) ** 2 / (4 * n * n / (n + 2) * (L2 - 1)))       # Theorem 4(b): <= 1
        print(f"(n,k)=({n},{k}): max of Thm 1 = {w1:.6f}, Thm 2 = {w2:.6f}, Thm 4(b) = {w4:.4f}, R(f)-R(T f) = {w6:.2e}", flush=True)
    for n, k in [(5, 2), (7, 2), (8, 3)]:                                                             # Theorem 6(b)
        Z = Zonal(n); q = n / k; T = lambda f: (lambda u: abs(u) ** (q - 2) * u)(Z.op(f, Z.mult(k)))
        for h in (3.0, -1.5):
            f = 1 + h * np.exp(-((abs(Z.x) - 1) / 0.03) ** 2); out = [1 - Z.R(f, k)]
            for _ in range(40): f = T(f); f = f / Z.mean(abs(f) ** (n / (n - k))) ** ((n - k) / n); out.append(1 - Z.R(f, k))
            print(f"iteration (n,k)=({n},{k}), spike {h}: 1-R = " + ' '.join(f"{v:.1e}" for v in out[::8]), flush=True)
