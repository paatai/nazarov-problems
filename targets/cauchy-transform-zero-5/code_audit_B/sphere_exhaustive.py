# Curated by Paata Ivanisvili
# Lemma 5, exhaustively: all data (tau, J) on N = 2n intervals (n pairs, J_aa = H_a, J depends on pairs only, values 1..L, J ultrametric).
# For each: do (C3), (C4), (C5) hold?  Euler characteristic of the glued surface.  Claim to test: (C3)-(C5) <=> connected and chi = 2.
import itertools, sys
from collections import Counter
def matchings(l):
    if not l: yield []; return
    a = l[0]
    for i in range(1, len(l)):
        for m in matchings(l[1:i]+l[i+1:]): yield [(a, l[i])]+m
def ultra(n, L):
    P = [(i, j) for i in range(n) for j in range(i, n)]
    def rec(k, J):
        if k == len(P): yield dict(J); return
        i, j = P[k]
        for x in range(1, L+1):
            J[i, j] = J[j, i] = x
            ok = True
            # check triples that are complete
            for (a, b, c) in itertools.product(range(n), repeat=3):
                if (a, b) in J and (b, c) in J and (a, c) in J and J[a, c] > max(J[a, b], J[b, c]): ok = False; break
            if ok and i != j and (J.get((i, i), 0) > x or J.get((j, j), 0) > x): ok = False
            if ok: yield from rec(k+1, J)
            del J[i, j]
            if i != j: del J[j, i]
    yield from rec(0, {})
sep = lambda a, b, x, y: ((a < x < b) or (b < x < a)) != ((a < y < b) or (b < y < a))
def conditions(N, st, J):
    c3 = not any(sep(a, st[a], b, st[b]) for a in range(N) for b in range(N) if len({a, b, st[a], st[b]}) == 4)
    c4 = all(J(a, x) <= J(x, y) for a in range(N) for x in range(N) for y in range(N) if len({a, st[a], x, y}) == 4 and sep(a, st[a], x, y))
    c5 = all(J(a, x) <= max(J(a, b), J(x, y)) for a, b, x, y in itertools.permutations(range(N), 4) if sep(a, b, x, y))
    return c3, c4, c5
def chi(N, st, H, J):
    lev = sorted({J(a, b) for a in range(N) for b in range(N)}); k = len(lev); par = {}
    def f(x):
        par.setdefault(x, x)
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    def u(x, y): par[f(x)] = f(y)
    F = S2 = 0; comp = {}
    for i in range(k):
        on = [a for a in range(N) if H(a) <= lev[i]]; done = set()
        for a0 in on:
            if a0 in done: continue
            K = [b for b in on if J(a0, b) <= lev[i]]; done |= set(K)
            for p, a in enumerate(K):
                b = K[(p+1) % len(K)]; F += 1
                U = (lambda c, s: 'oo') if i == k-1 else (lambda c, s: (i, c, 'u', s))
                u((i, a, 'l', 1), (i, b, 'l', 0)); u(U(a, 1), U(b, 0)); S2 += 2
                if H(a) < lev[i]:
                    u((i, a, 'l', 0), (i-1, a, 'u', 0)); u((i, a, 'l', 1), (i-1, a, 'u', 1)); S2 += 2
                else:
                    u((i, a, 'l', 0), (i, st[a], 'l', 1)); u((i, a, 'l', 1), (i, st[a], 'l', 0)); S2 += 1
    V = len({f(x) for x in list(par)}); E = S2//2
    return V-E+F if S2 % 2 == 0 else None
tot = Counter()
for n, L in ((1, 3), (2, 4), (3, 4), (4, 3)):
    N = 2*n; UL = list(ultra(n, L))
    for m in matchings(list(range(N))):
        st = {}; pid = {}
        for q, (a, b) in enumerate(m): st[a] = b; st[b] = a; pid[a] = pid[b] = q
        for M in UL:
            J = lambda a, b: M[pid[a], pid[b]]
            H = lambda a: M[pid[a], pid[a]]
            c = conditions(N, st, J); x = chi(N, st, H, J); tot[n, all(c), x] += 1
            if n <= 3 and not all(c): tot['violated', c, x] += 1
    print("pairs", n, "levels", L, "ultrametric matrices", len(UL), {(k[1], k[2]): v for k, v in tot.items() if k[0] == n}, flush=True)
print("violations for n<=3 (which of C3,C4,C5 hold, chi): count"); [print("  ", k[1:], v) for k, v in sorted(tot.items(), key=str) if k[0] == 'violated']
