# Curated by Paata Ivanisvili
"""Random test (evidence only) of the elementary claim used in the case p = q = 1:

for 0 < alpha < pi/2 and J = [p1,p2] in [0,pi/2], p1 < p2, the union J' of the intervals
[|t-alpha|, min(t+alpha, pi-t-alpha)], t in J, has length > |J| unless J = [0,pi/2].

It also checks the formula |J'| = pi/2 - dist(alpha,J) - dist(pi/2-alpha,J), and, on the circle,
the exact eigen-relation  int J-kernel sin(2s) ds = sin(2 alpha) sin(2t).
"""
import numpy as np

rng = np.random.default_rng(1)
H = np.pi / 2


def dist(x, a, b):
    return max(a - x, x - b, 0.0)


worst = np.inf
for _ in range(200000):
    al = H * rng.random()
    a, b = np.sort(H * rng.random(2))
    if rng.random() < 0.1:
        a = 0.0
    if rng.random() < 0.1:
        b = H
    if b - a < 1e-9 or (a == 0.0 and b == H):
        continue
    L = H - dist(al, a, b) - dist(H - al, a, b)
    gain = L - (b - a)
    # normalised by the distance of the data from the degenerate configurations
    scale = min(al, H - al)
    worst = min(worst, gain)
    assert gain > 0, (al, a, b, gain)
print("smallest gain |J'|-|J| found (positive):", worst)

for _ in range(200):
    al = 0.02 + (H - 0.04) * rng.random()
    a, b = np.sort(H * rng.random(2))
    t = np.linspace(a, b, 4001)
    lo = np.abs(t - al).min()
    hi = np.minimum(t + al, np.pi - t - al).max()
    assert abs((hi - lo) - (H - dist(al, a, b) - dist(H - al, a, b))) < 1e-3
print("formula for |J'| confirmed")

for _ in range(200):
    al = 0.02 + (H - 0.04) * rng.random()
    t = H * rng.random()
    lo, hi = abs(t - al), min(t + al, np.pi - t - al)
    val = 0.5 * (np.cos(2 * lo) - np.cos(2 * hi))
    assert abs(val - np.sin(2 * al) * np.sin(2 * t)) < 1e-12
print("eigen-relation on the circle confirmed")
