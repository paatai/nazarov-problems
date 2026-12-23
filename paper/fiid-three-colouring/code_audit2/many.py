"""Independent check of Lemma 'discrete' and Proposition 'many' (Section 3).

(3.3): 2(d-1-m)/k * P(J_m=2) < P(J_m>=2) for 0 <= m < d-1, J_m = number of colours missing among m uniform choices.
Exact integers only.  P(J_m=j) is computed in two ways: by the recursion of the paper and by inclusion-exclusion.
The size d-1 = floor(k log k) is certified by comparing k^k with rational bounds for e^(d-1), e^d.
"""
from fractions import Fraction as Q
from math import comb, log


def floor_klogk(k):
    """largest n with e^n <= k^k, certified with rational enclosures of e"""
    s, t = Q(0), Q(1)
    for i in range(1, 60):
        s += t; t /= i
    lo, hi = s, s + 2 * t                           # e in (lo, hi)
    n = int(k * log(k))
    while hi**n > k**k: n -= 1
    while hi**(n + 1) <= k**k: n += 1
    assert hi**n <= k**k and lo**(n + 1) > k**k      # n <= k log k < n+1
    return n


def table(k, M):
    """N[m][i]: sequences in [k]^m with exactly i different terms"""
    row = [1] + [0] * k
    yield row
    for _ in range(M):
        row = [i * row[i] + ((k - i + 1) * row[i - 1] if i else 0) for i in range(k + 1)]
        yield row


worst = {}
for k in range(3, 131):
    n = floor_klogk(k)                               # n = d-1
    best, ok = None, True
    for m, row in enumerate(table(k, n - 1)):
        if m in (0, 1, k - 2, n - 1) and k <= 12:    # cross-check with inclusion-exclusion
            for j in range(k + 1):
                ie = comb(k, j) * sum((-1)**i * comb(k - j, i) * (k - j - i)**m for i in range(k - j + 1))
                assert ie == row[k - j]
        L, R = 2 * (n - m) * row[k - 2], k * sum(row[:k - 1])
        if L >= R: ok = False
        if L > 0:
            r = Q(R, L)
            if best is None or r < best[0]: best = (r, m)
    worst[k] = (ok, float(best[0]), best[1], n)
print('k : (3.3) holds with d-1 = floor(k log k)?  smallest right/left, at m, d-1')
for k in (3, 4, 5, 6, 7, 8, 10, 20, 50, 99, 100, 130):
    print(k, worst[k])
bad = [k for k in worst if not worst[k][0]]
print('fails for k in', bad)
mn = min((worst[k][1], k) for k in range(6, 100))
print('6 <= k <= 99: smallest ratio', mn)
assert all(worst[k][0] for k in range(6, 131)) and mn[0] > 1.12

# analytic part, k >= 100
z = 13**.5 - 1
print('min of 1+z/3+z^2/12-2 log z:', 1 + z / 3 + z * z / 12 - 2 * log(z), ' at', z)
f = lambda k: 8 * log(k) / (k - 4) - 2 * log(1 - 3 / k)
print('2 log(1/theta) at k=100:', f(100), ' decreasing on 100..5000:', all(f(k + 1) < f(k) for k in range(100, 5000)))
# (3.4) and the two consequences P(J=3) >= z/3 P(J=2), P(J=4) >= z/4 P(J=3), tested exactly for k = 100, 117, 130
from math import exp
for k in (100, 117, 130):
    n = floor_klogk(k)
    th = (1 - 3 / k) * k**(-4 / (k - 4))
    mr = [9e9, 9e9]
    for m, row in enumerate(table(k, n - 1)):
        zz = th * k * exp(-m / k)
        if row[k - 2]: mr[0] = min(mr[0], float(Q(row[k - 3], row[k - 2])) / (zz / 3))
        if row[k - 3]: mr[1] = min(mr[1], float(Q(row[k - 4], row[k - 3])) / (zz / 4))
    print(f'k={k}: min P(J=3)/(z/3 P(J=2)) = {mr[0]:.4f}, min P(J=4)/(z/4 P(J=3)) = {mr[1]:.4f} (must be >= 1)')
