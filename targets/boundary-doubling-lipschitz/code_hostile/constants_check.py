"""Constants in Lemma D.1, Corollaries D.2/D.4 and Theorem A (Step 3(c)).
Usage: nice -n 10 python3 constants_check.py > constants_check.txt
"""
import numpy as np
from scipy.integrate import quad


def kappa(tau):
    u = 16 * tau
    return np.log((2 + u) / (1 - u)) / np.log((4 - u) / (2 + u))


ts = np.linspace(1e-6, 1 / 64, 200001)
vals = (kappa(ts) - 1) / ts
i = np.argmax(vals)
print("D.1: max_{0<tau<=1/64} (kappa-1)/tau = %.4f at tau = %.6f (claimed bound 84)" % (vals[i], ts[i]))
print("D.1: limit tau->0 of (kappa-1)/tau = 36/log 2 = %.4f" % (36 / np.log(2)))
u = ts * 16
lhs1 = np.log((2 + u) / (1 - u)); rhs1 = np.log(2) + 11 / 6 * u
lhs2 = np.log((4 - u) / (2 + u)); rhs2 = np.log(2) - 23 / 30 * u
print("D.1(iv): log((2+u)/(1-u)) <= log2 + 11u/6 on (0,1/4]:", bool(np.all(lhs1 <= rhs1 + 1e-15)))
print("D.1(iv): log((4-u)/(2+u)) >= log2 - 23u/30 >= 1/2 on (0,1/4]:", bool(np.all(lhs2 >= rhs2 - 1e-15)), bool(np.all(rhs2 >= 0.5)))
print("D.1(iv): 2(11/6+23/30) = %.4f, times 16 = %.4f" % (2 * (11 / 6 + 23 / 30), 32 * (11 / 6 + 23 / 30)))
print("D.2: 84/log 2 = %.4f (< 122)" % (84 / np.log(2)))
for c, g, r in [(0.01, None, 1e-6), (0.01, 0.5, 1e-6)]:
    rho0 = 1.0
    if g is None:
        f = lambda t: c / np.log(np.e * rho0 / t) / t
        exact = c * np.log(np.log(np.e * rho0 / r))
    else:
        f = lambda t: c * np.log(np.e * rho0 / t) ** (-g) / t
        exact = c / (1 - g) * (np.log(np.e * rho0 / r) ** (1 - g) - 1)
    num = quad(lambda s: f(np.exp(s)) * np.exp(s), np.log(r), 0, limit=200)[0]
    print("D.4: int_r^rho0 tau(t) dt/t, c=%.3f gamma=%s r=%.0e: numeric %.8f closed form %.8f" % (c, g, r, num, exact))
x = 0.5
print("Theorem A (c): distortion factors at |xi|=1/2: (1-x)/(1+x)^3 = %.6f (4/27 = %.6f), (1+x)/(1-x)^3 = %.1f" % ((1 - x) / (1 + x) ** 3, 4 / 27, (1 + x) / (1 - x) ** 3))
for L in [1.0, 10.0]:
    c0 = 1 / (4 * np.sqrt(1 + L * L))
    print("Theorem A: L=%.0f c0=%.5f additive constant log(4(27/(4c0))^2) = %.3f; 24*kappa_A = %.5f = 2c0" % (L, c0, np.log(4 * (27 / (4 * c0)) ** 2), 24 * c0 / 12))
