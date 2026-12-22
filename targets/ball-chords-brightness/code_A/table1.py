"""Curated by Paata Ivanisvili
Table 1 of constructor_A.md (Theorem 1, 9/4 <= Q <= 80): recomputation with 25 digits, rounded in the safe direction.
Rows with a number mu use (5.4); rows without mu use (5.5)."""
from mpmath import mp, mpf, sqrt, log, floor, ceil, expm1, pi
mp.dps = 25
def I(m):
    s = mpf(m) - 1
    return -expm1(-s * log(2)) / s if s != 0 else log(2)
def D1(e): return 1 - 2 * I(2 * e) + I(4 * e) + e / 2 * (1 - I(4 * e))
def eta(Q): return 1 - 1 / sqrt(Q) if Q <= 9 else mpf(1) / 2 + Q / 54
def m2(Q):
    if Q <= 9: return mpf(0)
    q = 1 / sqrt(Q); g = 1 - 3 * q; lam = 2 * g * (1 - q)
    return (1 + lam * log(2) + lam ** 2 / (2 - lam)) ** (-1 / g)
def m(Q): return max(4 ** (-eta(Q)), m2(Q))
def U(d): return (2 - d) ** 2 + 4 * d * (2 - d) / pi
def up(Q): return min(2 + 2 * D1(eta(Q)), U(m(Q)))
f4 = lambda x: mp.nstr(floor(x * 10 ** 4) / 10 ** 4, 6); c4 = lambda x: mp.nstr(ceil(x * 10 ** 4) / 10 ** 4, 6)
rows = [('2.25','2.4','.79'),('2.4','2.6','.80'),('2.6','2.85','.82'),('2.85','3.2','.84'),('3.2','3.75','.86'),('3.75','4.75','.89'),
        ('4.75','6.5','1'),('6.5','7.9','1'),('7.9','9','1'),('9','10',''),('10','12',''),('12','15',''),('15','17.5',''),('17.5','21',''),
        ('21','27.5','1.32'),('27.5','32.5','1.34'),('32.5','37','1.34'),('37','40.5','1.34'),('40.5','45.5','1.36'),('45.5','52','1.38'),
        ('52','60','1.40'),('60','71.5','1.43'),('71.5','80','1.41')]
print("| Q0 | Q1 | mu | a1 | c(a1) | lower bound of f1 | upper bound of 2r^2 |")
for q0, q1_, mu in rows:
    Q0, Q1 = mpf(q0), mpf(q1_); a = m(Q1); q = 1 / sqrt(Q1); b = 2 - a
    if mu:
        M = mpf(mu); J = (2 - 3 * q) * (1 - a) - q * a * a / 4
        c = 2 * M ** 3 * Q0 * a * a - b ** 3 * max(J, 0)
        low = Q0 * a * a + b ** 4 / 4 * (3 * M - 2 + q * a) / M ** 3
        der = 2 * Q0 * a - b ** 3 * (3 * M - 2 + q * a) / M ** 3 + b ** 4 * q / (4 * M ** 3)
        assert 9 * M - 6 - 4 * q + 5 * q * a > 0
        if der < 0: low -= der ** 2 / (4 * Q0)
    else:
        c = mpf(1); low = 3 * (Q0 * a * a * b * b / (4 - 2 * q * a)) ** (mpf(2) / 3)
    ok = c > 0 and low > up(Q1)
    print("|", q0, "|", q1_, "|", mu, "|", f4(a), "|", f4(c) if mu else "", "|", f4(low), "|", c4(up(Q1)), "|", "" if ok else "  <-- FAILS")
