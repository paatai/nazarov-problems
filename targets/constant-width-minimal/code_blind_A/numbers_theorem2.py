# Curated by Paata Ivanisvili
"""Numbers used in the proof of Theorem 2 (blind reconstruction A), and what the method gives after optimization.

Data of a body K: q_m >= 0 (m = 0, 2, 4, ...), sum m q_m <= 1.  For 0 < s < 1, 0 < b <= 1:
  A     = 2 + b(2s-1) + sum q_m (b - b^2 s^(2m)),   a = sqrt(1+A) - 1,
  theta = sum_{m>=2} m s^(2m-2) q_m,
  bound = a (1 - b^2 s^2 / a^2)^(theta/2).
"""
import numpy as np
from math import sqrt, log, exp

target = 14 * sqrt(2) / 25
s = b = 0.7
A0 = 2 + b * (2 * s - 1)
a0 = sqrt(1 + A0) - 1
beta2 = (b * s) ** 2
g2 = (b - b * b * s ** 4) / 2
a1 = sqrt(1 + A0 + g2) - 1
print("target 14 sqrt2/25 = %.6f, sqrt3-1 = %.6f" % (target, sqrt(3) - 1))
print("s=b=0.7: A0=%.6f a0=%.6f  g2=%.7f a1=%.6f  beta^2=%.4f" % (A0, a0, g2, a1, beta2))
print("ratios m s^(2m-2)/(b-b^2 s^(2m)), m=2,4,6,8:", [round(m * s ** (2 * m - 2) / (b - b * b * s ** (2 * m)), 4) for m in (2, 4, 6, 8)])
print("end points: v=0: %.6f, v=1: %.6f  (both must exceed the target)" % (a0, a1 * (1 - beta2 / a0 ** 2) ** (s * s / 2)))
print("global convexity: b s/sqrt(1-s^2) = %.4f < a0" % (b * s / sqrt(1 - s * s)))


def bound(q, s, b):
    A = 2 + b * (2 * s - 1) + sum(v * (b - b * b * s ** (2 * m)) for m, v in q.items())
    a = np.sqrt(1 + A) - 1
    th = sum(m * s ** (2 * m - 2) * v for m, v in q.items() if m >= 2)
    x = 1 - (b * s / a) ** 2
    ok = (x > 0) & (a > b * s / np.sqrt(1 - s * s))          # the condition a > b s/c of Proposition 4.3
    return np.where(ok, a * np.maximum(x, 1e-12) ** (th / 2), 0.0)


S, B = np.meshgrid(np.linspace(0.3, 0.98, 137), np.linspace(0.02, 1, 99), indexing="ij")
print("single frequency q_m = 1/m, best (s,b):")
for m in (2, 4, 6, 10, 20, 40):
    v = bound({m: 1.0 / m}, S, B)
    i = np.unravel_index(np.argmax(v), v.shape)
    print("  m=%d: %.4f at s=%.3f b=%.3f" % (m, v[i], S[i], B[i]))
worst = (9, None)
rng = np.random.default_rng(3)
ms = [2, 4, 6, 8, 12, 20, 40, 100, 1000]
for trial in range(1000):
    p = rng.dirichlet(np.full(len(ms) + 1, 0.25))
    q = {m: p[i] / m for i, m in enumerate(ms)}
    v = bound(q, S, B).max()
    if v < worst[0]:
        worst = (v, {m: round(m * x, 3) for m, x in q.items() if m * x > 0.01})
print("random mixtures, smallest value of max_{s,b}: %.4f at m q_m =" % worst[0], {m: float(v) for m, v in worst[1].items()})
print("no averaging (s=1), q=0-type worst case: sqrt(a^2-b^2), a^2+2a=2+b:", max(sqrt(max((sqrt(3 + bb) - 1) ** 2 - bb * bb, 0)) for bb in np.linspace(0, 0.6, 601)))
