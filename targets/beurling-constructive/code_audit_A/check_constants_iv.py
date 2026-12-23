# Curated by Paata Ivanisvili
"""Hostile audit A of N148: every numerical inequality of constructor_A.md, Sections 1-5, in interval arithmetic (mpmath.iv).
Written from the text of the report, not from its scripts. Inequalities with a free variable are reduced to an endpoint by a monotonicity
argument that is stated next to them."""
from mpmath import iv, mpf
iv.dps = 40
e, pi, log, exp, sqrt = iv.e, iv.pi, iv.log, iv.exp, iv.sqrt
R = lambda a, b=1: iv.mpf(a) / iv.mpf(b)
bad = 0


def le(name, a, b):
    global bad
    a, b = iv.mpf(a), iv.mpf(b)
    ok = a.b <= b.a
    bad += not ok
    print(("ok   " if ok else "FAIL ") + f"{name}:  {float(a.b):.6g} <= {float(b.a):.6g}")


# Lemma 2
le("L2: (16/pi) sqrt2 <= 8", 16 / pi * sqrt(iv.mpf(2)), 8)
# (1.2)
le("(1.2): log(2/(1-e^-5)) <= log 128 (n>=1, kappa<=1)", log(2 / (1 - exp(iv.mpf(-5)))), log(iv.mpf(128)))
le("(1.2): 256 pi <= 805", 256 * pi, 805)
# 3.1, 3.2
le("nu_k >= 0.86 mu_k: log 2 <= 0.14*5", log(iv.mpf(2)), R(7, 10))
le("T is not k-good: 9 e^{-5/2} < 1", 9 * exp(R(-5, 2)), R(999, 1000))
le("(ii): 9 e^{-mu_k} <= 1", 9 * exp(iv.mpf(-5)), 1)
le("(iii): 5 sqrt2 + e^{-mu_k/2} <= 9", 5 * sqrt(iv.mpf(2)) + exp(R(-5, 2)), 9)
# (G1): 3l = kappa^2 qb/(144 e log(12/kappa)) >= kappa^2 qb/(400 log(12/kappa))
le("(G1): 144 e <= 400", 144 * e, 400)
le("(G1): l < 2 pi", 1 / (432 * e * log(iv.mpf(12))), 2 * pi)
# (G2): R>=3 iff G <= qb/(66*81);  log(4R)/R is decreasing for 4R>e
le("(G2): 66*81 <= 5400", 66 * 81, 5400)
le("(G2): log 12 <= 0.83*3", log(iv.mpf(12)), R(249, 100))
le("(G2): 16 e*0.83 <= 37", 16 * e * R(83, 100), 37)
le("(G2): 37/66 <= 1", R(37, 66), 1)
# (G3)
le("(G3): 16 e*27*log 12 <= 5400", 16 * e * 27 * log(iv.mpf(12)), 5400)
# 3.4
le("3.4: 3.7 <= log(5400/132)", R(37, 10), log(R(5400, 132)))
# (400/66) log y * y^2/144 <= y^3 for y>=12: equivalent to log y/y <= 66*144/400; log y/y decreasing for y>e
le("3.4: 1/(66 c_2) <= (12/kappa)^3", log(iv.mpf(12)) / 12, R(66 * 144, 400))
le("3.4: 1/log(4/3) <= 3.48", 1 / log(R(4, 3)), R(348, 100))
le("3.4: 1 <= log log 12 / 0.91 (positivity)", R(91, 100), log(log(iv.mpf(12))))
le("3.4: 1+5400 pi+4 <= 17000", 5 + 5400 * pi, 17000)
le("3.4: 2*3.48 <= 7", R(696, 100), 7)
# 3.5
le("3.5: 8/0.86 <= 10", 8 / R(86, 100), 10)
le("3.5: log 4+1/5 <= 7.5*0.215", log(iv.mpf(4)) + R(1, 5), R(75, 10) * R(215, 1000))
le("3.5: 25/12 <= 2.1", R(25, 12), R(21, 10))
le("(1.1): 2.1+17.5*17000 <= 3e5", R(21, 10) + R(175, 10) * 17000, 300000)
le("(1.1): 17.5*7 <= 123", R(175, 10) * 7, 123)
le("(1.1): 24 pi <= 76", 24 * pi, 76)
# 4(a)
le("4(a): 5*sum_{n>=5} n^-2 >= 1", 1, 5 * (pi**2 / 6 - R(205, 144)))
le("4(a): 1/4 > 1/10", R(1, 10), R(1, 4))
le("4(a): total length e(0.2+(3 log 49+4)/49) <= pi/2", e * (R(2, 10) + (3 * log(iv.mpf(49)) + 4) / 49), pi / 2)
le("4(a): eta <= 1/pi-1/4 for N>=50, Lambda>=5", exp(iv.mpf(-10)) / (2 * pi * 49**2), 1 / pi - R(1, 4))
le("4(a): pi/(2 pi n^2) <= 1", R(1, 2 * 50**2), 1)
le("4(a): 4/(2 pi n^2) <= 1, n>=49", 4 / (2 * pi * 49**2), 1)
# 4(b), (c)
le("4(b): 2 log 13 >= 5", 5, 2 * log(iv.mpf(13)))
le("4(c): 2 log 26 >= 5", 5, 2 * log(iv.mpf(26)))
le("4(b): supports, 2 delta <= pi", R(2, 13), pi)
# interval version of 4(b): 1-cos d >= d^2/3 for d<=1/13; loglog(3/d^2) <= (log 3/log 2)*log(2 log(1/d))
le("4(b) on [-1,1]: d^2/24 <= 1/6", R(1, 13)**2 / 24, R(1, 6))
le("4(b) on [-1,1]: log 3 <= log(1/d)", log(iv.mpf(3)), log(iv.mpf(13)))
# optional sharper form: sum of qb_k <= 1+5400 pi+8b+4*3.48 b loglog, and b<=1
le("sharper form: 1+5400 pi+8 <= 17000", 9 + 5400 * pi, 17000)
le("sharper form: 17.5*4*3.48 <= 245", R(175, 10) * 4 * R(348, 100), 245)
print("number of failures:", bad)
