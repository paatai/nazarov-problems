# Curated by Paata Ivanisvili
"""Example E of cross_check_additions.md (n = 2), evidence only.
beta_Q(c delta_a) = c |Q|^-1 F((a-z_Q)/l(Q)), F(t) = max(1, 1/|t-t0|), t0 = centre of [0,1)^2, F(t0) = 1.
Tested: invariance under x -> lam x + b, homogeneity, beta >= average, finiteness for every cube containing a,
blow-up of beta_Q(delta_a) * <nu>_Q for cubes whose centre tends to a, and failure of the third property of (c)."""
import math
import random

random.seed(7)


def F(t):
    d = math.hypot(t[0] - .5, t[1] - .5)
    return 1.0 if d == 0 else max(1.0, 1 / d)


def beta(c, a, z, l):
    t = ((a[0] - z[0]) / l, (a[1] - z[1]) / l)
    assert 0 <= t[0] < 1 and 0 <= t[1] < 1
    return c / l ** 2 * F(t)


ok = True
for _ in range(100000):
    l = 2 ** random.uniform(-10, 10); z = (random.uniform(-5, 5), random.uniform(-5, 5))
    a = (z[0] + l * random.random() * .999, z[1] + l * random.random() * .999); c = random.uniform(.1, 10)
    b0 = beta(c, a, z, l)
    lam = 2.0 ** random.randint(-8, 8); b = (random.randint(-9, 9), random.randint(-9, 9))
    b1 = beta(c, (lam * a[0] + b[0], lam * a[1] + b[1]), (lam * z[0] + b[0], lam * z[1] + b[1]), lam * l)
    ok &= abs(b1 * lam ** 2 / b0 - 1) < 1e-6 and abs(beta(3 * c, a, z, l) / (3 * b0) - 1) < 1e-12
    ok &= b0 >= c / l ** 2 and math.isfinite(b0)
print("invariance, homogeneity, bump, finite:", ok)
# nu = Lebesgue measure on the unit square at (3,3), mu = delta_0, cubes of side 20 with centre (-eta, 0)
print("beta_Q(delta_0) <nu>_Q, centre at distance eta:",
      [round(beta(1, (0, 0), (-10 - 10.0 ** -k, -10), 20.0) * (1 / 400), 6) for k in range(0, 7)])
# third property: Q = [-1/2,1/2)^2 shifted by eta, Q' = concentric with the point, l(Q') = 2 l(Q)
print("beta_Q/beta_Q' for Q in Q', l(Q') = 2 l(Q):",
      [round(beta(1, (0, 0), (-.5 - 10.0 ** -k, -.5), 1.0) / beta(1, (0, 0), (-1.0, -1.0), 2.0), 1) for k in range(1, 7)])
