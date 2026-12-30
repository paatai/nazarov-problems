# Curated by Paata Ivanisvili
# Lemma 9 for B_2-sets A (not B_3): types of 3-cycles, inequality with T_3, bound T_3 <= H R/N, and the count "4H" of Corollary 11.
import numpy as np, random, itertools
from collections import Counter, defaultdict
random.seed(3); rng = np.random.default_rng(3)
def isB2(S):
    s = [a + b for a, b in itertools.combinations_with_replacement(S, 2)]; return len(s) == len(set(s))
def randB2(n, M):
    S = []
    while len(S) < n:
        x = random.randrange(M)
        if x not in S and isB2(S + [x]): S.append(x)
    return S
def Rm(S): c = Counter(a - b for a in S for b in S if a != b); return max(c.values(), default=1)
st = Counter(); w1 = w2 = 0.
for trial in range(400):
    A = randB2(random.randint(6, 10), random.choice([150, 250, 500])); D = {a - c: (a, c) for a in A for c in A if a != c}
    B = {random.choice(A) - 3 + random.choice(list(D)) * (random.random() < .5) for _ in range(9)} | ({a + 5 for a in A} if trial % 2 else set())
    B = sorted(B - set(A))[:14]; L = A + B; R = Rm(B); As = set(A)
    rows = []
    for a in A:
        if a + 5 in B: v = np.zeros(len(L), complex); v[L.index(a)] = 1; v[L.index(a + 5)] = -1; rows.append(v / 2 ** .5)
    G = np.array(rows) if len(rows) > 3 else np.linalg.qr((rng.normal(size=(len(L), 3)) + 1j * rng.normal(size=(len(L), 3))))[0].T
    N = len(G); rho = G.T @ G.conj() / N; ix = {x: i for i, x in enumerate(L)}; d = rho.diagonal().real; s = Counter(); w = defaultdict(complex)
    for a in A:
        for b in B: s[a - b] += d[ix[a]]; w[a - b] += rho[ix[a], ix[b]]
    H = Counter(); prop = []
    for b1, b2, b3 in itertools.permutations(B, 3):
        if b1 - b2 in D and b2 - b3 in D and b3 - b1 in D:
            (a12, a21), (a23, a32), (a31, a13) = D[b1 - b2], D[b2 - b3], D[b3 - b1]
            if {a12, a23, a31} & {a21, a32, a13}:
                c1 = a12 == a13 and a23 == a21 and a31 == a32; c2 = a12 == a32 and a23 == a13 and a31 == a21
                assert c1 or c2; st["common summand -> Case 1/2"] += 1
            else: prop.append((b1, b2, b3)); H[b1, b2] += 1; st["proper"] += 1
    h = max(H.values(), default=0)
    rel = Counter()                                            # Corollary 11: relations a+x+y = a'+z+w, disjoint, x<=y, z<=w
    P2 = [(x + y, x, y) for x, y in itertools.combinations_with_replacement(A, 2)]; by = {q: (x, y) for q, x, y in P2}
    for a in A:
        for c in A:
            if a != c:
                rel[a, c] = sum(1 for q, x, y in P2 if (a + q - c) in by and not ({a, x, y} & {c, *by[a + q - c]}))
    assert all(H[b1, b2] <= 4 * rel[D[b1 - b2]] for b1, b2 in H)
    g = lambda a, b: abs(rho[ix[a], ix[b]]) / d[ix[b]] ** .5 if d[ix[b]] > 1e-14 else 0.
    for tau in (1.01, .4, .1):
        eps = sum(abs(w[k]) ** 2 for k in w if s[k] < tau)
        def h0(b, c): a, e = D[b - c]; return g(a, b) * g(e, c) if s.get(a - b, 0) < tau else 0.
        T3 = sum(h0(b1, b2) * h0(b2, b3) * h0(b3, b1) for b1, b2, b3 in prop); assert T3 <= h * R / N + 1e-12
        if eps > 1 / N: rhs = R * (min(tau, 1) + 2 * N ** -.5) + T3; assert (eps - 1 / N) ** 3 <= rhs; w1 = max(w1, (eps - 1 / N) ** 3 / rhs); st["eps>1/N"] += 1
        if h: w2 = max(w2, T3 / (h * R / N))
print(dict(st), "max (left/right) in Lemma 9: %.3f, max T_3/(HR/N): %.3f; bound 4H of Corollary 11 never exceeded" % (w1, w2))
