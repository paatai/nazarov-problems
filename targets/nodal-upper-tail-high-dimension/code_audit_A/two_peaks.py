# Curated by Paata Ivanisvili
# Hostile audit A: plausibility of the cost c K h in Proposition 4.2 for clusters of critical points (heuristic, no proof).
# Model: in a cluster of size delta = e^{-a h} the function F - ell is eps * T(x / delta), eps = e^{-h}, where T is a
# polynomial of degree D with K critical values of size 1.  The Taylor coefficient of order j must be O(eps / delta^j);
# this is a condition only if eps < delta^j, and it costs h - j a h.  The coefficient of order D has size at most 1, so
# eps <= delta^D, that is, a <= 1 / D.  The position of the cluster is free: gain (number of bad directions) * a h.
# (1) one bad direction: K = D - 1; (2) all directions bad: K = (D - 1)^m.
# "cost >= c K h" needs cost / (K h) to stay away from 0.
from math import comb, factorial
import numpy as np

print("one bad direction: K, best exponent a, cost / (K h)")
for D in list(range(2, 13)) + [30, 100]:
    a = np.linspace(0, 1 / D, 2001)
    cost = (1 - np.arange(D + 1)[:, None] * a).sum(0) - a
    i = cost.argmin()
    print(f"  K = {D - 1:3d}: a = {a[i]:.4f}, {cost[i] / (D - 1):.4f}")
print("all directions bad: K = (D - 1)^m, cost / (K h); limit 1 / (m + 1)!")
for m in (2, 3, 4):
    row = []
    for D in (2, 3, 4, 6, 9, 13, 40):
        a = np.linspace(0, 1 / D, 2001)
        cost = sum(comb(j + m - 1, m - 1) * (1 - j * a) for j in range(D + 1)) - m * a
        row.append(f"K = {(D - 1) ** m}: {cost.min() / (D - 1) ** m:.4f}")
    print(f"  m = {m}: " + ", ".join(row) + f";  limit {1 / factorial(m + 1):.4f}")
