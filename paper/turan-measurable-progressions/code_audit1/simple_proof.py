# Curated by Paata Ivanisvili
# Paper audit 1, O2: if t0 is an END point of I, |I| <= d, then |f(t)/f(t0)| >= |t-chi|/|I| with the linear coordinate t (no cut circle).
import numpy as np
rng = np.random.default_rng(4)
w = 9; cnt = 0
for _ in range(200000):
    d = 1.0; L = d * max(1e-3, rng.random()); r = np.exp(rng.normal() * rng.choice([0, 0.05, 1]))
    z = rng.random()                                  # minimum points z + Z; I = [0,L], t0 = L
    S = lambda t: np.sqrt((1 - r) ** 2 + 4 * r * np.sin(np.pi * (t - z)) ** 2)
    f0 = S(L)
    if f0 < 1e-9:
        continue
    r0 = abs((L - z + 0.5) % 1 - 0.5)
    xs = [z + k for k in (-2, -1, 0, 1, 2) if z + k + r0 > 1e-12 and z + k - r0 < L - 1e-12]
    assert len(xs) <= 1 or r0 < 1e-12, (L, z, xs)
    chi = max(xs[0], 0) if xs else 0.4 * L
    t = np.linspace(0, L, 60); w = min(w, np.min(S(t) / f0 - np.abs(t - chi) / L)); cnt += 1
print('configurations %d, smallest value of |f(t)/f(t0)| - |t-chi|/|I| = %.2e' % (cnt, w))
