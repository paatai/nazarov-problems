# Curated by Paata Ivanisvili
# (a) n = 1 lemma:  int |delta_{<k}|^2 dmubar <= int |delta_{<k}|^2 dm  for delta = delta_{t mubar}, mubar a probability measure.
# (b) S'':  for the optimal certificate v* = 1 + w:  int |w|^2 dmubar <= S_n(|w|)^2,  S_n(a) = sum_{q=1}^n E_q(t'), sum_{q=1}^n E_q(t')^2 = a^2.
import sys, time, math
import numpy as np
from adversary import delta_np, mu_hat
from ode_test import opt, Ecoef
def S_n(n, a2):
    lo, hi = 0.0, 1.0
    while (Ecoef(hi, n)[1:] ** 2).sum() < a2: hi *= 2
    for _ in range(80):
        mid = 0.5 * (lo + hi); lo, hi = (mid, hi) if (Ecoef(mid, n)[1:] ** 2).sum() < a2 else (lo, mid)
    return Ecoef(lo, n)[1:].sum()
T, seed = float(sys.argv[1]), int(sys.argv[2]); rng = np.random.default_rng(seed); t0 = time.time(); wa, wb = [], []; cnt = 0
while time.time() - t0 < T:
    cnt += 1; t = float(np.exp(rng.uniform(math.log(0.05), math.log(8)))); J = int(rng.integers(1, 6))
    w = rng.dirichlet(np.ones(J) * rng.choice([0.3, 1.0])); x = rng.uniform(0, 1, J) if rng.random() < 0.6 else rng.integers(0, 8, J) / 8.0
    Q = 60; d = delta_np(t * mu_hat(w, x, Q), Q); Z = np.exp(2j * np.pi * x)
    for k in range(1, Q + 1, 3):
        dk = d[:k]; val = sum(wj * abs(np.polyval(dk[::-1], z)) ** 2 for wj, z in zip(w, Z)); wa.append((val / (abs(dk) ** 2).sum(), t, k, J))
    n = int(rng.integers(1, 6)); g = int(rng.integers(1, 4)); K = sorted(rng.choice(np.arange(1, 30), n, replace=False).tolist()) if rng.random() < 0.7 else [g * k for k in range(1, n + 1)]
    v, c2 = opt(delta_np(t * mu_hat(w, x, K[-1]), K[-1]), K); ww = v.copy(); ww[0] = 0
    I = float(sum(wj * abs(np.polyval(ww[::-1], z)) ** 2 for wj, z in zip(w, Z))); a2 = float((abs(ww) ** 2).sum())
    if a2 > 1e-14: wb.append((I / S_n(n, a2) ** 2, t, n, K, [(round(float(p), 3), round(float(q), 4)) for p, q in zip(w, x)]))
wa.sort(key=lambda r: -r[0]); wb.sort(key=lambda r: -r[0])
print("%d measures (seed %d)" % (cnt, seed))
print("(a) largest int|delta_{<k}|^2 dmubar / P(k-1)^2:", [("%.5f" % r[0], "t=%.3f" % r[1], "k=%d" % r[2], "J=%d" % r[3]) for r in wa[:5]])
print("(b) largest int|w|^2 dmubar / S_n(|w|)^2:")
for r in wb[:5]: print("    %.5f  t = %.3f n = %d K = %s mubar %s" % r)
