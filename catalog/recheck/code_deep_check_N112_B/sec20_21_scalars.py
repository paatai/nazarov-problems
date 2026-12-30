# Curated by Paata Ivanisvili
"""Scalar claims of Sections 20 and 21 (n=26..89), ball arithmetic: S_n of (20.1); radius comparisons behind A>=(K0-1)/(K0-s^2); the constant .476;
with an argument also the lower bound of C from B>=1-.35e (sec21_transport.py): own result C>=.9380 for 38<=n<=89, C>=.9387 for 44<=n<=89.
The text has .93933; it may use its second (cubic) transport estimate, which is not checked here."""
from ivl import *
from sec21_C132 import pairs, aratio, beta, half, L0
import sys


def Sn(n):
    an = Q(Fraction(n, 2)) * (arb.pi() * (n + 2)).log() - Q(Fraction(n, 2) + 1).lgamma() - Q("1.2296") * n
    return (an / (n - 1)).exp()


print("S_26=%.6f S_27=%.6f" % (up(Sn(26)), up(Sn(27)))); assert Sn(26) < Q("1.159") and Sn(27) < Q("1.16")
assert all(1 / Sn(n) > Q("0.84") for n in range(26, 38)); print("1/S_n>.84 for n=26..37 ok")
# L_0(1.75)>1 for n=26: L_0 increases with C=a0/I0(k)
n = 26; k = Fraction(1, 1000)
while not (aratio(n) / L0(n, Q(k))[1] > Q("1.75")):
    k += Fraction(1, 1000)
assert L0(n, Q(k - Fraction(1, 1000)))[0] > 1; print("n=26: L_0(1.75)>1 ok")


def dblzero(T, T2, lo_, hi_, near=Fraction(3, 100)):
    """T(1)=T'(1)=0, T''>0 near 1, T>0 elsewhere"""
    cover(lambda y: bool(T2(y) > 0), 1 - near, 1 + near, maxdepth=30)
    cover(lambda y: bool(T(y) > 0), lo_, 1 - near, maxdepth=40); cover(lambda y: bool(T(y) > 0), 1 + near, hi_, maxdepth=40)


for K0, b in ((8, Fraction(2)), (9, Fraction(11, 5)), (10, Fraction(12, 5))):
    m = 37
    T = lambda y: 1 + K0 * (y - 1) - y ** 3 + (K0 - 3) * (y ** -m - 1) / m
    T2 = lambda y: -6 * y + (K0 - 3) * (m + 1) * y ** (-m - 2)
    # for y<=.5 the last term is >= (K0-3)(2^37-1)/37 > K0
    dblzero(T, T2, Fraction(1, 2), b)
    print("1+K0(y-1)-y^3+(K0-3)(y^-m-1)/m>=0 for y<=%.1f, K0=%d, m=37 ok" % (b, K0))
m = 26
T = lambda y: Q("0.476") * (y ** 3 - y + 2 * (y ** -m - 1) / m) - y ** -5 * (1 - y ** 3) ** 2
T2 = lambda y: Q("0.476") * (6 * y + 2 * (m + 1) * y ** (-m - 2)) - (30 * y ** -7 - 12 * y ** -4)
dblzero(T, T2, Fraction(1, 2), Fraction(20))
# y>=20: .476(y^3-y-1)-(y^-5+y) >0 ; y<=1/2: .476*2(y^-26-1)/26 - y^-5 - .476 y > 0
assert Q("0.476") * (8000 - 20 - 1) > 21; y = Q(half); assert Q("0.476") * 2 * (1 - y ** m) / 26 > y ** 21 * (1 + y)
print("constant .476 for n>=27 ok")

if len(sys.argv) > 1:
    prs = pairs(26); worst = 9
    for n in range(38, 90):
        m = n - 1; S = Sn(n); gam = beta(half, Fraction(n - 1, 2)) / beta(half, Fraction(n - 2, 2)); P = Fraction(n + 4, 5)
        Bq = (beta(Fraction(5, 2), (n - 1 - 3 * P) / 2) / beta(half, Fraction(n - 1, 2))) ** Q(1 / P); L1 = Q(Fraction(3 * n, 2) - Fraction(51, 8))
        Un = (3 / Q(n + 2)).sqrt() / aratio(n)
        Smax = Fraction(float(S.upper())).limit_denominator(10 ** 6) + Fraction(1, 10 ** 5)
        st = [(1 + (Smax - 1) * i / 8, 1 + (Smax - 1) * (i + 1) / 8, Fraction(j, 4), Fraction(j + 1, 4)) for i in range(8) for j in range(4)]
        low = 9
        while st:
            u, v, a_, b_ = st.pop()
            Al, Ah = 1 + (u - 1) * a_, 1 + (v - 1) * b_                    # A in [1,s]
            Amin = Q(u) ** n / S ** m
            if Amin > Q(Ah):
                continue
            Al_ = Amin if Amin > Q(Al) else Q(Al)
            e = Q(v).log() - Al_.log() / n
            As4 = Q(Ah * v ** 4)
            X = min([Q(l * (Ah - 1) + (1 - x) ** 2) for x, l in prs], key=lambda z: float(z))
            dl2 = 8 * (n + 4) * As4 / (Q(n) * (n + 2) ** 2) * X; D4 = 6 * (n + 1) * As4 / (Q(n) * (n + 2) * (n + 3))
            G = gam * (-1 + Q(Fraction(2 * n - 9, 2)) * (1 / Q(n) + dl2) + L1 * D4 ** Q(1 - 1 / P) * Bq)
            Vz = Q(n) * (n + 2) * dl2 / (2 * m * m) + G / (4 * (n + 2))
            c = (1 - Q("0.35") * e) / (1 + (2 * Un + Un ** 2) * Vz).sqrt()
            if c > Q("0.93933") or v - u < Fraction(1, 5000):
                low = min(low, lo(c)); continue
            mu, ma = (u + v) / 2, (a_ + b_) / 2
            st += [(u, mu, a_, ma), (mu, v, a_, ma), (u, mu, ma, b_), (mu, v, ma, b_)]
        worst = min(worst, low)
        if n in (38, 44, 60, 80, 89) or low < .9394:
            print("n=%d: C>=%.5f" % (n, low), flush=True)
    print("least lower bound of C, 38<=n<=89: %.5f" % worst)
