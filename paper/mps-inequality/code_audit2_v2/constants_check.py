"""Paper audit 2 (version 2): independent recomputation of every constant and printed decimal of Section 6.

Written from the formulas in main.tex (Lemma 6.4, Lemma 6.6, Proposition 6.7, proofs of Theorems A-D),
not from the project's scripts.  Usage: nice -n 10 timeout 600 python3 constants_check.py > constants_check.txt
"""
import mpmath as mp
import numpy as np
from scipy.optimize import minimize

mp.mp.dps = 40
pi = mp.pi
kappa = 1 / (1 - mp.sqrt(2) ** -1)


def E(eta):
    return 1 / (1 - mp.e ** (-eta))


def rho0(eta, eps):
    return 4 * kappa * eta + 2 * mp.sqrt(2) * eps


def Lup(eps):
    return (1 / eps ** 2 + 2 * mp.log(1 / eps) + mp.mpf("2.47")) / pi


def Ldown(eta, eps):
    return mp.mpf("0.8420") + 2 * kappa * (kappa * eta + eps / mp.sqrt(2))


def CB(eta, eps):
    return (E(eta) + 2 * Lup(eps)) / (1 - rho0(eta, eps))


def CC(eta):
    return (E(eta) + 2 * Ldown(eta, 0)) / (1 - rho0(eta, 0))


def CD(eta, eps):
    return (E(eta) + 2 * (Lup(eps) + Ldown(eta, eps))) / (1 - rho0(eta, eps))


def show(name, val, claim=None):
    s = f"  {name:58s} = {mp.nstr(val, 12)}"
    if claim is not None:
        s += f"   (paper: {claim})"
    print(s)


print("kappa = 2+sqrt2 check:", mp.nstr(kappa - (2 + mp.sqrt(2)), 5))
print("\nTheorem B (eta, eps) = (0.0171, 0.122)")
eta, eps = mp.mpf("0.0171"), mp.mpf("0.122")
show("E_eta", E(eta), "58.98...")
show("rho_0 = 4 kappa eta + 2 sqrt2 eps", rho0(eta, eps), "0.5786...")
show("L_up(eps)", Lup(eps), "23.51...")
show("C_B", CB(eta, eps), "251.552...; used as <= 251.553 and 251.6")

print("\nTheorem C (eta, eps) = (0.0335, 0)")
eta = mp.mpf("0.0335")
show("E_eta", E(eta), "30.35...")
show("rho_0 = 4 kappa eta", rho0(eta, 0), "0.4575...")
show("L_down(eta, 0) = 0.8420 + 2 kappa^2 eta", Ldown(eta, 0), "1.6230...")
show("C_C", CC(eta), "61.9352...; used as <= 61.936 and 61.94")

print("\nTheorem D (eta, eps) = (0.0167, 0.1201)")
eta, eps = mp.mpf("0.0167"), mp.mpf("0.1201")
show("E_eta", E(eta), "60.38...")
show("rho_0", rho0(eta, eps), "0.5677...")
show("L_up(eps)", Lup(eps), "24.203...")
show("L_down(eta, eps)", Ldown(eta, eps), "1.811...")
show("L = L_up + L_down", Lup(eps) + Ldown(eta, eps), "26.014...")
show("C_D", CD(eta, eps), "260.068...; stated 260.1")

print("\nTheorem A")
cb, cc = CB(mp.mpf("0.0171"), mp.mpf("0.122")), CC(mp.mpf("0.0335"))
show("C_B + C_C (exact at the stated parameters)", cb + cc, "<= 251.553 + 61.936 = 313.489 <= 313.5")
print("  251.553 + 61.936 =", 251.553 + 61.936, "; checks: C_B<=251.553:", cb <= mp.mpf("251.553"),
      " C_C<=61.936:", cc <= mp.mpf("61.936"), " C_C<=61.94:", cc <= mp.mpf("61.94"),
      " C_B<=251.6:", cb <= mp.mpf("251.6"), " C_D<=260.1:", CD(mp.mpf("0.0167"), mp.mpf("0.1201")) <= mp.mpf("260.1"))

print("\nUnconstrained minima (scipy Nelder-Mead from the stated parameters, then evaluated in mpmath)")
fB = lambda x: float(CB(mp.mpf(x[0]), mp.mpf(x[1]))) if x[0] > 0 and x[1] > 0 and float(rho0(x[0], x[1])) < 1 else 1e9
fC = lambda x: float(CC(mp.mpf(x[0]))) if x[0] > 0 and float(rho0(x[0], 0)) < 1 else 1e9
fD = lambda x: float(CD(mp.mpf(x[0]), mp.mpf(x[1]))) if x[0] > 0 and x[1] > 0 and float(rho0(x[0], x[1])) < 1 else 1e9
for name, f, x0 in (("C_B", fB, [0.0171, 0.122]), ("C_C", fC, [0.0335]), ("C_D", fD, [0.0167, 0.1201])):
    r = minimize(f, x0, method="Nelder-Mead", options=dict(xatol=1e-9, fatol=1e-12, maxiter=4000))
    print(f"  min {name} = {r.fun:.6f} at {np.round(r.x, 6)}")
print("  so the parameters of the proofs are optimal to the digits shown (C_C cannot be rounded to 61.9)")

print("\nElementary constants")
show("E_1(1/2)", mp.e1(mp.mpf(1) / 2), "0.5597... <= 0.56")
I = mp.quad(lambda y: mp.log(1 + 1 / y), [0, mp.mpf(1) / 2])
show("int_0^{1/2} log(1+1/y) dy", I, "log(3/2) + (1/2) log 3 < 0.955")
show("log(3/2) + (1/2) log 3", mp.log(1.5) + mp.log(3) / 2)
show("0.56 + 2*0.955", mp.mpf("0.56") + 2 * mp.mpf("0.955"), "2.47")
show("(1 + pi^2/6)/pi", (1 + pi ** 2 / 6) / pi, "0.84190... < 0.8420")
show("Li_2(1) via int_0^1 -log(1-v)/v dv", mp.quad(lambda v: -mp.log(1 - v) / v, [0, 1]), "pi^2/6")
show("int_0^inf log(1+1/u)/(1+u) du", mp.quad(lambda u: mp.log(1 + 1 / u) / (1 + u), [0, 1, mp.inf]), "pi^2/6")
show("2 kappa^2", 2 * kappa ** 2, "23.31...")
show("sqrt2 kappa", mp.sqrt(2) * kappa, "4.83...")
show("H_N > 130.05 k  <=>  1/(260.1k) > 1/(2 H_N): 260.1/2", mp.mpf("260.1") / 2, "130.05")

print("\nRemark 6.11 and Remark 6.9 decimals")
show("eps^-2 + 2 log(1/eps) + 2.47 at eps = 0.12", 1 / mp.mpf("0.12") ** 2 + 2 * mp.log(1 / mp.mpf("0.12")) + mp.mpf("2.47"), "76.16")
show("E_eta at eta = 0.03", E(mp.mpf("0.03")), "33.84")
show("4 kappa eta + 2 sqrt2 eps at (0.03, 0.25)", rho0(mp.mpf("0.03"), mp.mpf("0.25")), "1.117")
show("L_up(0.25)", Lup(mp.mpf("0.25")), "6.762")
show("L_up(0.122)", Lup(mp.mpf("0.122")), "23.51")
show("E_eta at eta = 0.0171", E(mp.mpf("0.0171")), "58.98")
show("L_down(0.0335, 0)", Ldown(mp.mpf("0.0335"), 0), "1.623")
H = lambda n: mp.harmonic(n)
show("(H_500/500 + pi^2/6)/pi", (H(500) / 500 + pi ** 2 / 6) / pi, "0.528")
show("(H_10^4/10^4 + pi^2/6)/pi", (H(10 ** 4) / 10 ** 4 + pi ** 2 / 6) / pi, "0.5239")
show("(1/pi) 1.157 log 8", mp.mpf("1.157") * mp.log(8) / pi, "0.766")
show("(1/pi) 1.1569 log 8", mp.mpf("1.1569") * mp.log(8) / pi)

print("\nRemark 6.10 (blind reconstruction constants as quoted)")
print("  916.80 + 90.46 =", 916.80 + 90.46, "-> 1/1008;  2*958 =", 2 * 958)
