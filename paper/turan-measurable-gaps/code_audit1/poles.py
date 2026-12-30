# Curated by Paata Ivanisvili
# Lemma 5.1 of turan-measurable-gaps: mean over E of log(|F|+A) against log((2N/|E|)(1+a)^(1+1/a)), a = A|E|/(2N) (paper audit 1).
import numpy as np
rng = np.random.default_rng(51); worst = -9.
for trial in range(4000):
    k = int(rng.integers(1, 5)); c = np.sort(rng.random(2*k)); E = [(c[2*i], c[2*i + 1]) for i in range(k) if c[2*i + 1] - c[2*i] > 1e-3]
    if not E: continue
    L = sum(b - a for a, b in E); N0 = int(rng.integers(1, 7)); N = N0 + (0 if rng.random() < .5 else rng.random()); A = 10.0**rng.uniform(-2, 2)
    kind = rng.integers(0, 3); z = (np.array([rng.uniform(*E[rng.integers(0, len(E))]) for _ in range(N0)]) if kind else rng.uniform(-.5, 1.5, N0)) + (1j*rng.normal(size=N0)*10.0**rng.uniform(-4, 0) if kind != 1 else 0)
    if kind == 1 and rng.random() < .4: z = np.array([(E[0][0] + E[0][1])/2]*N0)
    s = 0.
    for a, b in E:                      # midpoint rule on cells that shrink geometrically at the real parts of the poles
        cuts = np.unique(np.clip(np.concatenate([[a, b]] + [np.concatenate([[p], p + 2.0**-np.arange(0, 40), p - 2.0**-np.arange(0, 40)]) for p in z.real]), a, b)); g, w = np.polynomial.legendre.leggauss(8)
        lo, hi = cuts[:-1], cuts[1:]; t = (lo + hi)[:, None]/2 + (hi - lo)[:, None]/2*g; F = (1/(t[..., None] - z)).sum(-1); s += ((np.log(np.abs(F) + A)*w).sum(1)*(hi - lo)/2).sum()
    al = A*L/(2*N); worst = max(worst, s/L - np.log(2*N/L) - (1 + 1/al)*np.log(1 + al))
print('Lemma 5.1: largest (left side - right side) in 4000 cases: %.5f (claimed <= 0)' % worst)
