# Curated by Paata Ivanisvili
# Sanity test of the stationarity identity (A) of the blind report n045_EK, Section 3.1:
#    D'(r) = (a/r) D(r) + 2 J(r),   a = k - alpha = s - 1,  weight y^(1-alpha),
# in the toy case k = 1, 0 < s < 1 (alpha = 2 - s in (1,2)): lambda = sum of unit masses at the integers
# (force free by symmetry), arbitrary centre x0 (not a point of the support).
# Counter-test: points 0 and 1 only (not force free) -> the identity must fail beyond the first point.
import numpy as np
from scipy.integrate import quad
from scipy.special import zeta


def make_grad(s, pts=None):
    M = 60

    def grad(x, y):
        # gradient of sum_j (1-s)^(-1)|X-j|^(1-s): sum_j (X-j)|X-j|^(-s-1), symmetric summation
        if pts is not None:
            j = np.array(pts, float)
            w = ((x - j) ** 2 + y * y) ** (-(s + 1) / 2)
            return np.sum((x - j) * w), y * np.sum(w)
        j = np.arange(-M, M + 1, dtype=float)
        w = ((x - j) ** 2 + y * y) ** (-(s + 1) / 2)
        gx, gy = np.sum((x - j) * w), y * np.sum(w)
        # tail |j|>M by expansion in (x,y): F_x ~ -2 s x sum j^(-s-1) + O(j^(-s-3)), F_y ~ 2 y sum j^(-s-1)
        z1, z3 = zeta(s + 1, M + 1), zeta(s + 3, M + 1)
        gx += -2 * s * x * z1 - (s * (s + 1) * (s + 2) / 3) * x ** 3 * z3 + s * (s + 1) * (s + 2) * 0 * z3
        gx += (s + 1) * (s + 2) * x * y * y * z3
        gy += 2 * y * z1 + (s + 1) * (s + 2) * y * x * x * z3 - (s + 1) * y ** 3 * z3
        return gx, gy

    return grad


def circle(s, x0, r, grad, sing):
    al = 2 - s

    def f(t, radial):
        x, y = x0 + r * np.cos(t), r * np.sin(t)
        gx, gy = grad(x, y)
        v = (gx * np.cos(t) + gy * np.sin(t)) ** 2 if radial else gx * gx + gy * gy
        return v

    # weight y^(1-al) = r^(1-al) sin(t)^(1-al), exponent s-1 > -1: substitute t = u^(1/s)
    def half(radial, left):
        g = lambda u: f(u ** (1 / s) if left else np.pi - u ** (1 / s), radial) * (np.sin(u ** (1 / s)) / u ** (1 / s)) ** (s - 1) / s
        return quad(g, 0, (np.pi / 2) ** s, limit=400, epsabs=1e-11, epsrel=1e-10)[0]

    tot = half(False, True) + half(False, False)
    rad = half(True, True) + half(True, False)
    return r ** (1 - al) * r * tot, r ** (1 - al) * r * rad  # D', J


def run(s, x0, radii, pts=None):
    grad = make_grad(s, pts)
    dists = sorted({abs(x0 - j) for j in range(-5, 6)} if pts is None else {abs(x0 - j) for j in pts})
    a = s - 1
    for r in radii:
        br = [0.0] + [d for d in dists if d < r] + [r]
        D = 0.0
        for lo, hi in zip(br[:-1], br[1:]):
            mid = (lo + hi) / 2
            p = 1 / (1 - s)  # singularity |rho-d|^(-s) at the lattice distances
            D += quad(lambda u: circle(s, x0, lo + u ** p, grad, None)[0] * p * u ** (p - 1), 0, (mid - lo) ** (1 / p), limit=100, epsrel=1e-6)[0]
            D += quad(lambda u: circle(s, x0, hi - u ** p, grad, None)[0] * p * u ** (p - 1), 0, (hi - mid) ** (1 / p), limit=100, epsrel=1e-6)[0]
        Dp, J = circle(s, x0, r, grad, None)
        print(f"s={s} x0={x0} r={r}: D={D:.7f}   (r/a)(D'-2J)={(r / a) * (Dp - 2 * J):.7f}")


if __name__ == "__main__":
    print("lattice (force free):")
    run(0.4, 0.3, (0.2, 0.5, 1.0))
    run(0.7, 0.3, (0.2, 0.5))
    print("two points 0 and 1 only (not force free, identity must fail for r beyond a point):")
    run(0.4, 0.3, (0.2, 0.5), pts=(0, 1))
