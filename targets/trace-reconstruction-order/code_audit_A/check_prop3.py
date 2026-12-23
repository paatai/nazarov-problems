"""Hostile audit A of trace-reconstruction-order (N203): Proposition 3 by exhaustion, and the consequence for adaptive readers.
(a) all pairs of different 0/1 sequences on {0..m-1}, m <= 12: never equal zeroth and first moments of all pair products
    (translates of the same set count as different sequences: the first moment sees the translation);
(b) how many different sets share all zeroth moments (homometric up to translation/reflection), as a control that the first moment is needed;
(c) decision trees of depth k over {0,1,_}: the indicator of a set of leaves is a sum of products of k indicators (degree <= k): tested by
    Moebius inversion on small random trees (used in the remark on algorithms that read k letters of each trace)."""
import itertools, random
from collections import defaultdict
rnd = random.Random(4)
for m in range(1, 13):
    d0, d01 = defaultdict(int), defaultdict(int)
    for w in range(1 << m):
        A = [a for a in range(m) if w >> a & 1]; s = set(A)
        z = tuple(sum(a+D in s for a in A) for D in range(-m+1, m)); f = tuple(sum(a for a in A if a+D in s) for D in range(-m+1, m))
        d0[z] += 1; d01[z, f] += 1
    assert max(d01.values()) == 1
    if m in (4, 8, 12): print(f'm={m}: {1<<m} sequences, {len(d0)} different lists of zeroth moments, {len(d01)} different lists of zeroth and first moments')
def tree(k, n, used=()):
    if k == 0: return rnd.randint(0, 1)
    v = rnd.randrange(n); return (v, {c: tree(k-1, n) for c in '01_'})
def ev(t, y):
    while isinstance(t, tuple): t = t[1][y[t[0]]]
    return t
for _ in range(60):
    n, k = 5, rnd.randint(1, 3); t = tree(k, n); val = {y: ev(t, y) for y in itertools.product('01_', repeat=n)}
    for y in itertools.product('01_', repeat=n):                 # coefficient of prod 1[Y_s = w_s], w_s in {1,_}, support U = {s: y_s != 0}
        U = [i for i in range(n) if y[i] != '0']
        c = sum((-1)**(len(U)-r)*val[tuple(y[i] if i in S else '0' for i in range(n))] for r in range(len(U)+1) for S in itertools.combinations(U, r))
        assert abs(c) <= 2**len(U) and (len(U) <= k or c == 0)
print('decision trees of depth k have degree <= k in the sense of Theorem 1\' (60 random trees)')
