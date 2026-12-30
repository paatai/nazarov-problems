# Curated by Paata Ivanisvili
"""Closed sets against Borel sets for plans (disc, C concentric, uniform measure).

O: symmetric open set of directions (finite approximation of an open dense set of
small measure), V = {x in C : x/|x| in O}.  Map T(x) = x/s on V, T(x) = -x/s on C-V.
T is measure preserving (C -> K) and the closure of its graph contains all extremal
needles if O is dense.  The set
    B = {w in K : w/|w| not in O, |w| > t0},   t0 = max(s, 1 - delta(1+s)),
satisfies mes(B n [x,z]) <= delta|x-z| for all x in C, z in [x,T(x)], but
mu(B) > 1 - phi(mu(C)) if O is small.  B is Borel; for dense O it is not open.
"""
import numpy as np

s, d = 0.5, 0.4
rng = np.random.default_rng(2)
cent = rng.uniform(0, np.pi, 40)
rad = 0.02 * 0.8**np.arange(40)
t0 = max(s, 1 - d * (1 + s))


def inO(th):
    th = np.mod(th, np.pi)                       # symmetric under th -> th+pi
    diff = np.abs(th[..., None] - cent)
    diff = np.minimum(diff, np.pi - diff)
    return (diff < rad).any(-1)


grid = (np.arange(400000) + 0.5) / 400000 * 2 * np.pi
share = inO(grid).mean()
muB = (1 - share) * (1 - t0**2)
print(f"share of O {share:.4f}, t0={t0}, mu(B)={muB:.5f},"
      f" 1-phi(mu(C))={1 - (d * s + 1 - d)**2:.5f}")
worst = np.inf
for _ in range(20000):
    th, r = rng.uniform(0, 2 * np.pi), s * np.sqrt(rng.random())
    x = r * np.array([np.cos(th), np.sin(th)])
    v = inO(np.array(th))
    y = x / s if v else -x / s
    z = x + rng.random() * (y - x) if rng.random() < 0.7 else y
    q = (np.arange(400) + 0.5) / 400
    w = x + q[:, None] * (z - x)
    R = np.hypot(w[:, 0], w[:, 1])
    B = (R > t0) & ~inO(np.arctan2(w[:, 1], w[:, 0]))
    worst = min(worst, (d - B.mean()) * np.hypot(*(z - x)))
print(f"min of delta|x-z| - mes(B n [x,z]) over 20000 pairs: {worst:+.5f}")
