# Curated by Paata Ivanisvili
# A placement of classes V_c, U_c (0 removed) with R(Lambda_1),R(Lambda_2)<=4 for which (i) of Corollary 17 fails:
# c_j + 1/c_j = 2(f-2j), labels h_j = -j*delta. Then (x,x,0)+delta lies in A_{c_j}-B_{c_{j+1}} for ALL j.
import sys
from collections import Counter, defaultdict
def runs(pmax):
    best = {}
    for p in [q for q in range(5, pmax) if all(q % d for d in range(2, int(q ** .5) + 1))]:
        sq = {x * x % p for x in range(1, p)}; m = 0
        for s in range(p):
            k = 0
            while (s - 2 * k) % p in sq and k < p: k += 1
            if k > m: m, st = k, s
        best[p] = (m, st)
    return best
def sqrt(a, p): return next(x for x in range(p) if x * x % p == a % p)
def build(p, m, st, delta_mult=1):
    f = (st - 1) % p; L = m - 1; C = []
    for j in range(L):
        g = (f - 2 * j) % p; c = (g + sqrt(g * g - 1, p)) % p; assert (c + pow(c, -1, p) - 2 * g) % p == 0; C.append(c)
    assert len(set(C)) == L and 0 not in C
    return C
def sets(p, C):
    psi = lambda z: z[0] + 4 * p * z[1] + 16 * p * p * z[2]; D = 5 * psi((p, p, p)); A, B = {}, {}
    for j, c in enumerate(C):
        for s in range(1, p):
            A[-j * D + psi((s, c * s % p, c * s * s % p))] = j; B[-j * D + psi((-s % p, c * s % p, c * s * s % p))] = j
    return A, B, D
def Rint(S):
    c = Counter(); S = sorted(S)
    for i, x in enumerate(S):
        for y in S[:i]: c[x - y] += 1
    return max(c.values())
if __name__ == "__main__":
    best = runs(420); top = sorted(best.items(), key=lambda t: (-t[1][0] / t[0] ** .5, t[0]))[:5]
    pick = [(p, *best[p]) for p in (71, 191, 311) if p in best] + [(p, *v) for p, v in top[:1]]
    for p, m, st in dict((t[0], t) for t in pick).values():
        C = build(p, m, st); A, B, D = sets(p, C); com = set(A) & set(B); B = {b: j for b, j in B.items() if b not in com}
        M = Counter(); cross = Counter()
        for a, i in A.items():
            for b, j in B.items():
                M[a - b] += 1
        for a, i in A.items():
            for b, j in B.items():
                if i != j: cross[a - b] = M[a - b]
        # shared residues (x,x,0) between A_j and B_{j+1}
        full = all((c - 1) ** 2 * pow(c, -1, p) % p == (d + 1) ** 2 * pow(d, -1, p) % p for c, d in zip(C, C[1:]))
        line = "p=%d classes L=%d identity (c-1)^2/c=(c'+1)^2/c' for all neighbours: %s; R(L1)=%d R(L2)=%d; max M across classes=%d, inside=%d" % (p, len(C), full, Rint(A), Rint(B), max(cross.values()), max(M.values()))
        for T in (1, 2, 3):
            par = {}; f = lambda x: x if par[x] == x else f(par[x]); sys.setrecursionlimit(10 ** 6)
            for x in list(A) + list(B): par[x] = x
            for a in A:
                for b in B:
                    if M[a - b] > T:
                        u, v = f(a), f(b)
                        if u != v: par[u] = v
            g = defaultdict(set); sz = Counter()
            for x in par: r = f(x); sz[r] += 1; g[r].add(A.get(x, B.get(x)))
            r = max(sz, key=sz.get); line += "\n    T=%d: largest component has %d of %d points and meets %d of %d classes" % (T, sz[r], len(par), len(g[r]), len(C))
        print(line, flush=True)
