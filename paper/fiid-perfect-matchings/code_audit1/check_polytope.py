# Curated by Paata Ivanisvili
# Theorem A(b): the k-matching polytope of a finite graph H=(Q,E).
# For random graphs and random objectives c the maximum of c over the system
#   0<=z<=1, z(E_x)<=k, 2z(E(A))+2z(I)<=k|A|+|I|-1 (A subset Q, I subset dA, k|A|+|I| odd)
# is compared with the maximum of c over all k-matchings (brute force).
import itertools, random
import numpy as np
from scipy.optimize import linprog

random.seed(1)
rng = np.random.default_rng(1)


def system(n, E, k):
    rows, rhs = [], []
    m = len(E)
    for x in range(n):
        rows.append([1.0 if x in e else 0.0 for e in E]); rhs.append(k)
    for r in range(1, n + 1):
        for A in itertools.combinations(range(n), r):
            A = set(A)
            ins = [i for i, e in enumerate(E) if e[0] in A and e[1] in A]
            bd = [i for i, e in enumerate(E) if (e[0] in A) != (e[1] in A)]
            for q in range(len(bd) + 1):
                if (k * len(A) + q) % 2 == 0:
                    continue
                for I in itertools.combinations(bd, q):
                    v = [0.0] * m
                    for i in ins: v[i] = 2.0
                    for i in I: v[i] = 2.0
                    rows.append(v); rhs.append(k * len(A) + q - 1)
    return np.array(rows), np.array(rhs, float)


def brute(n, E, k, C):
    m = len(E)
    best = np.zeros(C.shape[0])
    for mask in range(1 << m):
        deg = [0] * n; ok = True; idx = []
        for i in range(m):
            if mask >> i & 1:
                a, b = E[i]; deg[a] += 1; deg[b] += 1; idx.append(i)
                if deg[a] > k or deg[b] > k: ok = False; break
        if ok: best = np.maximum(best, C[:, idx].sum(axis=1))
    return best


worst, tests = 0.0, 0
weak = 0   # how often the odd constraints matter
for trial in range(60):
    n = random.choice([4, 5, 5, 6])
    allE = list(itertools.combinations(range(n), 2))
    m = min(len(allE), random.randint(n, 10))
    E = random.sample(allE, m)
    for k in (1, 2, 3):
        Arows, b = system(n, E, k)
        C = np.vstack([rng.normal(0.4, 1.0, (4, m)), np.ones((1, m))])
        B = brute(n, E, k, C)
        for c, bb in zip(C, B):
            val = -linprog(-c, A_ub=Arows, b_ub=b, bounds=(0, 1), method='highs').fun
            rel = -linprog(-c, A_ub=Arows[:n], b_ub=b[:n], bounds=(0, 1), method='highs').fun
            worst = max(worst, abs(val - bb)); tests += 1
            weak += rel > bb + 1e-7
print("Theorem A(b): objectives tested", tests, " largest |LP - brute force| = %.1e" % worst,
      " cases where the odd inequalities are needed:", weak)
assert worst < 1e-6
