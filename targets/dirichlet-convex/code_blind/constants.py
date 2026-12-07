"""Numerical check of the explicit constants used in the analytic bounds (evidence for arithmetic only)."""
import numpy as np
from scipy import integrate, special
import mpmath as mp

mp.mp.dps = 30
c0 = mp.beta(mp.mpf(1) / 2, mp.mpf(1) / 4)
print("c0 = B(1/2,1/4) =", c0, " check int_R (1+s^2)^{-3/4} =", mp.quad(lambda s: (1 + s * s) ** (-0.75), [-mp.inf, 0, mp.inf]))
print("2 sqrt2 c0 =", 2 * mp.sqrt(2) * c0)
kL = mp.pi / (4 * mp.sqrt(3) * c0)
print("lower slope pi/(4 sqrt3 c0) =", kL)
Istar = mp.quad(lambda v: (mp.sqrt(2) - mp.sqrt(2 - v)) / v, [0, 1])
Istar_cf = 2 * ((mp.sqrt(2) - 1) - mp.sqrt(2) * mp.log(2 * mp.sqrt(2) / (mp.sqrt(2) + 1)))
print("I* =", Istar, " closed form", Istar_cf)
print("sharper lower bound: ", kL * mp.sqrt(2), "*log(t/2) -", kL * Istar, ";  in log t:", kL * mp.sqrt(2), "log t -", kL * mp.sqrt(2) * mp.log(2) + kL * Istar)
print("Gaussian-limit slope Gamma(3/4)/(2 Gamma(1/4)) =", mp.gamma(0.75) / (2 * mp.gamma(0.25)), " = sqrt(pi)/(2c0) =", mp.sqrt(mp.pi) / (2 * c0))

# upper bound pieces
z3 = mp.zeta(3)
s2 = mp.pi ** 2 - 4                  # sup_{|x|<=1/2} sum_{m!=0} (x+m)^{-2}
s3 = 14 * z3 - 8                     # sup_{|x|<=1/2} sum_{m!=0} |x+m|^{-3}
print("pi^2-4 =", s2, "  14 zeta(3)-8 =", s3)
x = mp.mpf(1) / 2
print("check sums at x=1/2:", mp.nsum(lambda m: (x + m) ** -2, [1, mp.inf]) + mp.nsum(lambda m: (m - x) ** -2, [2, mp.inf]) + (x - 1) ** -2,
      mp.nsum(lambda m: (x + m) ** -3, [1, mp.inf]) + mp.nsum(lambda m: (m - x) ** -3, [1, mp.inf]))
F = lambda T: mp.quad(lambda s: (1 + s * s) ** (-0.75), [0, T])
K = lambda T: mp.quad(lambda u: mp.sqrt(1 - 1 / mp.sqrt(1 + 4 * u * u)) / u, [0, T])
print("F(2) =", F(2), " bound 1+2^{-3/4} =", 1 + mp.mpf(2) ** (-0.75))
print("K(1) =", K(1), " bound 1+log(2)/2 =", 1 + mp.log(2) / 2)
for T in [1, 10, 100, 1000]:
    print("  K(T)-log T at T=", T, ":", K(T) - mp.log(T))
pref = mp.pi / (2 * mp.sqrt(2))
# t >= 2
tT2 = 2 * c0 + 2 * mp.sqrt(2) * (1 + mp.log(2) / 2)
tT3 = mp.sqrt(2 * s2 + s3 / 2)
tJ = 2 * mp.sqrt(2) * (c0 - mp.sqrt(2))
print("t>=2: const =", pref * (1 + (tT2 + tT3) / tJ), " slope =", pref * 2 * mp.sqrt(2) / tJ)
# 1 <= t <= 2
tT2b = 2 * (2 * (1 + mp.mpf(2) ** (-0.75)) + mp.sqrt(2) * (1 + mp.log(2) / 2))
tT3b = mp.sqrt(2 * s2 + s3)
tJb = 2 * mp.sqrt(2) * (c0 - 2)
print("1<=t<=2: const =", pref * (1 + (tT2b + tT3b) / tJb))

# check J lower/upper bounds and C(u) bound on a grid
import model
for t in [1, 1.5, 2, 3, 4, 8, 16, 64, 256, 4096]:
    J = model.J_exact(t)
    print(f"t={t:7.1f}  tJ={t*J:.5f}  upper 2sqrt2c0={float(2*mp.sqrt(2)*c0):.5f}  lower 2sqrt2(c0-2/sqrt t)={float(2*mp.sqrt(2)*(c0-2/mp.sqrt(t))):.5f}")
us = np.concatenate([np.linspace(1e-4, 3, 300), np.logspace(0.5, 3, 60)])
Cu = np.array([2 * sum((u * u + (j - 0.5) ** 2) ** -1.5 for j in range(1, 20001)) + 2 * (1 / u**2) * (1 - 20000.5 / np.sqrt(u * u + 20000.5**2)) for u in us])
Cb = 2 * (us ** 2 + 0.25) ** -1.5 + (2 / us ** 2) * (1 - 1 / np.sqrt(1 + 4 * us ** 2))
print("C(u) <= bound on grid:", bool(np.all(Cu <= Cb * (1 + 1e-12))), " max ratio", float(np.max(Cu / Cb)))
