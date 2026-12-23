# Curated by Paata Ivanisvili
# Paper audit 1: independent check of Lemma 3.4 and Proposition 3.5.
#  A. Lemma 3.4: g - x g' = sum_m binom(n,m)(1-x)^m x^(n-m) [ P(J_m>=2) - (2(n-m)/k) P(J_m=2) ] as polynomials (exact)
#  B. (3.3) for 6 <= k <= 99, d-1 = floor(k log k), with P(J_m = j) from surjection numbers by inclusion-exclusion
#     (the paper uses a recursion in m); floor(k log k) with 60-digit logarithms
#  C. k >= 100: every single inequality of the proof, for k = 100,...,130, 200, 400 and all m (50-digit arithmetic)
#  D. the constants 0.51 and 0.45, and monotonicity of 2 log(1/theta)
from fractions import Fraction as F
from math import comb
from mpmath import mp, mpf, log, exp, sqrt, floor
import sys
sys.stdout.reconfigure(line_buffering=True)
mp.dps = 60

def surj_table(M, K):
    """T[m][i] = number of maps from an m-set onto an i-set, m<=M, i<=K, from T(m,i) = i (T(m-1,i)+T(m-1,i-1)); cross-checked below"""
    T = [[0] * (K + 1) for _ in range(M + 1)]; T[0][0] = 1
    for m in range(1, M + 1):
        for i in range(1, K + 1): T[m][i] = i * (T[m - 1][i] + T[m - 1][i - 1])
    return T
incl = lambda m, i: sum((-1) ** j * comb(i, j) * (i - j) ** m for j in range(i + 1))

# A
def padd(a, b):
    n = max(len(a), len(b)); return [(a[i] if i < len(a) else F(0)) + (b[i] if i < len(b) else F(0)) for i in range(n)]
def pmul(a, b):
    r = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] += x * y
    return r
def trim(a):
    a = a[:]
    while len(a) > 1 and a[-1] == 0: a.pop()
    return a
okA = True
for k in range(3, 8):
    for d in range(3, 15):
        n = d - 1; T = surj_table(n, k)
        assert all(T[m][i] == incl(m, i) for m in range(n + 1) for i in range(k + 1))
        pj = lambda m, j: F(comb(k, j) * T[m][k - j], k ** m)            # P(J_m = j)
        a = [sum(pj(m, j) for j in range(2, k + 1)) for m in range(n + 1)]
        assert all(a[m] - a[m + 1] == F(2, k) * pj(m, 2) for m in range(n))
        g = [F(0)]; rhs = [F(0)]
        for m in range(n + 1):
            b = [F(comb(n, m))]
            for _ in range(m): b = pmul(b, [F(1), F(-1)])
            b = [F(0)] * (n - m) + b
            g = padd(g, [a[m] * c for c in b]); rhs = padd(rhs, [(a[m] - F(2 * (n - m), k) * pj(m, 2)) * c for c in b])
        form = [F(0)]
        for j in range(2, k + 1):
            p = [F(1)]
            for _ in range(n): p = pmul(p, [1 - F(j, k), F(j, k)])
            form = padd(form, [(-1) ** j * (j - 1) * comb(k, j) * c for c in p])
        okA &= trim(g) == trim(form) and trim([(1 - i) * c for i, c in enumerate(g)]) == trim(rhs)
print("A. identity of Lemma 3.4 for 3<=k<=7, 3<=d<=14:", okA)

# B
best = None; okB = True
for k in range(6, 100):
    n = int(floor(k * log(mpf(k)))); assert k ** k > 0 and mpf(n) <= k * log(mpf(k)) < n + 1
    T = surj_table(n, k)
    for m in range(n):
        if m in (0, n // 2, n - 1): assert T[m][k - 2] == incl(m, k - 2)
        N = [comb(k, i) * T[m][i] for i in range(k + 1)]                  # sequences with exactly i different terms
        assert sum(N) == k ** m
        L, R = 2 * (n - m) * N[k - 2], k * sum(N[: k - 1])
        okB &= L < R
        if L:
            q = F(R, L)
            if best is None or q < best[0]: best = (q, k, n, m)
print("B. (3.3) for 6<=k<=99:", okB, " smallest quotient %.6f at k=%d, d-1=%d, m=%d" % (float(best[0]), *best[1:]))
print("   quotient > 1.12:", best[0] > F(112, 100))

# C
okC = True; worst = mpf(10)
for k in list(range(100, 131)) + [200, 400]:
    n = int(floor(k * log(mpf(k)))); T = surj_table(n, k); th = (1 - mpf(3) / k) * mpf(k) ** (-mpf(4) / (k - 4))
    for m in range(n):
        pj = lambda j: mpf(comb(k, j) * T[m][k - j]) / mpf(k) ** m
        p2, p3, p4 = pj(2), pj(3), pj(4)
        if p2 == 0: okC &= sum(T[m][: k - 1]) > 0; continue
        z = th * k * exp(-mpf(m) / k)
        okC &= p3 >= mpf(k - 2) / 3 * (mpf(k - 3) / (k - 2)) ** m * p2 >= z / 3 * p2 and p4 >= mpf(k - 3) / 4 * (mpf(k - 4) / (k - 3)) ** m * p3 >= z / 4 * p3
        lhs = mpf(2 * (n - m)) / k; okC &= lhs <= 2 * log(z) + 2 * log(1 / th) + mpf(10) ** -40
        tail = 1 - pj(0) - pj(1); okC &= tail >= (1 + z / 3 + z * z / 12) * p2 * (1 - mpf(10) ** -40) and lhs * p2 < tail
        worst = min(worst, tail / (lhs * p2))
print("C. all inequalities of the case k>=100 for k=100..130, 200, 400 and all m:", okC, " smallest true quotient %.4f" % worst)

# D
z0 = sqrt(mpf(13)) - 1; f = lambda z: 1 + z / 3 + z * z / 12 - 2 * log(z); t = lambda k: 8 * log(mpf(k)) / (k - 4) - 2 * log(1 - mpf(3) / k)
print("D. minimum of 1+z/3+z^2/12-2 log z = %.6f at z = %.6f (derivative %.1e); 2 log(1/theta) at k=100: %.6f; decreasing for 100<=k<=5000: %s"
      % (f(z0), z0, float(1 / mpf(3) + z0 / 6 - 2 / z0), t(100), all(t(k + 1) < t(k) for k in range(100, 5000))))
print("   0.51 < min:", f(z0) > mpf('0.51'), "  2log(1/theta)(100) < 0.45:", t(100) < mpf('0.45'))
print("   for which k does the analytic argument work: k >=", next(k for k in range(6, 200) if t(k) < f(z0)))
