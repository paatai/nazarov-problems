"""Extrapolate the gap x_1(N) of periodic_gap_output.txt to N = infinity (evidence only).

Fits x_1(N) = g + C N^(-gamma) through the last three values (N = 128, 256, 512), and also
reports the exponent of the second spacing x_2 - x_1, to compare with 1/(1 + beta/2), the value
for a density vanishing like (x - g)^(beta/2) at the edge of the slab.
"""
import math
from collections import defaultdict

rows = defaultdict(list)
with open("periodic_gap_output.txt") as f:
    next(f)
    for line in f:
        p = line.split()
        beta, W0, M, N, x1, g2 = float(p[0]), float(p[1]), float(p[2]), int(p[3]), float(p[4]), float(p[5])
        rows[(beta, W0, M)].append((N, x1, g2))

print("beta  W0   gamma(fit)  1/(1+beta/2)  g_extrap     x_1(512)    exp(2nd spacing)")
for (beta, W0, M), r in sorted(rows.items()):
    r.sort()
    (_, a, _), (_, b, g2b), (_, c, g2c) = r[-3:]
    ratio = (b - c) / (a - b)
    gamma = -math.log2(ratio)
    g = c - (b - c) * ratio / (1 - ratio)
    e2 = math.log2(g2b / g2c)
    print(f"{beta:.1f}  {W0:.1f}  {gamma:.4f}      {1 / (1 + beta / 2):.4f}        {g:.6f}     {c:.6f}    {e2:.4f}")
