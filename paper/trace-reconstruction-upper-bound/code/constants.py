# Curated by Paata Ivanisvili
# Paper "An improved upper bound for worst-case trace reconstruction": all numerical inequalities that the proofs use, in exact
# rational arithmetic (own bounds for pi, arctan, exp, log; no floating point decides anything). The proofs in the paper do not need this program.
from fractions import Fraction as F
def fl(x, up, bits=160):
    n = (x * 2**bits).__floor__(); return F(n + (1 if up and F(n, 2**bits) != x else 0), 2**bits)
def at0(x, m=40):                                   # 0 <= x <= 1/2, alternating series
    s, p = F(0), x
    for j in range(m): s += (-1)**j * p / (2*j + 1); p *= x * x
    return fl(s, 0), fl(s + p / (2*m + 1), 1)
A5, A239, AH = at0(F(1, 5)), at0(F(1, 239)), at0(F(1, 2))
PI = (16*A5[0] - 4*A239[1], 16*A5[1] - 4*A239[0])
def at(x):
    if x > 1: lo, hi = at(1/x); return PI[0]/2 - hi, PI[1]/2 - lo
    if x > F(1, 2): lo, hi = at0((x - F(1, 2)) / (1 + x/2)); return AH[0] + lo, AH[1] + hi
    return at0(x)
def ex(x, m=80):                                    # e^x for 0 <= x <= 4
    s, t = F(0), F(1)
    for j in range(m): s += t; t = t * x / (j + 1)
    return fl(s, 0), fl(s + 2*t, 1)
res = []
def ok(name, b, val=None): res.append(b); print(("OK      " if b else "FAILED  ") + name + ("" if val is None else "   [%.7f]" % float(val)))
f = lambda s: F(s)
e = 1 / ex(PI[0] / f("2.12"))[0]                     # upper bound for exp(-pi/2.12)
m2 = 1 - 4 * at(e)[1] / PI[0]
ok("Lemma 3.2(i): 1-(4/pi)arctan(exp(-pi/2.12)) > 0.7155", m2 > f("0.7155"), m2)
tail = (1/(250 - f("2.0023")) + 1/(250 + f("2.0023"))) / PI[0]
ok("Lemma 3.2(i): tail < 0.0026", tail < f("0.0026"), tail)
ok("Lemma 3.2(i): 0.7155 - 2*0.0026 > 0.71", f("0.7155") - 2*f("0.0026") > f("0.71"))
ok("Lemma 3.2: 2*1.002/0.71 < 2.895", 2*f("1.002")/f("0.71") < f("2.895"), 2*f("1.002")/f("0.71"))
M = (at(f("0.1177"))[0] + at(f("4.1223"))[0]) / PI[1]
ok("Lemma 3.2(ii): M > 0.46", M > f("0.46"), M)
c, k = f("2.895"), f("0.355")
q = lambda R: k*R + 2*(c - R)*(f("0.46") - k*R/c)
ok("Lemma 3.2(ii): the quadratic polynomial is 2.6634-1.275R+(0.71/2.895)R^2", all(q(F(j)) == f("2.6634") - f("1.275")*j + f("0.71")/c*j*j for j in range(3)))
mn = f("2.6634") - f("1.275")**2 * c / (4*f("0.71"))
ok("Lemma 3.2(ii): its minimum > 1.006 > 1.002", mn > f("1.006"), mn)
ok("Lemma 4.1: 4/3 < e^{100}, 16 e^{-100} < 1/4, e^{90} > 32", 2**100 > 64 and 2**90 > 32)
ok("Lemma 4.1: 1.001 + log 2/10^4 < 1.002 (log 2 < 1)", f("1.001") + F(1, 10**4) < f("1.002"))
r0 = 1 / f("2.002"); d0 = 1 - 4*r0*r0
ok("Section 5.1: delta_0 = 1-4 rho^2 > 0", d0 > 0, d0)
ok("Lemma 5.2: 10^-8*50000^2/8 > 3 and 10^-4*50000^2/2 > 3", F(50000**2, 8*10**8) > 3 and F(50000**2, 2*10**4) > 3)
ok("Lemma 5.3: 2.002/0.9999 < 2.0023, 4*1.0001 < 4.001, 2.2*4.001 < 9, 250*1.0001 < 251", f("2.002")/f("0.9999") < f("2.0023") and 4*f("1.0001") < f("4.001") and f("2.2")*f("4.001") < 9 and 250*f("1.0001") < 251)
ok("Lemma 5.4: 3(251+1/16) < 754, 1/4+rho/2 < 1", 3*(251 + F(1, 16)) < 754 and F(1, 4) + r0/2 < 1)
ok("Section 5.6: 0.001+0.002-5.84 < -5.8-0.03, 0.002-29 < -28", f("0.003") - f("5.84") < -f("5.83") and f("0.002") - 29 < -28)
ok("Lemma 6.3: 1-e^{-2} > 0.86, 0.86/9 > 0.09, (1-e^{-2})/4 > 0.09", 1 - 1/ex(F(2))[0] > f("0.86") and f("0.86")/9 > f("0.09") and (1 - 1/ex(F(2))[0])/4 > f("0.09"))
ok("Lemma 6.2: 1/(e^4-1) < 1/2", 1/(ex(F(4))[0] - 1) < F(1, 2))
ok("Lemma 2.1: log 32 < 3.5", ex(f("3.5"))[0] > 32)
ok("Section 6: log_2 5.84 + 0.001 < 2.547", 584**1000 < 2**2546 * 100**1000)
ok("Section 6: 1 + 2 log n <= 4 log n for n >= 2 (log 2 > 1/2)", ex(F(1, 2))[1] < 2)
print("all inequalities hold" if all(res) else "SOME INEQUALITY FAILED")
