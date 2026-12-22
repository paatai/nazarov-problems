# Curated by Paata Ivanisvili
"""Exact verification of the finitely many inequalities in Section 3 and of the numbers in Section 4 (Step 4) of the paper
"Factor of i.i.d. colourings of regular trees and the measurable chromatic number of F_2".

Only integers and fractions of the standard library are used; there is no floating point in any decision.
g_{d,k}(x) = P(d-1 independent children show at most k-2 colours), where a child is uncoloured with probability x and has each
of the k colours with probability (1-x)/k.  To be verified: P_{d,k} = g - x g' > 0 on [0,1] (condition (1.2)), directly for a
few pairs (d,k), and through the sufficient condition (3.3) for 6 <= k <= 99 and d-1 = floor(k log k)."""
from fractions import Fraction as Q
from math import comb, lcm


def mul(a, b):
    r = [Q(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r


def add(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else Q(0)) + (b[i] if i < len(b) else Q(0)) for i in range(n)]


def trim(a):
    while len(a) > 1 and a[-1] == 0:
        a = a[:-1]
    return a


def g_direct(d, k):
    """from the definition: Markov chain of the number of different colours when the d-1 children are inspected one by one"""
    p = [[Q(1)]] + [[Q(0)]] * k
    for _ in range(d - 1):
        q = [[Q(0)] for _ in range(k + 1)]
        for m in range(k + 1):
            q[m] = add(q[m], mul(p[m], [Q(m, k), Q(k - m, k)]))                      # x + (1-x) m/k: no new colour
            if m < k:
                q[m + 1] = add(q[m + 1], mul(p[m], [Q(k - m, k), -Q(k - m, k)]))      # (1-x)(k-m)/k: a new colour
        p = q
    r = [Q(0)]
    for m in range(k - 1):
        r = add(r, p[m])
    return trim(r)


def g_formula(d, k):
    """formula (3.1): sum_{j=2}^k (-1)^j (j-1) binom(k,j) (1 - (j/k)(1-x))^(d-1)"""
    r = [Q(0)]
    for j in range(2, k + 1):
        q = [Q(1)]
        for _ in range(d - 1):
            q = mul(q, [1 - Q(j, k), Q(j, k)])
        r = add(r, [(-1) ** j * (j - 1) * comb(k, j) * c for c in q])
    return trim(r)


def P(d, k):
    a = g_direct(d, k)
    assert a == g_formula(d, k)
    return [(1 - i) * c for i, c in enumerate(a)]


def value(p, x):
    return sum(c * x ** i for i, c in enumerate(p))


def bernstein(p, a, b):
    """b_0,...,b_n with p(a + (b-a) y) = sum_j b_j binom(n,j) y^j (1-y)^(n-j)"""
    n = len(p) - 1; q = [Q(0)]; power = [Q(1)]
    for c in p:
        q = add(q, [c * t for t in power]); power = mul(power, [a, b - a])
    return [sum(Q(comb(j, i), comb(n, i)) * q[i] for i in range(j + 1)) for j in range(n + 1)]


def same(p, q):
    return trim(p) == trim([Q(c) for c in q])


# Lemma 3.2: identities for (4,3) and (6,4)
assert same([9 * c for c in P(4, 3)], [1, 0, -12, 20])
sq = mul([-Q(2, 5), Q(1)], [-Q(2, 5), Q(1)])
assert same([1, 0, -12, 20], add([Q(9, 25)], [20 * c for c in mul(sq, [Q(1, 5), Q(1)])]))
assert same([128 * c for c in P(6, 4)], [23, 0, -150, 60, 855, -660])
s1 = mul(mul([-Q(3, 5), Q(1)], [-Q(3, 5), Q(1)]), [Q(3, 10), Q(1)]); s2 = mul([-Q(16, 65), 0, 1], [-Q(16, 65), 0, 1])
rhs = add(add([0, 0, 0, 0, 660, -660], [60 * c for c in s1]), add([195 * c for c in s2], [Q(1529, 325)]))
assert same([23, 0, -150, 60, 855, -660], rhs)
print("Lemma 3.2: identities for (4,3) and (6,4) verified")

# Lemma 3.3: Bernstein coefficients for (9,5) and (12,6) on [0,1/2] and [1/2,1]
for d, k in ((9, 5), (12, 6)):
    p = P(d, k); D = lcm(*(c.denominator for c in p))
    print(f"(d,k) = ({d},{k}):  {D} (g - x g') =", " ".join(f"{int(c * D):+d}x^{i}" for i, c in enumerate(p) if c))
    for a, b in ((Q(0), Q(1, 2)), (Q(1, 2), Q(1))):
        c = bernstein(p, a, b); E = lcm(*(t.denominator for t in c)); n = len(c) - 1
        for x in (a, (a + b) / 3, b):                       # the expansion reproduces the polynomial
            y = (x - a) / (b - a)
            assert value(p, x) == sum(c[j] * comb(n, j) * y ** j * (1 - y) ** (n - j) for j in range(n + 1))
        assert min(c) > 0
        print(f"   [{a},{b}]: coefficients times {E}:", [int(t * E) for t in c], f" smallest {float(min(c)):.4f}")

# Remark after Lemma 3.3: the condition fails for one more neighbour
for d, k in ((5, 3), (7, 4), (10, 5), (13, 6)):
    v = value(P(d, k), Q(2, 5)); assert v < 0
    print(f"(d,k) = ({d},{k}): g - x g' = {v} = {float(v):.4f} < 0 at x = 2/5")

# Proposition 3.5 for 6 <= k <= 99: condition (3.3) with n = d-1 = floor(k log k), as inequalities between integers.
# N[i] = number of sequences of m colours out of k with exactly i different terms.
E_LOW, E_HIGH, E_DEN = 27182818284, 27182818285, 10 ** 10                 # E_LOW/E_DEN < e < E_HIGH/E_DEN
smallest = None
for k in range(6, 100):
    n = 0
    while k ** k * E_DEN ** (n + 1) >= E_LOW ** (n + 1):                  # stops when k^k < e^(n+1), so k log k < n+1
        n += 1
    assert E_HIGH ** n <= k ** k * E_DEN ** n                             # e^n <= k^k, so n <= k log k
    N = [1] + [0] * k
    for m in range(n):
        left, right = 2 * (n - m) * N[k - 2], k * sum(N[:k - 1])
        assert left < right, (k, n, m)
        if left:
            quotient = Q(right, left)
            if smallest is None or quotient < smallest[0]:
                smallest = (quotient, k, n, m)
        N = [i * N[i] + ((k - i + 1) * N[i - 1] if i else 0) for i in range(k + 1)]
assert smallest[0] > Q(112, 100)
print("Proposition 3.5: condition (3.3) verified for 6 <= k <= 99 and d-1 = floor(k log k);",
      f"smallest quotient {float(smallest[0]):.4f} at k = {smallest[1]}, d-1 = {smallest[2]}, m = {smallest[3]}")

# Theorem 1.5, Step 4: k (1-1/k)^(d/2) < 1, that is, k^2 (k-1)^d < k^d
for k, d in ((2, 3), (3, 6), (4, 10), (5, 15)):
    assert k ** 2 * (k - 1) ** d < k ** d and k ** 2 * (k - 1) ** (d - 1) >= k ** (d - 1)
print("Theorem 1.5, Step 4: k(1-1/k)^(d/2) < 1 for (k,d) = (2,3), (3,6), (4,10), (5,15), and >= 1 for d-1 in place of d")
