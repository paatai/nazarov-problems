# Evidence only: Lemma 2.1 (size of the constant), Lemma 2.2 (exact, small k) and Lemma 2.3(b) (exact).
import itertools, random
from fractions import Fraction as Fr
from math import comb, sqrt
import numpy as np
random.seed(3)

# Lemma 2.1: the i-th root of ||Delta_S^i nu_m||_1, divided by S sqrt(i/m)
for q in (.2, .5, .8):
    p = 1 - q; worst = 0
    N = int(420 / p)
    nu = {0: np.r_[1., np.zeros(N)]}
    for m in range(1, 201):
        v = np.zeros(N + 1); prev = nu[m - 1]
        for d in range(1, N + 1): v[d] = q * v[d - 1] + p * prev[d - 1]
        nu[m] = v
    for m in (1, 2, 5, 10, 20, 50, 100, 200):
        for S in (1, 2, 3, 5, 8, 13):
            for i in (1, 2, 3, 4, 6, 8, 10):
                if i > m: continue
                u = np.r_[np.zeros(S * i), nu[m], np.zeros(S * i)]
                for _ in range(i): u = np.r_[u[S:], np.zeros(S)] - u
                worst = max(worst, np.abs(u).sum() ** (1 / i) / (S * sqrt(i / m)))
    print('Lemma 2.1, q = %.1f: largest C_q needed %.2f (m <= 200, S <= 13, i <= 10)' % (q, worst))

# Lemma 2.3(b)
def TM(r): return [(-1) ** bin(c).count('1') for c in range(2 ** r)]
pats = [(1, [1, -1]), (2, [1, -1, -1, 1]), (3, TM(3)), (4, TM(4)), (3, [1, -1, 0, -1, 1, 0, 0, 0][:0] or TM(3) + [0, 0])]
for r, s in pats:
    L = len(s); assert all(sum(x * c ** i for c, x in enumerate(s)) == 0 for i in range(r))
    B = [sum(s[j] * comb(l - j + r - 1, r - 1) for j in range(l + 1)) for l in range(L)]
    assert all(b == 0 for b in B[L - r:]) and all(abs(b) <= comb(l + r, r) <= comb(L, r) for l, b in enumerate(B[:L - r]))
    H = [Fr(random.randint(-99, 99), 7) for _ in range(L)]
    d = lambda l: sum((-1) ** (r - i) * comb(r, i) * H[l + i] for i in range(r + 1))
    assert sum(a * h for a, h in zip(s, H)) == (-1) ** r * sum(B[l] * d(l) for l in range(L - r))
print('Lemma 2.3(b): division by (1-X)^r and the bound for the coefficients: ok')

# Lemma 2.2: sum |D_J^r mu| <= sum_i binom(r,i) ||Delta_S^i nu_{m2}|| ||Delta_S^{r-i} nu_{m1}||, k = 3, J = {2}, exact in the differences d_2, d_3
q = Fr(1, 2); p = 1 - q
def nuF(m, N): return [Fr(0) if d < m else comb(d - 1, m - 1) * p ** m * q ** (d - m) for d in range(N)]
def diffs(u, S, i):
    u = [Fr(0)] * (S * i) + list(u) + [Fr(0)] * (S * i)
    for _ in range(i): u = [(u[z + S] if z + S < len(u) else 0) - u[z] for z in range(len(u))]
    return sum(map(abs, u))
for m1, m2, S, r in ((3, 4, 1, 2), (4, 3, 2, 2), (5, 5, 1, 3)):
    N = 34; a, b = nuF(m1, N), nuF(m2, N); pad = S * r; tot = Fr(0)
    A = lambda d: a[d] if 0 <= d < N else 0
    Bb = lambda d: b[d] if 0 <= d < N else 0
    for d2 in range(-pad, N + pad):
        for d3 in range(-pad, N + pad):
            tot += abs(sum((-1) ** (r - i) * comb(r, i) * A(d2 + i * S) * Bb(d3 - i * S) for i in range(r + 1)))
    bound = sum(comb(r, i) * diffs(b, S, i) * diffs(a, S, r - i) for i in range(r + 1))
    assert tot <= bound
    print('Lemma 2.2: m1 = %d, m2 = %d, S = %d, r = %d: %.4f <= %.4f' % (m1, m2, S, r, float(tot), float(bound)))
