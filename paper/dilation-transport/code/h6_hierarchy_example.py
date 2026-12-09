"""Hostile audit B, item 5: closed-form optima for the example of constructor_B §4
(C = [0,2] u [3,L), mu = Exp(1) truncated at L = 10, delta = 1/2, kappa = 0), to compare with the LP values
0.97932 ((I2)) and 0.97813 (full core property).

Full core property: B in (2,3) with |B cap (2,y)| <= delta(y-2) and |B cap (y,3)| <= delta(3-y); the density is decreasing, so
the optimum is the uniform density delta on (2,3) (pointwise-maximal cumulative function).
(I2): prefix constraints from a = 2 only up to the centre z, suffix constraints from b = 3 only down to z.  The problem
decouples: density delta on (2,z], then density 1 on (z, z + delta(3-z)) (front-loaded; feasible since
(1-delta)z <= (1-delta)y).
"""
from mpmath import mp, mpf, exp, log, sqrt
mp.dps = 30
L, a, b, d = mpf(10), mpf(2), mpf(3), mpf(1) / 2
Z = 1 - exp(-L)
F = lambda x: (1 - exp(-x)) / Z
Finv = lambda t: -log(1 - t * Z)
muJ = F(b) - F(a)
s = 1 - muJ
chi = 1 - sqrt(s)
full = d * muJ
z = Finv(F(a) / s)
i2 = d * (F(z) - F(a)) + (F(z + d * (b - z)) - F(z))
print('s =', s, ' centre z =', z, ' chi(1-s) =', chi)
print('full core property: max mu(B)/chi =', full / chi)
print('(I2)              : max mu(B)/chi =', i2 / chi)
