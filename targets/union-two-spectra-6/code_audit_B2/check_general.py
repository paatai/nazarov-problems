# Curated by Paata Ivanisvili
# (1) Generalised Proposition 6': A in Z_{R'}, every z has at most Q elements a with z=a+a1-a2, a2 not in {a,a1}; B in Z_R:
#     (eps-1/N)^3 <= R tau + (3Q+1) R' R / N.   (2) exact B_2 example: s_k = 1/(2p), ||g|| = 1/2.
import numpy as np, random
from collections import defaultdict, Counter
from check_prop6 import Rmax, orthonormal
random.seed(77); rng = np.random.default_rng(77)
def Q3(A):
    c = defaultdict(set)
    for a in A:
        for a1 in A:
            for a2 in A:
                if a2 != a and a2 != a1: c[a + a1 - a2].add(a)
    return max((len(v) for v in c.values()), default=0)
worst = 0; seen = Counter()
for t in range(500):
    n = random.randint(5, 14)
    A = sorted(random.sample(range(0, random.choice([60, 200, 1000])), n)) if t % 2 else sorted({int(1.6 ** (j + 2)) for j in range(n)})
    r = random.randint(1, 40); B = sorted(({a + r for a in A} | {random.randint(-50, 300) for _ in range(4)}) - set(A))
    R1, R, Q = max(1, Rmax(A)), max(1, Rmax(B)), Q3(A); L = A + B; idx = {v: i for i, v in enumerate(L)}
    rows = []; used = set()
    for a in A:
        if a + r in B and a + r not in used:
            v = np.zeros(len(L), complex); v[idx[a]] = 1; v[idx[a + r]] = -np.exp(2j * np.pi * rng.random() * (t % 3 == 0)); rows.append(v / 2 ** .5); used.add(a + r)
    G = np.array(rows) if rows and t % 4 else orthonormal(rng.normal(size=(max(1, len(L) // 3), len(L))) + 0j)
    N = len(G); rho = G.T @ G.conj() / N; w = defaultdict(complex); s = defaultdict(float)
    for a in A:
        for b in B: w[a - b] += rho[idx[a], idx[b]]; s[a - b] += rho[idx[a], idx[a]].real
    for tau in (1, .6, .51, .3, .1, .03, .01):
        eps = sum(abs(v) ** 2 for k, v in w.items() if s[k] < tau)
        if eps > 1 / N: worst = max(worst, (eps - 1 / N) ** 3 / (R * tau + (3 * Q + 1) * R1 * R / N))
    seen[(R1, min(Q, 9))] += 1
print("(1) largest quotient:", round(worst, 4), "(<= 1); (R',Q) seen:", len(seen), "different, e.g.", sorted(seen)[:3], sorted(seen)[-2:])
for p in (5, 7, 11):
    # one function per block l: f_l = (sum_s e_{V_l(s)} + sum_t e_{U_l(t)}) / sqrt(2p); N = p-1; group F_p^3 x Z^{p-1}
    N = p - 1; w = Counter(); s = Counter()
    for l in range(1, p):
        for a in range(p):
            for b in range(p):
                k = ((a + b) % p, l * (a - b) % p, l * (a * a - b * b) % p)      # V_l(a)-U_l(b), the labels cancel
                w[k] += 1 / (2 * p * N); s[k] += 1 / (2 * p * N)                  # rho(a,b) and rho_a are both 1/(2pN)
    print("(2) p=%d: ||g|| = %.4f, max s_k = %.4f = 1/(2p) = %.4f, N = %d, differences: %d" % (p, sum(v * v for v in w.values()) ** .5, max(s.values()), 1 / (2 * p), N, len(w)))
