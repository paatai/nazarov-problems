"""Curated by Paata Ivanisvili
Table in Section 6.3 (chords in R^3, Q >= 4.9). 25 digits; lower bounds are rounded down, upper bounds are rounded up."""
from mpmath import mp, mpf, sqrt, log, floor, ceil, expm1, pi, inf
mp.dps = 25
r = mpf('0.2189')                                            # r_*
def I(m):                                                    # int_1^2 t^(-m) dt
    s = mpf(m) - 1
    return -expm1(-s * log(2)) / s if s != 0 else log(2)
def Lam(c): return 1 - 2 * I(2 * c) + I(4 * c) + c / 2 * (1 - I(4 * c))
def c(Q): return 1 - 1 / sqrt(Q) if Q <= 9 else mpf(1) / 2 + Q / 54
def aQ(Q): return max(4 ** (-c(Q)), r) if Q < inf else r
def Theta(x): return (2 - x) ** 2 + 4 * x * (2 - x) / pi
def R(Q):
    q = 1 / sqrt(Q) if Q < inf else mpf(0); a = aQ(Q)
    return (2 - a) ** 3 * ((2 - 3 * q) * (1 - a) - q * a * a / 4)
def second(Q, mu): return (2 - aQ(Q)) ** 4 * (3 * mu - 2 + aQ(Q) / sqrt(Q)) / (4 * mu ** 3)
Qs = 27 * log(1 / (2 * r)) / log(2)                          # Q_*
def minfirst(Q0, Q1):                                        # minimum of Q a_Q^2 on [Q0, Q1], by (iii)
    v = [Q0 * aQ(Q0) ** 2] + ([Q1 * aQ(Q1) ** 2] if Q1 < inf else [])
    if Q0 < Qs < Q1: v.append(Qs * r ** 2)
    return min(v)
def minsecond(Q0, Q1, mu):                                   # by (iv)
    tail = (2 - r) ** 4 * (3 * mu - 2) / (4 * mu ** 3)
    if Q0 >= Qs: return tail
    return second(Q0, mu) if Q1 <= Qs else min(second(Q0, mu), tail)
down = lambda x: mp.nstr(floor(x * 10 ** 4) / 10 ** 4, 6)
up = lambda x: mp.nstr(ceil(x * 10 ** 4) / 10 ** 4, 6)
if __name__ == "__main__":
    print("Q_* =", mp.nstr(Qs, 8), "  27/(2 log 2) =", mp.nstr(27 / (2 * log(2)), 8), "  Theta(r_*) <=", up(Theta(r)))
    print("4(1-(r_*/2)^(2/3))^3 - Theta(r_*)/2 =", mp.nstr(4 * (1 - (r / 2) ** (mpf(2) / 3)) ** 3 - Theta(r) / 2, 4))
    print("%6s %6s %5s %8s %8s %8s %8s" % ("Q0", "Q1", "mu", "L", "R", "T", "2 Gamma <="))
    for q0, q1, m in [('4.9', '7', '1'), ('7', '9', '1'), ('9', '10.5', '1'), ('10.5', '20', '1.3'), ('20', '28', '1.3'), ('28', '36', '1.3'), ('36', '45', '1.3'), ('45', 'inf', '1.3')]:
        Q0, Q1, mu = mpf(q0), (inf if q1 == 'inf' else mpf(q1)), mpf(m)
        L = 2 * mu ** 3 * minfirst(Q0, Q1); T = minfirst(Q0, Q1) + minsecond(Q0, Q1, mu)
        U = min(2 + 2 * Lam(c(Q1)), Theta(r)) if Q1 < inf else Theta(r)
        print("%6s %6s %5s %8s %8s %8s %8s  %s" % (q0, q1, m, down(L), up(R(Q1)), down(T), up(U), "ok" if L > R(Q1) and T > U else "FAILS"))
