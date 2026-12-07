import numpy as np
from common import Mk, Phi
rng = np.random.default_rng(5)
e1 = e2 = 0.0
for _ in range(20000):
    k = rng.choice([1.0, 0.9, 0.5, 0.1, 0.0, -0.1, -0.7, -2.0, -10.0])
    d = rng.uniform(0.01, 0.99)
    # (0.1)
    c = 1 / k if k > 0 else 50.0
    u, v = np.sort(rng.uniform(0, c * 0.999, 2)); th = rng.uniform()
    tau = (lambda w: np.exp(-w)) if k == 0 else (lambda w: (1 - k * w)**(1 / k))
    tv = tau((1 - th) * u + th * v); e1 = max(e1, abs(tv - Mk(tau(v), tau(u), th, k)) / tv)
    # split identity
    x, y = rng.uniform(0, 1, 2) * rng.uniform(0, 1)
    if x + y >= 1 or x + y <= 0:
        continue
    t = x / (x + y)
    lhs = (t - Mk(x, t, d, k)) + ((1 - t) - Mk(y, 1 - t, d, k))
    e2 = max(e2, abs(lhs - (1 - Phi(x + y, d, k))))
print("max rel err (0.1):", e1, "  max err split identity:", e2)
