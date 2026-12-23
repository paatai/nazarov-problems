# (1) quadrant version of Section 9: living states (0,0),(1,0), matrix [[-1,1],[1,-2]] -> exponent (3-sqrt5)/2 at criticality.
# (2) condition (rho4) of Nazarov-Sodin for additive fields: explicit barrier with frequencies in a small part of spt(rho_i).
import numpy as np
from math import sqrt, pi

print("(1) top eigenvalue %.6f, -(3-sqrt5)/2 = %.6f" % (np.linalg.eigvalsh([[-1.0, 1], [1, -2]]).max(), -(3 - sqrt(5)) / 2))

# (2) phi(x) = (1+d x^2) cos(2 pi l0 x), approximated by cosines with frequencies in [l0-h, l0+h] (second divided difference)
l0, h, d = 1.0, 0.05, 0.2
f = lambda lam, x: np.cos(2 * pi * lam * x)
phi = lambda x: f(l0, x) - d / (2 * pi) ** 2 * (f(l0 + h, x) - 2 * f(l0, x) + f(l0 - h, x)) / h**2
a = 1 / (2 * l0)                       # first minimum
x = np.linspace(-a, a, 2001)
M = phi(x).max()
print("(2) phi(0)=%.4f max_[-a,a]=%.4f phi(+-a)=%.4f: on the boundary of [-a,a]^2 phi(x1)+phi(x2) <= %.4f < 0 < phi(0)+phi(0)=%.4f" % (phi(0.0), M, phi(a), phi(a) + M, 2 * phi(0.0)))
