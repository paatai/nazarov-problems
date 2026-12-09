"""Constants of Table 1 (Lemmas 5.2-5.5) and of the proof of Theorem 1.5 (Section 5.8), version 2.

Exact rational arithmetic (fractions.Fraction) wherever the definition is rational; pi and sqrt(3)
enter only C_G, C_A, C_B, C_F and the threshold, which are evaluated in double precision.
Every inequality that the paper states as a numerical fact is checked at the end, including the case M = 8
of Lemma 5.7 and Step C stated in Section 6.5 (version 2, revision 1).
Standard library only.  Run:  python3 constants_local.py > constants_local_output.txt
"""
from fractions import Fraction as Fr
import math

rows = []


def show(name, value, definition=""):
    if isinstance(value, Fr):
        exact = f"{value.numerator}/{value.denominator}" if value.denominator != 1 else f"{value.numerator}"
        if len(exact) > 30:
            exact = "(long rational)"
        rows.append(f"{name:<8} {float(value):>18.10f}   exact {exact:<26} {definition}")
    else:
        rows.append(f"{name:<8} {value:>18.10f}   {'':<32} {definition}")


# Lemma 5.2(b): angle bounds for s in [0,1]
u0 = Fr(1, 5) * Fr(11, 10)
sigma0_exact = (Fr(9, 10) - u0) / Fr(11, 10)
sigma0 = Fr(3, 5)
sigma_star = Fr(9, 10) / Fr(11, 10)
show("u0", u0, "(1/5)(11/10)")
show("sig0ex", sigma0_exact, "(9/10 - u0)/(11/10), Lemma 3.1")
show("sigma0", sigma0, "value used")
show("sigma*", sigma_star, "(9/10)/(11/10)")

# Table 1
Qm = Fr(9, 10) * sigma0 ** 3
c1 = 1 / (Fr(9, 10) * sigma0)
c2 = c1 ** 2 * (Fr(6, 5) * c1 + 2)
c3 = 1 + c1 / 10
c4 = 2 * c1 + (c1 ** 2 + c2) / 10
c5 = c1 ** 2 + c2
c6 = c3 + Fr(33, 10) * c1
c7 = c4 + 6 * c1 * c3 + Fr(33, 5) * c1 ** 2 + Fr(33, 10) * c5
c8 = 2 * c1
c9 = (1 + c8 / 10 + Fr(33, 10) * c8) / Qm ** 2
Xi0 = 1 / Qm
Xi1 = c6 / Qm ** 2
Xi2 = c7 / Qm ** 2 + 2 * c6 ** 2 / Qm ** 3
cPhi = Fr(4, 15) + 2 / sigma0 + Fr(11, 10) / Qm
cE = Fr(11, 10) * Xi0 + Fr(121, 100) * Xi1 + Fr(1331, 6000) * Xi2
cEp = Fr(121, 200) * Xi0 + Fr(1331, 6000) * c9
cpsi0 = 1 / (Fr(9, 10) * sigma_star)
cpsi1 = 2 * cpsi0

for name, val, d in [
    ("Q_-", Qm, "(9/10) sigma0^3"),
    ("c1", c1, "((9/10) sigma0)^-1"),
    ("c2", c2, "c1^2((6/5)c1 + 2)"),
    ("c3", c3, "1 + c1/10"),
    ("c4", c4, "2c1 + (c1^2 + c2)/10"),
    ("c5", c5, "c1^2 + c2"),
    ("c6", c6, "c3 + (33/10)c1"),
    ("c7", c7, "c4 + 6c1c3 + (33/5)c1^2 + (33/10)c5"),
    ("c8", c8, "2c1"),
    ("c9", c9, "Q_-^-2 (1 + c8/10 + (33/10)c8)"),
    ("Xi0", Xi0, "Q_-^-1"),
    ("Xi1", Xi1, "c6 Q_-^-2"),
    ("Xi2", Xi2, "c7 Q_-^-2 + 2 c6^2 Q_-^-3"),
    ("cPhi", cPhi, "4/15 + 2/sigma0 + (11/10)/Q_-"),
    ("cE", cE, "(11/10)Xi0 + (121/100)Xi1 + (1331/6000)Xi2"),
    ("cE'", cEp, "(121/200)Xi0 + (1331/6000)c9"),
    ("cpsi0", cpsi0, "((9/10) sigma*)^-1"),
    ("cpsi1", cpsi1, "2 cpsi0"),
]:
    show(name, val, d)

# Lemma 5.4(b) and Section 5.8
mult0 = math.sqrt(3) / 2 - 1 / 3
mult2 = 16 / math.pi ** 2
CG = 11 * math.pi ** 2 / 18 * float(cEp) * float(cpsi1)
CA = float(cPhi) / (2 * mult0)
CB = CG / math.pi + float(cEp) * float(cpsi0) + float(cE)
CF = max(CA, math.pi ** 2 / 32 * CB)
Cint = 8 * (2 + Fr(1, 9 - 4))
threshold = 1 / (float(Cint) ** 2 * CF)
Cint8 = 8 * (2 + Fr(1, 8 - 4))
threshold8 = 1 / (float(Cint8) ** 2 * CF)
show("mult0", mult0, "sqrt(3)/2 - 1/3  (k = 0 mod 4)")
show("mult2", mult2, "16/pi^2  (m_k/lambda^2, k = 2 mod 4, |k| >= 6)")
show("C_G", CG, "(11 pi^2/18) cE' cpsi1")
show("C_A", CA, "cPhi / (2 mult0)")
show("C_B", CB, "C_G/pi + cE' cpsi0 + cE")
show("C_F", CF, "max{C_A, (pi^2/32) C_B}")
show("C_int", Cint, "8(2 + 1/(M-4)), M = 9")
show("thresh", threshold, "1/(C_int^2 C_F): Theorem 1.5(a) holds below this")
show("C_int8", Cint8, "8(2 + 1/(M-4)), M = 8 (Section 6.5)")
show("thresh8", threshold8, "1/(C_int8^2 C_F): the C^8 version holds below this")

print("Constants of Table 1 and Section 5.8 (version 2)")
print("=" * 100)
for r in rows:
    print(r)

checks = [
    ("sigma0 = 3/5 <= (9/10 - u0)/(11/10) = 34/55", sigma0 <= sigma0_exact),
    ("cot bound sqrt(1 - sigma0^2)/sigma0 = 4/3", Fr(4, 5) / sigma0 == Fr(4, 3)),
    ("lambda H <= (1/5)(9/8) < 7/8", Fr(1, 5) * Fr(9, 8) < Fr(7, 8)),
    ("C_G < 1359", CG < 1359),
    ("C_F < 1416", CF < 1416),
    ("C_A <= (pi^2/32) C_B (so C_F comes from Step B)", CA <= math.pi ** 2 / 32 * CB),
    ("17.6^2 = 309.76", Cint ** 2 == Fr(30976, 100)),
    ("309.76 * 1416 * 2e-6 < 0.88", 309.76 * 1416 * 2e-6 < 0.88),
    ("threshold > 2e-6", threshold > 2e-6),
    ("Section 6.5, M = 8: 8(2 + 1/4) = 18 and 18^2 = 324", Cint8 == 18 and Cint8 ** 2 == 324),
    ("Section 6.5, M = 8: 324 * 1416 * 2e-6 < 0.92 < 1 (exact)", Fr(324 * 1416 * 2, 10 ** 6) < Fr(92, 100) < 1),
    ("Section 6.5, M = 8: threshold 1/(324 C_F) > 2e-6", threshold8 > 2e-6),
    ("sqrt(3)/2 - 1/3 > 0.53", mult0 > 0.53),
    ("0.53 >= 2.12 lambda^2 for lambda <= 1/2", 0.53 >= 2.12 * 0.25),
    ("2.12 > 16/pi^2", 2.12 > mult2),
    ("sin(beta) >= (3/pi) beta on [0, pi/6]: equality at pi/6", abs(math.sin(math.pi / 6) - 0.5) < 1e-15),
    ("lambda <= pi (11/9)^2 / 25 = 121 pi/2025 < 0.188 < 1/5", 121 * math.pi / 2025 < 0.188 < 0.2),
    ("Lemma 5.6: e^{2*0.18} < 1.5", math.exp(0.36) < 1.5),
    ("Lemma 5.6: e^{-0.18}(1 - 0.06) > 0.78", math.exp(-0.18) * 0.94 > 0.78),
    ("Lemma 5.6: 1/0.78 < 1.29", 1 / 0.78 < 1.29),
    ("Lemma 5.6: 2 * 1.29 <= 2.6", 2 * 1.29 <= 2.6),
]
print()
print("Checks")
print("=" * 100)
ok = True
for text, value in checks:
    ok = ok and bool(value)
    print(f"  {'OK  ' if value else 'FAIL'} {text}")
print(f"  309.76 * C_F * 2e-6 = {309.76 * CF * 2e-6:.10f}")
print(f"  324 * C_F * 2e-6    = {324 * CF * 2e-6:.10f}")
print(f"  121 pi / 2025       = {121 * math.pi / 2025:.10f}")
print()
print("all checks passed" if ok else "SOME CHECK FAILED")
