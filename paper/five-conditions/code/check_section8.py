"""Checks for Section 8 (Proposition 8.1(b) and Remark 8.2). Floating point with 40 digits; evidence only.

Run: python3 check_section8.py > check_section8.txt
Notation of the paper: V(k), W(k) are the integrals of v_1, w_1 over J_k = [0, 2^-k). Sums over k >= m are cut at
k = N; for the conditions that hold, a bound of the rest is added.
"""
import math

from mpmath import exp, fsum, mp, mpf, nstr, sqrt

mp.dps = 40
N = 4000
TESTS = [0, 1, 2, 3, 5, 8, 12, 20, 40, 80, 160, 320]


def V(k):
    return exp(-sqrt(mpf(k)))


def W(k):
    return mpf(1) / (k + 1)


def qw(k):
    return mpf(2 * k) / (k + 2)


def qv(k):
    return 2 * abs(2 * exp(sqrt(mpf(k)) - sqrt(mpf(k + 1))) - 1)


def lam(k):
    return mpf(2) ** (-k) * exp(sqrt(mpf(k)) / 2)


def S(m):
    return fsum(exp(-sqrt(mpf(k)) / 2) for k in range(m, N)) + (4 * sqrt(mpf(N)) + 9) * exp(-sqrt(mpf(N)) / 2)


def check_definitions():
    eps = mpf(10) ** -30
    for k in range(200):
        for f, q in ((V, qv), (W, qw)):
            left, right = f(k + 1) * mpf(2) ** (k + 1), (f(k) - f(k + 1)) * mpf(2) ** (k + 1)
            assert abs(abs(left - right) / (f(k) * mpf(2) ** k) - q(k)) < eps
        assert abs(lam(k) ** 2 * (k + 1) * V(k) * W(k) * mpf(4) ** k - 1) < eps
    print("(8.1) and the two forms of lambda: agree for k < 200")
    print("largest lambda on the intervals J_k + 2:", nstr(max(lam(k) for k in range(200)), 6))


def check_second_case():
    parts = [nstr(fsum(mpf(4 * k * k) / ((k + 1) * (k + 2) ** 2) for k in range(K)), 6) for K in (10, 100, 1000, 10000)]
    print("(1.2) fails alone: sums over k < 10, 100, 1000, 10000 at J = [1,2):", ", ".join(parts))


def check_third_case():
    A = [qw(k) * qv(k) for k in range(N)]
    print("smallest product of the two quotients in (8.1) for k >= 1:", nstr(min(A[1:]), 6), "(paper: at least 2/5)")
    c12 = c13 = ct2 = full = mpf(0)
    rows = []
    for m in TESTS:
        assert S(m) <= 13 * sqrt(mpf(m + 1)) * exp(-sqrt(mpf(m)) / 2)
        c12 = max(c12, (fsum((qw(k) / (k + 1)) ** 2 for k in range(m, N)) + mpf(4) / N) / W(m))
        rest = 8 * (sqrt(mpf(N - 1)) + 1) * exp(-sqrt(mpf(N - 1))) / N
        c13 = max(c13, (fsum(qv(k) ** 2 * V(k) / (k + 1) for k in range(m, N)) + rest) / V(m))
        s1 = s2 = i1 = i2 = mpf(0)
        for j in range(m, N - 1):
            s1 += A[j] * exp(sqrt(mpf(j)) / 2) / (j + 1)
            s2 += A[j] * exp(-sqrt(mpf(j)) / 2)
            i1 += s1 ** 2 * (V(j) - V(j + 1))
            i2 += s2 ** 2 * (W(j) - W(j + 1))
        ct2 = max(ct2, (i2 + (4 * S(m)) ** 2 * W(N - 1)) / V(m))
        rows.append((m, i1 / W(m), (m + 1) / (1600 * sqrt(mpf(m))) if m >= 12 else None))
        # Remark 8.2: the intervals J_k + 2 with k < m, for the test interval J_m + 2
        t = out = mpf(0)
        for j in range(m):
            t += 4 * exp(sqrt(mpf(j)) / 2)
            out += t ** 2 * (W(j) - W(j + 1) if j < m - 1 else W(j))
        full = max(full, out * V(m))
    print("(T1) fails alone, test intervals J_m + 2, m in", TESTS)
    print("   best constants found: (1.2) %s (paper: 8), (1.3) %s (52), (T2) %s (2704)" % tuple(nstr(x, 6) for x in (c12, c13, ct2)))
    print("   Remark 8.2, contribution of the larger intervals: %s (paper: 256 e = %s)" % (nstr(full, 6), nstr(256 * exp(mpf(1)), 6)))
    print("   left side of (T1) divided by the average of w, cut at k = %d; lower bound of the paper:" % N)
    for m, x, y in rows:
        print("      m = %3d: %s%s" % (m, nstr(x, 6), "" if y is None else "; " + nstr(y, 4)))
        assert y is None or x >= y


def check_inequalities():
    for m in range(12, 3000):
        r, j = math.isqrt(m), 2 * m
        assert 2 * r * r >= m and sqrt(mpf(j)) - sqrt(mpf(j - r)) <= mpf(1) / 2 and j - r + 1 >= m
        assert mpf(r) / (10 * m) * exp(-mpf(1) / 4) >= 1 / (20 * sqrt(mpf(m)))
        assert 1 - exp(sqrt(mpf(4 * m - 1)) - sqrt(mpf(4 * m))) >= 1 / (8 * sqrt(mpf(m)))
    s = mpf(0)
    for l in range(1500):
        s += exp(sqrt(mpf(l)) / 2) / sqrt(mpf(l + 1))
        assert s <= 4 * exp(sqrt(mpf(l + 1)) / 2)
    print("elementary inequalities of the proof (12 <= m < 3000) and of Remark 8.2 (l < 1500): hold")


if __name__ == "__main__":
    check_definitions()
    check_second_case()
    check_third_case()
    check_inequalities()
