# Curated by Paata Ivanisvili
# Check of Lemma D: N(3t/2, sqrt2 (t+1)^{m/2} eta^2) <= 4 (3+2 log t)^m N(t,eta) for m=2 and hostile point sets.
import numpy as np
rng = np.random.default_rng(1); m = 2
def sv(Y, L):
    b = np.arange(-L, L + 1); B = np.stack(np.meshgrid(b, b), -1).reshape(-1, 2)
    return np.linalg.svd(np.exp(1j * B @ Y.T), compute_uv=False)
def sets(k):
    g = np.stack(np.meshgrid(np.arange(k), np.arange(k)), -1).reshape(-1, 2)
    yield 'grid', 0.8 * g / k
    yield 'random', rng.uniform(-.5, .5, (k * k, 2))
    s = np.linspace(-.5, .5, k * k); yield 'near a line (1e-4)', np.c_[s, .3 * s + 1e-4 * rng.normal(size=k * k)]
    yield 'near a parabola (1e-6)', np.c_[s, s**2 + 1e-6 * rng.normal(size=k * k)]
    yield 'clusters', np.concatenate([rng.uniform(-.5, .5, 2) + 1e-3 * rng.normal(size=(k, 2)) for _ in range(k)])
for k in (5, 8):
    for name, Y in sets(k):
        for t in (2, 4, 6):
            a, b = sv(Y, t), sv(Y, 3 * t // 2); worst = 0; best = 1e9
            for e in 10.0**np.arange(1, -7.1, -.25):
                N, N2 = (a >= e).sum(), (b >= np.sqrt(2) * (t + 1)**(m / 2) * e * e).sum()
                assert N2 <= 4 * (3 + 2 * np.log(t))**m * N
                if N: worst = max(worst, N2 / N)
            print(f'points {len(Y):3d} {name:24s} t={t}: largest N(3t/2,..)/N(t,eta) = {worst:.2f}')
