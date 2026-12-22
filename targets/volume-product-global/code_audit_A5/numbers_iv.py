# Curated by Paata Ivanisvili
"""Audit of constructor_A5.md, Section 4. Written from the text of Proposition 12 and of Lemma 9 of
constructor_A4.md, not from table8.py. Interval arithmetic: mpmath.iv (outward rounding), 50 digits.

part 1: (C1), (C2) with xi = 2 and (4.1) for 3 <= n <= 60 (the text needs n <= 45 only)
part 2: every numerical bound in the paragraph "n >= 45" and in the paragraph "n > 45" of the proof of (b)
part 3: the sign of the slack: largest R (in steps) for which the criterion holds, for some xi
"""
from fractions import Fraction as F

from mpmath import iv, mp

iv.dps = 50
mp.dps = 50


def q(x):
    x = F(x)
    return iv.mpf(x.numerator) / x.denominator


def lt(a, b):
    return bool(iv.mpf(a).b < iv.mpf(b).a)


def up(x):
    return float(mp.make_mpf(x._mpi_[1]))


def crit(n, R, xi):
    """returns the two sides of (C1) and (C2) as intervals, from the text"""
    R = q(R)
    xi = q(xi)
    tau = iv.log(R)
    assert lt(R * tau, 1)
    p = F(n + 1, n - 1)
    W = R**(n - 1)
    g = 1 / iv.sqrt(q(2 * n))
    g1 = 1 / iv.sqrt(q(4 * (n + 2)))
    delta = iv.sqrt(tau * xi)
    y = W * (g + delta)
    z = 3 * g1 * y + q(F(9 * n, 2 * (n + 1))) * W**(n - 1) * R * y * y
    L = n * R * xi / (1 - R * tau) + z
    e = 1 - 1 / R
    lw = (n - 1) * tau                                   # log W
    c1 = iv.exp(q(F(3, 2)) * tau) * (R + tau * L + 3 * iv.exp(q(p - 1) * lw) * delta * y + (n - 1) * delta * g)
    c2 = e * L + 3 * g1 * y + e * 9 * iv.exp(q(2 - p) * lw) * y * y / ((n - 1) * (n + 1))
    return c1, c2


def Rn(n):
    return F(1025, 1000) if n == 3 else 1 + min(F(1, 11 * n), F(4, n * n))


def eps(n):
    return F(9, 1000) if n == 3 else min(F(1, 4 * n * (n + 6)), F(10, n**3))


def position(n, R, ep):
    lhs = 1 - (q(1 + ep) / q(R))**2
    rhs = q(F(2 * (n + 2), n - 1)) / iv.pi * (q(1 + ep)**(n - 1) - 1)
    return lhs, rhs


def part1():
    worst = {}
    for n in range(3, 61):
        c1, c2 = crit(n, Rn(n), 2)
        l, r = position(n, Rn(n), eps(n))
        assert lt(c1, 2) and lt(c2, q(F(n + 1, 2 * n))) and lt(r, l) and eps(n) < Rn(n) - 1, n
        worst[n] = (up(c1), up(c2), (n + 1) / (2 * n), up(r / l))
    for n in (3, 4, 5, 6, 10, 20, 44, 45, 46, 60):
        print("n=%2d  (C1) %.5f < 2   (C2) %.5f < %.5f   (4.1) right/left = %.4f" % ((n,) + worst[n]))
    print("part 1: all three conditions proved for 3 <= n <= 60; largest right/left in (4.1): %.4f at n=%d"
          % max((v[3], k) for k, v in worst.items()))


def part2():
    n = 45
    e = iv.exp
    s45 = iv.sqrt(q(45))
    chk = []
    chk.append(("W <= e^(4/45) <= 1.093", lt(e(q(F(4, 45))), q(F(1093, 1000)))))
    chk.append(("e^4 <= 54.6", lt(e(q(4)), q(F(546, 10)))))
    R = q(1 + F(4, 2025))
    chk.append(("R <= 1.002, R^1.5 <= 1.003", lt(R, q(F(1002, 1000))) and lt(R * iv.sqrt(R), q(F(1003, 1000)))))
    chk.append(("R tau <= 0.002", lt(R * iv.log(R), q(F(2, 1000)))))
    chk.append(("sqrt(8) <= 2.829, 1/sqrt 2 <= 0.7072", lt(iv.sqrt(q(8)), q(F(2829, 1000))) and lt(1 / iv.sqrt(q(2)), q(F(7072, 10000)))))
    y = q(F(1093, 1000)) * (q(F(7072, 10000)) + q(F(2829, 1000)) / s45)
    chk.append(("y sqrt n <= 1.235", lt(y, q(F(1235, 1000)))))
    chk.append(("1.235^2 <= 1.526, 3/2*1.235 <= 1.86", F(1235, 1000)**2 <= F(1526, 1000) and F(3, 2) * F(1235, 1000) <= F(186, 100)))
    z = F(186, 100) + F(45, 10) * F(546, 10) * F(1002, 1000) * F(1526, 1000)
    chk.append(("z n <= 378", z <= 378))
    chk.append(("378/n <= 0.187 n", F(378, 45) <= F(187, 1000) * 45))
    chk.append(("2R/(1-R tau) <= 2.009", 2 * F(1002, 1000) / (1 - F(2, 1000)) <= F(2009, 1000)))
    chk.append(("2.009+0.187 <= 2.2", F(2009, 1000) + F(187, 1000) <= F(22, 10)))
    chk.append(("3 R^2*2.829*1.235 <= 10.6", 3 * F(1002, 1000)**2 * F(2829, 1000) * F(1235, 1000) <= F(106, 10)))
    chk.append(("2.829*0.7072 <= 2.01", F(2829, 1000) * F(7072, 10000) <= F(201, 100)))
    c1 = q(F(1003, 1000)) * (q(F(1002, 1000)) + q(F(88, 450)) + q(F(106, 10)) / (45 * s45) + q(F(201, 100)) / s45)
    chk.append(("(C1) at n=45 <= 1.55", lt(c1, q(F(155, 100)))))
    third = q(F(4, 2025)) * 9 * q(F(1093, 1000)) * q(F(1526, 1000)) / 45 / (44 * 46)
    chk.append(("third term of (C2) <= 1e-5", lt(third, q(F(1, 100000)))))
    chk.append(("(C2) at n=45 <= 0.24", F(88, 450) + F(186, 4500) + F(1, 100000) <= F(24, 100)))
    # proof of (b), n >= 46
    n = 46
    chk.append(("eps_n = 10/n^3 for n >= 46", all(F(10, m**3) < F(1, 4 * m * (m + 6)) for m in (46, 47, 50, 100, 10**6)) and 46**2 > 40 * 52))
    chk.append(("4-8/n^2-10/n >= 3.77", 4 - F(8, n * n) - F(10, n) >= F(377, 100)))
    chk.append(("7.54-7.54^2/(2n^2) >= 7.5", F(754, 100) - F(754, 100)**2 / (2 * n * n) >= F(75, 10)))
    rhs = 2 / iv.pi * q(F(47, 44)) * (e(q(F(10, n * n))) - 1) * n * n
    chk.append(("(2/pi)(47/44)(e^(10/n^2)-1) n^2 <= 6.9", lt(rhs, q(F(69, 10)))))
    for t, ok in chk:
        assert ok, t
    print("part 2: %d numerical bounds of the two hand paragraphs proved" % len(chk))


def part3():
    out = []
    for n in (3, 4, 5, 10, 45, 60, 200):
        best = None
        for k in range(1, 4000):
            R = 1 + F(k, 2000 * n)
            if not lt(q(R) * iv.log(q(R)), 1):
                break
            ok = False
            for xi in (F(3, 2), 2, F(5, 2), 3):
                a, b = crit(n, R, xi)
                if lt(a, q(xi)) and lt(b, q(F(n + 1, 2 * n))):
                    ok = True
            if not ok:
                break
            best = R
        out.append("n=%d: R-1 = %.5f = %.3f/n (text: %.5f)" % (n, float(best - 1), float((best - 1) * n), float(Rn(n) - 1)))
    print("part 3: largest R for which Proposition 12 applies: " + "; ".join(out))


if __name__ == "__main__":
    part1()
    part2()
    part3()
