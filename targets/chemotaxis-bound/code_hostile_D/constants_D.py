"""Hostile audit D: recompute every numerical constant of constructor_D.md sections 3-4
(mpmath, 30 digits; plain evaluation, no interval arithmetic: the owner directive says
constants are not essential, so this only guards against slips that could flip an inequality)."""
import mpmath as mp

mp.mp.dps = 30
pi, sqrt, e = mp.pi, mp.sqrt, mp.e
CF = mp.mpf("0.655")
A_over_root = mp.mpf("7.76")
out = []


def rec(name, val, claim, ok):
    out.append(f"{name:60s} {mp.nstr(val, 10):>16s}   claimed {claim:>10s}   {'OK' if ok else 'FAIL'}")


rec("1 + 6.3 sqrt(pi)", 1 + 6.3 * sqrt(pi), "<=12.17", 1 + 6.3 * sqrt(pi) <= 12.17)
rec("sqrt(pi)", sqrt(pi), "<=1.78", sqrt(pi) <= 1.78)
rec("2 sqrt2 + 2 sqrt3 (Lemma 3.1)", 2 * sqrt(2) + 2 * sqrt(3), "<=6.3", 2 * sqrt(2) + 2 * sqrt(3) <= 6.3)
rec("1.78*2*sqrt2 (Remark (a))", 1.78 * 2 * sqrt(2), "<=5.04", 1.78 * 2 * sqrt(2) <= 5.04)
m = 4 * mp.exp(-0.5)
rec("max_z z e^{-z^2/32}", m, "=4e^-1/2", True)
v = 1 + sqrt(pi) * (sqrt(2) * m + 6.3)
rec("G^c factor 1+sqrt(pi)(sqrt2*4e^-1/2+6.3)", v, "<=18.3", v <= 18.3)
z, rt, t = mp.mpf(20), mp.mpf(40), mp.mpf(2)
a = 8 / mp.mpf(800) + 4 / rt + 16 * sqrt(2 * pi) / rt + 8 * sqrt(2 * pi) / t
rec("case (a) total (rho^2>=800, rho sqrt t>=40, t>=2)", a, "<=11.2", a <= 11.2)
c1, c2 = sqrt(2), 2 * sqrt(2 * CF)
rec("case (b) 2 sqrt(2 C_F)", c2, "<=2.29", c2 <= 2.29)
b0 = 16 * sqrt(2 * pi) / t * 1.42 + 64 * sqrt(2 * pi) / rt + 32 / mp.mpf(800) + 8 * 1.42 / rt
b1 = 16 * sqrt(2 * pi) / t * 2.29 + 8 * 2.29 / rt
rec("case (b) constant term", b0, "<=33", b0 <= 33)
rec("case (b) gamma^1/4 coefficient", b1, "<=47", b1 <= 47)
P20 = 2 * mp.exp(-mp.mpf(400) / 256)
rec("2 e^{-400/256} (P bound at z=20)", P20, "<=0.42", P20 <= 0.42)
c_P = 16 + 4 * sqrt(2)
c_s = 4 * sqrt(2) * 2 * sqrt(A_over_root)
rec("case (c) 16+4sqrt2", c_P, "<=21.7", c_P <= 21.7)
rec("case (c) 8 sqrt2 sqrt(7.76)", c_s, "<=31.6", c_s <= 31.6)
zP = 2 * sqrt(128) * mp.exp(-0.5)
zsP = sqrt(2) * 16 * mp.exp(-0.5)
rec("2 max z e^{-z^2/256}", zP, "<=13.8", zP <= 13.8)
rec("sqrt2 max z e^{-z^2/512}", zsP, "<=13.8", zsP <= 13.8)
k = 2 * sqrt(2 * pi)
rec("2 sqrt(2 pi)", k, "<=5.02", k <= 5.02)
c0 = 21.7 * P20 + 5.02 * 21.7 * 13.8
c1_ = 31.6 * sqrt(P20) + 5.02 * 31.6 * 13.8
rec("case (c) constant", c0, "<=1513", c0 <= 1513)
rec("case (c) gamma^1/4 coefficient", c1_, "<=2210", c1_ <= 2210)
d0 = e ** 0.25 * 48.5 * (0.65 + 69.3)
d1 = e ** 0.25 * 47.4 * (0.65 + 69.3)
rec("case (d) 40+8.5", mp.mpf(48.5), "=48.5", True)
rec("case (d) 8.5*2sqrt(7.76)", 8.5 * 2 * sqrt(A_over_root), "<=47.4", 8.5 * 2 * sqrt(A_over_root) <= 47.4)
rec("case (d) constant e^1/4*48.5*69.95", d0, "<=4360", d0 <= 4360)
rec("case (d) gamma^1/4 coefficient", d1, "<=4260", d1 <= 4260)
rec("4360/2pi", 4360 / (2 * pi), "<=700", 4360 / (2 * pi) <= 700)
rec("4260/2pi", 4260 / (2 * pi), "<=680", 4260 / (2 * pi) <= 680)
# Theorem D2 final sum with kappa <= 320 + 9.7 g^{1/4}, g^{1/4} >= sqrt(10)
q = sqrt(10)
terms = [320 * 30.5 / q ** 3, 320 * 5.04 / q, 9.7 * 30.5 / q ** 2, 9.7 * 5.04, 700 / q ** 3, 680 / q ** 2]
rec("Theorem D2 coefficient sum (gamma>=100)", sum(terms), "<=1000", sum(terms) <= 1000)
# exact sup over gamma >= 100 of the bound / gamma^{3/4} (using the max form of kappa)
def bound(g):
    kap = max(320, 10.7 + 9.7 * g ** 0.25)
    return kap * (30.5 + 5.04 * g ** 0.5) + 700 + 680 * g ** 0.25
mx = max(bound(mp.mpf(10) ** (2 + j / 100)) / (mp.mpf(10) ** (2 + j / 100)) ** 0.75 for j in range(0, 1201))
rec("max_{100<=g<=1e14} bound/g^{3/4} (grid)", mx, "<=1000", mx <= 1000)
# A1 with T = 2 needs 2 <= 1e-4 gamma^{1/2}
rec("smallest gamma for A1 at T=2", (2 / mp.mpf("1e-4")) ** 2, "1e8 (text)", False)

# (M2D) on the diagonal: rigorous lower bound p_{2u}(y,y) >= e^{-1} c^2/(pi u), c = P(|N(0,2uI)| < 0.75 sqrt u)
cprob = 1 - mp.exp(-mp.mpf(0.75) ** 2 / 4)
rec("(M2D) counterexample: c = P(|sqrt2 B_u| < 0.75 sqrt u)", cprob, "", True)
rec("   p_{2u}(y,y) >= e^{-1} c^2/(pi u): coefficient", mp.exp(-1) * cprob ** 2 / pi, "", True)
txt = "\n".join(out)
print(txt)
with open(__file__.replace(".py", "_out.txt"), "w") as fh:
    fh.write(txt + "\n")
