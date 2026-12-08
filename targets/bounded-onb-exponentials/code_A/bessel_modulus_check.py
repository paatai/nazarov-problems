"""Numerical check of (W): (pi/2) (x^2 - nu^2)^{1/2} (J_nu(x)^2 + Y_nu(x)^2) <= 1 for x > nu (constructor_A §6.2)."""
import numpy as np
from scipy.special import jv, yv

worst = 0.0
for nu in [0.6, 0.75, 1.5, 2.5] + list(range(1, 201)):
    x = nu + np.geomspace(1e-6, 50 * nu + 50, 20000)
    r = (jv(nu, x) ** 2 + yv(nu, x) ** 2) * np.sqrt(x * x - nu * nu) * np.pi / 2
    worst = max(worst, r.max())
print("max over tested nu of (pi/2) sqrt(x^2-nu^2) (J^2+Y^2) =", worst)
