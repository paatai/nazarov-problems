"""Numerical checks of explicit constants used in constructor_A.md (evidence only).

1. eps_L = sum_{m in Z^2 \\ 0} exp(-L^2 |m|^2 / 2) = theta(L^2/2)^2 - 1  (Gershgorin constant of the lattice Gram matrix).
2. sup_b Var log|b + zeta| for a standard complex Gaussian zeta (claimed <= 9/4).
3. phi(x) = log Gamma(1+x) + gamma*x <= zeta(2) x^2 on |x| <= 1/2.
"""
import numpy as np
from mpmath import mp, jtheta, mpf, exp, loggamma, euler, quad, log, pi, inf, besseli

mp.dps = 30


def theta_sum(a):
    return sum(exp(-a * j * j) for j in range(-60, 61))


def eps(L2):
    return theta_sum(mpf(L2) / 2) ** 2 - 1


for L2 in [np.pi, 3.17, 3.18, 3.2, 3.3, 4.0, 9.0]:
    print(f"L^2={L2:.4f}  eps_L={float(eps(L2)):.6f}")

# threshold where eps_L = 1
lo, hi = mpf(3), mpf(4)
for _ in range(80):
    mid = (lo + hi) / 2
    if eps(mid) > 1:
        lo = mid
    else:
        hi = mid
print("Gershgorin threshold L^2 =", float(hi))
print("bound 4.01*exp(-4.5) =", 4.01 * np.exp(-4.5), " eps_3 =", float(eps(9)))


# Var log|b+zeta| as a function of |b| (radial): density of w=b+zeta is exp(-|w-b|^2)/pi.
# E f(|w|) = int_0^inf f(t) * 2 t exp(-t^2-|b|^2) I_0(2|b|t) dt
def moments(b):
    b = mpf(b)
    dens = lambda t: 2 * t * exp(-(t - b) ** 2) * besseli(0, 2 * b * t) * exp(-2 * b * t)
    m1 = quad(lambda t: log(t) * dens(t), [0, b / 2 if b > 0 else 1, b + 1 if b > 0 else 2, inf])
    m2 = quad(lambda t: log(t) ** 2 * dens(t), [0, b / 2 if b > 0 else 1, b + 1 if b > 0 else 2, inf])
    return m2 - m1 ** 2


vals = [(b, float(moments(b))) for b in [0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 2, 3, 5, 10]]
for b, v in vals:
    print(f"|b|={b:5.2f}  Var log|b+zeta| = {v:.5f}")
print("pi^2/24 =", float(pi ** 2 / 24))

# phi(x) <= zeta(2) x^2 on |x|<=1/2
xs = np.linspace(-0.5, 0.5, 2001)
ratio = max(float((loggamma(1 + mpf(x)) + euler * x) / (x * x)) for x in xs if abs(x) > 1e-9)
print("max phi(x)/x^2 on |x|<=1/2:", ratio, " zeta(2)=", float(pi ** 2 / 6))
