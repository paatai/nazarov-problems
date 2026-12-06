"""Evaluate Var n(R) for GEF zeros in the disk R*D from the Nazarov-Sodin variance formula
(ICM 2010 survey, Theorem 1.1; NS IMRN 2011):

    Var n(r,h) = r^2 int |hat h(lam)|^2 M(lam/r) dm(lam),
    M(lam) = pi^3 |lam|^4 sum_{a>=1} a^{-3} exp(-pi^2 |lam|^2 / a).

For h = 1_D and r = R this becomes (polar coordinates, hat 1_D(xi) = J_1(2 pi |xi|)/|xi|)

    Var n(R) = 2 pi R^2 int_0^infty J_1(2 pi R rho)^2 m(rho) / rho  d rho,   m(rho) = M(rho).

We compare with c_1 R, c_1 = zeta(3/2)/(4 sqrt(pi)), and print Var n(R) - c_1 R (expected O(1)).
The tail rho > rho_max uses m = 1/pi (error ~ exp(-c rho)) and
int_U^infty J_1(u)^2/u du = (J_0(U)^2 + J_1(U)^2)/2.
"""
import numpy as np
from scipy.special import j0, j1, zeta


def m_func(rho):
    """m(rho) = pi^3 rho^4 sum_{a>=1} a^{-3} exp(-pi^2 rho^2/a), vectorised, with an exact tail integral."""
    rho = np.atleast_1d(np.asarray(rho, dtype=float))
    out = np.empty_like(rho)
    for i, r in enumerate(rho):
        s = np.pi**2 * r * r
        if s == 0.0:
            out[i] = 0.0
            continue
        A = int(max(2000, 60 * s))
        a = np.arange(1, A + 1, dtype=float)
        partial = np.sum(a**-3 * np.exp(-s / a))
        # tail sum_{a>A} ~ int_{A+1/2}^infty x^{-3} e^{-s/x} dx = s^{-2} (1 - (1+y) e^{-y}), y = s/(A+1/2)
        y = s / (A + 0.5)
        tail = s**-2 * (-np.expm1(-y) - y * np.exp(-y))
        out[i] = np.pi**3 * r**4 * (partial + tail)
    return out


def var_n(R, rho_max=4.0, nodes_per_unit=None):
    U = 2 * np.pi * R * rho_max
    # composite Gauss-Legendre on [0, rho_max] with panels shorter than one oscillation half-period
    n_panels = int(np.ceil(4 * R * rho_max)) + 50
    xg, wg = np.polynomial.legendre.leggauss(16)
    edges = np.linspace(0.0, rho_max, n_panels + 1)
    a, b = edges[:-1], edges[1:]
    mid, half = (a + b) / 2, (b - a) / 2
    rho = (mid[:, None] + half[:, None] * xg[None, :]).ravel()
    w = (half[:, None] * wg[None, :]).ravel()
    # m on a fine grid, then interpolate (m is smooth)
    grid = np.linspace(0.0, rho_max, 4001)
    mg = m_func(grid)
    m_vals = np.interp(rho, grid, mg)
    integrand = j1(2 * np.pi * R * rho) ** 2 * m_vals / rho
    main = 2 * np.pi * R**2 * np.sum(w * integrand)
    tail = R**2 * (j0(U) ** 2 + j1(U) ** 2)
    return main + tail


if __name__ == "__main__":
    c1 = zeta(1.5) / (4 * np.sqrt(np.pi))
    print(f"c1 = zeta(3/2)/(4 sqrt pi) = {c1:.12f}")
    print("check m(rho) -> 1/pi:", m_func([1.0, 2.0, 3.0, 4.0]) * np.pi)
    # check int_0^infty rho^2 khat(rho) d rho = zeta(3/2)/(4 pi^{5/2}) via (1/pi) int m/rho^2 = c1/1
    grid = np.linspace(1e-6, 4.0, 40001)
    mg = m_func(grid)
    val = np.trapezoid(mg / grid**2, grid) + (1 / np.pi) / 4.0  # tail int_4^inf (1/pi)/rho^2
    print("(1/pi) int_0^inf m(rho)/rho^2 d rho =", val / np.pi, " vs c1 =", c1)
    for R in [2, 4, 8, 16, 32, 64]:
        v = var_n(R)
        print(f"R={R:4d}  Var n(R)={v:.8f}  c1*R={c1*R:.8f}  Var/R={v/R:.8f}  Var-c1R={v-c1*R:+.6f}")
