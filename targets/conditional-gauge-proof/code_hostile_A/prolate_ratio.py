"""Independent check of constructor A, Section 6.1 (R^3, q = lam * 1_{B(0,1)}).

Ratio R(x, y) = (G_2(x,y)/G(x,y)) / theta,  theta = lam/2,
G_2/G = lam/(4 pi) * I(x,y),  I(x,y) = int_{B_1} |x-y| / (|x-z||z-y|) dz.

Prolate spheroidal coordinates with foci x, y on the e1-axis (centre m, half focal distance a):
  |z-x| = a(xi+eta), |z-y| = a(xi-eta), dz = a^3 (xi^2-eta^2) dxi deta dphi,
so the integrand |x-y| dz / (|x-z||z-y|) = 2 a^2 dxi deta dphi and
  I = 4 pi a^2 * Area{(xi,eta) in [1,inf)x[-1,1] : z in B_1},
  R = I/(2 pi) = 2 a^2 * Area.
|z|^2 = m^2 + 2 m a xi eta + a^2 (xi^2 + eta^2 - 1).

Symmetric pairs x = -s e1, y = s e1 (m = 0, a = s) give the closed form
  R(s) = 2 s + 2 (1 + s^2) arctan(s) - 4 s^2          (s <= 1)
  R(s) = 2 (1 + s^2) arctan(1/s) - 2 s                (s >= 1).
"""
import numpy as np
from scipy import integrate, optimize


def area(m, a):
    def width(eta):
        disc = (a * a - m * m) * (1 - eta * eta) + 1.0
        if disc < 0:
            return 0.0
        r = np.sqrt(disc)
        xp = (-m * eta + r) / a
        xm = (-m * eta - r) / a
        lo = max(1.0, xm)
        return max(0.0, xp - lo)

    val, _ = integrate.quad(width, -1.0, 1.0, limit=400, epsabs=1e-13, epsrel=1e-12)
    return val


def R_pair(x1, y1):
    m = 0.5 * (x1 + y1)
    a = 0.5 * abs(y1 - x1)
    return 2 * a * a * area(m, a)


def R_sym_closed(s):
    if s <= 1:
        return 2 * s + 2 * (1 + s * s) * np.arctan(s) - 4 * s * s
    return 2 * (1 + s * s) * np.arctan(1 / s) - 2 * s


if __name__ == "__main__":
    print("symmetric pairs: closed form vs prolate quadrature")
    for s in [0.1, 0.25, 0.4, 0.5, 0.6, 0.7, 0.73, 0.8, 1.0, 1.5, 2.0]:
        print(f"  s={s:5.3f}  closed={R_sym_closed(s):.6f}  prolate={R_pair(-s, s):.6f}")
    print("pi - 2 =", np.pi - 2, " 2*5*atan(1/2)-4 =", 10 * np.arctan(0.5) - 4)
    # critical point of the symmetric closed form: R'(s) = 4 + 4 s atan(s) - 8 s = 0
    s_star = optimize.brentq(lambda s: 1 + s * np.arctan(s) - 2 * s, 0.5, 0.9)
    print(f"symmetric max: s*={s_star:.6f}  R(s*)={R_sym_closed(s_star):.6f}  1/R={1/R_sym_closed(s_star):.6f}")
    # maximise over all axis pairs (x1 < y1)
    best = None
    for x0 in [(-0.73, 0.73), (-0.9, 0.5), (-0.5, 0.9), (-0.2, 1.0), (-1.0, 0.3)]:
        res = optimize.minimize(lambda v: -R_pair(v[0], v[1]), x0=list(x0), method="Nelder-Mead",
                                options=dict(xatol=1e-7, fatol=1e-10, maxiter=4000))
        if best is None or res.fun < best.fun:
            best = res
    print(f"max over axis pairs: x1={best.x[0]:.6f} y1={best.x[1]:.6f} R={-best.fun:.6f} 1/R={-1/best.fun:.6f}")
    # a few off-axis-centre (non-symmetric) samples
    rng = np.random.default_rng(0)
    vals = []
    for _ in range(300):
        x1, y1 = np.sort(rng.uniform(-1.5, 1.5, 2))
        if y1 - x1 > 1e-3:
            vals.append((R_pair(x1, y1), x1, y1))
    vals.sort(reverse=True)
    print("top random axis pairs:", [(round(v, 5), round(a, 3), round(b, 3)) for v, a, b in vals[:3]])
