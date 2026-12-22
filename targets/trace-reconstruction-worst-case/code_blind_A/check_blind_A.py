# Curated by Paata Ivanisvili
"""Blind reconstruction A for N203: tests of the lemmas (evidence only, no proof depends on them).
1  deck thresholds kappa(n), n <= 16, by exhaustive search
2  exact identities: smaller decks from larger ones; the unbiased estimator
3  total variation of one trace for pairs with equal (kappa-1)-decks, also with padding, exact fractions
4  the decoder of Theorem 1 at the number of traces stated there, simulated by multinomial sampling
5  the numerical inequality used in Theorem 2; Prouhet-Thue-Morse pairs
"""
import itertools, math
from fractions import Fraction as Fr
import numpy as np


def N(u, x):
    """number of occurrences of u as a subsequence of x"""
    a = [1] + [0] * len(u)
    for ch in x:
        for j in range(len(u), 0, -1):
            if u[j - 1] == ch:
                a[j] += a[j - 1]
    return a[len(u)]


W = lambda k: [''.join(t) for t in itertools.product('01', repeat=k)]

# ---------------------------------------------------------------- 1
print('1. kappa(n):')


def kappa_all(n, kmax):
    """decks of all words of length n, one letter at a time; dictionary u -> array over the words"""
    D = {'': np.ones(1, dtype=np.int64)}
    for k in range(1, kmax + 1):
        for u in W(k):
            D[u] = np.zeros(1, dtype=np.int64)
    for i in range(n):                                    # words x -> x0, x1
        D = {u: np.concatenate([v + (D[u[:-1]] if u and u[-1] == '0' else 0), v + (D[u[:-1]] if u and u[-1] == '1' else 0)]) for u, v in D.items()}
    for k in range(1, kmax + 1):
        M = np.stack([D[u] for u in W(k)], 1); M = M[np.lexsort(M.T)]
        if not np.any(np.all(M[1:] == M[:-1], axis=1)):
            return k
    return None


kap = {}
for n in range(1, 17):
    kap[n] = kappa_all(n, min(n, 6))
print('  ', kap, ' kappa(n) > log2 n:', all(k > math.log2(n) for n, k in kap.items()))

# ---------------------------------------------------------------- 2
ok = True
for n in range(1, 7):
    for x in W(n):
        for k in range(0, n + 1):
            for j in range(0, k + 1):
                for v in W(j):
                    ok &= sum(N(u, x) * N(v, u) for u in W(k)) == math.comb(n - j, k - j) * N(v, x)
print('2. sum_u N(u,x) N(v,u) = C(n-j,k-j) N(v,x):', ok)


def law(x, p):
    n = len(x); q = {}
    for l in range(n + 1):
        for S in itertools.combinations(range(n), l):
            w = ''.join(x[i] for i in S); q[w] = q.get(w, 0) + p**l * (1 - p)**(n - l)
    return q


ok = True; p = Fr(2, 7)
for n in range(1, 7):
    for k in range(1, n + 1):
        pi = sum(math.comb(n, l) * p**l * (1 - p)**(n - l) for l in range(k, n + 1))
        for x in W(n)[::3]:
            q = law(x, p)
            for u in W(k):
                ok &= sum(pr * Fr(N(u, y), math.comb(len(y), k)) for y, pr in q.items() if len(y) >= k) == pi * Fr(N(u, x), math.comb(n, k))
print('   E[ 1(|Y|>=k) N(u,Y)/C(|Y|,k) ] = pi N(u,x)/C(n,k):', ok)

# ---------------------------------------------------------------- 3
tv = lambda a, b: sum(abs(a.get(w, 0) - b.get(w, 0)) for w in set(a) | set(b)) / 2
worst = 0; pairs = 0
for m in (2, 4, 7):
    k = kap[m]
    decks = {}
    for x in W(m):
        decks.setdefault(tuple(N(u, x) for u in W(k - 1)), []).append(x)
    for g in decks.values():
        for x, y in itertools.combinations(g, 2):
            for p in (Fr(1, 9), Fr(1, 2)):
                pi = sum(math.comb(m, l) * p**l * (1 - p)**(m - l) for l in range(k, m + 1))
                for pad in (0, 3):
                    worst = max(worst, tv(law(x + '0' * pad, p), law(y + '0' * pad, p)) / pi); pairs += 1
print('3. %d exact cases: max of TV/pi = %.4f (must be <= 1)' % (pairs, worst))

# ---------------------------------------------------------------- 4
rng = np.random.default_rng(203)
for n, p, delta in ((3, .3, .1), (4, .3, .1), (4, .05, .25), (5, .4, .4)):
    k = kap[n]; pi = sum(math.comb(n, l) * p**l * (1 - p)**(n - l) for l in range(k, n + 1)); C = math.comb(n, k)
    T = math.ceil(16 * C**2 * (k + 1 + math.log(1 / delta)) / pi); words = W(n)
    F = np.array([[N(u, x) / C for u in W(k)] for x in words]); fail = 0; runs = 0
    for i, x in enumerate(words):
        q = law(x, p); ys = list(q); pr = np.array([q[y] for y in ys]); Z = np.array([[N(u, y) / math.comb(len(y), k) if len(y) >= k else 0. for u in W(k)] for y in ys])
        cnt = rng.multinomial(T, pr / pr.sum(), size=400); S = cnt @ Z
        good = np.abs(S[:, None, :] - T * pi * F[None]).max(2) < T * pi / (2 * C)
        assert good.sum(1).max() <= 1
        fail += int((~good[:, i]).sum()); runs += 400
    print('4. n=%d kappa=%d p=%.2f delta=%.2f: T=%d, failures %d of %d' % (n, k, p, delta, T, fail, runs))

# ---------------------------------------------------------------- 5
P = np.geomspace(1e-12, 1e-3, 2000); print('5. max of e p^(1/4) (1+p^(1/2)) for p <= 1/1000: %.4f (must be < 1)' % (math.e * P**.25 * (1 + P**.5)).max())
t, s = '0', '1'
for k in range(1, 7):
    t, s = t + s, s + t
    print('   Prouhet-Thue-Morse, length %d: equal %d-decks: %s; equal %d-decks: %s' % (2**k, k, all(N(u, t) == N(u, s) for u in W(k)), k + 1, all(N(u, t) == N(u, s) for u in W(k + 1))))
