"""By-product probe: density on (-3,3) that is NOT log-concave but has log-concave F and R; run the per-gap LP."""
import numpy as np
from common import Lfun, Measure
from lp_tests import test_gap

eps, om = 0.005, 30.0
x = np.linspace(-3, 3, 600001)
xi = 0.5 * (x[1:] + x[:-1])
p = np.exp(-xi**2 / 2) * (1 + eps * np.cos(om * xi))
lp = np.log(p)
d2 = np.diff(lp, 2) / (xi[1] - xi[0])**2
print("max (log p)'' =", d2.max(), "(>0 means p not log-concave)")
mu = Measure(x, p)
F = mu.c[1:-1]; R = 1 - F
lF = np.log(F); lR = np.log(R)
hx = x[1] - x[0]
print("max (log F)'' =", (np.diff(lF, 2) / hx**2).max(), " max (log R)'' =", (np.diff(lR, 2) / hx**2).max())

# rescale to (0,1) for the LP helper
y = (x + 3) / 6
mu2 = Measure(y, p)
rng = np.random.default_rng(3)
worst = -1
for t in range(60):
    d = rng.uniform(0.05, 0.95)
    typ = rng.integers(0, 3)
    if typ == 0:
        a, b = 0.0, rng.uniform(0.05, 0.95)
    elif typ == 1:
        a, b = rng.uniform(0.05, 0.95), 1.0
    else:
        a, b = np.sort(rng.uniform(0.02, 0.98, 2))
        if b - a < 0.02:
            continue
    val, L = test_gap(mu2, a, b, d, 0, n=300)
    worst = max(worst, val - L)
print("max (LP - L) over 60 random gaps:", worst)
