"""Curated by Paata Ivanisvili
Lemma G for three intervals (random lengths and gaps): smallest quotient d(S)/[(1/40) l/log(2+l/g)] over both gaps."""
import numpy as np
from mpmath import mp, mpf, log
from constants_lemmaG import maxu
mp.dps = 25
rng = np.random.default_rng(3)
worst = 1e9
for k in range(14):
    L = np.exp(rng.uniform(np.log(.05), 0, 3)); G = np.exp(rng.uniform(np.log(1e-3), np.log(3), 2))
    x = mpf(0); S = []
    for i in range(3):
        S.append((x, x+mpf(L[i]))); x += mpf(L[i])+(mpf(G[i]) if i < 2 else 0)
    d = sum(b-a for a, b in S)-2*maxu(S, 160, 24)
    qs = []
    for i in range(2):
        l = min(sum(L[:i+1]), sum(L[i+1:]))
        qs.append(float(d/(mpf(l)/log(2+l/G[i])/40)))
    worst = min(worst, min(qs))
    print(np.round(L, 3), np.round(G, 4), 'd = %.4f' % float(d), 'quotients', np.round(qs, 1), flush=True)
print('smallest quotient', worst)
