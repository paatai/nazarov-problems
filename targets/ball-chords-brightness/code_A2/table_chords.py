"""Curated by Paata Ivanisvili
Table 1 of constructor_A2.md (Theorem 1, Q >= 4.9), 25 digits, rounded in the safe direction.
For Q0 <= Q <= Q1 and a >= a_Q = max(4^(-eta), d0):
  L = lower bound of 2 mu^3 Q a^2,  R = upper bound of b^3 J_1,  T = lower bound of f_1,  U = upper bound of 2 r^2."""
from mpmath import mp, mpf, sqrt, log, floor, ceil, expm1, pi, inf
mp.dps = 25
d0 = mpf('0.2189')
def I(m):
    s = mpf(m) - 1
    return -expm1(-s * log(2)) / s if s != 0 else log(2)
def D1(e): return 1 - 2 * I(2 * e) + I(4 * e) + e / 2 * (1 - I(4 * e))
def eta(Q): return 1 - 1 / sqrt(Q) if Q <= 9 else mpf(1) / 2 + Q / 54
def aQ(Q): return max(4 ** (-eta(Q)), d0) if Q < inf else d0
def R(Q):
    q = 1 / sqrt(Q) if Q < inf else mpf(0); a = aQ(Q); return (2 - a) ** 3 * ((2 - 3 * q) * (1 - a) - q * a * a / 4)
def second(Q, mu): a = aQ(Q); return (2 - a) ** 4 * (3 * mu - 2 + a / sqrt(Q)) / (4 * mu ** 3)
Ud = lambda d: (2 - d) ** 2 + 4 * d * (2 - d) / pi
f4 = lambda x: mp.nstr(floor(x * 10 ** 4) / 10 ** 4, 6); c4 = lambda x: mp.nstr(ceil(x * 10 ** 4) / 10 ** 4, 6)
# the minimum of Q a_Q^2 on [Q0,Q1]: Q a_Q^2 increases up to Q = 27/(2 log 2) = 19.47.., then decreases as long as a_Q > d0, then increases
Qs = 27 * log(1 / (2 * d0)) / log(2)          # a_Q = d0 for Q >= Qs
def minfirst(Q0, Q1):
    c = [Q0 * aQ(Q0) ** 2] + ([Q1 * aQ(Q1) ** 2] if Q1 < inf else [])
    if Q0 < Qs < Q1: c.append(Qs * d0 ** 2)
    return min(c)
rows = [('4.9','7','1'),('7','9','1'),('9','10.5','1'),('10.5','20','1.3'),('20','28','1.3'),('28','36','1.3'),('36','45','1.3'),('45','inf','1.3')]
print("a_Q = d0 for Q >=", mp.nstr(Qs, 8), "  27/(2 log 2) =", mp.nstr(27 / (2 * log(2)), 8), "  U(d0) =", c4(Ud(d0)))
print("| Q0 | Q1 | mu | L | R | T | U |")
for a, b, m in rows:
    Q0, Q1, mu = mpf(a), (inf if b == 'inf' else mpf(b)), mpf(m); mf = minfirst(Q0, Q1)
    # second term: increasing in Q while a_Q decreases; for a_Q = d0 use q a >= 0
    sec = second(Q0, mu) if Q0 < Qs else (2 - d0) ** 4 * (3 * mu - 2) / (4 * mu ** 3)
    sec = min(sec, (2 - d0) ** 4 * (3 * mu - 2) / (4 * mu ** 3)) if Q1 > Qs else sec
    L = 2 * mu ** 3 * mf; T = mf + sec; Up = min(2 + 2 * D1(eta(Q1)), Ud(d0)) if Q1 < inf else Ud(d0)
    print("|", a, "|", b, "|", m, "|", f4(L), "|", c4(R(Q1)), "|", f4(T), "|", c4(Up), "|", "" if L > R(Q1) and T > Up else "<-- FAILS")
g = lambda d: 4 * (1 - (d / 2) ** (mpf(2) / 3)) ** 3 - Ud(d) / 2
print("4(1-(d0/2)^(2/3))^3 - U(d0)/2 =", mp.nstr(g(d0), 5), "(> 0: so min rho > d0)")
