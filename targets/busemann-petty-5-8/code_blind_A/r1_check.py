"""Check Lemma 1.2 (one-sided derivative of the section function) on a non-trivial body in R^3.

K = conv(D x {0}, +-p), D = l^3 unit disc in e3^perp, p = (p', 1), p' = (0.3, 0.1).
Gauge: ||x||_K = ||x' - x3 p'||_D + |x3|.  u = e3.
Formula: -A'(u;w) = int_{S_u} rho^3 * [ <xi,w> <grad||.||_D(xi), p'> + |<xi,w>| ] dphi
(the bracket is ||.||'(xi; -<xi,w> u) for this gauge).
"""
import numpy as np

P = np.array([0.3, 0.1])
q = 3.0


def normD(y1, y2):
    return (np.abs(y1) ** q + np.abs(y2) ** q) ** (1.0 / q)


def gradD(y1, y2):
    n = normD(y1, y2)
    return (np.sign(y1) * np.abs(y1) ** (q - 1) / n ** (q - 1),
            np.sign(y2) * np.abs(y2) ** (q - 1) / n ** (q - 1))


def gaugeK(x1, x2, x3):
    return normD(x1 - x3 * P[0], x2 - x3 * P[1]) + np.abs(x3)


M = 400000
phi = (np.arange(M) + 0.5) * 2 * np.pi / M
c, s = np.cos(phi), np.sin(phi)
dphi = 2 * np.pi / M


def A_dir(t, w):
    """A(u + t w) = (1/2) int rho(xi - t<xi,w>u)^2 dphi, u = e3, w in e3^perp."""
    xw = c * w[0] + s * w[1]
    r = 1.0 / gaugeK(c, s, -t * xw)
    return 0.5 * np.sum(r ** 2) * dphi


def minus_Aprime_formula(w):
    xw = c * w[0] + s * w[1]
    rho = 1.0 / normD(c, s)
    g1, g2 = gradD(c, s)
    bracket = xw * (g1 * P[0] + g2 * P[1]) + np.abs(xw)
    return np.sum(rho ** 3 * bracket) * dphi


def zonoid_part(w):
    xw = c * w[0] + s * w[1]
    rho = 1.0 / normD(c, s)
    return np.sum(rho ** 3 * np.abs(xw)) * dphi   # f_u = (1/2) rho^3 (N+M) = rho^3 here (N+M = 2)


if __name__ == "__main__":
    A0 = A_dir(0.0, (1.0, 0.0))
    print("A(e3) =", A0)
    for ang in [0.0, 0.7, 1.3, 2.2, 3.9, 5.1]:
        w = (np.cos(ang), np.sin(ang))
        fd = []
        for t in [1e-3, 1e-4, 1e-5]:
            fd.append(-(A_dir(t, w) - A0) / t)
        form = minus_Aprime_formula(w)
        lin = form - zonoid_part(w)
        print(f"w-angle {ang:4.2f}: -dA/dt+ (t=1e-3,1e-4,1e-5) = {fd[0]:.6f} {fd[1]:.6f} {fd[2]:.6f} ;"
              f" formula = {form:.6f} ; linear part <z_u,w> = {lin:+.6f}")
    # one-sidedness: A'(u;w) + A'(u;-w) = -2 h_Z(w) != 0
    w = (np.cos(0.7), np.sin(0.7))
    print("sum of one-sided derivatives  -(A'(u;w)+A'(u;-w)) =",
          minus_Aprime_formula(w) + minus_Aprime_formula((-w[0], -w[1])),
          " ; 2 h_Z(w) =", 2 * zonoid_part(w))
