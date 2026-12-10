"""Configurations [0,d] u {p} u [1, inf), 0 < d < p < 1 (Theorem G, n = 2, first component nondegenerate).  [numerical]
By Theorem G(ii) (and Lemma D), with D = (0,d) u (1,inf):
  rho_1(x) = (x(d-x))^s G_1(x) on (0,d),  G_1(x) = c[ wp (p(p-d))^-s/(p-x) + int_1^inf rho_2(y) (y(y-d))^-s/(y-x) dy ],
  rho_2(x) = (x-1)^s G_2(x) on (1,inf),   G_2(x) = b + c[ wp (1-p)^-s/(x-p) + int_0^d rho_1(z) (1-z)^-s/(x-z) dz ].
For given (wp, b) this linear system is solved by a Gauss-Jacobi Nystrom method for G_1.  The measure is reflectionless iff
W(0) = W(1) and W(p) = W(1) (W is constant on [0,d] and on [1,inf) by construction).  These are two homogeneous linear conditions on
(wp, b); a configuration exists iff the 2x2 determinant vanishes with a positive kernel vector.
Check: as d -> 0 the zero of the determinant should tend to p_* of Theorem AH(b) (0.58402 for beta = 0.5).
"""
import sys
import numpy as np
from scipy import integrate, special, optimize

EPS = dict(epsabs=1e-13, epsrel=1e-12, limit=200)


class Config:
    def __init__(self, beta, d, p, N=24):
        self.beta, self.s = beta, beta / 2
        self.c = np.sin(np.pi * self.s) / np.pi
        self.d, self.p, self.N = d, p, N
        s = self.s
        t, w = special.roots_jacobi(N, s, s)
        self.z = d * (1 + t) / 2
        self.wz = w * (d / 2) ** (1 + 2 * s)   # int_0^d (z(d-z))^s f(z) dz ~ sum wz f(z)
        self._build()

    def _w(self, y):
        return (y * (y - self.d)) ** (-self.s)

    def _int1inf(self, f):
        # int_1^inf (y-1)^s f(y) dy, f smooth on [1, inf) with f = O(y^-1-) at infinity
        s = self.s
        a = integrate.quad(f, 1, 2, weight='alg', wvar=(s, 0), **EPS)[0]
        b = integrate.quad(lambda y: (y - 1) ** s * f(y), 2, np.inf, **EPS)[0]
        return a + b

    def _build(self):
        N, z, d, p, s, c = self.N, self.z, self.d, self.p, self.s, self.c
        hb = np.array([self._int1inf(lambda y, x=x: self._w(y) / (y - x)) for x in z])
        hp = np.array([self._int1inf(lambda y, x=x: self._w(y) / ((y - x) * (y - p))) for x in z])
        H = np.zeros((N, N))
        for i in range(N):
            for k in range(i, N):
                H[i, k] = H[k, i] = self._int1inf(lambda y, x=z[i], zz=z[k]: self._w(y) / ((y - x) * (y - zz)))
        Kmat = c * c * H * (self.wz * (1 - z) ** (-s))[None, :]
        Amat = np.eye(N) - Kmat
        rhs_p = c * ((p * (p - d)) ** (-s) / (p - z) + c * (1 - p) ** (-s) * hp)
        rhs_b = c * hb
        self.g_p = np.linalg.solve(Amat, rhs_p)   # G_1 at nodes for (wp, b) = (1, 0)
        self.g_b = np.linalg.solve(Amat, rhs_b)   # for (wp, b) = (0, 1)
        self.cond = np.linalg.cond(Amat)

    def G1_poly(self, g):
        t = 2 * self.z / self.d - 1
        return np.polynomial.legendre.Legendre.fit(t, g, self.N - 1, domain=[-1, 1])

    def G2(self, x, wp, b, g):
        s, c, p = self.s, self.c, self.p
        return b + c * (wp * (1 - p) ** (-s) / (x - p) + np.sum(self.wz * g * (1 - self.z) ** (-s) / (x - self.z)))

    def k(self, t):
        return np.sign(t) * abs(t) ** (-self.beta) if t != 0 else 0.0

    def field_diff(self, t, wp, b, g):
        """W(t) - W(1) for t <= p (t = 0 or t = p) or t in (0,d) or t > 1"""
        s, beta, d, p = self.s, self.beta, self.d, self.p
        val = wp * (self.k(t - p) - self.k(1 - p))
        G1 = self.G1_poly(g)
        g1 = lambda y: G1(2 * y / d - 1)
        # interval part: int_0^d [k(t-y) - k(1-y)] (y(d-y))^s G1(y) dy
        if t == 0:
            a1 = -integrate.quad(lambda y: g1(y) * (d - y) ** s, 0, d, weight='alg', wvar=(s - beta, 0), **EPS)[0]
            a2 = -integrate.quad(lambda y: (1 - y) ** (-beta) * g1(y), 0, d, weight='alg', wvar=(s, s), **EPS)[0]
            val += a1 + a2
        elif 0 < t < d:
            a1 = integrate.quad(lambda y: (d - y) ** s * g1(y), 0, t, weight='alg', wvar=(s, -beta), **EPS)[0]
            a2 = -integrate.quad(lambda y: y ** s * g1(y), t, d, weight='alg', wvar=(-beta, s), **EPS)[0]
            a3 = -integrate.quad(lambda y: (1 - y) ** (-beta) * g1(y), 0, d, weight='alg', wvar=(s, s), **EPS)[0]
            val += a1 + a2 + a3
        else:
            val += integrate.quad(lambda y: (self.k(t - y) - self.k(1 - y)) * g1(y), 0, d, weight='alg', wvar=(s, s), **EPS)[0]
        # half-line part: int_1^inf [k(t-x) - k(1-x)] (x-1)^s G2(x) dx
        G2 = lambda x: self.G2(x, wp, b, g)
        if t < 1:
            # (x-1)^-beta - (x-t)^-beta = (x-1)^-beta * one_minus(x), computed without cancellation
            one_minus = lambda x: -np.expm1(beta * np.log1p(-(1 - t) / (x - t)))
            kd = lambda x: (x - 1) ** (-beta) * one_minus(x)
            a = integrate.quad(lambda x: one_minus(x) * G2(x), 1, 2, weight='alg', wvar=(s - beta, 0), **EPS)[0]
            # tail via u = x^-s
            tail = integrate.quad(lambda u: kd(u ** (-1 / s)) * (u ** (-1 / s) - 1) ** s * G2(u ** (-1 / s)) * u ** (-1 / s - 1) / s,
                                  0, 2 ** (-s), **EPS)[0]
            val += a + tail
        else:
            raise NotImplementedError
        return val

    def det_and_kernel(self):
        r = np.array([[self.field_diff(0.0, 1, 0, self.g_p), self.field_diff(0.0, 0, 1, self.g_b)],
                      [self.field_diff(self.p, 1, 0, self.g_p), self.field_diff(self.p, 0, 1, self.g_b)]])
        return np.linalg.det(r), r


def solve_p(beta, d, N=24, lo=None, hi=0.97):
    f = lambda p: Config(beta, d, p, N).det_and_kernel()[0]
    lo = lo if lo is not None else d + 0.02
    ps = np.linspace(lo, hi, 12)
    vals = [f(p) for p in ps]
    for a, b, fa, fb in zip(ps[:-1], ps[1:], vals[:-1], vals[1:]):
        if fa * fb < 0:
            return optimize.brentq(f, a, b, xtol=1e-12)
    return None


if __name__ == "__main__":
    beta = float(sys.argv[1]) if len(sys.argv) > 1 else 0.5
    mode = sys.argv[2] if len(sys.argv) > 2 else "scan"
    print(f"beta={beta} mode={mode}")
    if mode == "scan":
        for d in [0.02, 0.05, 0.1, 0.2]:
            for p in [0.45, 0.55, 0.6, 0.7, 0.8]:
                if p <= d + 0.05:
                    continue
                C = Config(beta, d, p)
                D, r = C.det_and_kernel()
                print(f"  d={d} p={p}: det={D:.4e} rows={np.array2string(r, precision=5)} cond={C.cond:.2e}")
                sys.stdout.flush()
    elif mode == "curve":
        for d in [0.001, 0.005, 0.01, 0.02, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]:
            p = solve_p(beta, d)
            if p is None:
                print(f"  d={d}: no sign change of det in p")
                continue
            C = Config(beta, d, p)
            D, r = C.det_and_kernel()
            wp, b = 1.0, -r[0, 0] / r[0, 1]
            g = wp * C.g_p + b * C.g_b
            checks = [C.field_diff(t, wp, b, g) - C.field_diff(0.0, wp, b, g) for t in (d / 3, 2 * d / 3)]
            res = [C.field_diff(0.0, wp, b, g), C.field_diff(p, wp, b, g)]
            print(f"  d={d}: p(d)={p:.10f}  b/wp={b:.8f}  [W(0)-W(1), W(p)-W(1)]=[{res[0]:.2e}, {res[1]:.2e}]  "
                  f"W(d/3)-W(0)={checks[0]:.2e}  W(2d/3)-W(0)={checks[1]:.2e}  min G1={min(g):.3e}")
            sys.stdout.flush()
    elif mode == "conv":
        d = 0.2
        for N in (12, 16, 24, 32):
            p = solve_p(beta, d, N=N, lo=0.6, hi=0.7)
            print(f"  d={d} N={N}: p(d)={p:.12f}")
            sys.stdout.flush()
