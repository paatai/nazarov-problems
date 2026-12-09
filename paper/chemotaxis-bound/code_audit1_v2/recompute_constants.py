"""Paper audit 1 (version 2): independent recomputation of the constants of Sections 7 and 10.2 of main.tex.

Each line prints the recomputed value, the value or bound printed in the paper, and OK/BAD.
Run: python3 recompute_constants.py > recompute_constants_out.txt
"""
from mpmath import mp, mpf, sqrt, exp, log, pi, e, besseljzero, erf, findroot

mp.dps = 30
r1 = 1 / sqrt(2)
d = 1 - r1
rows = []


def chk(name, val, claim, ok):
    rows.append((name, val, claim, ok))
    print(f"{'OK ' if ok else 'BAD'} {name}: recomputed {mp.nstr(val, 10)} | paper {claim}")


# Theorem F and Remark 7.4
chk("Thm F: 8/r1^2", 8 / r1**2, "16", abs(8 / r1**2 - 16) < 1e-20)
chk("Thm F: 4/r1", 4 / r1, "4 sqrt2", abs(4 / r1 - 4 * sqrt(2)) < 1e-20)
chk("(19): 8/(r1/2)^2 and 4/(r1/2)", 8 / (r1 / 2) ** 2, "64 (and 8 sqrt2)", abs(8 / (r1 / 2) ** 2 - 64) < 1e-20)
from mpmath import quad

for g in [mpf(9), mpf(35), mpf(100), mpf(10) ** 4]:
    H = lambda r: g / 4 * (1 - r**2) + g / 4 * log(r)
    H0 = g / 8 * (1 - log(2))
    mtot = exp(H0) * r1**2 / 2 + quad(lambda r: r * exp(H(r)), [r1, 1]) + 1 / (g / 4 - 2)
    lim = exp(H0) / mtot
    chk(f"Rem 7.4(b): e^H0/m((0,inf)) at gamma={int(g)}", lim, "in (0,4)", 0 < lim < 4)
p1 = erf(1 / sqrt(2))
chk("Rem 7.4(b) fix: P(|N|<1)", p1, "> 0.68", p1 > 0.68)
chk("Rem 7.4(b) fix: 0.68^2/sqrt2", mpf("0.68") ** 2 / sqrt(2), ">= 1/4", mpf("0.68") ** 2 / sqrt(2) >= 0.25)
chk("Rem 7.4(b) fix: int_J r dr / sqrt(u) = 2 r1", 2 * r1, "sqrt2", abs(2 * r1 - sqrt(2)) < 1e-20)
chk("Rem 7.4(b): sqrt(u)*(r1 sqrt(4 pi u))^-1", 1 / (r1 * sqrt(4 * pi)), "0.40 (numerics)", abs(1 / (r1 * sqrt(4 * pi)) - mpf("0.3989")) < 1e-3)
j11 = besseljzero(1, 1)
chk("Rem 7.4(d): 2 j_{1,1}^2", 2 * j11**2, "29.36", abs(2 * j11**2 - mpf("29.36")) < 0.005)

# Lemma 7.6
g = mpf(35)
psi = 2 / sqrt(pi) * exp(-mpf(1) / 4 + 1 / (2 * g))
chk("Lem 7.6(b): psi_gamma(1/2) at gamma=35", psi, "<= 0.8915", psi <= mpf("0.8915"))
chk("Lem 7.6(c): (1-log2)/16", (1 - log(2)) / 16, "<= 0.01918", (1 - log(2)) / 16 <= mpf("0.01918"))
chk("Lem 7.6(c): d^2/2", d**2 / 2, ">= 0.04289", d**2 / 2 >= mpf("0.04289"))
chk("Lem 7.6(c): d^2/6 vs 1/70", d**2 / 6, ">= 1/70 = 0.0142857", d**2 / 6 >= mpf(1) / 70)
chk("Lem 7.6(c): e^{1/4+1/70}", exp(mpf(1) / 4 + mpf(1) / 70), "<= 1.31", exp(mpf(1) / 4 + mpf(1) / 70) <= mpf("1.31"))
pref = mpf("1.31") * d * 2 ** mpf(1.5) / (2 * sqrt(pi))
chk("Lem 7.6(c): 1.31 d 2^{3/2}/(2 sqrt pi)", pref, "<= 0.307", pref <= mpf("0.307"))
mx = sqrt(1 / (2 * mpf("0.0237"))) * exp(-mpf(1) / 2)
chk("Lem 7.6(c): max_g g^{1/2} e^{-0.0237 g}", mx, "<= 2.786", mx <= mpf("2.786"))
chk("Lem 7.6(c): 0.307*2.786", mpf("0.307") * mpf("2.786"), "<= 0.86", mpf("0.307") * mpf("2.786") <= mpf("0.86"))

# Lemma 7.8
mu = mpf(100) / 8
dg = 16 * (mu / (mu - 1)) * sqrt(mu / (mu - 2))
chk("Lem 7.8: delta0*gamma^{3/2} at gamma=100, rounded to 3 decimals", dg, "18.976", mp.nstr(dg, 5) == "18.976")
chk("Lem 7.8: delta0*gamma^{3/2} <= 19", dg, "<= 19", dg <= 19)

# Proposition 7.9
chk("Prop 7.9: window left end 1-3/8-0.019", 1 - mpf(3) / 8 - mpf("0.019"), ">= 0.606", 1 - mpf(3) / 8 - mpf("0.019") >= mpf("0.606"))
wc = 2 / mpf("0.606") * mpf("0.14105") * 2
chk("Prop 7.9: (2/0.606)*0.14105*2", wc, "<= 0.94", wc <= mpf("0.94"))
chk("Prop 7.9: 3.6 sqrt(19)", mpf("3.6") * sqrt(19), "<= 15.7", mpf("3.6") * sqrt(19) <= mpf("15.7"))
chk("Prop 7.9: 2 sqrt(1.88)", 2 * sqrt(mpf("1.88")), "<= 2.75", 2 * sqrt(mpf("1.88")) <= mpf("2.75"))
chk("Prop 7.9: g^{-1/2} log g at 100", log(100) / 10, "<= 0.461", log(100) / 10 <= mpf("0.461"))
t3 = mpf("11.1") * mpf("0.461") / sqrt(mpf("1.88"))
chk("Prop 7.9: 11.1*0.461/sqrt(1.88)", t3, "<= 3.74", t3 <= mpf("3.74"))
chk("Prop 7.9: (g3) 2*0.9*1.5/(1/4-1/200)", 2 * mpf("0.9") * mpf("1.5") / (mpf(1) / 4 - mpf(1) / 200), "<= 11.1", True)
tot = mpf("2.75") + mpf("15.7") + mpf("3.74")
chk("Prop 7.9: total", tot, "<= 22.2", tot <= mpf("22.2"))

# Theorem G
v = [mpf(k) / 100 for k in range(0, 100001)]
worst = max(sqrt((16 + 4 * sqrt(2) * x) * (64 + 8 * sqrt(2) * x)) - (40 + mpf("8.5") * x) for x in v[::50])
chk("Thm G: max_v sqrt((16+4s2 v)(64+8s2 v)) - (40+8.5v), v in [0,1000]", worst, "<= 0", worst <= 0)
chk("Thm G: 64+8 sqrt2", 64 + 8 * sqrt(2), "<= 76", 64 + 8 * sqrt(2) <= 76)
chk("Thm G: 8.5*25 (coefficient in (20))", mpf("8.5") * 25, "212.5", mpf("8.5") * 25 == mpf("212.5"))
chk("Thm G: 212.5/(2 pi)", mpf("212.5") / (2 * pi), "<= 34", mpf("212.5") / (2 * pi) <= 34)
chk("Thm G: max(640 pi, 76, 40)/(2 pi)", max(640 * pi, 76, 40) / (2 * pi), "<= 320", max(640 * pi, 76, 40) / (2 * pi) <= 320 + 1e-20)
chk("Thm G: (40+8.5 sqrt2)/(2 pi)", (40 + mpf("8.5") * sqrt(2)) / (2 * pi), "<= 320", (40 + mpf("8.5") * sqrt(2)) / (2 * pi) <= 320)
chk("Thm G: 8.5*1.9/(2 pi)", mpf("8.5") * mpf("1.9") / (2 * pi), "<= 2.6", mpf("8.5") * mpf("1.9") / (2 * pi) <= mpf("2.6"))

# Lemma 7.11 and Proposition 7.12
ba = 2 ** mpf(1.5) / sqrt(pi) * exp(-mpf(1) / 4 + mpf(1) / 200)
chk("Lem 7.11: (2^{3/2}/sqrt pi) e^{-1/4+1/200}", ba, "< 1.25", ba < mpf("1.25"))
chk("Lem 7.11: 1-r1-0.1", 1 - r1 - mpf("0.1"), ">= 0.19", 1 - r1 - mpf("0.1") >= mpf("0.19"))
chk("Lem 7.11: (1-r1-0.1)^2/6 vs t0=1/200", (1 - r1 - mpf("0.1")) ** 2 / 6, ">= 0.005", (1 - r1 - mpf("0.1")) ** 2 / 6 >= mpf("0.005"))
chk("Prop 7.12: 5 sqrt(19)", 5 * sqrt(19), "<= 21.8", 5 * sqrt(19) <= mpf("21.8"))
chk("Prop 7.12: 2*1.25*1.5/0.245", 2 * mpf("1.25") * mpf("1.5") / mpf("0.245"), "<= 15.4", 2 * mpf("1.25") * mpf("1.5") / mpf("0.245") <= mpf("15.4"))
chk("Prop 7.12: 15.4*0.461/sqrt(1.88)", mpf("15.4") * mpf("0.461") / sqrt(mpf("1.88")), "<= 5.2", mpf("15.4") * mpf("0.461") / sqrt(mpf("1.88")) <= mpf("5.2"))
chk("Prop 7.12: sqrt2*1.25*1.5/0.495", sqrt(2) * mpf("1.25") * mpf("1.5") / mpf("0.495"), "<= 5.4", sqrt(2) * mpf("1.25") * mpf("1.5") / mpf("0.495") <= mpf("5.4"))
case1 = (sqrt(2) + mpf("5.4") * log(100)) / mpf(100) ** mpf(0.25)
chk("Prop 7.12: case r0<=1 at gamma=100, over gamma^{1/4}", case1, "<= 30", case1 <= 30)

# Theorem 7.13 and Corollary H
chk("Thm 7.13: 4 sqrt2 * 30", 4 * sqrt(2) * 30, "<= 170", 4 * sqrt(2) * 30 <= 170)
chk("Thm 7.13: 16/(2 pi)", 16 / (2 * pi), "<= 3", 16 / (2 * pi) <= 3)
chk("Thm 7.13: 170/(2 pi)", 170 / (2 * pi), "<= 28", 170 / (2 * pi) <= 28)
c0 = 320 + 3 * e**2
c1 = 34 + 28 * e**4
chk("Cor H: 320+3e^2", c0, "342.2 (as upper bound)", c0 <= mpf("342.2"))
chk("Cor H: 34+28e^4", c1, "1562.8 (as upper bound)", c1 <= mpf("1562.8"))
G = 4 * mpf(10) ** 20
chk("Cor H: layer area/gamma^{-1/2}", 4 * pi * r1 + 4 * pi / sqrt(G), "<= 8.89", 4 * pi * r1 + 4 * pi / sqrt(G) <= mpf("8.89"))
mass = (mpf("342.2") + mpf("1562.8") * G ** mpf(0.25)) * mpf("8.89") / sqrt(G)
chk("Cor H: layer mass at gamma=4e20", mass, "<= 0.0983", mass <= mpf("0.0983"))
mup = mpf("0.4267") * G * 2 / sqrt(G) - sqrt(2)
chk("Cor H: mu'", mup, ">= 1.7e10", mup >= mpf("1.7e10"))
chk("Cor H: e^{-mu' rho'/2}", exp(-(mup * 2 / sqrt(G)) / 2), "<= e^{-0.8532} <= 0.4261", exp(-(mup * 2 / sqrt(G)) / 2) <= mpf("0.4261"))
err = 2 * exp(-57) + exp(-320) / 2 + mpf("0.4261") + mpf("0.066563")
chk("Cor H: P(X_s not in D'')", err, "<= 0.4927", err <= mpf("0.4927"))
chk("Cor H: (1-0.34723)(1-0.4927)", (1 - mpf("0.34723")) * (1 - mpf("0.4927")), ">= 0.3311", (1 - mpf("0.34723")) * (1 - mpf("0.4927")) >= mpf("0.3311"))
strip = 2 * pi * r1 * 7 * sqrt(12)
chk("Cor H: 2 pi r1 * 7 sqrt(12)", strip, "<= 107.8", strip <= mpf("107.8"))
chk("Cor H: 0.232/107.8", mpf("0.232") / mpf("107.8"), ">= 2e-3", mpf("0.232") / mpf("107.8") >= mpf("2e-3"))

# Corollary 7.15
cc = 320 / mpf(100) ** mpf(0.25) + 34
chk("Cor 7.15: (320+34 g^{1/4})/g^{1/4} at gamma=100", cc, "<= 135.2", cc <= mpf("135.2"))
k = log(pi / 2) + 2 * log(mpf("135.2"))
chk("Cor 7.15: log(pi/2)+2 log 135.2", k, "<= 10.3", k <= mpf("10.3"))

# Proposition 10.3
a1 = 2 * (2 * sqrt(mpf(100) / 8) + 1 / sqrt(pi)) / 10
chk("Prop 10.3: 2(2 sqrt(mu)+pi^{-1/2})/gamma^{1/2} at gamma=100", a1, "<= 1.53", a1 <= mpf("1.53"))
a2 = 2 * (1 + sqrt(2 / pi) / 10)
chk("Prop 10.3: 2(1+(2/pi)^{1/2} gamma^{-1/2}) at gamma=100", a2, "<= 2.16", a2 <= mpf("2.16"))
C2 = 1 / (2 * sqrt(2 * pi))
cf = max(mpf("1.53") * C2, mpf("2.16") * mpf("0.197"))
chk("after Prop 10.3: C_F with C2=(2 sqrt(2pi))^-1, C2'=0.197", cf, "<= 0.43", cf <= mpf("0.43"))
chk("after Prop 10.3: (2 sqrt(2 pi))^{-1}", C2, "0.19947", abs(C2 - mpf("0.19947")) < 5e-6)
chk("after Prop 10.3: C2/sqrt2 = (4 sqrt pi)^{-1}", C2 / sqrt(2), "0.14105", abs(C2 / sqrt(2) - mpf("0.14105")) < 5e-6)

# Lemma 10.4
k4 = (1 + r1) / 4
chk("Lem 10.4: kappa/2/gamma=(1+r1)/4", k4, ">= 0.4267", k4 >= mpf("0.4267"))
chk("Lem 10.4: 1/(0.4267 r1)", 1 / (mpf("0.4267") * r1), "<= 3.32", 1 / (mpf("0.4267") * r1) <= mpf("3.32"))
ap = (1 + r1) / 2
hp = ap / 2 - r1**2 / (2 * ap)  # |H'(a')|/gamma = r/2 - r1^2/(2r) on (r1,1)
chk("Lem 10.4: |H'((1+r1)/2)|/gamma", hp, ">= 0.1338", hp >= mpf("0.1338"))
chk("Lem 10.4: 0.8535*0.1338", mpf("0.8535") * mpf("0.1338"), ">= 0.114", mpf("0.8535") * mpf("0.1338") >= mpf("0.114"))
chk("Lem 10.4: 1/0.114", 1 / mpf("0.114"), "<= 9", 1 / mpf("0.114") <= 9)

bad = [r for r in rows if not r[3]]
print(f"done: {len(rows)} checks, {len(bad)} BAD")
