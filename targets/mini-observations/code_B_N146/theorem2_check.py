"""Theorem 2 instance for N146 (evidence only): c = 1/2, a = 1/20.

g = -3/2 on [0,a], -c/2 on [2a,1], linear between; p = Chebyshev interpolant of g with |p-g| < c/8;
H = max|p|, L = max(2H, 8H^2/c), F = L + p, mu = (1/d) sum of unit masses at the zeros of F,
delta = 1/(L d), and on [0,1]: u = U^mu + C = (1/d) log|F/L| = delta * L log(1 + p/L).

Checks: |p-g| < c/8; u < 0 on [0,1]; [0,a] in E = {u <= -delta}; {u <= -c delta} in [0,2a);
the root representation (1/d) sum log|x-z_j| + C agrees with (1/d) log|F(x)/L|.
"""
import numpy as np
from numpy.polynomial import chebyshev as Ch

c, a = 0.5, 0.05


def g(x):
    return np.where(x <= a, -1.5, np.where(x >= 2 * a, -c / 2, -1.5 + (x - a) / a * (1.5 - c / 2)))


xs = np.linspace(0.0, 1.0, 400001)
for n in [50, 100, 200, 400, 800]:
    coef = Ch.chebinterpolate(lambda y: g((y + 1) / 2), n)
    pv = Ch.chebval(2 * xs - 1, coef)
    err = np.max(np.abs(pv - g(xs)))
    print(f"degree {n}: max|p-g| on grid = {err:.4f} (need < c/8 = {c / 8})")
    if err < c / 8 * 0.9:
        break

d = len(coef) - 1
H = 1.01 * np.max(np.abs(pv))
L = max(2 * H, 8 * H * H / c)
delta = 1 / (L * d)
v = L * np.log1p(pv / L)
print(f"d = {d}, H = {H:.4f}, L = {L:.4f}, delta = 1/(L d) = {delta:.3e}")
print(f"max |v - p| = {np.max(np.abs(v - pv)):.4f} (<= H^2/L = {H * H / L:.4f}); "
      f"max |v - g| = {np.max(np.abs(v - g(xs))):.4f} (need < c/4)")
print(f"max_[0,1] v = {np.max(v):.4f} (< 0 means u < 0)")
print(f"max_[0,a] v = {np.max(v[xs <= a]):.4f} (< -1 means [0,a] in E)")
print(f"min_[2a,1] v = {np.min(v[xs >= 2 * a]):.4f} (> -c means {{u <= -c delta}} in [0,2a))")
h = xs[1] - xs[0]
print(f"|E| ~ {h * np.sum(v <= -1):.5f}, |{{u <= -c delta}}| ~ {h * np.sum(v <= -c):.5f} (a = {a}, 2a = {2 * a})")

Fc = coef.copy()
Fc[0] += L
zy = Ch.chebroots(Fc)
zx = (zy + 1) / 2
logC = (np.log(abs(Fc[-1])) + (2 * d - 1) * np.log(2.0) - np.log(L)) / d
print(f"number of zeros = {len(zx)}, min distance of zeros to [0,1] = "
      f"{np.min(np.abs(zx - np.clip(zx.real, 0, 1))):.3e}")
worst = 0.0
for x in np.linspace(0.0, 1.0, 41):
    ur = np.sum(np.log(np.abs(x - zx))) / d + logC
    ud = np.log(abs(L + Ch.chebval(2 * x - 1, coef)) / L) / d
    worst = max(worst, abs(ur - ud))
print(f"root representation vs direct formula: max difference at 41 points = {worst:.2e} "
      f"(compare delta = {delta:.2e})")
