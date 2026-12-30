# Curated by Paata Ivanisvili
# Sharpness of q>6 in Proposition 12. Classes c in C_+ (one of c,-c), group F_p^3 x Z^N (labels = unit vectors):
#   V_c = {(s, cs-3s^2, cs^2-2s^3)},  U_c = {(-t, ct+3t^2, ct^2+2t^3)},   V_c-U_c in K = {(x,y,xy+x^3)} for every c.
from collections import Counter
from itertools import combinations_with_replacement
for p in (7, 11, 13, 17, 19):
    C = range(1, (p - 1) // 2 + 1); N = len(C)
    V = {c: [(s, (c*s - 3*s*s) % p, (c*s*s - 2*s**3) % p) for s in range(p)] for c in C}
    U = {c: [(-t % p, (c*t + 3*t*t) % p, (c*t*t + 2*t**3) % p) for t in range(p)] for c in C}
    sub = lambda a, b: tuple((x - y) % p for x, y in zip(a, b)); K = {(x, y, (x*y + x**3) % p) for x in range(p) for y in range(p)}
    M = Counter(sub(v, u) for c in C for v in V[c] for u in U[c]); assert set(M) <= K
    def Rmax(S):
        d0 = Counter(sub(a, b) for c in C for a in S[c] for b in S[c] if a != b); r = max(d0.values())
        for c in C:
            for d in C:
                if c != d: r = max(r, max(Counter(sub(a, b) for a in S[c] for b in S[d]).values()))
        return r
    # ordered representations n = x1+x2+x3 (labels fix the multiset of classes)
    r3 = 0
    for c1, c2, c3 in combinations_with_replacement(C, 3):
        S2 = Counter(tuple((x + y) % p for x, y in zip(a, b)) for a in V[c1] for b in V[c2]); cnt = Counter()
        for q, m in S2.items():
            for e in V[c3]: cnt[tuple((x + y) % p for x, y in zip(q, e))] += m
        perms = {1: 1, 2: 3, 3: 6}[len({c1, c2, c3})]; r3 = max(r3, perms * max(cnt.values()))
    # gamma_c = (sum_V e + sum_U e)/sqrt(2p): rho(a,b)=1/(2pN) inside a class; w(k)=M(k)/(2pN), s_k = sum of rho_a = M'(k)/(2pN)
    w2 = sum(m * m for m in M.values()) / (2 * p * N) ** 2; sk = Counter()
    for c in C:
        us = set(U[c])
        for k in M:
            sk[k] += sum(1 for v in V[c] if sub(v, k) in us)
    print("p=%2d N=%d: R(L1)=%d R(L2)=%d; M(k) between %d and %d; ||g||^2=%.4f; max s_k=%.4f, 1/p=%.4f; max ordered reps of sums of 3 elements=%d => Lambda(6)-constant <= %.3f"
          % (p, N, Rmax(V), Rmax(U), min(M.values()), max(M.values()), w2, max(sk.values()) / (2 * p * N), 1 / p, r3, r3 ** (1 / 6)), flush=True)
