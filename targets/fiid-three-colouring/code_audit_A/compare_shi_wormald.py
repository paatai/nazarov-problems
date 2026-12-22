# Curated by Paata Ivanisvili
"""Hostile audit: the system (8.1) for (d,k) = (4,3), activated type (3,2), against the PUBLISHED closed form of L. Shi and
N. Wormald, Colouring random 4-regular graphs, Combin. Probab. Comput. 16 (2007) 309-344, Section 11.  Their variables:
u_(i,j) = y_(i,j)/s, i coloured neighbours, j colours seen, per colour set; time v, s = d e^(-2v).  Translation:
z_(4,3) = s u_00, z_(3,2) = 3 s u_11, z_(2,2) = 3 s u_21, z_(1,2) = 3 s u_31, and the time s of (8.1) is their v."""
from math import exp, sqrt
import numpy as np
from scipy.linalg import expm

r = sqrt(17); a, b = (1 + r) / 6, (1 - r) / 6
u = lambda v: (exp(-2 * v) / 4,
               (3 / 38 - 41 * r / 1938) * exp(a * v) + (3 / 38 + 41 * r / 1938) * exp(b * v) - 3 / 19 * exp(-2 * v),
               (97 * r / 2584 - 25 / 152) * exp(a * v) - (97 * r / 2584 + 25 / 152) * exp(b * v) + 3 / 38 * exp(-2 * v) + 1 / 4,
               ((357 - 45 * r) * exp(a * v) + (357 + 45 * r) * exp(b * v) - 68 * exp(-2 * v) - 646) / 3876)
# (8.1) for (4,3), types (4,3), (3,2), (2,2), (1,2)
M = np.array([[-4, 0, 0, 0], [8 / 3, -8 / 3, -2 / 9, -1 / 3], [0, 1, -2, 0], [0, 0, 2 / 3, -1]])
worst = 0
for v in np.linspace(0, 2.153, 200):
    z = expm(M * v) @ np.array([1.0, 0, 0, 0]); s = 4 * exp(-2 * v); w = u(v)
    worst = max(worst, max(abs(z - np.array([s * w[0], 3 * s * w[1], 3 * s * w[2], 3 * s * w[3]]))))
print(f"largest difference between (8.1) and the published solution on [0, 2.153]: {worst:.1e}")
w = u(2.1530); print("published values at v0 = 2.1530 (0.0034, 0, 0.0860, 0.1568):", [round(x, 4) for x in w], " mean offspring", round(12 * w[0] + 6 * 3 * w[1] + 2 * 3 * w[2], 4))
