# Curated by Paata Ivanisvili
# Random search for violations of Statements 1 and 2 (S = interval, clusters = intervals, h >= M arbitrary, up to 25 clusters).
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from refute1 import solve, order, params, beta1, fill
def beta2(iv):
    I, s, d = params(iv); P = len(I); h, M = s[0], s[1]; best = (9e9, None)
    for q in range(2, P+1):
        g0 = min(d[j] for j in range(1, q))
        for g in g0*np.array([1, .8, .6, .4, .25, .1]):
            c = max([s[j]/min(d[j], g) for j in range(q, P)]+[0.0])
            if c*g > M: continue
            b = .5*np.sqrt((g+M)*(g+h))*(np.log(1+M/g)+c-np.log(1+c))
            if b < best[0]: best = (b, (q, g, c))
    return best
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
w = {k: (0, None) for k in ['S1 short', 'S1 pair', 'S2 short', 'S2 pair']}
for tr in range(int(sys.argv[2]) if len(sys.argv) > 2 else 3000):
    h = 10**rng.uniform(0, 1.5); r0 = 10**rng.uniform(-1, 1); N = rng.integers(1, 5); mode = rng.integers(0, 3)
    big = [1.0]*N if mode else list(10**rng.uniform(-1, 0, N)); pos = rng.integers(0, N+1); L = big[:pos]+[h]+big[pos:]; iv = []; x = 0.0
    for i, l in enumerate(L):
        iv.append((x, x+l)); x += l
        if i < len(L)-1:
            G = max(min(l, L[i+1]), .1)/r0*(1 if rng.random() < .6 else 10**rng.uniform(0, 1)); iv += fill(x, x+G, r0*rng.uniform(.5, 1), int(rng.integers(0, 4))); x += G
    if rng.random() < .5:                                       # small clusters outside the hull, close to the ends
        e = rng.uniform(.02, .3); iv = [(-e/r0-e, -e/r0)]+iv+[(x+e/r0, x+e/r0+e)]
    if len(iv) > 40: continue
    u = solve(iv, 20); I, s, d = params(iv); lk = {p: v for p, v in zip(iv, u)}; m2 = max(lk[p] for p in I[1:]); m = max(u); h1, M = s[0], s[1]
    b1 = beta1(iv)[0]; b2, arg = beta2(iv)
    for key, val in [('S1 short', m2/b1), ('S1 pair', (m-(h1-M)/2)/b1), ('S2 short', m2/b2), ('S2 pair', (m-(h1-M)/2)/b2)]:
        if val > w[key][0]: w[key] = (val, (len(iv), round(h1/M, 2), round(float(beta1(iv)[1]), 2), arg))
for k in w: print(k, 'largest ratio', w[k])
