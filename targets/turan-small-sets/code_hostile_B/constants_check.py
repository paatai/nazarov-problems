"""Hostile audit B: independent re-computation of every numerical constant in constructor_B.md.

Run: nice -n 10 timeout 600 python3 constants_check.py
Each check prints the computed value, the claimed value, and PASS/FAIL.
"""
import math
import numpy as np
from scipy import integrate

ok_all = True


def check(name, value, claim, rel="<="):
    global ok_all
    good = value <= claim if rel == "<=" else value >= claim
    ok_all &= good
    print(f"{'PASS' if good else 'FAIL'}  {name}: computed {value:.6g} {rel} claimed {claim:.6g}")


# ---------------------------------------------------------------- Lemma G (exact)
# X ~ CN(0,1), Y = alpha X + V, V ~ CN(0, s2) independent, |alpha|^2 + s2 = B^2 >= 1 (K = 1, ||a|| = 1).
# R = V/X has density s2 / (pi (s2 + |r|^2)^2).  Failure = |alpha + R| < c0 = 0.1.
c0 = 0.1


def fail_exact(B, rho):
    a = math.sqrt(rho) * B
    s2 = (1 - rho) * B * B
    if s2 == 0:
        return 1.0 if a < c0 else 0.0

    def dens_polar(r, phi):
        x = -a + r * math.cos(phi)
        y = r * math.sin(phi)
        return s2 / (math.pi * (s2 + x * x + y * y) ** 2) * r

    val, _ = integrate.dblquad(lambda r, phi: dens_polar(r, phi), 0, 2 * math.pi, 0, c0, epsabs=1e-12, epsrel=1e-10)
    return val


worst = (0, None)
for B in [1.0, 1.01, 1.1, 1.5, 2, 4, 10]:
    for rho in np.linspace(0, 1, 41):
        p = fail_exact(B, rho)
        if p > worst[0]:
            worst = (p, (B, rho))
print(f"Lemma G exact worst failure probability on grid: {worst[0]:.6f} at (B, rho) = {worst[1]}; closed form at rho=0,B=1: {0.01/1.01:.6f}")
check("Lemma G failure prob (exact, grid max)", worst[0], 0.02)
c = math.sqrt(2) / 10
check("Lemma G case 2 bound c^2/(e(1-2c)^2)", c * c / (math.e * (1 - 2 * c) ** 2), 0.0144)

# ---------------------------------------------------------------- Theorem VW, Step 1 (W = 12, eta = 1)
W, eta = 12.0, 1.0
Ncoef_b = W / math.pi                          # N <= a + (12/pi) b
Sig_a, Sig_b = 1 / W ** 2, 2 / (math.pi * W)   # Sigma_12 <= a/144 + b/(6 pi)
check("N coefficient of b (3.8197)", Ncoef_b, 3.8197 + 1e-4)
check("Sigma_12 coeff a (0.006945)", Sig_a, 0.006945)
check("Sigma_12 coeff b (0.05306)", Sig_b, 0.05306)
# |Re beta| <= sqrt(pi (2a + 3.82 b) * 0.05306 (a+b)) <= 0.798 (a+b): worst ratio over a,b >= 0
worst_re = 0
for th in np.linspace(0, math.pi / 2, 2001):
    a_, b_ = math.cos(th), math.sin(th)
    val = math.sqrt(math.pi * (2 * a_ + Ncoef_b * b_) * (Sig_a * a_ + Sig_b * b_)) / (a_ + b_)
    worst_re = max(worst_re, val)
check("|Re beta| <= 0.798 (a+b) (exact Sigma used)", worst_re, 0.798)
Im_a = 1.5 * math.pi + (eta / (2 * (1 - eta / W))) * Sig_a
Im_b = 1 + (math.pi / 2) * Ncoef_b + (eta / (2 * (1 - eta / W))) * Sig_b
check("|Im beta| coeff a (4.717)", Im_a, 4.717)
check("|Im beta| coeff b (7.029)", Im_b, 7.029)
beta_a, beta_b = 0.798 + 4.717, 0.798 + 7.029
check("Bernstein-Walsh base 12+sqrt(145) <= 25", 12 + math.sqrt(145), 25)
g1a = 6.5 * beta_a + math.log(25) * 1 + 78 * Sig_a
g1b = 6 + 6.5 * beta_b + math.log(25) * Ncoef_b + 78 * Sig_b
check("gamma_1 coeff of (s-1) (39.7)", g1a, 39.7)
check("gamma_1 coeff of Lambda (73.4)", g1b, 73.4)

# ---------------------------------------------------------------- Steps 2-5
AN = 316.0
Gam_a = 39.7 + math.log(2 * AN)
check("Gamma coeff of (s-1) (46.2)", Gam_a, 46.2)
check("Gamma constant 0.5 log 2 (0.35)", 0.5 * math.log(2), 0.35)
gE = 0.5772156649
EN_const = (math.log(25 * math.sqrt(math.pi) / 2) + gE / 2) / math.log(2)
check("E N_u constant (4.89)", EN_const, 4.89)
check("E N_u Gamma coefficient (1.443)", 1 / math.log(2), 1.443)
avg = 1 + math.log(8)
check("rearrangement average (1+log 8) <= 3.08", avg, 3.08)
harn = max(2 * R / (R - 1) ** 2 for R in np.linspace(1.75, 2, 1001))
check("Harnack 2R/(R-1)^2 on [7/4,2] (6.23)", harn, 6.23)
check("3.1 + log 2 <= 3.8", 3.1 + math.log(2), 3.8)
inner_G = 1 + 3.8 * (1 / math.log(2))
inner_c = math.log(9 * math.sqrt(math.pi) / 2) + gE / 2 + 3.8 * EN_const
check("E K0 Gamma coefficient (41)", 6.23 * inner_G, 41)
check("E K0 constant (132)", 6.23 * inner_c, 132)

# ---------------------------------------------------------------- final count at theta = 1/4
C_H = (math.pi ** 2 / 8) / 0.915965594177219   # Davis' sharp weak (1,1) constant (H normalised by 1/pi)
C_W = 2 * math.pi * (1 + C_H)
print(f"Davis constant C_H = {C_H:.5f}, C_W = 2 pi (1 + C_H) = {C_W:.4f}")
th = 0.25
gco = ((20 * C_W / th + 2) * (1 / math.log(2)) + (20 / th) * 41) / 0.98
cco = ((20 * C_W / th + 2) * 4.89 + (20 / th) * 132) / 0.98
check("count Gamma coefficient (5.1e3)", gco, 5.1e3)
check("count constant (1.7e4)", cco, 1.7e4)
# implied C_V with count <= 4 C_V (s + Lambda + 1) at theta = 1/4
CV = max(gco * 46.2 + (cco + gco * 0.35), gco * 73.4) / 4
print(f"implied C_V (theta=1/4, count <= C_V (s+Lam+1)/theta) ~ {CV:.3e}; D_1 = 128 pi C_V (s+Lam+1) ~ {128*math.pi*CV:.3e} (s+Lam+1)")

# ---------------------------------------------------------------- Theorem G constants
beta_fac = math.exp(1 / 16) / 16
check("Theorem G: e^{1/16}/16 <= 0.0666", beta_fac, 0.0666)
low = math.sqrt(0.8) - math.sqrt(8 / 15) * 0.0666
check("Theorem G: sqrt(0.8) - sqrt(8/15)*0.0666 >= 0.845", low, 0.845, rel=">=")
check("Theorem G: 0.845^2 e^{-1/8} >= 0.63", 0.845 ** 2 * math.exp(-1 / 8), 0.63, rel=">=")
check("Theorem G: sqrt(0.63/4) >= 0.39", math.sqrt(0.63 / 4), 0.39, rel=">=")
check("Theorem G: 1/0.39 <= 2.6", 1 / 0.39, 2.6)
check("Theorem G: irregular measure 16*15pi/3840pi <= 1/16", 16 * 15 / 3840, 1 / 16)
check("Theorem G: MV boundary+integral (1/3 + 1/5) = 8/15", 1 / 3 + 1 / 5, 8 / 15 + 1e-15)

# ---------------------------------------------------------------- Theorem P constants
check("Theorem P: irregular measure 4*2pi/(128 pi) <= 1/16", 4 * 2 / 128, 1 / 16)
print("ALL PASS" if ok_all else "SOME CHECK FAILED")
