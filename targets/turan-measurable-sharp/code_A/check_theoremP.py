# Curated by Paata Ivanisvili
# Sanity check of Theorem P and P': |{t in I: |p| <= c}| <= 4|I| (c/sup_I|p|)^(1/N) for p = prod (a_k + b_k e^{i h_k t}), I=[0,1].
import numpy as np
rng = np.random.default_rng(5); t = (np.arange(40000) + 0.5) / 40000
worst = {}
for tr in range(4000):
    N = int(rng.integers(1, 9)); same = rng.random() < 0.6
    if same: h = np.full(N, rng.choice([0.05, 0.5, 1.5, 2.0, 2.01, 3.0, 6.2, 6.3, 7.0, 12.6, 13.0, 30.0]) * rng.uniform(0.98, 1.02))
    else: h = rng.uniform(0.01, 2.0, size=N)
    mode = rng.random()
    if mode < 0.4: z = np.full(N, rng.uniform(-0.2, 1.2)) + 0j
    elif mode < 0.7: z = rng.uniform(0, 1, size=N) + 0j
    else: z = rng.uniform(-0.5, 1.5, size=N) + 1j * rng.normal(size=N) * 0.3
    if rng.random() < 0.3:            # Chebyshev type zeros near the right end
        d = rng.uniform(0.02, 0.9); z = 1 - d / 2 + d / 2 * np.cos(np.pi * (np.arange(N) + 0.5) / N) + 0j
    v = np.zeros_like(t)
    for hk, zk in zip(h, z): v += np.log(np.abs(np.sin(hk * (t - zk) / 2)) + 1e-300)
    v -= v.max(); s = np.sort(v); m = (np.arange(len(t)) + 1) / len(t)
    # for the level e^{s_j} the sublevel set has measure m_j; claim: m_j <= 4 exp(s_j/N)
    j0 = 40; q = (m[j0:] / (4 * np.exp(s[j0:] / N))).max()
    key = 'same h, h|I|<=2' if same and h[0] <= 2 else ('same h, h|I|>2' if same else 'different h<=2')
    worst[key] = max(worst.get(key, 0), q)
print('max of |E| / (4|I| (sup_E|p|/sup_I|p|)^(1/N)) (must be <= 1):', {k: round(float(v), 4) for k, v in worst.items()})
