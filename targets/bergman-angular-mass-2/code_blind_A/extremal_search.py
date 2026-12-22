"""
Attempt to refute Theorem 1 numerically: minimise

    R(f) = m_{p,beta}(f; f^{-1}(Sigma_eps)) / m_{p,beta}(f; D)

over polynomials f(z) = a_1 z + ... + a_N z^N (so f(0)=0).  If Theorem 1 were false, the minimum for p=1, beta=0
would tend to 0 as N grows.  Above the threshold of Theorem 2 it does tend to 0.

Smoothed indicator chi_s(theta) = logistic((eps-|theta|)/s), s annealed; analytic gradient through FFTs; L-BFGS.
The numbers printed are the ratios with the SHARP indicator on a finer grid.
"""
import sys
import numpy as np
from scipy.optimize import minimize


class Grid:
    def __init__(self, N, beta, nr, nth):
        x, w = np.polynomial.legendre.leggauss(nr)
        # u = 1-r^2 = y^m (graded to the boundary when beta<0), dA = (1/2) d(r^2) dtheta
        m = 1 if beta >= 0 else max(1, int(np.ceil(2 / (1 + beta))))
        y = 0.5 * (x + 1)
        u = y ** m
        self.r = np.sqrt(1 - u)
        self.wr = 0.5 * 0.5 * w * m * y ** (m - 1) * u ** beta * (2 * np.pi / nth)
        self.nth = nth
        self.k = np.arange(1, N + 1)
        self.rk = self.r[:, None] ** self.k[None, :]

    def values(self, a):
        F = np.zeros((len(self.r), self.nth), complex)
        F[:, self.k] = self.rk * a[None, :]
        return np.fft.ifft(F, axis=1) * self.nth

    def adj(self, G):
        # g_k = int G conj(z)^k dmu
        H = np.fft.fft(G * self.wr[:, None], axis=1)[:, self.k]
        return (H * self.rk).sum(0)


def sharp_ratio(a, N, p, beta, eps, nr=240, nth=8192):
    g = Grid(N, beta, nr, nth)
    f = g.values(a)
    m = np.abs(f) ** p * g.wr[:, None]
    return m[np.abs(np.angle(f)) < eps].sum() / m.sum()


def make_obj(g, p, eps, s, scale):
    n = len(scale)

    def obj(x):
        a = (x[:n] + 1j * x[n:]) * scale
        f = g.values(a)
        af = np.abs(f) + 1e-300
        th = np.angle(f)
        q = np.clip((eps - np.abs(th)) / s, -60, 60)
        chi = 1 / (1 + np.exp(-q))
        dchi = -np.sign(th) * chi * (1 - chi) / s
        m = af ** p
        w = g.wr[:, None]
        Nn = (m * chi * w).sum()
        D = (m * w).sum()
        base = af ** (p - 2) * f
        gN = g.adj(base * (p * chi + 1j * dchi))
        gD = g.adj(base * p)
        R = Nn / D
        gr = (gN - R * gD) / D * scale
        return R, np.concatenate([gr.real, gr.imag])
    return obj


def taylor_fr(N, eps, r):
    """Taylor coefficients 1..N of f_r = 1-((1+rz)/(1-rz))^alpha (sign so that Sigma_eps is the avoided sector)."""
    al = 2 - 2 * eps / np.pi
    nth = 1 << 14
    rho = 1.0
    z = rho * np.exp(2j * np.pi * np.arange(nth) / nth)
    f = 1 - ((1 + r * z) / (1 - r * z)) ** al
    c = np.fft.fft(f) / nth
    return c[1:N + 1]


def search(N, p, beta, eps, starts, seed=0):
    rng = np.random.default_rng(seed)
    g = Grid(N, beta, max(24, int(0.6 * N) + 16), max(128, 8 * N))
    scale = np.arange(1, N + 1) ** (0.5 * 0)
    best, abest = np.inf, None
    for a0 in starts:
        a = np.zeros(N, complex)
        a[:min(N, len(a0))] = a0[:N]
        a = a / np.sqrt((np.abs(a) ** 2).sum())
        for s in (0.3, 0.1, 0.04, 0.015):
            obj = make_obj(g, p, eps, s, scale)
            x0 = np.concatenate([(a / scale).real, (a / scale).imag])
            res = minimize(obj, x0, jac=True, method="L-BFGS-B", options=dict(maxiter=400, maxcor=20))
            a = (res.x[:N] + 1j * res.x[N:]) * scale
            a = a / np.sqrt((np.abs(a) ** 2).sum())
        R = sharp_ratio(a, N, p, beta, eps)
        if R < best:
            best, abest = R, a
    return best, abest


if __name__ == "__main__":
    Ns = [1, 2, 4, 8, 16, 32, 64, 128]
    cases = [(1.0, 0.0, 1 / 2), (1.0, 0.0, 1 / 4), (1.0, 0.0, 1 / 8), (2.0, 0.0, 1 / 3), (1.0, -0.5, 1 / 6)]
    if len(sys.argv) > 1:
        cases = [tuple(float(eval(v)) for v in arg.split(",")) for arg in sys.argv[1:]]
    print("minimal ratio found over polynomials of degree N with f(0)=0")
    print("   p   beta  eps/pi  q-(2+beta) " + " ".join(f"N={N:<8d}" for N in Ns))
    for p, beta, e in cases:
        eps = e * np.pi
        row, prev = [], None
        for N in Ns:
            rng = np.random.default_rng(N)
            starts = [taylor_fr(N, eps, 1 - c / N) if N > 1 else np.array([1.0 + 0j]) for c in (1.0, 3.0)]
            starts += [(rng.normal(size=N) + 1j * rng.normal(size=N)) for _ in range(2)]
            if prev is not None:
                starts.append(prev)
                starts.append(np.concatenate([prev, 0.05 * (rng.normal(size=N) + 1j * rng.normal(size=N)) / np.sqrt(N)])[:N]
                              if N > len(prev) else prev)
            R, prev = search(N, p, beta, eps, starts)
            row.append(R)
        q = p * (2 - 2 * e)
        print(f"{p:5.2f} {beta:5.2f} {e:7.4f} {q-2-beta:9.3f}   " + " ".join(f"{x:<10.5f}" for x in row), flush=True)
