"""Evidence only. Checks the kernel identities used for R1 (single-threaded).

(I1)  int P_t(v) k(w-v) dv      = w (|w|^2+t^2)^{-(s+1)/2}
(I2)  int P_t(v) v.k(w-v) dv    = -t^2 (|w|^2+t^2)^{-(s+1)/2}
with k(u) = u|u|^{-s-1} on R^m, P_t(v) = c t^{2nu}(|v|^2+t^2)^{-(m+2nu)/2}, nu=(m+1-s)/2, int P_t = 1.
Also the Melnikov triangle identity for K(x)=x/|x|^2 in R^5.
"""
import math

import numpy as np
from scipy import integrate, special


def Pt(m, s, t, r2):
    nu = (m + 1 - s) / 2
    c = math.exp(special.gammaln(m / 2 + nu) - (m / 2) * math.log(math.pi) - special.gammaln(nu))
    return c * t ** (2 * nu) * (r2 + t * t) ** (-(m + 2 * nu) / 2)


def check_m2(s, t, w):
    # polar coordinates centred at w: v = w + rho e_a, k(w - v) = -e_a rho^{-s}
    w = np.array(w, float)

    def integrand(rho, a, comp):
        e = np.array([math.cos(a), math.sin(a)])
        v = w + rho * e
        p = Pt(2, s, t, v @ v)
        kk = -e * rho ** (-s)
        if comp == 0:
            return p * kk[0] * rho
        if comp == 1:
            return p * kk[1] * rho
        return p * (v @ kk) * rho

    out = []
    for comp in range(3):
        val = 0.0
        # split radial range for accuracy
        for (r0, r1) in [(0, 0.5), (0.5, 5), (5, 100), (100, np.inf)]:
            v_, _ = integrate.dblquad(lambda rho, a: integrand(rho, a, comp), 0, 2 * math.pi, r0, r1,
                                      epsabs=1e-11, epsrel=1e-9)
            val += v_
        out.append(val)
    W2 = w @ w + t * t
    exact = [w[0] * W2 ** (-(s + 1) / 2), w[1] * W2 ** (-(s + 1) / 2), -t * t * W2 ** (-(s + 1) / 2)]
    return out, exact


def check_m1(s, t, w):
    def i1(v):
        u = w - v
        return Pt(1, s, t, v * v) * math.copysign(abs(u) ** (-s), u)

    def i2(v):
        u = w - v
        return Pt(1, s, t, v * v) * v * math.copysign(abs(u) ** (-s), u)

    a = 0.0
    b = 0.0
    for (lo, hi) in [(-np.inf, w - 1), (w - 1, w), (w, w + 1), (w + 1, np.inf)]:
        a += integrate.quad(i1, lo, hi, limit=400, epsabs=1e-12)[0]
        b += integrate.quad(i2, lo, hi, limit=400, epsabs=1e-12)[0]
    W2 = w * w + t * t
    return (a, b), (w * W2 ** (-(s + 1) / 2), -t * t * W2 ** (-(s + 1) / 2))


def melnikov(rng):
    K = lambda x: x / (x @ x)
    worst = 0.0
    for _ in range(2000):
        x = rng.normal(size=(3, 5))
        tot = 0.0
        for (i, j, k) in [(0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)]:
            tot += K(x[i] - x[j]) @ K(x[i] - x[k])
        a = np.linalg.norm(x[1] - x[2]); b = np.linalg.norm(x[0] - x[2]); c = np.linalg.norm(x[0] - x[1])
        area = 0.5 * np.linalg.norm(np.cross(x[1, :3] - x[0, :3], x[2, :3] - x[0, :3])) if False else None
        # circumradius via Gram determinant (works in R^5)
        u = x[1] - x[0]; v = x[2] - x[0]
        area = 0.5 * math.sqrt(max((u @ u) * (v @ v) - (u @ v) ** 2, 0.0))
        curv2 = (4 * area / (a * b * c)) ** 2
        worst = max(worst, abs(tot - curv2) / curv2)
    return worst


if __name__ == "__main__":
    for (s, t, w) in [(1.5, 0.7, (0.3, -0.2)), (1.0, 1.3, (1.1, 0.4)), (1.9, 0.4, (-0.5, 0.25)), (0.6, 0.9, (0.2, 0.7))]:
        got, ex = check_m2(s, t, w)
        print(f"m=2 s={s} t={t} w={w}: numeric={np.round(got, 9)} exact={np.round(ex, 9)}")
    for (s, t, w) in [(0.3, 0.8, 0.45), (0.7, 1.5, -1.2), (0.95, 0.3, 0.1)]:
        got, ex = check_m1(s, t, w)
        print(f"m=1 s={s} t={t} w={w}: numeric={np.round(got, 9)} exact={np.round(ex, 9)}")
    print("Melnikov identity, max rel. error over 2000 random triangles in R^5:", melnikov(np.random.default_rng(1)))
