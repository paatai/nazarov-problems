"""Exact geometry of Euclidean balls in R^n (used by the ball-basis scripts).

cap_frac(n, h) = |{y in B(0,1): y_1 >= h}| / |B(0,1)| for h in [-1, 1]
              = 0.5 * I_{1-h^2}((n+1)/2, 1/2)          (h >= 0)
lens_frac(n, a, r, s) = |B(a e_1, r) ∩ B(0, s)| / |B(a e_1, r)|   (exact, via caps)
V1_cdf(n, v) = P(V <= v), V = first coordinate of a uniform point of B^n (density ∝ (1-v^2)^{(n-1)/2}).
"""
import math
import numpy as np
from scipy.special import betainc


def cap_frac(n, h):
    """Fraction of the unit n-ball with first coordinate >= h (vectorised in h)."""
    h = np.clip(np.asarray(h, dtype=float), -1.0, 1.0)
    x = 1.0 - h * h
    half = 0.5 * betainc((n + 1) / 2.0, 0.5, x)
    return np.where(h >= 0, half, 1.0 - half)


def V1_cdf(n, v):
    return 1.0 - cap_frac(n, v)


def lens_frac(n, a, r, s=1.0):
    """|B(a e1, r) ∩ B(0, s)| / |B(a e1, r)|, a >= 0, r > 0, s > 0 (scalars)."""
    a = float(abs(a)); r = float(r); s = float(s)
    if a >= r + s:
        return 0.0
    if a + r <= s:
        return 1.0
    if a + s <= r:
        return math.exp(n * math.log(s / r))
    if a == 0.0:
        return min(1.0, (s / r) ** n)
    h0 = (a * a + s * s - r * r) / (2.0 * a)      # radical hyperplane y_1 = h0
    # part of B(0,s) with y_1 >= h0, relative to |B(0,s)|, times (s/r)^n (in logs: avoids overflow)
    c = float(cap_frac(n, h0 / s))
    part1 = 0.0 if c <= 0.0 else math.exp(math.log(c) + n * math.log(s / r))
    # part of B(a e1, r) with y_1 <= h0: cap of B(ae1,r) beyond distance (a - h0) on the near side
    part2 = float(cap_frac(n, (a - h0) / r))
    return part1 + part2
