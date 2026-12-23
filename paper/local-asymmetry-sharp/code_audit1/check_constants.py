# Curated by Paata Ivanisvili
# Audit 1: recomputes every explicit numerical constant and inclusion used in main.tex
# (md5 49ae6c61...) and in the replacements of fixes.diff.  Rational arithmetic where possible,
# 50 digits otherwise.  Evidence that no constant is misprinted; the proofs are checked by hand.
from fractions import Fraction as Fr
from mpmath import mp, mpf, pi, sqrt, log, besseljzero, asin, quad, linspace

mp.dps = 50
bad = 0


def ok(name, cond):
    global bad
    if not cond:
        bad += 1
    print(('ok   ' if cond else 'FAIL ') + name)


# Section 1.4 / 2: phases and the similarity principle
ok('pi/3+1/2 < pi/2', pi / 3 + mpf(1) / 2 < pi / 2)
ok('|s| <= (1/pi)(1/4)(2 pi) = 1/2', abs((1 / pi) * mpf(1) / 4 * 2 * pi - mpf(1) / 2) < mpf(10) ** -40)

# Lemma 3.2
g = pi / 2
ok('X+sqrt(X/pi) < gamma/(8 pi) at X = gamma^2/1600, gamma = pi/2 (and hence for smaller gamma)',
   g ** 2 / 1600 + g / (40 * sqrt(pi)) < mpf('0.016') * g and mpf('0.016') < 1 / (8 * pi))
ok('m = max(1,floor(x)) >= x/2, x = M/(8 pi)', all(max(1, int(x)) >= x / 2 for x in linspace(0, 50, 5001)))
ok('gamma^2/6400 = pi^2/57600 at gamma = pi/3', Fr(1, 9) / 6400 == Fr(1, 57600))

# Lemma 3.3
ok('(1/4+3/4)/(1+3/16) = 16/19', Fr(1) / (1 + Fr(3, 16)) == Fr(16, 19))
ok('1/log(19/16) <= 6', 1 / log(mpf(19) / 16) <= 6)
ok('Harnack 3/8,1/8 -> 2 and 3/8,1/4 -> 5',
   (Fr(3, 8) + Fr(1, 8)) / (Fr(3, 8) - Fr(1, 8)) == 2 and (Fr(3, 8) + Fr(1, 4)) / (Fr(3, 8) - Fr(1, 4)) == 5)
ok('80 + 24 pi <= 160', 80 + 24 * pi <= 160)
ok('2 arcsin(3/8) <= pi', 2 * asin(mpf(3) / 8) <= pi)

# Section 4
ok('1/5-1/8 > 0', Fr(1, 5) - Fr(1, 8) > 0)
ok('(1/32)/(1-1/32) = 1/31, 2(1/8)(32/31) = 8/31, (8/31)(31/30) = 4/15 <= 1/2',
   Fr(1, 32) / (1 - Fr(1, 32)) == Fr(1, 31) and 2 * Fr(1, 8) * Fr(32, 31) == Fr(8, 31)
   and Fr(8, 31) * Fr(31, 30) == Fr(4, 15) and Fr(4, 15) <= Fr(1, 2))
ok('(32/31)/(30/31) = 16/15, log(16/15) <= 1', Fr(32, 31) / Fr(30, 31) == Fr(16, 15) and log(mpf(16) / 15) <= 1)
ok('4+b <= (3+b)^2, b >= 0', 4 <= 9)
ok('3/32 <= 1/8', Fr(3, 32) <= Fr(1, 8))
ok('4 B <= B^3 for B >= 3', 4 * 3 <= 27)

# Section 5
j2 = besseljzero(0, 1) ** 2
ok('j_{0,1} < 2.405, j^2 < 5.79, j^2/16 < 1/2', besseljzero(0, 1) < mpf('2.405') and j2 < mpf('5.79') and j2 / 16 < mpf(1) / 2)
ok('4 sqrt 2 < 6', 4 * sqrt(2) < 6)
ok('Lemma 5.1: q <= R_1^2 <= 1/16 < 1/8', Fr(1, 16) < Fr(1, 8))

# Section 6
t = Fr(1, 2048)
ok('n = (3/4)/t = 1536', Fr(3, 4) / t == 1536)
ok('64 t = 1/32', 64 * t == Fr(1, 32))
ok('r_a = 1/32 <= r_0/2 for r_0 > 1/8', Fr(1, 32) <= Fr(1, 16))
ok('r_1-r_0 > 15/64-9/64 = 3/32', Fr(15, 64) - Fr(9, 64) == Fr(3, 32))
ok('3 sqrt2/5 < 1', 3 * sqrt(2) / 5 < 1)
ok('(pi+1)/3 <= 3/2', (pi + 1) / 3 <= mpf(3) / 2)
ok('pi+1 < 2 pi', pi + 1 < 2 * pi)
ok('sqrt2 (3/4+8t) < 2', sqrt(2) * (mpf(3) / 4 + 8 * mpf(1) / 2048) < 2)
ok('3/4+34 t < 1, 24 t <= 1/4, 26 t < 1/64', Fr(3, 4) + 34 * t < 1 and 24 * t <= Fr(1, 4) and 26 * t < Fr(1, 64))
ok('alpha = log(12/9)/log(12/(2/3))', abs(log(mpf(12) / 9) / log(12 / (mpf(2) / 3)) - log(mpf(4) / 3) / log(18)) < mpf(10) ** -40)
ok('printed version: log(k/64) >= (1/7) log k at k = 128', abs(log(2) - log(128) / 7) < mpf(10) ** -40)
ok('printed version: 1+log 128 < 6', 1 + log(128) < 6)

# replacements (log^2)
ok('log^2 k <= k at k = 64 and k-log^2 k increasing for k >= 64', log(64) ** 2 <= 64 and 2 * log(64) / 64 < 1)
ok('(N2): 6.5 < 7 <= k/8 at k = 64', 7 <= Fr(64, 8))
ok('number of j with 4 <= 2^j <= k/8 is >= 0.4 log k for 64 <= k < 2^60',
   all((J - 3) - 2 + 1 >= mpf('0.4') * log(mpf(2) ** (J + 1)) for J in range(6, 60)))
ok('L^2 >= (1+M^2)/18 if L >= 1 and L >= M/3', Fr(1, 2) + Fr(1, 2) * Fr(1, 9) == Fr(5, 9) and Fr(1, 18) <= Fr(1, 2))

# Section 7
K0 = mpf(16) / 15
ok('(16/15)^2 < 2', K0 ** 2 < 2)
ok('int_{-1}^1 log|y| dy = -2, -1 > log 2 - 2', abs(quad(lambda y: log(y), [0, 1]) + 1) < mpf(10) ** -20 and -1 > log(2) - 2)
ok('1-(1/2)/16 -> 32^-K; (1/8)/16 = 1/128', Fr(1, 2) / 16 == Fr(1, 32) and Fr(1, 8) / 16 == Fr(1, 128))
ok('pi/8 <= 1', pi / 8 <= 1)
ok('(1-1/6)(3/4) = 5/8, (1/6)(3/4) = 1/8', Fr(5, 6) * Fr(3, 4) == Fr(5, 8) and Fr(1, 6) * Fr(3, 4) == Fr(1, 8))

# Theorem E
for L in [mpf(1), mpf('1.3'), mpf(2), mpf(10)]:
    T = L + L ** 3
    K = (T + sqrt(T * T - 4)) / 2
    ok('K+1/K = L+L^3 gives ((K-1)/(K+1))^2 = (T-2)/(T+2), L = %s' % mp.nstr(L, 3),
       abs(((K - 1) / (K + 1)) ** 2 - (T - 2) / (T + 2)) < mpf(10) ** -40)
    ok('sqrt(I(0))/sqrt(pi/L) = L/2, L = %s' % mp.nstr(L, 3),
       abs(sqrt(L / (4 * pi) * pi ** 2) / sqrt(pi / L) - L / 2) < mpf(10) ** -40)
ok('(L/2)(2/(3L)) = 1/3, (1/3)/(1-1/3) = 1/2', Fr(1, 3) / (1 - Fr(1, 3)) == Fr(1, 2))
ok('3+b+log 3 <= (3+b)^2, b >= 0', 3 + log(3) <= 9)
print('FAILURES:', bad)
