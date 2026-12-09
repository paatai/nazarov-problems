"""Validation of ball_common.lens_frac: closed forms for n = 1, 2, 3 and Monte Carlo for n = 10."""
import json
import math
import numpy as np
from ball_common import lens_frac


def exact1(a, r, s):
    return max(0.0, min(a + r, s) - max(a - r, -s)) / (2 * r)


def exact2(d, r, R):
    if d >= r + R:
        return 0.0
    if d + r <= R:
        return 1.0
    if d + R <= r:
        return (R / r) ** 2
    A = (r * r * math.acos((d * d + r * r - R * R) / (2 * d * r)) + R * R * math.acos((d * d + R * R - r * r) / (2 * d * R))
         - 0.5 * math.sqrt((-d + r + R) * (d + r - R) * (d - r + R) * (d + r + R)))
    return A / (math.pi * r * r)


def exact3(d, r, R):
    if d >= r + R:
        return 0.0
    if d + r <= R:
        return 1.0
    if d + R <= r:
        return (R / r) ** 3
    V = math.pi * (R + r - d) ** 2 * (d * d + 2 * d * r - 3 * r * r + 2 * d * R + 6 * r * R - 3 * R * R) / (12 * d)
    return V / (4.0 / 3.0 * math.pi * r ** 3)


def mc(n, a, r, s, m, rng):
    g = rng.standard_normal((m, n))
    g /= np.linalg.norm(g, axis=1, keepdims=True)
    y = g * (r * rng.random(m) ** (1.0 / n))[:, None]
    y[:, 0] += a
    p = float(np.mean((y ** 2).sum(1) <= s * s))
    return p, math.sqrt(max(p * (1 - p), 1e-12) / m)


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    worst = {1: 0.0, 2: 0.0, 3: 0.0}
    for n, ex in [(1, exact1), (2, exact2), (3, exact3)]:
        for _ in range(2000):
            a, r, s = rng.uniform(0.01, 3), rng.uniform(0.05, 3), rng.uniform(0.2, 2)
            worst[n] = max(worst[n], abs(lens_frac(n, a, r, s) - ex(a, r, s)))
    mc_rows = []
    for (a, r) in [(0.3, 1.0), (0.6, 0.7), (0.9, 0.5), (1.0, 1.2), (0.2, 1.3)]:
        p, se = mc(10, a, r, 1.0, 200000, rng)
        v = lens_frac(10, a, r, 1.0)
        mc_rows.append({"n": 10, "a": a, "r": r, "formula": v, "monte_carlo": p, "std_err": se, "z": (v - p) / se if se > 0 else 0.0})
    out = {"max_abs_error_vs_closed_form": {str(k): v for k, v in worst.items()}, "monte_carlo_n10": mc_rows}
    print(json.dumps(out, indent=1))
    json.dump(out, open("check_lens.json", "w"), indent=1)
