"""Hostile audit B: independent recomputation of the constants in constructor_B.md.

Exact rationals where possible; mpmath (50 digits) for logarithms.
Run: nice -n 10 timeout 600 python3 constants_check.py > constants_check_output.txt
"""
from fractions import Fraction as Fr
import math
import mpmath as mp

mp.mp.dps = 50
out = []
def chk(name, ok, val=""):
    out.append(f"[{'OK' if ok else 'FAIL'}] {name}  {val}")

# Lemma B.2 constant: C <= 2*(65/63)*(64/63)*(1+L^2) for beta_1 <= 1/64
C0 = Fr(2) * Fr(65, 63) * Fr(64, 63)
chk("2*(65/63)*(64/63) == 8320/3969", C0 == Fr(8320, 3969), f"= {C0} = {float(C0):.6f}")
chk("8320/3969 < 2.1", C0 < Fr(21, 10))
# 63^2 (1+Lam^2) <= 65^2 (1+L^2) with Lam <= (64L+1)/63  <=>  129L^2 - 128L + 255 > 0 for all L
disc = 128**2 - 4 * 129 * 255
chk("discriminant of 129L^2-128L+255 < 0", disc < 0, f"disc = {disc}")
# expansion: 65^2(1+L^2) - [63^2 + (64L+1)^2] = 129L^2 - 128L + 255
for L in [0, Fr(1, 3), 1, 3, 10, 1000]:
    L = Fr(L)
    lhs = 63**2 + (64 * L + 1) ** 2
    rhs = 65**2 * (1 + L**2)
    assert rhs - lhs == 129 * L**2 - 128 * L + 255
chk("expansion identity 65^2(1+L^2)-63^2-(64L+1)^2 = 129L^2-128L+255 (spot check)", True)
# Lambda <= (64L+1)/63 when beta_1 <= 1/64: (L+b)/(1-b) increasing in b
b = Fr(1, 64)
chk("(L+1/64)/(1-1/64) == (64L+1)/63 (L=7/3)", (Fr(7, 3) + b) / (1 - b) == (64 * Fr(7, 3) + 1) / 63)

# Theorem F: theta = C*beta <= 8320/(3969*68) < 1/32 ; minimal integer N
theta = C0 / 68
chk("theta = 8320/(3969*68) < 1/32", theta < Fr(1, 32), f"= {float(theta):.6f} vs 0.03125")
N = 1
while C0 / N > Fr(1, 32):
    N += 1
chk("minimal integer N with 8320/(3969 N) <= 1/32 is 68", N == 68, f"N = {N}; exact threshold = {float(C0*32):.4f}")
# beta_1 = beta*sqrt(1+L^2) <= 1/(68 sqrt(1+L^2)) <= 1/68 < 1/64
chk("1/68 < 1/64", Fr(1, 68) < Fr(1, 64))
# beta(1+Lambda) <= 64(1+L)/(63*68(1+L^2)) <= 64*sqrt(2)/(63*68) < 1
chk("64*sqrt2/(63*68) < 1", 64 * math.sqrt(2) / (63 * 68) < 1, f"= {64*math.sqrt(2)/(63*68):.5f}")
mx = max((1 + L) / (1 + L * L) for L in [i / 10000 for i in range(0, 200001)])
chk("max_L (1+L)/(1+L^2) <= sqrt2 (grid)", mx <= math.sqrt(2), f"max = {mx:.6f} (exact (1+sqrt2)/2 = {(1+math.sqrt(2))/2:.6f})")

# c_F = 15.96 * 8320/3969 < 33.46 <= 34
cF = Fr(1596, 100) * C0
chk("c_F = 15.96*8320/3969 < 33.46", cF < Fr(3346, 100), f"= {float(cF):.5f}")

# kappa(a) on [0, 4/33]
def kappa(a):
    a = mp.mpf(a)
    return mp.log((2 + a) / (1 - a)) / mp.log((4 - a) / (2 + a))
chk("95/58 == 1/2 + 33/29", Fr(95, 58) == Fr(1, 2) + Fr(33, 29))
chk("97/128 == 33/128 + 1/2", Fr(97, 128) == Fr(33, 128) + Fr(1, 2))
den_lb = mp.log(2) - mp.mpf(97) / 128 * mp.mpf(4) / 33
chk("log2 - (97/128)(4/33) >= 0.6012", den_lb >= mp.mpf("0.6012"), f"= {mp.nstr(den_lb, 10)}")
ratio_bound = (mp.mpf(95) / 58 + mp.mpf(97) / 128) / mp.mpf("0.6012")
chk("(95/58+97/128)/0.6012 < 3.99", ratio_bound < mp.mpf("3.99"), f"= {mp.nstr(ratio_bound, 8)}")
# direct check of the two log inequalities and of kappa(a) <= 1+3.99a on a fine grid
worst = mp.mpf(0); worst_a = None; ok_num = True; ok_den = True
n = 20000
for i in range(1, n + 1):
    a = mp.mpf(4) / 33 * i / n
    if mp.log((2 + a) / (1 - a)) > mp.log(2) + mp.mpf(95) / 58 * a:
        ok_num = False
    if mp.log((4 - a) / (2 + a)) < mp.log(2) - mp.mpf(97) / 128 * a:
        ok_den = False
    r = (kappa(a) - 1) / a
    if r > worst:
        worst, worst_a = r, a
chk("log((2+a)/(1-a)) <= log2 + (95/58)a on grid", ok_num)
chk("log((4-a)/(2+a)) >= log2 - (97/128)a on grid", ok_den)
chk("sup (kappa(a)-1)/a on (0,4/33] < 3.99 (grid)", worst < mp.mpf("3.99"), f"sup ~ {mp.nstr(worst, 6)} at a = {mp.nstr(worst_a, 6)}")
lim0 = mp.diff(kappa, mp.mpf("1e-30"))
chk("kappa'(0+) = (9/4)/log2 (limit of the ratio at 0)", abs(lim0 - mp.mpf(9) / 4 / mp.log(2)) < mp.mpf("1e-10"),
    f"= {mp.nstr(lim0, 8)} vs {mp.nstr(mp.mpf(9)/4/mp.log(2), 8)}")
chk("4*theta/(1+theta) <= 4/33 iff theta <= 1/32 (at theta=1/32 equality)", Fr(4, 32) / (1 + Fr(1, 32)) == Fr(4, 33))
chk("3.99*4 = 15.96", Fr(399, 100) * 4 == Fr(1596, 100))

# Cor F.1, F.2 constants
L2 = mp.log(2)
chk("c_F/log2 < 48.3 < 49", mp.mpf(float(cF)) / L2 < mp.mpf("48.3"), f"= {mp.nstr(mp.mpf(float(cF))/L2, 6)}")
chk("3.99*2/log2 < 11.6 < 12", mp.mpf("7.98") / L2 < mp.mpf("11.6"), f"= {mp.nstr(mp.mpf('7.98')/L2, 6)}")
chk("15.96/log2 < 23.1", mp.mpf("15.96") / L2 < mp.mpf("23.1"), f"= {mp.nstr(mp.mpf('15.96')/L2, 6)}")
chk("4*8320/3969 <= 8.4  (eq. (4))", 4 * C0 <= Fr(84, 10), f"= {float(4*C0):.5f}")
# F.2 => F.1 needs eps <= 4/33, i.e. 4*C*beta <= 4/33, i.e. beta <= 1/(33*C0*(1+L^2))
thr = 1 / (33 * C0)
chk("F.2=>F.1 threshold: beta <= 1/(33*8320/3969 (1+L^2)) = 1/(69.17(1+L^2)) is STRICTLY below beta_0 = 1/(68(1+L^2))",
    thr < Fr(1, 68), f"1/thr = {float(1/thr):.4f}")
chk("e_F(4 rho0) <= 1/32 gives eps <= 4/32 = 1/8, which EXCEEDS 4/33 (so 'in particular this holds' is not justified)",
    Fr(4, 32) > Fr(4, 33))
# 12 * 8.4 = 100.8 (the 'worse constant' in F.2 => F.1)
chk("12*8.4 = 100.8 > 49 (F.2 gives F.1 with a worse constant)", Fr(12) * Fr(84, 10) > 49, f"= {float(Fr(12)*Fr(84,10))}")

# Lemma K geometry
okK = True
for i in range(0, 100001):
    L = i / 1000.0
    I = math.ceil(math.log2(10 * L + 46))
    K = 2**I
    rho1 = 2 ** (I - 1) - 2
    if not (rho1 >= 5 * L + 21 - 1e-12 and rho1 >= max(5 * L + 11, 21) and K > 20
            and math.sqrt(25 + (5 * L + 6) ** 2) <= 5 * L + 11 + 1e-12
            and 5 + 5 * L + 5.5 < 5 * L + 11 and 2 ** (I - 1) < K):
        okK = False
        break
chk("Lemma K: rho_1 >= 5L+21 >= max(K_1,21), |U_0| within B(0,K_1), K > 20 (L in [0,100])", okK)
# Theorem G admissibility: 17 c_1 s <= R/2 for c_1 <= 1/34, s <= R
chk("17/34 == 1/2", Fr(17, 34) == Fr(1, 2))

# Theorem F remark (1): L=0 gives 33.46 beta vs paper Prop 4.3 31.92 tau (= 7.98*4)
chk("Prop 4.3 constant 4*7.98 = 31.92", Fr(798, 100) * 4 == Fr(3192, 100))

print("\n".join(out))
print("\nFAILS:", sum(1 for s in out if s.startswith("[FAIL")))
