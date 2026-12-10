"""Gap around the heavy atom as a function of its weight W0 (light mass M = 1), beta = 0.5.

Uses periodic_gap.solve; extrapolates x_1(N) from N = 128, 256, 512 with the exponent
1/(1 + beta/2). Evidence only.
"""
import math
from periodic_gap import solve

beta = 0.5
r = 2 ** (-1 / (1 + beta / 2))
print("W0      x1(128)     x1(256)     x1(512)     g_extrap    g_extrap/W0   max|F|")
for W0 in [0.5, 0.2, 0.1, 0.05, 0.02, 0.01]:
    xs = []
    res = 0.0
    for N in (128, 256, 512):
        x, rr, _ = solve(beta, N, W0, 1.0)
        xs.append(x[0])
        res = max(res, rr)
    g = xs[2] - (xs[1] - xs[2]) * r / (1 - r)
    print(f"{W0:<6}  {xs[0]:.6f}    {xs[1]:.6f}    {xs[2]:.6f}    {g:.6f}    {g / W0:.4f}        {res:.1e}")
