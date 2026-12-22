# Curated by Paata Ivanisvili
# Lemma A1 (open): t -> || (exp(-t g))_{<=m} ||_2 is non-decreasing, g = H[mubar] - 1, mubar a probability measure on the circle.
# Equivalent: R = int |D|^2 dmubar / |D|^2 <= 1 for D = (exp(-t g))_{<=m}.  Hill climbing over atoms (J <= 6), t and m. Usage: lemma_a.py seconds seed
import sys, time, math
import numpy as np
from adversary import delta_np, mu_hat
def R(w, x, t, m):
    d = delta_np(t * mu_hat(w, x, m), m); Z = np.exp(2j * np.pi * x)
    return float(sum(wj * abs(np.polyval(d[::-1], z)) ** 2 for wj, z in zip(w, Z)) / (abs(d) ** 2).sum())
T, seed = float(sys.argv[1]), int(sys.argv[2]); rng = np.random.default_rng(seed); t0 = time.time(); res = []
while time.time() - t0 < T:
    J = int(rng.integers(1, 7)); m = int(rng.integers(1, 40)); t = float(np.exp(rng.uniform(math.log(0.05), math.log(10))))
    w = rng.dirichlet(np.ones(J)); x = rng.uniform(0, 1, J); cur = R(w, x, t, m); step = 0.2
    for it in range(200):
        w2, x2, t2 = w.copy(), x.copy(), t
        r = rng.random()
        if r < 0.5: x2 = (x + step * rng.standard_normal(J) * (rng.random(J) < 0.5)) % 1
        elif r < 0.8: w2 = w * np.exp(step * 2 * rng.standard_normal(J)); w2 /= w2.sum()
        else: t2 = t * math.exp(step * rng.standard_normal())
        c = R(w2, x2, t2, m)
        if c > cur: w, x, t, cur = w2, x2, t2, c
        elif it % 25 == 24: step *= 0.7
    res.append((cur, m, t, [(round(float(a), 3), round(float(b), 4)) for a, b in zip(w, x)]))
res.sort(key=lambda r: -r[0])
print("%d climbs (seed %d). Largest int|D|^2 dmubar / |D|^2 (m >= 1):" % (len(res), seed))
for r in res[:6]: print("   %.6f  m = %d t = %.3f mubar %s" % r)
