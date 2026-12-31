# Curated by Paata Ivanisvili
# Attack on the main factor of T8 (and T6): S = long intervals (lengths <= b0, mutual distances >= hL) and short ones (<= b), all distances >= h = 1, also from the point 0, where a light piece of measure mu sits.
# For Sigma = one interval the exact exponent of the content at 0 is proportional to mu |Sigma| X_S(0); T8 claims X_S(0) <= C (1+b0/hL) ((1+b/h)(1+b0/h))^{1/2}, T6 (one long interval) X_S(0) <= C (1+b/h)(1+b0/h)^{1/2}.
import math, sys, time, numpy as np
from martin import Martin
rng = np.random.default_rng(3); lim = float(sys.argv[1]); LMIN = float(sys.argv[2]) if len(sys.argv) > 2 else 0.   # LMIN: lower bound for the lengths of the long intervals
def place(D):                                       # D: list of (kind, side, gap, length); intervals are put one after the other on each side of 0
    pos = {1: 1., -1: 1.}; S = []; last = {}; first = True
    for k, sd, g, l in D:
        a = pos[sd] if not any(s == sd for s, *_ in S) else pos[sd]+g; S.append((sd, a, a+l, k)); pos[sd] = a+l
    return S
def value(D):
    S = place(D); I = sorted([(sd*a, sd*(b)) if sd > 0 else (-b, -a) for sd, a, b, k in S]); L = sorted([(sd*a, sd*b) if sd > 0 else (-b, -a) for sd, a, b, k in S if k == 'L']); sh = [b-a for sd, a, b, k in S if k == 'S']
    b0 = max([b-a for a, b in L]+sh); b = max(sh+[0.]); hL = min([L[i+1][0]-L[i][1] for i in range(len(L)-1)]+[math.inf]); 
    if any(I[i+1][0]-I[i][1] < 1-1e-9 for i in range(len(I)-1)): return 0, 0, None
    X = float(Martin(I).X([0.])[0]); f8 = (1+b0/hL)*math.sqrt((1+b)*(1+b0)); f6 = (1+b)*math.sqrt(1+b0) if len(L) == 1 else math.inf; return X/f8, X/f6, (round(X, 2), len(L), len(sh), round(b0, 1), round(b, 2), round(hL, 1))
for name, qmax in (('one long interval (T6, T8)', 1), ('two to four long intervals (T8)', 4)):
    best = (0, 0, None); t0 = time.time(); n = 0
    while time.time()-t0 < lim:
        q = 1 if qmax == 1 else int(rng.integers(2, qmax+1)); m = int(rng.integers(0, 6)); D = [('L', int(rng.choice([1, -1])), float(1+np.exp(rng.uniform(-3, 6))), float(np.exp(rng.uniform(1, 9)))) for _ in range(q)]+[('S', int(rng.choice([1, -1])), float(1+np.exp(rng.uniform(-4, 3))), float(np.exp(rng.uniform(-2, 4)))) for _ in range(m)]; rng.shuffle(D); D = [(k, int(s), float(g), float(max(l, LMIN) if k == 'L' else l)) for k, s, g, l in D]; cur = value(D); n += 1
        for it in range(60):
            E = [(k, s, 1+(g-1)*float(np.exp(rng.normal(0, .5))), l*float(np.exp(rng.normal(0, .4)))) for k, s, g, l in D]; v = value(E) if min(l for k, s, g, l in E if k == 'L') >= LMIN else (0, 0, None); n += 1
            if v[0] > cur[0]: cur, D = v, E
        if cur[0] > best[0]: best = cur
    print(f'{name}: {n} configurations, largest X_S(0)/(factor of T8) = {best[0]:.3f}'+(f', then X_S(0)/(factor of T6) = {best[1]:.3f}' if qmax == 1 else '')+f' at (X, q, m, b0, b, hL) = {best[2]}', flush=True)
