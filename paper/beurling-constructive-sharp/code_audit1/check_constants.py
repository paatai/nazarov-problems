# Curated by Paata Ivanisvili
# Independent check of every numerical inequality used in the proofs of the paper
# (interval arithmetic; evidence for the numbers, the arguments are checked by hand in the report).
from mpmath import iv, mpf, mp
iv.dps = 40
mp.dps = 40
E, PI = iv.e, iv.pi
L = iv.log
R = iv.mpf
bad = 0


def chk(name, lhs, op, rhs):
    global bad
    lhs, rhs = R(lhs), R(rhs)
    ok = {'<': lhs.b < rhs.a, '<=': lhs.b <= rhs.a, '>': lhs.a > rhs.b, '>=': lhs.a >= rhs.b}[op]
    if not ok:
        bad += 1
    print('%-62s %s %s %s   %s' % (name, mp.nstr(mpf(lhs.mid), 9), op, mp.nstr(mpf(rhs.mid), 9), 'ok' if ok else '***FAIL***'))


# Section 1
chk('exp(-e) <= 1/13 (use of delta=exp(-e^s), s>=1)', iv.exp(-E), '<', R(1) / 13)
chk('2 log 13 >= 5', 2 * L(R(13)), '>', 5)
# Lemma 2.1
chk('3 sqrt3 pi e < 45', 3 * iv.sqrt(R(3)) * PI * E, '<', 45)
# Lemma 2.2
chk('sqrt2 pi <= 5', iv.sqrt(R(2)) * PI, '<', 5)
# Section 3.2
chk('log(2/0.99) <= 0.71', L(R(2) / (R(99) / 100)), '<', R(71) / 100)
chk('1-e^-5 > 0.99', 1 - iv.exp(R(-5)), '>', R(99) / 100)
chk('log(45/2pi) > 1.9', L(R(45) / (2 * PI)), '>', R(19) / 10)
# Section 3.3
chk('9 e^{-5/2} < 1', 9 * iv.exp(R(-5) / 2), '<', 1)
chk('9 e^{-5} <= 1', 9 * iv.exp(R(-5)), '<', 1)
chk('5 sqrt2 + e^{-5/2} <= 9', 5 * iv.sqrt(R(2)) + iv.exp(R(-5) / 2), '<', 9)
chk('5 - log 2 >= 5/2', 5 - L(R(2)), '>', R(5) / 2)
# Lemma 3.2
chk('16e*27 <= 1175', 16 * E * 27, '<', 1175)
chk('2*1175 <= 2400', 2350, '<=', 2400)
chk('6000 >= 74*81', 6000, '>=', 74 * 81)
chk('log 12 <= 0.83*3', L(R(12)), '<', R(249) / 100)
chk('16e*0.83 <= 36.2', 16 * E * R(83) / 100, '<', R(362) / 10)
chk('36.2/74 <= 1/2', R(362) / 740, '<', R(1) / 2)
chk('16e*27*log12 <= 2920', 16 * E * 27 * L(R(12)), '<', 2920)
chk('2*2920 <= 6000', 5840, '<=', 6000)
# Lemma 3.3
chk('log(6000/148) > 3.7', L(R(6000) / 148), '>', R(37) / 10)
chk('1/log(4/3) <= 3.5', 1 / L(R(4) / 3), '<', R(35) / 10)
chk('800/74*log(12) <= 12^3 (kappa=1)', R(800) / 74 * L(R(12)), '<', 1728)
chk('800/74*(12/e) <= 1728 (sup of kappa*log(12/kappa))', R(800) / 74 * 12 / E, '<', 1728)
chk('3/3.7 <= 1', R(30) / 37, '<', 1)
chk('6000 pi + 5 <= 19000', 6000 * PI + 5, '<', 19000)
# Lemma 3.4
chk('1/5+log4 < 1.6', R(1) / 5 + L(R(4)), '<', R(16) / 10)
print('1.6 = 6.4/4 exactly (used with q_j > 1/4)')
chk('8+6.4 <= 15', R(144) / 10, '<', 15)
chk('1+1/2+1/3+1/4 < 3', R(25) / 12, '<', 3)
# Section 4.1
chk('e(1/5+(3log49+4)/49) < 1.42', E * (R(1) / 5 + (3 * L(R(49)) + 4) / 49), '<', R(142) / 100)
chk('1.42 < pi/2', R(142) / 100, '<', PI / 2)
eta = iv.exp(R(-10)) / (2 * PI * 49 ** 2)
chk('1/pi - eta >= 1/4', 1 / PI - eta, '>', R(1) / 4)
chk('4 eta <= e^{-Lambda}, Lambda=5', 4 * eta, '<', iv.exp(R(-5)))
# Lemma 5.1 and Theorem 3
chk('1+e^-5 <= e^0.01', 1 + iv.exp(R(-5)), '<', iv.exp(R(1) / 100))
chk('2/e < 1 (y not in K)', 2 / E, '<', 1)
chk('2 - log 2 >= 1.3', 2 - L(R(2)), '>', R(13) / 10)
chk('log 2 < 1 (numerator >= Lambda-1)', L(R(2)), '<', 1)
chk('2e^{-2} < 1', 2 * iv.exp(R(-2)), '<', 1)
chk('e^{-1}+e^{-3} < 1', iv.exp(R(-1)) + iv.exp(R(-3)), '<', 1)
# Section 6
chk('79/14 > 5', R(79) / 14, '>', 5)
chk('1/(8e*256) < 1/32', 1 / (8 * E * 256), '<', R(1) / 32)
chk('5*pi^2/6 < 10', 5 * PI ** 2 / 6, '<', 10)
c0 = R(1)
t = R(80)
for i in range(60):
    c0 *= (1 - 1 / (16 * t)) / ((1 + R(2) ** (-i)) * (1 + 2 / t))
    t *= 16
print('   partial product of p_i/16 over i<60 (t_0=80):', mp.nstr(mpf(c0.mid), 8))
# Section 7
chk('(39/40)/(2*7/5) >= 1/3', R(39) / 40 / (R(14) / 5), '>', R(1) / 3)
chk('1/48 >= 1/64^2', R(1) / 48, '>', R(1) / 4096)
# Section 8
chk('9/100 <= 1/10', R(9) / 100, '<', R(1) / 10)
chk('4 e^{-10} <= 1', 4 * iv.exp(R(-10)), '<', 1)
chk('2 e^{-5} <= 1', 2 * iv.exp(R(-5)), '<', 1)
chk('4.1/2=2.05: 2^{2.05}/2 < 2.1', R(2) ** (R(205) / 100) / 2, '<', R(21) / 10)
chk('log 1.05 < 10/11', L(R(105) / 100), '<', R(10) / 11)
# Section 9
d = R(1) / 13
chk('1-cos(d) >= d^2/3 at d=1/13', 1 - iv.cos(d), '>', d * d / 3)
chk('log 13 >= log 3', L(R(13)), '>', L(R(3)))
print('failures:', bad)
