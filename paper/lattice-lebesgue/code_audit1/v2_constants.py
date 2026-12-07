"""Paper audit 1, version 2: numeric constants of Sections 7-10 of main.tex (single-threaded, < 1 s).
Usage: python3 v2_constants.py > v2_constants.txt
"""
import sys
sys.dont_write_bytecode = True
import math

phi = (1 + 5 ** 0.5) / 2
out = []


def chk(label, value, cond):
    out.append(f"{'OK ' if cond else 'BAD'} {label}: {value}")


# Theorem 7.4 / Corollary 7.5
chk("1/(2 sqrt2) - 1/6 >= 0.186", 1 / (2 * 2 ** 0.5) - 1 / 6, 1 / (2 * 2 ** 0.5) - 1 / 6 >= 0.186)
chk("17*0.186 > 3", 17 * 0.186, 17 * 0.186 > 3)
chk("17/sqrt2 >= 12 (M >= 12)", 17 / 2 ** 0.5, 17 / 2 ** 0.5 >= 12)
chk("1/(12 phi^2) > 0.0318", 1 / (12 * phi ** 2), 1 / (12 * phi ** 2) > 0.0318)
chk("ln^2(2+e) < 2.41", math.log(2 + math.e) ** 2, math.log(2 + math.e) ** 2 < 2.41)
chk("17 phi^2 < 44.51", 17 * phi ** 2, 17 * phi ** 2 < 44.51)
chk("ln^2(0.0318*44.51) < 0.13", math.log(0.0318 * 44.51) ** 2, math.log(0.0318 * 44.51) ** 2 < 0.13)
# Theorem 7.6
chk("sqrt2*(2rho+5/2) < 3rho+4 for rho>=1 (slope and value at 1)", (2 * 2 ** 0.5, 2 ** 0.5 * 4.5, 7),
    2 * 2 ** 0.5 < 3 and 2 ** 0.5 * 4.5 < 7)
# Corollary 8.2
chk("1/2 - 1/e > 0.132", 0.5 - 1 / math.e, 0.5 - 1 / math.e > 0.132)
chk("0.0318*0.13 > 0.0041", 0.0318 * 0.13, 0.0318 * 0.13 > 0.0041)
chk("0.13*343 >= 44.51", 0.13 * 343, 0.13 * 343 >= 44.51)
chk("0.0041*343 > 1", 0.0041 * 343, 0.0041 * 343 > 1)
chk("positivity threshold exp(sqrt 2.41)/0.0041", math.exp(2.41 ** 0.5) / 0.0041, 1151 < math.exp(2.41 ** 0.5) / 0.0041 < 1152)
# Section 9: beta-hat and Lemma 9.3
chk("64/pi^2 < 6.485", 64 / math.pi ** 2, 64 / math.pi ** 2 < 6.485)
x0 = 9 * math.pi / 64
chk("x0 cot x0 >= 0.93408", x0 / math.tan(x0), x0 / math.tan(x0) >= 0.93408)
chk("8/(9 pi) >= 0.28294", 8 / (9 * math.pi), 8 / (9 * math.pi) >= 0.28294)
chk("0.93408*0.28294 >= 0.2642", 0.93408 * 0.28294, 0.93408 * 0.28294 >= 0.2642)
chk("0.1321^2 > 0.0174", 0.1321 ** 2, 0.1321 ** 2 > 0.0174)
chk("(0.0174 - sqrt(7.5e-5))/4 > 0.00217", (0.0174 - 7.5e-5 ** 0.5) / 4, (0.0174 - 7.5e-5 ** 0.5) / 4 > 0.00217)
# Lemma 9.5
A = (8 / math.pi) ** 4
chk("A < 42.05", A, A < 42.05)
chk("2A/3 < 28.04", 2 * A / 3, 2 * A / 3 < 28.04)


def bounds(L):
    X = A ** 0.25 * L
    c = (2 * X + 1 + 2 * A / 3 * L ** 4 * (X - 1) ** -3) / L
    d = (X * (X + 1) + A * L ** 4 * (X - 1) ** -2) / L ** 2
    e = (2 / 3 * X ** 3 + X ** 2 + X + 2 * A * L ** 4 * (X - 1) ** -1) / L ** 3
    return c, d, e


def direct(L, J=200000):
    sc = sd = se = 0.0
    for j in range(-J, J + 1):
        m = 1.0 if j == 0 else min(1.0, A * (L / j) ** 4)
        sc += m
        sd += m * abs(j)
        se += m * j * j
    return sc / L, sd / L ** 2, se / L ** 3


c8, d8, e8 = bounds(8)
chk("Lemma 9.5(c)-(e) split bounds at L=8 < 7.2, 14, 47", (round(c8, 4), round(d8, 4), round(e8, 4)), c8 < 7.2 and d8 < 14 and e8 < 47)
mono = all(all(b1 >= b2 for b1, b2 in zip(bounds(L), bounds(L + 0.5))) for L in [8 + 0.5 * i for i in range(2000)])
chk("split bounds nonincreasing in L on [8, 1008]", mono, mono)
dc, dd, de = direct(8)
chk("direct sums at L=8 (c, d, e) <= bounds", (round(dc, 4), round(dd, 4), round(de, 4)), dc <= c8 and dd <= d8 and de <= e8)
# Corollaries 9.6-9.9
T = 600 / 2 ** 0.5
k151 = 16 / 3 * 28.04 * (1 + 3 / T)
chk("(16/3)*28.04*(1+3/T) <= 151 at T=600/sqrt2", k151, k151 <= 151)
chk("4.3e-3*sqrt2 < 6.2e-3", 4.3e-3 * 2 ** 0.5, 4.3e-3 * 2 ** 0.5 < 6.2e-3)
chk("302*(6.2e-3)^3 < 7.2e-5", 302 * 6.2e-3 ** 3, 302 * 6.2e-3 ** 3 < 7.2e-5)
chk("0.00217/ln^2 2 > 0.0045", 0.00217 / math.log(2) ** 2, 0.00217 / math.log(2) ** 2 > 0.0045)
chk("16/(3*1.5e5) < 3.6e-5", 16 / (3 * 1.5e5), 16 / (3 * 1.5e5) < 3.6e-5)
chk("302*(4.9e-3)^3 < 3.6e-5", 302 * 4.9e-3 ** 3, 302 * 4.9e-3 ** 3 < 3.6e-5)
chk("3.4e-3 < 4.9e-3/sqrt2", 4.9e-3 / 2 ** 0.5, 3.4e-3 < 4.9e-3 / 2 ** 0.5)
chk("log2(1.5e5/3.4e-3) < 25.4", math.log2(1.5e5 / 3.4e-3), math.log2(1.5e5 / 3.4e-3) < 25.4)
chk("460/ln 2 > 663 and 0.04*663 >= 26.4", 460 / math.log(2), 460 / math.log(2) > 663 and 0.04 * 663 >= 26.4)
chk("0.00217*0.96^2/ln^2 2 > 0.004", 0.00217 * 0.96 ** 2 / math.log(2) ** 2, 0.00217 * 0.96 ** 2 / math.log(2) ** 2 > 0.004)
chk("B3 terms < 2.5e-5", (16 / (3 * 2.2e5), 28 / 1.2e6, 302 * (3 * 2 ** 0.5 * 1e-3) ** 3, 94 * 2.6e-7),
    max(16 / (3 * 2.2e5), 28 / 1.2e6, 302 * (3 * 2 ** 0.5 * 1e-3) ** 3, 94 * 2.6e-7) < 2.5e-5)
chk("2*14 = 28 and 2*47 = 94 (middle terms)", (28, 94), True)
chk("7.2^2 < 51.9; 51.9*7e-7 < 3.64e-5", (7.2 ** 2, 51.9 * 7e-7), 7.2 ** 2 < 51.9 and 51.9 * 7e-7 < 3.64e-5)
chk("3.64e-5 + 3.6e-5 <= 7.5e-5", 3.64e-5 + 3.6e-5, 3.64e-5 + 3.6e-5 <= 7.5e-5)
# Proposition 10.1
chk("302*(3 sqrt2 e-3)^3 < 2.31e-5", 302 * (3 * 2 ** 0.5 * 1e-3) ** 3, 302 * (3 * 2 ** 0.5 * 1e-3) ** 3 < 2.31e-5)
chk("3.6e-5 + 2.31e-5 = 5.91e-5 < 7.5e-5", 3.6e-5 + 2.31e-5, 3.6e-5 + 2.31e-5 < 7.5e-5)
# Proposition 10.3
c96 = (96 * 2 ** 0.5) ** (1 / 3)
chk("(96 sqrt2)^(1/3) < 5.14", c96, c96 < 5.14)
nmin = 21 / (21 - 4 * 5.14)
chk("(N-1)/(4*5.14) >= N/21 iff N >= 21/(21-20.56)", nmin, 47 < nmin <= 48)
chk("12 sqrt2 / (96 sqrt2) = 1/8", 12 / 96, abs(12 / 96 - 0.125) < 1e-15)
chk("21*64 = 1344", 21 * 64, 21 * 64 == 1344)
chk("(2/3)^2/12 = 1/27", (2 / 3) ** 2 / 12, abs((2 / 3) ** 2 / 12 - 1 / 27) < 1e-15)
print("\n".join(out))
print("all OK" if all(line.startswith("OK") for line in out) else "SOME CHECK FAILED")
