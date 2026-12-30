# Curated by Paata Ivanisvili
# Test 3: the Example.  D(delta) = log sup|p| - int log|p| dmu_delta - log(4/delta), p(t)=sin(pi t).
# x = delta sin^2(s/2), s in (0,pi), turns the arcsine law into ds/pi; x<=delta/2 iff s<=pi/2.
# On the right half chi(x)=1-delta+x and sin(pi chi(x)) = sin(pi(delta-x)), delta-x = delta cos^2(s/2).
from mpmath import mp, mpf, quad, log, sin, cos, pi, catalan
mp.dps = 30
target = 4 * catalan / pi - log(pi)
print("4G/pi - log pi =", target)
for d in ("0.9", "0.5", "0.1", "0.01", "0.001", "0.0001", "0.000001"):
    d = mpf(d)
    I1 = quad(lambda s: log(sin(pi * d * sin(s / 2) ** 2)), [0, pi / 8, pi / 4, pi / 2]) / pi
    I2 = quad(lambda s: log(sin(pi * d * sin(s / 2) ** 2)), [0, pi / 8, pi / 4, pi / 2]) / pi   # s -> pi - s
    D = -(I1 + I2) - log(4 / d)
    print("delta", mp.nstr(d, 4), " D =", mp.nstr(D, 15), " D - target =", mp.nstr(D - target, 5), " (D-target)/delta^2 =", mp.nstr((D - target) / d ** 2, 5))
# direct Monte-Carlo-free check of the push-forward: midpoint rule in s for the original definition of chi
import numpy as np
for d in (.1, .01):
    n = 2000000; s = (np.arange(n) + .5) * np.pi / n; x = d * np.sin(s / 2) ** 2
    chi = np.where(x <= d / 2, x, 1 - d + x)
    print("midpoint rule, delta", d, ":", -np.mean(np.log(np.abs(np.sin(np.pi * chi)))) - np.log(4 / d))
