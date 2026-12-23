"""Arithmetic behind the R5 existence proof (z0 = 1/2, eta <= 4e-4, delta = 110 eta).
A priori set S: X = 0 on [0,1/2], |X| <= 5 on I1 = (1/2, 1/2+eta], |X| <= delta on I2 = (1/2+eta, 1].
|Xi| <= pi/(2g) + 3 pi X^2 z^2/(8 g^3);  g in [1-60 eta, 1+60 eta] subset [0.9, 1.1].
"""
from math import pi, sqrt

eta = 4e-4
delta = 110 * eta
gmin, gmax = 0.9, 1.1
assert 60 * eta <= 0.1
xi1 = pi / (2 * gmin) + 3 * pi * 25 * 0.51 ** 2 / (8 * gmin ** 3)
xi2 = pi / (2 * gmin) + 3 * pi * delta ** 2 / (8 * gmin ** 3)
c1 = 25 * xi1 / pi                 # phase-1 contribution to |B| per unit eta
c2 = 0.5 * xi2 / pi                # phase-2 contribution to |B| per unit delta^2
beta_coef = c1 + c2 * 110 ** 2 * eta   # |B| <= beta_coef * eta
beta = beta_coef * eta
print("sup|Xi| phase1 <= %.4f, phase2 <= %.4f" % (xi1, xi2))
print("|B| <= %.3f eta + %.4f delta^2 <= %.3f eta = %.5f" % (c1, c2, beta_coef, beta))
d1 = 2 * 0.51 * beta / gmin
d2 = 2 * 1.0 * beta / gmin
print("phase1: |2yB/g| <= %.4f ; |Phi_-| <= (gmax/0.5)(1+sqrt(1+%.4f)) = %.4f  (need <= 5)" %
      (d1, d1, gmax / 0.5 * (1 + sqrt(1 + d1))))
print("phase2: |2yB/g| <= %.4f ; |Phi_+| <= 2|B|/(1+sqrt(1-%.4f)) = %.3f eta  (need <= 110 eta)" %
      (d2, d2, 2 * beta_coef / (1 + sqrt(1 - d2))))
g1 = 1 - 60 * eta
print("jump of g' at y1: 2 g/y1 sqrt(1-2 y1 B/g) >= %.4f > 0" % (2 * g1 / (0.5 + eta) * sqrt(1 - d1)))
print("for smaller eta every bound above improves (all are increasing in eta); g >= 1 - 60 eta.")
