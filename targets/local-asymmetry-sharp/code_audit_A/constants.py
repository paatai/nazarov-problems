# Curated by Paata Ivanisvili
"""Hostile audit A: numerical values of every constant and radius that matters in constructor_A.md (evidence only)."""
from fractions import Fraction as Fr
from math import pi, sqrt, log, e
from scipy.special import jn_zeros

ok = True
def chk(name, cond, val=""):
    global ok
    ok &= bool(cond)
    print(("ok   " if cond else "FAIL ") + name, val)

# section 3
chk("(3.2) pi/3+1/2 < pi/2", pi/3+0.5 < pi/2, f"{pi/3+.5:.4f} < {pi/2:.4f}")
chk("Lemma 2: (1/pi)*(1/4)*2pi = 1/2", abs((1/pi)*(1/4)*(2*pi)-.5) < 1e-15)
# Lemma 4, step 1 (worst case gamma = pi/2)
g = pi/2
chk("Lemma 4: g/1600+1/(40 sqrt pi) < 0.016 < 1/(8 pi)", g/1600+1/(40*sqrt(pi)) < .016 < 1/(8*pi),
    f"{g/1600+1/(40*sqrt(pi)):.5f}, {1/(8*pi):.5f}")
chk("Lemma 4: m >= M/(16 pi) for all M >= 2 pi",
    all(max(1, int(M/(8*pi))) >= M/(16*pi) for M in [2*pi+0.01*k for k in range(200000)]))
# Lemma 5
chk("Lemma 5: Blaschke value 16/19", (Fr(1, 4)+Fr(3, 4))/(1+Fr(1, 4)*Fr(3, 4)) == Fr(16, 19))
chk("Lemma 5: 1/log(19/16) <= 6", 1/log(19/16) <= 6, f"{1/log(19/16):.3f}")
chk("Lemma 5: Harnack factors 2 and 5", (Fr(3, 8)+Fr(1, 8))/(Fr(3, 8)-Fr(1, 8)) == 2 and (Fr(3, 8)+Fr(1, 4))/(Fr(3, 8)-Fr(1, 4)) == 5)
chk("Lemma 5: 80+24 pi <= 160", 80+24*pi <= 160, f"{80+24*pi:.2f}")
# Lemma 7
chk("Lemma 7: 2*(1/8)*(32/31)*(31/30) = 4/15 <= 1/2", 2*Fr(1, 8)*Fr(32, 31)*Fr(31, 30) == Fr(8, 30) <= Fr(1, 2))
# (F4)
j = jn_zeros(0, 1)[0]
chk("(F4): 2 j^2/18 < 0.65", 2*j*j/18 < .65, f"{2*j*j/18:.4f}")
# section 6
chk("Step 1: q <= R1^2 <= 1/16 <= 1/8", Fr(1, 4)**2 <= Fr(1, 8))
# section 7
t = Fr(1, 2**11)
sa, sb = sqrt(2)/64, float(t)/sqrt(2)
chk("s_a/s_b = 2^6", abs(sa/sb-64) < 1e-9)
chk("q <= 2*sigma^2*lambda = 1/8", 2*Fr(1, 16) == Fr(1, 8))
chk("sqrt2*s_a = 1/32", abs(sqrt(2)*sa-1/32) < 1e-15)
chk("sqrt2*(3/5) < 1", sqrt(2)*.6 < 1)
chk("r_a = 1/32 <= r_0/2 for r_0 > 1/8", Fr(1, 32) <= Fr(1, 16))
chk("r_1-r_0 > 3/32", Fr(15, 64)-Fr(9, 64) == Fr(3, 32))
chk("n = 1536 = (3/4)/t", Fr(3, 4)/t == 1536)
chk("discs of radius 26t about z' stay in D", Fr(3, 4)+8*t+26*t < 1, float(Fr(3, 4)+34*t))
chk("Lemma 3 with R=24t: 24t <= 1-|x|", 24*t <= Fr(1, 4))
chk("26 t <= 1/64", 26*t <= Fr(1, 64), f"{float(26*t):.5f} <= {1/64:.5f}")
chk("(pi+1)/3 <= 3/2", (pi+1)/3 <= 1.5, f"{(pi+1)/3:.4f}")
chk("sqrt2*(3/4+8t) < 2", sqrt(2)*(0.75+8/2048) < 2, f"{sqrt(2)*(0.75+8/2048):.4f}")
chk("alpha = log(4/3)/log 18 in (0,1); radii 2/3 < 9 < 12", 0 < log(4/3)/log(18) < 1 and abs(12/(2/3)-18) < 1e-12)
chk("log(K/64) >= log(K)/7 for K >= 128", all(log(K/64) >= log(K)/7-1e-12 for K in range(128, 100000)))
chk("1+log 128 < 6", 1+log(128) < 6)
chk("floor(rho)-7 >= rho/2 for rho >= 16", all(int(r/100)-7 >= r/200 for r in range(1600, 200000)))
print("ALL OK" if ok else "SOMETHING FAILS")
