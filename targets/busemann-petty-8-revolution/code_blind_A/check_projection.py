"""Numerical sanity checks (evidence only) for the projection-body part (P5) of blind_reconstruction_A.md.

Bodies of revolution K in R^n, axis e_n, profile (|x|/Q)^a + (|z|/P)^b <= 1, parametrised by the normal angle phi.
L = Pi K.  We compare
  (1) h_L(u_phi) from Cauchy's formula with  x_L sin + z_L cos,  x_L, z_L from formulas (4.3), (4.2);
  (2) the derivative inequality of Lemma 2(i) (instances with mu_K >= lam_K):
      (lam_L - mu_L)(phi) >= (1/(n-1)) int y_1^2 (mu_K-lam_K)[y_1^2 sin^2 phi] dS_{K_phi}(y)      (n = 3);
  (3) r_{Pi N} = 4 Q H, H_{Pi N} = pi r^2 for N = {vertical segment half-length H, top disc radius r} (n = 3).
"""
import numpy as np
from math import gamma, pi
from scipy.integrate import quad
from scipy.optimize import brentq

def ball(k): return pi ** (k / 2) / gamma(k / 2 + 1)
def sph(k): return 2 * pi ** (k / 2) / gamma(k / 2)

class Body:
    """profile curve (x(psi), z(psi)), normal angle phi(psi)"""
    def __init__(s, Q, P, a, b): s.Q, s.P, s.a, s.b = Q, P, a, b
    def pt(s, phi):
        # X = Q(1-w)^{1/a}, Z = P w^{1/b}, w = 1/(1+exp(-y)); normal ratio tan(phi) = (a X^{a-1}/Q^a)/(b Z^{b-1}/P^b)
        lt = np.log(np.tan(phi))
        lw = lambda y: -np.logaddexp(0, -y)
        l1 = lambda y: -np.logaddexp(0, y)
        f = lambda y: np.log(s.a / s.Q) + (1 - 1 / s.a) * l1(y) - np.log(s.b / s.P) - (1 - 1 / s.b) * lw(y) - lt
        y = brentq(f, -400, 400, xtol=1e-13)
        return s.Q * np.exp(l1(y) / s.a), s.P * np.exp(lw(y) / s.b)
    def h(s, phi):
        X, Z = s.pt(phi); return X * np.sin(phi) + Z * np.cos(phi)

def pi_n(t, n):      # P(|omega_1| < t), omega uniform on S^{n-2}
    if t >= 1: return 1.0
    if n == 3: return 2 / pi * np.arcsin(t)
    c = quad(lambda w: (1 - w * w) ** ((n - 4) / 2), 0, 1)[0]
    return quad(lambda w: (1 - w * w) ** ((n - 4) / 2), 0, t)[0] / c

def e_n(t, n):       # E[omega_1 ; omega_1 > t]
    if t >= 1: return 0.0
    if n == 3: return np.sqrt(1 - t * t) / pi
    c = 2 * quad(lambda w: (1 - w * w) ** ((n - 4) / 2), 0, 1)[0]
    return (1 - t * t) ** ((n - 2) / 2) / (n - 2) / c

def grid(K, n, N=6000):
    """normal angles graded at both ends; increments of x^{n-1} and of |z|"""
    th = (pi / 2) * np.sin(pi * np.arange(N + 1) / (2 * N)) ** 2
    pts = [K.pt(t) for t in th[1:-1]]
    X = np.array([0.0] + [p[0] for p in pts] + [K.Q]); Z = np.array([K.P] + [p[1] for p in pts] + [0.0])
    mid = (th[1:] + th[:-1]) / 2
    return mid, np.diff(X ** (n - 1)), (n - 1) * ((X[1:] + X[:-1]) / 2) ** (n - 2) * (-np.diff(Z))

def xzL(K, n, phi, g):
    mid, dF, dG = g                    # dG = tan(theta) d(x^{n-1}) = (n-1) x^{n-2} |dz|
    ct = 1 / np.tan(phi)
    zL = ball(n - 1) * sum(pi_n(ct / np.tan(t), n) * d for t, d in zip(mid, dF))
    xL = 2 * ball(n - 1) * sum(e_n(ct / np.tan(t), n) * d for t, d in zip(mid, dG))
    return xL, zL

def hL_cauchy(K, n, phi):
    """|K|u_phi^perp| as the volume of the body in R^{n-1} with support function H(y) = h_K(normal height |y_1| sin phi).
    n = 3 only: area = (1/2) int (H^2 - H'^2) dt."""
    N = 20000; t = (np.arange(N) + 0.5) * 2 * pi / N
    H = np.array([K.h(np.arccos(min(1 - 1e-15, abs(np.cos(s)) * np.sin(phi)))) for s in t])
    dH = (np.roll(H, -1) - np.roll(H, 1)) / (2 * (2 * pi / N))
    return 0.5 * np.mean(H ** 2 - dH ** 2) * 2 * pi

if __name__ == "__main__":
    print("(1) h_L = x_L sin + z_L cos versus the area of the projection, n = 3")
    for (Q, P, a, b) in ((1, 1, 2, 2), (1.2, 0.7, 1.6, 2.7), (0.6, 1.3, 2.5, 1.5)):
        K = Body(Q, P, a, b); g = grid(K, 3)
        for phi in (0.5, 1.0, 1.4):
            xL, zL = xzL(K, 3, phi, g)
            print(f"   body=({Q},{P},{a},{b}) phi={phi}: {xL*np.sin(phi)+zL*np.cos(phi):.6f}  {hL_cauchy(K,3,phi):.6f}")
    print("(1') the unit ball: x_L = kappa_{n-1} sin, z_L = kappa_{n-1} cos")
    for n in (3, 4, 5, 6):
        K = Body(1, 1, 2, 2); g = grid(K, n, 1500)
        xL, zL = xzL(K, n, 0.7, g)
        print(f"   n={n}: {xL/np.sin(0.7)/ball(n-1):.5f} {zL/np.cos(0.7)/ball(n-1):.5f}")
    print("(2) derivative inequality, n = 3, bodies with mu_K >= lam_K (smooth bodies: lhs = (n-1) rhs exactly)")
    for (Q, P, a, b) in ((0.6, 1.3, 2.0, 2.0), (0.6, 1.3, 2.1, 1.9), (0.5, 1.4, 2.2, 1.9)):
        K = Body(Q, P, a, b); g = grid(K, 3)
        D = lambda phi: K.pt(phi)[1] / np.cos(phi) - K.pt(phi)[0] / np.sin(phi)
        mn = min(D(p) for p in np.linspace(0.02, pi / 2 - 0.02, 60))
        for phi in (0.6, 1.1):
            xL, zL = xzL(K, 3, phi, g)
            lhs = xL / np.sin(phi) - zL / np.cos(phi)
            N = 4000; t = (np.arange(N) + 0.5) * 2 * pi / N
            nh = np.arccos(np.minimum(1 - 1e-12, np.abs(np.cos(t)) * np.sin(phi)))
            H = np.array([K.h(p) for p in nh]); d = 2 * pi / N
            rad = H + (np.roll(H, -1) - 2 * H + np.roll(H, 1)) / d ** 2
            rhs = 0.5 * np.sum(np.cos(t) ** 2 * np.array([D(p) for p in nh]) * rad) * d
            print(f"   body=({Q},{P},{a},{b}) min(mu-lam)={mn:.3f} phi={phi}: lhs={lhs:.5f} rhs={rhs:.5f}")
    print("(3) cylinder check: Pi of the cylinder radius Q, half-height P has radius 4QP and half-height pi Q^2;")
    print("    c = 16 pi Q^2 P for Pi^2 K = cK: ratios",
          [(4 * (4*Q*P) * (pi*Q*Q) / Q / (16*pi*Q*Q*P), pi * (4*Q*P) ** 2 / P / (16*pi*Q*Q*P)) for Q, P in ((1, 1), (0.3, 2.0))])
