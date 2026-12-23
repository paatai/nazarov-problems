# Audit A. (1) quasi-independent sets have R <= 2, dissociate sets R <= 1 (exhaustive); (2) lambda_4^4 <= 4(1+R) in Z^r;
# (3) the choice of k in item (6b): min over k of 2*3^k eps^beta + 2 exp(-kappa k) L <= 8 L eps^gamma, L = lambda_4^4 >= 1.
import itertools, math, numpy as np
from collections import Counter
def mult(S):
    c = Counter(tuple(np.subtract(a, b)) if isinstance(a, tuple) else a-b for a in S for b in S if a != b); return max(c.values()) if c else 0
def free(S, C): return not any(any(e) and sum(a*b for a, b in zip(e, S)) == 0 for e in itertools.product(range(-C, C+1), repeat=len(S)))
best = {1: 0, 2: 0}; num = {1: 0, 2: 0}; ex = {}
for size in (2, 3, 4, 5):
    for S in itertools.combinations(range(1, {2: 40, 3: 40, 4: 26, 5: 20}[size]), size):
        for C in (1, 2):
            if free(S, C) if C == 1 or size < 5 else free(S, C):
                num[C] += 1; r = mult(S)
                if r > best[C]: best[C], ex[C] = r, S
print('quasi-independent sets:', num[1], 'max R =', best[1], 'e.g.', ex[1], '| dissociate sets:', num[2], 'max R =', best[2])
assert best[1] == 2 and best[2] == 1
rng = np.random.default_rng(5); worst = 0; n_cfg = 0
for n in (2, 3, 5):
    for r in (3, 5, 8):
        for R in (1, 2, 3):
            for rep in range(6):
                P = []
                for _ in range(2):
                    S, cnt = [], Counter()
                    for _ in range(400):
                        x = tuple(int(t) for t in rng.integers(0, n, r))
                        if x in S or any(x in q for q in P): continue
                        d = Counter()
                        for y in S: v = tuple(np.subtract(x, y)); d[v] += 1; d[tuple(-t for t in v)] += 1
                        if all(cnt[v]+d[v] <= R for v in d): S.append(x); cnt.update(d)
                        if len(S) == 14: break
                    P.append(S)
                F = P[0]+P[1]; pairs = {}
                for i, a in enumerate(F):
                    for j, b in enumerate(F): pairs.setdefault(tuple(np.subtract(a, b)), []).append((i, j))
                c = rng.normal(size=len(F))+1j*rng.normal(size=len(F)); c /= np.linalg.norm(c)
                def L4(c): return sum(abs(sum(c[i]*np.conj(c[j]) for i, j in v))**2 for v in pairs.values())
                for _ in range(25):                                   # fixed point iteration for the maximum of ||f||_4^4
                    g = np.zeros(len(F), complex)
                    for v in pairs.values():
                        b = sum(c[i]*np.conj(c[j]) for i, j in v)
                        for i, j in v: g[i] += b*c[j]
                    c = g/np.linalg.norm(g)
                q = L4(c)/(4*(1+R)); worst = max(worst, q); n_cfg += 1
print('cube model: %d configurations, largest ||f||_4^4/(4(1+R)) found: %.3f' % (n_cfg, worst)); assert worst <= 1
bad = 0; w = 0
for n in (2, 3, 7):
    beta = 1/(2*(n-1))
    for kap in (.02, .1, .5, 1):
        gam = kap/(4*(n-1)*math.log(3))
        for L in (1, 4, 100):
            for t in np.linspace(0, 400, 1601):
                eps = math.exp(-t); k = math.floor((beta/2)*t/math.log(3)+1e-12)
                lhs = 2*math.exp(k*math.log(3)-beta*t)+2*math.exp(-kap*k)*L; w = max(w, lhs/(8*L*math.exp(-gam*t)))
print('item (6b), choice of k: max of (sum of the two terms)/(8 L eps^gamma) = %.3f' % w); assert w <= 1
print('all checks passed')
