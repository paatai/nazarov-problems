"""Check of the integer Krawtchouk recurrence used by exact_p6_check.py (function int_krawtchouk).

K_m(j) = sum_{|S|=m} w_S(x) for x with j coordinates equal to -1, i.e. the coefficient of z^m in (1-z)^j (1+z)^(n-j).
The script compares int_krawtchouk(n, n+1) with the explicit sum sum_i (-1)^i C(j,i) C(n-j,m-i) for all n <= 60 and all
m, j, and checks the orthogonality sum_j C(n,j) K_m(j) K_l(j) = 2^n C(n,m) [m = l] for n in {50, 200} and m, l < 40.
Run: python3 check_int_krawtchouk.py
"""
from math import comb
from exact_p6_check import int_krawtchouk


def explicit(n, m, j):
    return sum((-1) ** i * comb(j, i) * comb(n - j, m - i) for i in range(0, min(j, m) + 1))


bad = 0
for n in range(1, 61):
    K = int_krawtchouk(n, n + 1)
    for m in range(n + 1):
        for j in range(n + 1):
            if K[m][j] != explicit(n, m, j):
                bad += 1
print("recurrence vs explicit sum, n = 1..60, all m, j: mismatches =", bad)
for n in (50, 200):
    K = int_krawtchouk(n, 40)
    w = [comb(n, j) for j in range(n + 1)]
    worst = 0
    for m in range(40):
        for l in range(m, 40):
            s = sum(w[j] * K[m][j] * K[l][j] for j in range(n + 1))
            target = 2 ** n * comb(n, m) if m == l else 0
            worst += (s != target)
    print("orthogonality, n = %d, m, l < 40: failures =" % n, worst)
