# Curated by Paata Ivanisvili
"""Hostile audit A, N054, second target: the sign of S(x,y,z) when the three values of Phi are free (evidence only).

Only |Phi(u)-Phi(v)| <= delta*|u-v| is used.  The report (Section 2) proves S >= 0 for delta <= 1/100; so the error term in Lemma 3.1(ii) is not needed.
Random search for negative values, for small and for large delta.
"""
import numpy as np

rng = np.random.default_rng(3)


def step(t):
    u = np.clip(t - 1.0, 0.0, 1.0)
    a = np.where(u > 0, np.exp(-1.0 / np.maximum(u, 1e-300)), 0.0)
    b = np.where(u < 1, np.exp(-1.0 / np.maximum(1 - u, 1e-300)), 0.0)
    return a / (a + b)


n = 1000000
for delta in (0.01, 0.05, 0.1, 0.2, 0.3, 0.5, 0.8):
    neg, worst = 0, 0.0
    for rep in range(6):
        x = np.zeros(n, complex)
        y = rng.uniform(.5, 2.5, n) + 0j
        z = rng.uniform(.5, 2.5, n) * np.exp(1j * (np.pi / 2 + rng.uniform(0, 1, n) ** (1 + rep % 3) * np.pi / 2))   # angle at x between 90 and 180 degrees
        px = np.ones(n)
        py = px + delta * abs(x - y) * rng.choice([-1, 1, 0], n) * rng.random(n) ** (rep % 2)
        lo = np.maximum(px - delta * abs(x - z), py - delta * abs(y - z)); hi = np.minimum(px + delta * abs(x - z), py + delta * abs(y - z))
        pz = lo + (hi - lo) * rng.choice([0, 1, .5], n)
        ok = (py > .05) & (pz > .05)
        kxy = step(2 * abs(x - y) / (px + py)) / (x - y)
        kxz = step(2 * abs(x - z) / (px + pz)) / (x - z)
        kyz = step(2 * abs(y - z) / (py + pz)) / (y - z)
        s = np.real(kxy * np.conj(kxz) - kxy * np.conj(kyz) + kxz * np.conj(kyz))[ok]
        neg += int(np.sum(s < -1e-12)); worst = min(worst, s.min())
    print(f'delta={delta}: {neg} negative values among {6 * n} obtuse triangles, minimum of S*Phi(x)^2 = {worst:.3e}', flush=True)
