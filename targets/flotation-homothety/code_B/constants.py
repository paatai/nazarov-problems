"""Explicit constants of constructor_B.md, Section 6-10 (exact arithmetic where possible).

Standing assumptions: ||f||_{C^4} <= eta0 = 1/10, s in [0,1], h_s = 1 + s f, lam in (0, lam0], lam0 = 1/5,
|u| <= u0 = 11/50.  a_j = ||f||_{C^j}.
"""
from fractions import Fraction as Fr
import math

eta0 = Fr(1, 10)
lam0 = Fr(1, 5)
rho_m, rho_p = 1 - eta0, 1 + eta0          # bounds for h_s and r_s = h_s + h_s''
u0 = lam0 * rho_p                           # 11/50
sig0_exact = (rho_m - u0) / rho_p           # lower bound for sin(beta_+ - theta), |u| <= u0
sig0 = Fr(3, 5)
assert sig0 <= sig0_exact
sig_star = rho_m / rho_p                    # lower bound for sin(psi - theta) (u = 0)
kap = eta0                                  # bound for |s r_f'|, |s r_f''|, |h_s'| (s in [0,1])
Qm = rho_m * sig0 ** 3                      # lower bound for Q = r_s(beta) sin^3

c1 = 1 / (rho_m * sig0)                     # |beta_s| <= c1 a1
c2 = c1 ** 2 * ((rho_p + kap) * c1 + 2)     # |beta_ss| <= c2 a1 a2
c3 = 1 + kap * c1                           # |P_s| <= c3 a2
c4 = 2 * c1 + kap * c1 ** 2 + kap * c2      # |P_ss| <= c4 a3^2
c5 = c1 ** 2 + c2                           # |S_ss| <= c5 a2^2
c6 = c3 + 3 * rho_p * c1                    # |Q_s| <= c6 a2
c7 = c4 + 6 * c3 * c1 + 6 * rho_p * c1 ** 2 + 3 * rho_p * c5   # |Q_ss| <= c7 a3^2
Xi0 = 1 / Qm                                # |Xi| <= Xi0
Xi1 = c6 / Qm ** 2                          # |Xi_s| <= Xi1 a2
Xi2 = c7 / Qm ** 2 + 2 * c6 ** 2 / Qm ** 3  # |Xi_ss| <= Xi2 a3^2
c8 = 2 * c1                                 # |beta_theta - 1| <= c8 a2   (s = 1)
c9 = ((1 + c8 * eta0) + 3 * rho_p * c8) / Qm ** 2   # |Xi_theta| <= c9 a3  (s = 1)

cot0 = math.sqrt(1 - sig0 ** 2) / sig0      # |d_u b| = |cot| <= 4/3
cPhi = lam0 / 2 * 2 * cot0 + 2 / sig0 + rho_p / 2 * 2 / (rho_m * sig0 ** 3)   # |d_s^2 Phi_lam| <= cPhi a1^2
cE = (2 * rho_p * 2 * Xi0 + 4 * (rho_p ** 2 / 2) * 2 * Xi1 + (rho_p ** 3 / 3) * 2 * Xi2) / 4  # |d_s^2 E| <= cE a3^2
cEp = (rho_p ** 2 * 2 * Xi0 + (rho_p ** 3 / 3) * 2 * c9) / 4      # |d_theta E| <= cEp a3
cpsi0 = 1 / (rho_m * sig_star)              # |psi_h - psi_0| <= cpsi0 a1
cpsi1 = 2 / (rho_m * sig_star)              # |1 - psi_h'| <= cpsi1 a2
psimin = rho_m / rho_p                      # psi_h' >= psimin

c0 = math.sqrt(3) / 2 - 1 / 3               # m_k >= c0 for k = 0 mod 4, k != 0, lam <= 1/2
cm = 16 / math.pi ** 2                      # m_k >= cm lam^2 for k = 2 mod 4, |k| >= 6, lam <= 1/2

stepA = float(cPhi) / 2 / c0                # |f_k| <= stepA a1^2, k = 0 mod 4
G_L1 = float(1 / psimin) * (math.pi / 2) * float(cEp) * math.pi * float(cpsi1)   # ||G||_{L^1(0,pi)} <= G_L1 a3^2
stepB_rhs = G_L1 / math.pi + float(cEp * cpsi0) + float(cE)
stepB = stepB_rhs / (2 * cm)                # |f_k| <= stepB a3^2, k = 2 mod 4
Call = max(stepA, stepB)
M = 9
Cint = 8 * (2 + Fr(1, M - 4))               # ||f||_{C^3} <= Cint a^{1-4/M} Gamma^{4/M}
Gamma0 = 1 / (float(Cint) ** 2 * Call)

rows = [("sigma0 (exact lower bound)", sig0_exact), ("sigma0 used", sig0), ("sigma_*", sig_star), ("Q_-", Qm),
        ("c1", c1), ("c2", c2), ("c3", c3), ("c4", c4), ("c5", c5), ("c6", c6), ("c7", c7),
        ("Xi0", Xi0), ("Xi1", Xi1), ("Xi2", Xi2), ("c8", c8), ("c9", c9),
        ("cot bound", cot0), ("cPhi", cPhi), ("cE", cE), ("cE'", cEp), ("cpsi0", cpsi0), ("cpsi1", cpsi1),
        ("psi' min", psimin), ("c0 (k=0 mod 4)", c0), ("cm (k=2 mod 4)", cm),
        ("Step A constant", stepA), ("||G||_L1 constant", G_L1), ("Step B rhs constant", stepB_rhs),
        ("Step B constant", stepB), ("C_all", Call), ("C_int (M=9)", Cint), ("Gamma0 = 1/(C_int^2 C_all)", Gamma0)]
for name, val in rows:
    print(f"{name:28s} = {float(val):.6g}" + (f"   (exact {val})" if isinstance(val, Fr) and val.denominator < 10 ** 6 else ""))
