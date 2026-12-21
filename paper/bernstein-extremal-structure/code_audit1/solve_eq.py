# Curated by Paata Ivanisvili
# Independent numerical solution of  L sin v(x) sinh u(x) = x^p  (x > 0), evidence only.
# Variable s = log x, unknown g(s) = d v(e^s)/ds.  With t = e^tau
#   u(x) - x = (1/pi) int_0^oo log|(t+x)/(t-x)| v'(t) dt = (1/pi) int_R log coth(|s-tau|/2) g(tau) dtau ,
# a convolution whose symbol is tanh(pi w/2)/w.  Sinc discretisation, Newton's method.
import sys
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import sici

np.seterr(all="ignore")


def kernels(N, h):
    """k[n] = h * sinc-interpolated kernel of u - x,  c[n] = h*(1/2 + Si(pi n)/pi)."""
    n = np.arange(-(N - 1), N)
    W = np.pi / h
    # composite Gauss-Legendre on (0, W) for (1/pi) int tanh(pi w/2)/w cos(w n h) dw
    panels = int(max(40, N * 1.0))
    xg, wg = leggauss(24)
    edges = np.linspace(0, W, panels + 1)
    mid = 0.5 * (edges[1:] + edges[:-1])
    hw = 0.5 * (edges[1:] - edges[:-1])
    w = (mid[:, None] + hw[:, None] * xg[None, :]).ravel()
    ww = (hw[:, None] * wg[None, :]).ravel()
    f = np.tanh(np.pi * w / 2) / w * ww
    k = np.array([np.dot(f, np.cos(w * (j * h))) for j in range(N)]) / np.pi * h
    kfull = np.concatenate([k[:0:-1], k])
    c = h * (0.5 + sici(np.pi * n)[0] / np.pi)
    return kfull, c


class Solver:
    def __init__(self, p, h, xmin, xmax):
        self.p = p
        self.h = h
        self.s = np.arange(np.log(xmin), np.log(xmax) + h / 2, h)
        self.N = len(self.s)
        k, c = kernels(self.N, h)
        idx = np.arange(self.N)[:, None] - np.arange(self.N)[None, :] + self.N - 1
        self.K = k[idx]
        self.C = c[idx]                # int_{-oo}^{s_j} g
        self.D = h - self.C            # int_{s_j}^{oo} g
        self.x = np.exp(self.s)

    def fields(self, g):
        u = self.x + self.K @ g
        V = self.C @ g
        T = self.D @ g
        return u, V, T

    def residual(self, g, logL, branch):
        u, V, T = self.fields(g)
        if branch == -1:               # v -> pi: use pi - v = tail for the sine where v > pi/2
            up = V > np.pi / 2
            sn = np.where(up, np.sin(T), np.sin(V))
            ct = np.where(up, -np.cos(T) / np.sin(T), np.cos(V) / np.sin(V))
        else:
            up = np.arange(self.N) > np.argmax(V)
            sn = np.where(up, np.sin(-T), np.sin(V))
            ct = np.where(up, np.cos(T) / np.sin(-T), np.cos(V) / np.sin(V))
        r = np.log(sn) + np.log(np.sinh(u)) + logL - self.p * self.s
        return r, u, V, T, up, ct

    def solve(self, g, logL, branch, verbose=False, tol=1e-11, maxit=60):
        N = self.N
        for it in range(maxit):
            r, u, V, T, up, ct = self.residual(g, logL, branch)
            # derivative of log sin v with respect to g
            dV = np.where(up[:, None], -self.D, self.C)      # dv = -(d tail) or + d(int)
            J = ct[:, None] * dV + (np.cosh(u) / np.sinh(u))[:, None] * self.K
            if branch == -1:
                A = np.zeros((N + 1, N + 1))
                A[:N, :N] = J
                A[:N, N] = 1
                A[N, :N] = self.h
                b = np.concatenate([-r, [np.pi - self.h * g.sum()]])
                d = np.linalg.lstsq(A, b, rcond=1e-14)[0]
                dg, dl = d[:N], d[N]
            else:
                A = np.zeros((N + 1, N))
                A[:N] = J
                A[N] = self.h
                b = np.concatenate([-r, [-self.h * g.sum()]])
                dg = np.linalg.lstsq(A, b, rcond=1e-14)[0]
                dl = 0.0
            lam = 1.0
            r0 = np.linalg.norm(b)
            while lam > 1e-6:
                g1, l1 = g + lam * dg, logL + lam * dl
                rr = self.residual(g1, l1, branch)[0]
                c = (np.pi if branch == -1 else 0.0) - self.h * g1.sum()
                nr = np.sqrt(np.sum(rr ** 2) + c * c)
                if np.isfinite(nr) and nr < (1 - 0.1 * lam) * r0:
                    break
                lam /= 2
            g, logL = g1, l1
            if verbose:
                print(it, "res", r0, "->", nr, "lam", lam, "L", np.exp(logL))
            if nr < tol or lam <= 1e-6 or np.linalg.norm(dg) < 1e-13:
                break
        return g, logL, nr

    def upper(self, g, y):
        """Poisson integral of v at iy: (2/pi) int arctan(y/t) v'(t) dt  (v(0)=0)."""
        y = np.atleast_1d(y)
        return np.array([2 / np.pi * self.h * np.sum(np.arctan2(yy, self.x) * g) for yy in y])


def alternation(S, g, count):
    """points y with y + P v(iy) = j pi, j = 1..count, by bisection (value v(oo) - ... handled exactly)."""
    pts = []
    for j in range(1, count + 1):
        a, b = max((j - 1) * np.pi, 1e-12), j * np.pi
        f = lambda y: y + S.upper(g, y)[0] - j * np.pi
        for _ in range(80):
            m = 0.5 * (a + b)
            if f(m) > 0:
                b = m
            else:
                a = m
        pts.append(0.5 * (a + b))
    return np.array(pts)


if __name__ == "__main__":
    h = float(sys.argv[1]) if len(sys.argv) > 1 else 0.05
    for p in (0.5, 1.0, 1.5, 2.5, 3.0, 4.5):
        s = abs(np.sin(np.pi * p / 2))
        q = p / 2 if p < 2 else p - 1        # v ~ const * x^q at 0
        S = Solver(p, h, 10 ** (-8.0 / q), 25.0)
        x = S.x
        # starting values: v = pi x^q/(x^q + c) damped
        best = None
        for c in (2.0, 4.0, 8.0, 1.0, 0.5):
            v0 = lambda t: 2 * np.arctan(t ** q * np.exp(np.minimum(t, 600.0)) / (c * (1 + t) ** (p + q)))
            g0 = (v0(np.exp(S.s + 1e-4)) - v0(np.exp(S.s - 1e-4))) / 2e-4
            g0 *= np.pi / (S.h * g0.sum())
            g, l, nr = S.solve(g0, np.log(0.4 / s), -1, verbose='-v' in sys.argv)
            if np.isfinite(nr) and (best is None or nr < best[2]):
                best = (g, l, nr)
            if np.isfinite(nr) and nr < 1e-8:
                break
        g, l, nr = best
        L = np.exp(l)
        u, V, T = S.fields(g)
        c1 = 2 / np.pi * S.h * np.sum(T * x)
        pts = alternation(S, g, 5)
        print("p=%.2f N=%d res=%.1e  L0|s| = %.10f  c1 = %.6f  min x v'/(pi-v) (1e-3<x<20) %.2e  min(u-x)/x %.3e"
              % (p, S.N, nr, L * s, c1, (g / T)[(x > 1e-3) & (x < 20)].min(), ((u - x) / x)[(x > 1e-3) & (x < 20)].min()))
        print("      x_k      ", " ".join("%.6f" % t for t in pts))
        print("      gaps     ", " ".join("%.6f" % t for t in np.diff(np.concatenate([[0], pts]))))
        rho = T[(x > 8) & (x < 25)]
        xx = x[(x > 8) & (x < 25)]
        print("      rho(x) L0 e^x/(2 x^p) at x=%.2f, %.2f, %.2f: %.5f %.5f %.5f" % (
            xx[0], xx[len(xx) // 2], xx[-1], *[rho[i] * L * np.exp(xx[i]) / (2 * xx[i] ** p) for i in (0, len(xx) // 2, -1)]))
