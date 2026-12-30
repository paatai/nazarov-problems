# Curated by Paata Ivanisvili
# Mixed families: B = (A1+r) u (q-A2): popular part (gamma = (e_a - e_{a+r})/sqrt2) + reflection part (symmetric unitary), so both cases occur.
import numpy as np, random, itertools
from collections import Counter
import check_prop6 as c
random.seed(8); rng = np.random.default_rng(8)
stat = dict(a=0, ratio_b=0, case1=0, case2=0, n1=0, n2=0)
for trial in range(120):
    n1, n2 = random.randint(6, 12), random.randint(3, 7)
    A = c.randB3(n1 + n2, 60000); A1, A2 = A[:n1], A[n1:]
    r, q = random.randint(1, 50), random.randint(-50, 50)
    B1, B2 = [a + r for a in A1], [q - a for a in A2]; B = B1 + B2
    if set(A) & set(B) or len(set(B)) < len(B): continue
    L = A + B; n = len(L); rows = []
    for i in range(n1):
        v = np.zeros(n, complex); v[i] = 1; v[len(A) + i] = -1; rows.append(v / np.sqrt(2))
    V = np.linalg.qr(rng.normal(size=(n2, n2)) + 1j * rng.normal(size=(n2, n2)))[0]; U = V @ V.T          # symmetric unitary
    for i in range(n2):
        v = np.zeros(n, complex); v[n1 + i] = 1; v[len(A) + n1:] = U[i]; rows.append(v / np.sqrt(2))
    G = np.array(rows); W = np.linalg.qr(rng.normal(size=(len(G),) * 2) + 1j * rng.normal(size=(len(G),) * 2))[0]
    c.test(A, B, W @ G, [1.0, 0.6, 0.45, 0.3, 0.1, 0.02], stat)
print("mixed families:", {k: (round(v, 4) if isinstance(v, float) else v) for k, v in stat.items()})

def types(A, B):
    As = set(A); t = Counter(); D = {a - b: (a, b) for a in A for b in A if a != b}
    K = {(b, x): D[b - x][0] - b for b in B for x in B if b != x and b - x in D}
    for (b1, b2), k12 in K.items():
        for b3 in B:
            if (b2, b3) in K and (b3, b1) in K:
                k23, k31 = K[(b2, b3)], K[(b3, b1)]
                a12, a21, a23, a32, a31, a13 = b1+k12, b2+k12, b2+k23, b3+k23, b3+k31, b1+k31
                if k12 == k23 == k31: t["I: equal k"] += 1
                elif a12 == a32 and a23 == a13 and a31 == a21: t["II: reflection"] += 1
                else: t["other"] += 1
    return dict(t)
tot = Counter(); tot2 = Counter()
for _ in range(60):
    A = c.randB3(9, 1500); D = [a - b for a in A for b in A if a != b]
    b0 = random.randint(-1500, 1500)                       # B = b0 + part of (A-A): many cycles by construction
    B = list({b0 + d for d in random.sample(D, 40)} | {random.choice(A) + random.choice(D) for _ in range(20)})
    tot.update(types(A, B))
for p in (5, 7):                                             # B_2 but not B_3: parabola blocks of item (xix), written in Z by a generic linear map
    M = (1, 40 * p, 1600 * p * p + 7)
    A = [sum(x * y for x, y in zip(M, (s, l * s % p, l * s * s % p))) + 10 ** 7 * 7 ** l for l in range(1, p) for s in range(p)]
    B = [sum(x * y for x, y in zip(M, (-t % p, l * t % p, l * t * t % p))) + 10 ** 7 * 7 ** l for l in range(1, p) for t in range(p)]
    tot2.update(types(A, B))
print("3-cycles, A a B_3-set (60 pairs):", dict(tot)); print("3-cycles, B_2-sets of item (xix) lifted to Z:", dict(tot2))
