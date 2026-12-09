"""Hostile audit B: recompute every explicit constant in constructor_B.md (sections 3-9).
Pure arithmetic, double precision; prints each claimed value next to the recomputed one.
Usage: python constants_check.py"""
import numpy as np
from scipy.integrate import quad

r1 = 2 ** -0.5
sp = np.sqrt(np.pi)
out = []


def show(label, value, claim, ok):
    print(f"{'OK ' if ok else 'BAD'} {label}: recomputed {value}  | claimed {claim}")


# ---------------- Theorem K and remarks
show("8/r1^2", 8 / r1 ** 2, 16, abs(8 / r1 ** 2 - 16) < 1e-12)
show("4/r1", 4 / r1, "4 sqrt2", abs(4 / r1 - 4 * 2 ** 0.5) < 1e-12)
show("8/(r1/2)^2, 4/(r1/2)", (8 / (r1 / 2) ** 2, 4 / (r1 / 2)), "64, 8 sqrt2", True)
show("64+8sqrt2", 64 + 8 * 2 ** 0.5, "<= 76", 64 + 8 * 2 ** 0.5 <= 76)
v = np.linspace(0, 1e4, 200001)
lhs = (16 + 4 * 2 ** 0.5 * v) * (64 + 8 * 2 ** 0.5 * v)
show("sqrt((16+4s2 v)(64+8s2 v)) <= 40+8.5v (v<=1e4)", np.max(np.sqrt(lhs) - (40 + 8.5 * v)), "<=0", np.all(np.sqrt(lhs) <= 40 + 8.5 * v))

# ---------------- Lemma V: min of V on (r1,1)
for g in (8.0, 35.0, 100.0, 1e4):
    A = 1 + g / 4
    rr = np.linspace(r1, 1, 200001)
    V = (A * A - 2 * A) / (4 * rr ** 2) + g * g * rr ** 2 / 16 - g * (A + 1) / 4
    show(f"Lemma V min V on [r1,1], gamma={g}", V.min(), f">= {-(g / 2 + 1)} (attained at r1: {-(g / 2 + 0.5)})", V.min() >= -(g / 2 + 1) - 1e-9)

# ---------------- Lemma H
c = 2 / sp * np.exp(-0.25)
show("Lemma H(a): (2/sqrt pi) e^{-1/4}", c, 0.879, c <= 0.879)
show("Lemma H(a): times e^{1/70} (gamma=35)", c * np.exp(1 / 70), "<= 0.9", c * np.exp(1 / 70) <= 0.9)
d = 1 - r1
show("H(c): d^2/4", d * d / 4, 0.02145, abs(d * d / 4 - 0.02145) < 5e-5)
show("H(c): (1-log2)/16", (1 - np.log(2)) / 16, "<= 0.0192", (1 - np.log(2)) / 16 <= 0.0192)
show("H(c): argmax of t^{-3/2}e^{-d^2/4t} = d^2/6", d * d / 6, ">= 0.0143 >= 1/70", d * d / 6 >= 1 / 70)
show("H(c): e^{1/4+1/70}", np.exp(0.25 + 1 / 70), "<= 1.31", np.exp(0.25 + 1 / 70) <= 1.31)
pref = 1.31 * d / (2 * sp) * 2 ** 1.5
show("H(c): 1.31*0.2929*2^{3/2}/(2 sqrt pi)", pref, "0.305 (slip: 0.306)", pref <= 0.305)
gg = np.linspace(1, 400, 400001)
mx = np.max(np.sqrt(gg) * np.exp(-((1 - np.log(2)) / 16 - d * d / 2) * -1 * gg))
expo = (1 - np.log(2)) / 16 - d * d / 2
mx = np.max(np.sqrt(gg) * np.exp(expo * gg))
show("H(c): exponent (0.0192-0.0429)", expo, -0.0237, abs(expo + 0.0237) < 2e-4)
show("H(c): max_gamma sqrt(g) e^{expo g}", mx, "<= 2.79", mx <= 2.79)
show("H(c): final constant", pref * mx, "< 0.86", pref * mx < 0.86)

# ---------------- Lemma E
def lemmaE_bound(g):
    k = g * (1 + r1) / 2
    L0 = 1 - r1
    t1 = (2 * 2 ** 0.5 / k) * np.exp(1 / k) * np.sqrt(2 * np.pi / k)
    t2 = np.log((k * L0 - 2 ** 0.5) / 2 ** 0.5) / k
    t3 = 4 * L0 / (g - 8)
    return t1 + t2 + t3


show("E: 2sqrt2*sqrt(2pi)", 2 * 2 ** 0.5 * np.sqrt(2 * np.pi), "7.1", 2 * 2 ** 0.5 * np.sqrt(2 * np.pi) <= 7.1)
show("E: kappa*Lambda0 = gamma/4", (1 + r1) / 2 * (1 - r1), 0.25, abs((1 + r1) / 2 * (1 - r1) - 0.25) < 1e-12)
G = np.geomspace(100, 1e12, 4000)
ratio = np.array([lemmaE_bound(g) / (np.log(g) / g) for g in G])
show("E: max over gamma>=100 of phi(1)-bound / (log g/g)", ratio.max(), "<= 1.5", ratio.max() <= 1.5)
inter = np.array([lemmaE_bound(g) - (1.172 * np.log(g) / g + 0.17 / g) for g in G])
show("E: bound <= 1.172 log g/g + 0.17/g", inter.max(), "<= 0", inter.max() <= 0)

# ---------------- Lemma W
for g in (32.0, 100.0, 1e3, 1e6):
    mu = g / 8
    s1 = np.sqrt(mu / (2 * np.pi)) / np.sqrt(g)
    d0 = 1 / (2 ** 0.5 * (mu - 1) * np.sqrt(mu - 2))
    print(f"    W: gamma={g:g}: sqrt(mu/2pi)/sqrt(g)={s1:.5f}, delta0*g^1.5={d0 * g ** 1.5:.3f}, "
          f"sqrt2 sd(S) <= E S: {2 ** 0.5 / (4 * (mu - 1) * np.sqrt(mu - 2)) <= 1 / (4 * (mu - 1))}")
show("W: delta0 <= 19 g^{-3/2} at g=100", 1 / (2 ** 0.5 * 11.5 * np.sqrt(10.5)) * 1000, "<= 19", 1 / (2 ** 0.5 * 11.5 * np.sqrt(10.5)) * 1000 <= 19)

# ---------------- Proposition A
d0_100 = 1 / (2 ** 0.5 * 11.5 * np.sqrt(10.5))
smin = 1 - 3 / 8 - d0_100
cw = 2 / smin * np.sqrt(1 / (16 * np.pi)) * 2
show("A: smallest window start t-3/8-eps (gamma=100,t=1)", smin, ">= 0.62 (claimed)", smin >= 0.62)
show("A: window coefficient 4*0.14105/s_min", cw, "0.91 (claimed)", cw <= 0.91)
show("A: (g3) 2*0.9*1.5/(1/4-1/200)", 2 * 0.9 * 1.5 / (0.25 - 0.005), "<= 11.1", 2 * 0.9 * 1.5 / (0.25 - 0.005) <= 11.1)
show("A: r0<=1 case 0.9*1.5/0.495", 0.9 * 1.5 / 0.495, "<= 2.73", 0.9 * 1.5 / 0.495 <= 2.73)
show("A: 3.6 sqrt(19)", 3.6 * 19 ** 0.5, "<= 15.7", 3.6 * 19 ** 0.5 <= 15.7)
show("A: max_{g>=100} g^{-1/2} log g", np.max(np.log(G) / np.sqrt(G)), "<= 0.461", np.max(np.log(G) / np.sqrt(G)) <= 0.461)


def propA_total(g, cwin):
    lam = 1 / (2 * cwin * np.sqrt(g))
    main = lam ** -0.5 + 2 * cwin * np.sqrt(g * lam)
    g3 = 2 * 0.9 * 1.5 / (0.25 - 1 / (2 * g)) * np.sqrt(lam) * np.log(g)
    mu = g / 8
    d0 = 1 / (2 ** 0.5 * (mu - 1) * np.sqrt(mu - 2))
    osc = 3.6 * g * np.sqrt(d0)
    return (main + g3 + osc) / g ** 0.25, lam


def cwin_of(g):
    mu = g / 8
    d0 = 1 / (2 ** 0.5 * (mu - 1) * np.sqrt(mu - 2))
    return 4 * np.sqrt(mu / (2 * np.pi)) / np.sqrt(g) / (1 - 3 / 8 - d0)


tot = np.array([propA_total(g, cwin_of(g))[0] for g in G])
show("A: total / g^{1/4} with correct window coefficient, max over g>=100", tot.max(), "22.3 (claimed), <= 25", tot.max() <= 25)
lam_ok = all(propA_total(g, cwin_of(g))[1] <= 1 / 8 for g in G)
show("A: lambda <= 1/8 for all g>=100", lam_ok, True, lam_ok)
r0case = np.max((2 ** 0.5 + 2 ** 0.5 * 2 * 0.9 * 1.5 / (2 * 0.495) * np.log(G)) / G ** 0.25)
show("A: case r0<=1: (sqrt2 + sqrt2*2.727 log g)/g^{1/4}", r0case, "<= 25", r0case <= 25)
show("A: unconditional 2 sqrt(0.9)", 2 * np.sqrt(0.9), "<= 1.9", 2 * np.sqrt(0.9) <= 1.9)

# ---------------- Theorem P
show("P: (40+8.5*25)/2pi coefficient", 8.5 * 25 / (2 * np.pi), "<= 34", 8.5 * 25 / (2 * np.pi) <= 34)
show("P: 40/2pi", 40 / (2 * np.pi), "<= 320", True)
show("P: unconditional (40+8.5 sqrt2)/2pi, 8.5*1.9/2pi", ((40 + 8.5 * 2 ** 0.5) / (2 * np.pi), 8.5 * 1.9 / (2 * np.pi)), "8.3, 2.6",
     (40 + 8.5 * 2 ** 0.5) / (2 * np.pi) <= 8.3 and 8.5 * 1.9 / (2 * np.pi) <= 2.6)
show("Prop C with delta=r1/2: 40/delta^2", 40 / (r1 / 2) ** 2, 320, abs(40 / (r1 / 2) ** 2 - 320) < 1e-9)

# ---------------- Lemma H_a, Proposition A_a, Theorem P'
ca = 2 ** 1.5 / sp * np.exp(-0.25) * np.exp(1 / 200)
show("H_a(a): 2^{3/2}/sqrt(pi) e^{-1/4} e^{1/200}", ca, "<= 1.25", ca <= 1.25)
show("H_a(c): (1-r1-0.1)^2/6 >= 1/200", (1 - r1 - 0.1) ** 2 / 6, ">= 0.005", (1 - r1 - 0.1) ** 2 / 6 >= 0.005)
show("A_a: 5 sqrt(19)", 5 * 19 ** 0.5, "<= 21.8", 5 * 19 ** 0.5 <= 21.8)
c3a = 2 * 1.25 * 1.5 / 0.245
show("A_a: (g3) 2*1.25*1.5/0.245", c3a, "15.4", c3a <= 15.4)
show("A_a: 15.4/sqrt(1.82)*0.461", 15.4 / np.sqrt(1.82) * 0.461, "<= 5.3", 15.4 / np.sqrt(1.82) * 0.461 <= 5.3)
show("A_a: r0<=1: sqrt2*1.25*1.5/0.495", 2 ** 0.5 * 1.25 * 1.5 / 0.495, "<= 5.4", 2 ** 0.5 * 1.25 * 1.5 / 0.495 <= 5.4)
show("P': 4 sqrt2 * 30", 4 * 2 ** 0.5 * 30, "<= 170", 4 * 2 ** 0.5 * 30 <= 170)
show("P': 16/2pi, 170/2pi", (16 / (2 * np.pi), 170 / (2 * np.pi)), "<= 3, <= 28", 16 / (2 * np.pi) <= 3 and 170 / (2 * np.pi) <= 28)

# ---------------- Corollary LB
g = 4e20
T = 1.0
w = 12 * T * g ** -0.5
mup = 0.4267 * g * 2 * g ** -0.5 - 2 ** 0.5
show("LB: mu'", mup, ">= 8532", mup >= 8532)
show("LB: 0.1w >= 0.6/mu'", (0.1 * w, 0.6 / mup), "", 0.1 * w >= 0.6 / mup)
e3 = np.exp(-mup * 2 * g ** -0.5 / 2)
show("LB: e^{-mu' rho'/2}", e3, "<= 0.4261", e3 <= 0.4261)
cap_b = 2 * np.exp(-49 / 14.4)
show("LB: 2e^{-49/14.4}", cap_b, "<= 0.066563", cap_b <= 0.066563)
tot_out = 2 * np.exp(-57) + 0.5 * np.exp(-0.0375 * 8532) + e3 + cap_b
show("LB: P(X_s not in D'')", tot_out, "<= 0.4927", tot_out <= 0.4927)
pin = (1 - 0.34723) * (1 - 0.4927)
show("LB: (1-0.34723)(1-0.4927)", pin, ">= 0.3311", pin >= 0.3311)
c1 = 320 + 3 * np.exp(2)
c2 = 34 + 28 * np.exp(4)
show("LB: P' constants K=2", (c1, c2), "342.2, 1562.7", abs(c1 - 342.2) < 0.05 and abs(c2 - 1562.7) < 0.05)
area_layer = np.pi * ((r1 + 2 * g ** -0.5) ** 2 - r1 ** 2) / g ** -0.5
show("LB: layer area / g^{-1/2}", area_layer, "<= 8.89", area_layer <= 8.89)
mass_layer = (c1 + c2 * g ** 0.25) * area_layer * g ** -0.5
show("LB: layer mass at g=4e20", mass_layer, "<= 0.0983", mass_layer <= 0.0983)
for gg_ in (3.9e20, 4e20, 1e21):
    mm = (c1 + c2 * gg_ ** 0.25) * np.pi * ((r1 + 2 * gg_ ** -0.5) ** 2 - r1 ** 2)
    print(f"    LB: layer mass at gamma={gg_:.2e}: {mm:.5f}")
area_strip = 2 * np.pi * r1 * 7 * np.sqrt(12)
show("LB: strip area coefficient 2 pi r1 7 sqrt(12)", area_strip, "<= 107.8", area_strip <= 107.8)
show("LB: final constant 0.232/107.8", 0.232 / 107.8, ">= 2.1e-3", 0.232 / 107.8 >= 2.1e-3)

# ---------------- (L)(i)
h_ann = (1 + r1) / 2 / 2
show("(L)(i): 1/(r1*0.4268)", 1 / (r1 * h_ann), "3.31", 1 / (r1 * h_ann) <= 3.31)
ap = (r1 + 1) / 2
show("(L)(i): |H'(a')|/gamma at a'=(r1+1)/2", (ap ** 2 - 0.5) / (2 * ap), "0.134", (ap ** 2 - 0.5) / (2 * ap) >= 0.134)
show("(L)(i): 1/(0.854*0.1339)", 1 / (ap * (ap ** 2 - 0.5) / (2 * ap)), "<= 9", 1 / (ap * (ap ** 2 - 0.5) / (2 * ap)) <= 9)

# ---------------- B-F2 step 4
C2 = 1 / (2 * np.sqrt(2 * np.pi))
C2p = 0.197
for g in (100.0, 1e3, 1e6):
    mu = g / 8
    a1 = C2 / (1 - 0.5) * (2 * np.sqrt(mu) + np.pi ** -0.5) / np.sqrt(g)
    a2 = (4 * C2p * np.sqrt(2 * mu) + 2 * C2p * np.sqrt(2 / np.pi)) / np.sqrt(g)
    print(f"    F2 step 4, gamma={g:g}: regime s>=2/mu: {a1:.4f}; regime s<=2/mu: {a2:.4f}  (claim C_F <= 0.43)")

# ---------------- Corollary D
show("D: 2*log(34 g^{1/4}) slope in log g", 0.5, "1/2", True)
print("done")
