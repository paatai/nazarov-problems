# Curated by Paata Ivanisvili
# Exact / numerical tests of single steps of the proof of Theorem 4 (text 6B).
import itertools, random
from collections import defaultdict
import numpy as np

random.seed(1)
rng = np.random.default_rng(1)


def is_Bh(S, h):
    seen = {}
    for t in itertools.combinations_with_replacement(sorted(S), h):
        s = sum(t)
        if s in seen:
            return False
        seen[s] = t
    return True


def random_Bh(h, n, M):
    S = []
    while len(S) < n:
        x = random.randrange(M)
        if x not in S and is_Bh(S + [x], h):
            S.append(x)
    return S


def conv_sq(c):
    out = defaultdict(complex)
    for a, x in c.items():
        for b, y in c.items():
            out[a + b] += x * y
    return out


def autocorr(c):
    out = defaultdict(complex)
    for a, x in c.items():
        for b, y in c.items():
            out[a - b] += x * np.conj(y)
    return out


def l2(d1, d2):
    keys = set(d1) | set(d2)
    return sum(abs(d1.get(k, 0) - d2.get(k, 0)) ** 2 for k in keys)


def coeffs(S):
    v = rng.normal(size=len(S)) + 1j * rng.normal(size=len(S))
    v /= np.linalg.norm(v)
    return dict(zip(S, v))


# (A) Step 2: the exact inequality for the mass of unmatched pairs, on random and on adversarial pairs.
worst = -1e9; cnt = 0
for trial in range(300):
    L1 = random_Bh(4, random.randint(2, 7), 3000)
    kind = trial % 4
    if kind == 0:
        L2 = [x for x in random_Bh(2, random.randint(2, 9), 200) if x not in L1]
    elif kind == 1:
        r = random.randint(1, 50); L2 = [x + r for x in L1]
    elif kind == 2:
        s = random.randint(-50, 50); L2 = [s - x for x in L1]
    else:
        L2 = [2 * x - L1[0] for x in L1[1:]]
    L2 = sorted(set(L2) - set(L1))
    if not L2 or not is_Bh(L2, 2):
        continue
    a, b = coeffs(L1), coeffs(L2)
    q = {u: abs(x) ** 2 for u, x in b.items()}
    sums = {v + w for v in L1 for w in L1 if v != w}
    difs = {v - w for v in L1 for w in L1 if v != w}
    un = sum(q[u] * q[t] for u in L2 for t in L2
             if u == t or (u + t not in sums) or (u - t not in difs))
    rhs = (sum(x ** 2 for x in q.values()) + l2(conv_sq(a), conv_sq(b))
           + sum(abs(x) ** 4 for x in a.values()) + l2(autocorr(a), autocorr(b)))
    worst = max(worst, un - rhs); cnt += 1
print("Step 2: max(unmatched mass - bound) =", worst, "over", cnt, "pairs (must be <= 0)")

# (B) Step 3: independence of D(u,u') of u' for a B_4-set, on ALL (u,u',u'') in Z (not only in Lambda_2).
for h in (2, 3, 4):
    viol = 0; tot = 0
    for trial in range(40):
        L1 = random_Bh(h, 8 if h < 4 else 6, 400 if h < 4 else 2500)
        sums = {v + w: (v, w) for v in L1 for w in L1 if v < w}
        difs = {v - w: (v, w) for v in L1 for w in L1 if v != w}
        D = defaultdict(set)
        for S, (v1, v2) in sums.items():
            for d, (v3, v4) in difs.items():
                vec = defaultdict(int)
                for z in (v1, v2, v3):
                    vec[z] += 1
                vec[v4] -= 1
                D[S + d].add(tuple(sorted((k, c) for k, c in vec.items() if c)))
        tot += len(D); viol += sum(len(x) > 1 for x in D.values())
    print("Step 3: B_%d-sets: numbers 2u with two different formal vectors: %d of %d" % (h, viol, tot))

# (C) Step 5: adjacency of neighbours (exhaustive for indices in a set of 5 elements).
I = range(5); bad = 0
def e(*pm):
    v = [0] * 5
    for i, s in pm:
        v[i] += s
    return tuple(v)
units = {e((s, 1), (t, -1)) for s in I for t in I if s != t}
for a, b, c, d in itertools.product(I, repeat=4):
    if a != b and c != d and (a, b) != (c, d):
        diff = e((a, 1), (b, -1), (c, -1), (d, 1))
        if (diff in units) != (a == c or b == d):
            bad += 1
print("Step 5: exceptions to 'adjacent iff a=c or b=d':", bad)
