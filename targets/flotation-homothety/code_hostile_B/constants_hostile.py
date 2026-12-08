"""Hostile audit B: independent recomputation of every constant of constructor_B.md (Sections 4-10).

Written from the formulas in the text (not by importing code_B/constants.py). Exact rationals where possible,
mpmath (50 digits) for pi, sqrt(3). Also checks the arithmetic linking D and lambda in Theorem B(b) and (C1).
"""
from fractions import Fraction as Fr
import mpmath as mp

mp.mp.dps = 50
pi = mp.pi


def F(x):
    return mp.mpf(x.numerator) / x.denominator if isinstance(x, Fr) else mp.mpf(x)


eta0, lam0 = Fr(1, 10), Fr(1, 5)
rm, rp, kap = 1 - eta0, 1 + eta0, eta0
u0 = lam0 * rp
sig0_exact = (rm - u0) / rp
sig0 = Fr(3, 5)
sig_star = rm / rp
Qm = rm * sig0 ** 3
c1 = 1 / (rm * sig0)
# step 2 of B2(d): |beta_ss| <= c1 [ (rp+kap) c1^2 a1^2 + 2 a2 c1 a1 ]  <=  c1^2 [(rp+kap) c1 + 2] a1 a2
c2 = c1 ** 2 * ((rp + kap) * c1 + 2)
c3 = 1 + kap * c1
c4 = 2 * c1 + kap * c1 ** 2 + kap * c2
c5 = c1 ** 2 + c2
c6 = c3 + 3 * rp * c1
c7 = c4 + 6 * c3 * c1 + 6 * rp * c1 ** 2 + 3 * rp * c5
Xi0 = 1 / Qm
Xi1 = c6 / Qm ** 2
Xi2 = c7 / Qm ** 2 + 2 * c6 ** 2 / Qm ** 3
c8 = 2 * c1
c9 = ((1 + kap * c8) + 3 * rp * c8) / Qm ** 2
cot0 = mp.sqrt(1 - F(sig0) ** 2) / F(sig0)
assert abs(cot0 - mp.mpf(4) / 3) < mp.mpf(10) ** -40
# B3(d): |d_s^2 Phi| <= (lam/2) a0^2 (8/3) + a0 (2 a0/sig0) + (1/2) rp (2 a1^2/(rm sig0^3))
cPhi = Fr(4, 3) * lam0 + 2 / sig0 + rp / (rm * sig0 ** 3)
# B3(b): (1/4)[ 2 a0^2 (2 Xi0) H + 4 a0 (2 Xi1 a2) H^2/2 + (2 Xi2 a3^2) H^3/3 ]
cE = Fr(1, 4) * (4 * rp * Xi0 + 4 * rp ** 2 * Xi1 + Fr(2, 3) * rp ** 3 * Xi2)
# B3(c): (1/4)[ 2 a1 (2 Xi0) H^2/2 + (2 c9 a3) H^3/3 ]
cEp = Fr(1, 4) * (2 * rp ** 2 * Xi0 + Fr(2, 3) * rp ** 3 * c9)
cpsi0 = 1 / (rm * sig_star)
cpsi1 = 2 / (rm * sig_star)
c0 = mp.sqrt(3) / 2 - mp.mpf(1) / 3
cm = 16 / pi ** 2
CA = F(cPhi) / (2 * c0)
CG = F(rp / rm) * (pi / 2) * F(cEp) * pi * F(cpsi1)  # (1/min psi') (pi/2) ||E'|| pi ||1-psi'||, 1/min psi' = 11/9
CB = CG / pi + F(cEp * cpsi0) + F(cE)
CBk = CB / (2 * cm)               # = (pi^2/32) C_B
Cstar = max(CA, CBk)
Cint = 8 * (2 + Fr(1, 5))         # Lemma B6, M = 9
crit = 1 / (F(Cint) ** 2 * Cstar)
Gamma0 = mp.mpf(2) * mp.mpf(10) ** -6
rows = [
    ("sigma0 exact (34/55)", sig0_exact), ("sigma0 used", sig0), ("sigma_*", sig_star), ("Q_-", Qm),
    ("c1", c1), ("c2", c2), ("c3", c3), ("c4", c4), ("c5", c5), ("c6", c6), ("c7", c7),
    ("Xi0", Xi0), ("Xi1", Xi1), ("Xi2", Xi2), ("c8", c8), ("c9", c9), ("cPhi", cPhi), ("cE", cE), ("cE'", cEp),
    ("cpsi0", cpsi0), ("cpsi1", cpsi1), ("c0 = sqrt3/2-1/3", c0), ("cm = 16/pi^2", cm), ("C_A", CA), ("C_G", CG),
    ("C_B", CB), ("(pi^2/32) C_B", CBk), ("C_* = max", Cstar), ("C_int (M=9)", Cint),
    ("critical Gamma = 1/(C_int^2 C_*)", crit),
]
for name, v in rows:
    s = mp.nstr(F(v), 12)
    extra = f"   exact {v}" if isinstance(v, Fr) and v.denominator < 10 ** 9 else ""
    print(f"{name:34s} {s}{extra}")
print()
print("checks:")
print("  sig0 <= sig0_exact:", sig0 <= sig0_exact)
print("  C_* <= 1416:", Cstar <= 1416, "  C_* =", mp.nstr(Cstar, 10))
print("  C_A <= C_*:", CA <= Cstar)
print("  17.6^2 =", mp.nstr(F(Cint) ** 2, 10))
print("  309.76 * C_* * Gamma0 =", mp.nstr(F(Cint) ** 2 * Cstar * Gamma0, 10), " (< 0.88 claimed, < 1 needed)")
print("  Gamma0 < critical:", Gamma0 < crit)
print("  16/pi^2 =", mp.nstr(cm, 10), "; 2.1 >= 16/pi^2:", 2.1 > cm, "; 0.53*4 = 2.12 >= 2.1")
print("  c0 > 0.53:", c0 > mp.mpf("0.53"))
print("  check (k beta > pi) case: c0 > 2.1 * lam^2 for lam <= 1/2:", c0 > mp.mpf("2.1") / 4)
print()
print("relation lambda <-> D in the proof of Theorem B(b), via Prop. prop:limit(b) with r = 9/10, R = 11/10:")
fac = pi * (mp.mpf(11) / 10) ** 2 / (mp.mpf(9) / 10) ** 2
print("  1/2 - 12/25 =", Fr(1, 2) - Fr(12, 25), "   1/2 - 1/25 =", Fr(1, 2) - Fr(1, 25))
print("  lambda < pi R^2/r^2 * (1/2 - D):")
print("     with 1/2 - D < 1/50 (D > 12/25):", mp.nstr(fac / 50, 8))
print("     with 1/2 - D < 1/25 (D > 23/50):", mp.nstr(fac / 25, 8), " = 121 pi/2025 (the number written in the proof)")
print("  largest 1/2 - D giving lambda <= 1/5 with r=9/10, R=11/10:", mp.nstr(mp.mpf(1) / 5 / fac, 8))
print("  same with r = R = 1 (h = 1 + f, ||f|| <= 2e-6 makes r, R = 1 +- 2e-6):", mp.nstr(mp.mpf(1) / (5 * pi), 8))
print()
print("Lemma B5 numbers:  e^{2*0.18} =", mp.nstr(mp.e ** 0.36, 8), "(< 1.5 needed);  e^{-0.18}*(1-0.06) =",
      mp.nstr(mp.e ** -0.18 * mp.mpf("0.94"), 8), "(> 0.78 claimed);  1/0.78 =", mp.nstr(1 / mp.mpf("0.78"), 8))
print("  ln(1.5)/2 =", mp.nstr(mp.log(1.5) / 2, 8), "(rho must be below this)")
