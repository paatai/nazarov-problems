# Curated by Paata Ivanisvili
# Remark in 4.1 (triangles without Laczkovich's theorem), n = 2p: every triangle with rational angles for which the two free angles need not
# occur equally often, all primes 5 <= p <= 31 (not only those left by Lemma 5.1).  L^2 = n A(s); is L a sum of at most n sides?
from mpmath import mp, mpf, sin, pi, sqrt
from fractions import Fraction as F
mp.dps = 40
fam = []
def add(*a): fam.append(tuple(F(x) for x in a))
# solve the vertex equations again: 60, b, 120-b with b < 60 and x' > x: (x'-x) b = 120 x' + 60 h - tau ; 120, a, 60-a with a < 30: (x'-x) a = 60 x' + 120 h - tau
B, A = set(), set()
for xp in range(1, 40):
    for x in range(xp):
        for h in range(7):
            for tau in (60, 180, 360):
                b = F(120 * xp + 60 * h - tau, xp - x)
                if 0 < b < 60 and x * b + xp * (120 - b) + 60 * h == tau: B.add(b)
                a = F(60 * xp + 120 * h - tau, xp - x)
                if 0 < a < 30 and x * a + xp * (60 - a) + 120 * h == tau: A.add(a)
print("60, b, 120-b with unequal numbers: b =", sorted(map(str, B)), "\n120, a, 60-a: a =", sorted(map(str, A)))
for b in sorted(B): add(60, b, 120 - b)
for a in sorted(A): add(120, a, 60 - a)
for t in ((30, 45, 105), (12, 72, 96), (30, 40, 110), (60, 60, 60), (30, 30, 120), (30, 60, 90)): add(*t)
hit = []
small = mpf(1)
for t in fam:
    s = [sin(mpf(x.numerator) / x.denominator * pi / 180) for x in t]
    a = 2 * s[0] * s[1] * s[2] / sqrt(3)          # area/(sqrt3/4) = 2 s1 s2 sin(third)/sqrt3
    for p in (5, 7, 11, 13, 17, 19, 23, 29, 31):
        n = 2 * p
        L = sqrt(n * a)
        o = sorted(s, reverse=True)
        best = mpf(9)
        for i in range(n + 1):
            if i * o[0] > L + 1e-9: break
            for j in range(n + 1 - i):
                r = L - i * o[0] - j * o[1]
                if r < -1e-9: break
                k = int(mp.nint(r / o[2]))
                if i + j + k <= n: best = min(best, abs(r - k * o[2]) / L)
        small = min(small, best)
        if best < mpf(10) ** -25: hit.append((tuple(map(str, t)), n))
print(len(fam), "triangles; n = 2p with L a sum of at most n sides:", hit, "; smallest relative distance", mp.nstr(small, 5))
