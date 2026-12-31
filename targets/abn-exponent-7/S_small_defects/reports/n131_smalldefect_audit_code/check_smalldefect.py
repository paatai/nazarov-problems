# Curated by Paata Ivanisvili
# (i) SMALL_PARTS_FINAL_D, Lemma 5: a(p), a(p)+b(p). (ii) near_intervals, Lemma 18, on random sets. (iii) Lemma 6 (sequences). (iv) Theorem 8 / two small parts: exact eigenvalues, T = two intervals, S = interval plus small pieces.
import numpy as np, math, time
from scipy.optimize import brentq
from martin import Martin
rng = np.random.default_rng(3)
I = lambda c: 2*c/math.sqrt(c*c-1)*math.atan(math.sqrt((c+1)/(c-1)))-math.pi/2
rho = lambda p: brentq(lambda r: 4/math.pi*I(1+2*r)-p, 1e-9, 1e4)
P = lambda s: 2/math.pi*math.atan(math.sqrt(s/(1+s))) if s > 0 else 0.
A = lambda p: (1+2*rho(p))*(P(p-.5)+P(p-1.5)); B = lambda p: (1+2*rho(p))*2*P(rho(p))
g1 = np.arange(.25, 1.5001, .0005); g2 = np.concatenate([np.arange(1.5, 12, .0005), np.geomspace(12, 2000, 400)]); a1 = [A(p) for p in g1]; a2 = [A(p)+B(p) for p in g2]
print(f'(i) max a(p), p <= 3/2: {max(a1):.4f} at {g1[int(np.argmax(a1))]:.3f} (claim .84); max a+b, p >= 3/2: {max(a2):.4f} at p = {g2[int(np.argmax(a2))]:.3f} (claim 1.985); rho(3/2) = {rho(1.5):.4f}')
worst = 9; n = 0; t0 = time.time()
while time.time()-t0 < 30:                                                     # Lemma 18: one long interval, small pieces on the right (and left), small gaps
    m = int(rng.integers(1, 6)); l = [1.]+list(np.exp(rng.uniform(-9, -1.2, m))); g = list(np.exp(rng.uniform(-16, -2, m))); 
    if rng.random() < .4: l = [float(np.exp(rng.uniform(-8, -2)))]+l; g = [float(np.exp(rng.uniform(-14, -2)))]+g
    l = np.array(l); l /= l.sum(); g = np.array(g); a = np.concatenate([[0], np.cumsum(l[:-1]+g)])
    try: M = Martin([(a[i], a[i]+l[i]) for i in range(len(l))], n=3000)
    except Exception: continue
    j = int(np.argmax([u.max() for u in M.u])); d = 1-2*M.max()
    if d > .1 or d < 1e-7: continue
    n += 1; gd = 0.
    for k in range(j+1, len(l)):
        gd += g[k-1]; q = min(l[k:].sum(), .5); G = min(gd, q/40)
        if q > 1e-6: worst = min(worst, d*math.log(32*q/G)/q)
print(f'(ii) Lemma 18: {n} random sets, smallest d log(32q/G)/q = {worst:.3f} (claim >= .29)')
bad = 0; top = 0
def minimal_M(c, PP):                                                             # smallest M_k with c_k <= w+M_k(P+N(w)) for all w >= 0
    W = np.unique(np.append(c, 0.)); N = np.array([(c > w).sum() for w in W]); return np.array([max(0., ((x-W)/(PP+N)).max()) for x in c])
for it in range(30000):                                                          # Lemma 6: random nonincreasing sequences with the smallest admissible M_k; hill climbing for the quotient c_2P/(8 sum M)
    if it % 100 == 0: PP = int(rng.integers(1, 5)); K = int(rng.integers(2*PP, 70)); c = np.sort(np.exp(rng.uniform(-6, 0, K)*rng.random()))[::-1]; cur = 0
    e = np.sort(c*np.exp(rng.normal(0, .3, K)*(rng.random(K) < .4)))[::-1]; q = e[2*PP-1]/(8*minimal_M(e, PP).sum())
    if q > cur: cur = q; c = e
    top = max(top, q); bad += q > 1+1e-12
print(f'(iii) Lemma 6: 30000 sequences with minimal M_k, violated {bad}, largest c_2P/(8 sum M) = {top:.3f} (claim <= 1)')
