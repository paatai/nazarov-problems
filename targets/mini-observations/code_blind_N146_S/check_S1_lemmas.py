"""Spot checks of Lemma 1 (g <= 2 sqrt(dist)) and Lemma 2 (u = a - N, a <= 2 sqrt(D) on [0,1], a is 1/D-Lipschitz)
for random admissible potentials (evidence only)."""
import numpy as np

rng = np.random.default_rng(146)


def g01(z):
    t = 2 * z - 1
    s = np.sqrt(t * t - 1 + 0j)
    w = t + s
    w = np.where(np.abs(w) < 1, t - s, w)
    return np.log(np.abs(w))


def dist01(z):
    x = np.clip(z.real, 0, 1)
    return np.abs(z - x)


# Lemma 1, second claim
Z = (rng.uniform(-0.5, 1.5, 400000) + 1j * rng.uniform(-1, 1, 400000)) * rng.choice([1, 1e-2, 1e-4], 400000)
Z = Z + rng.choice([0, 1], 400000)  # cluster near both endpoints too
ratio = g01(Z) / (2 * np.sqrt(np.maximum(dist01(Z), 1e-300)))
print("Lemma 1: max g/(2 sqrt dist) over random points =", float(np.nanmax(ratio)))

# Lemma 2 on random discrete measures (atoms in a box around [0,1], total mass <= 1), normalised so max_[0,1] u = 0
xs = np.concatenate([np.linspace(0, 1, 20001), np.geomspace(1e-12, 1e-2, 3000), 1 - np.geomspace(1e-12, 1e-2, 3000)])
worst = -np.inf
worst_lip = 0.0
for trial in range(300):
    n = rng.integers(1, 12)
    pts = rng.uniform(-0.3, 1.3, n) + 1j * rng.uniform(-0.3, 0.3, n) * (rng.uniform() < 0.5)
    w = rng.dirichlet(np.ones(n)) * rng.uniform(0.3, 1.0)
    U = (w[None, :] * np.log(np.abs(xs[:, None] - pts[None, :]) + 1e-300)).sum(1)
    C = -U.max()  # u <= 0 on [0,1] (up to grid resolution) and max = 0
    for D in [1e-6, 1e-4, 1e-2, 0.1, 0.25]:
        y = rng.uniform(0, 1, 50)
        a = C + (w[None, :] * np.log(np.maximum(D, np.abs(y[:, None] - pts[None, :])))).sum(1)
        N = (w[None, :] * np.maximum(0, np.log(D / np.abs(y[:, None] - pts[None, :])))).sum(1)
        u = C + (w[None, :] * np.log(np.abs(y[:, None] - pts[None, :]))).sum(1)
        assert np.allclose(u, a - N)
        worst = max(worst, float((a / (2 * np.sqrt(D))).max()))
        y2 = y + rng.uniform(-1, 1, 50) * D
        a2 = C + (w[None, :] * np.log(np.maximum(D, np.abs(y2[:, None] - pts[None, :])))).sum(1)
        worst_lip = max(worst_lip, float((np.abs(a2 - a) * D / np.abs(y2 - y)).max()))
print("Lemma 2: max over trials of a(y)/(2 sqrt D) (should be <= 1) =", worst)
print("Lemma 2: max Lipschitz quotient |a(y)-a(y')| D/|y-y'| (should be <= 1) =", worst_lip)
