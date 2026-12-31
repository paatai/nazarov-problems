# Curated by Paata Ivanisvili
"""Exponent bookkeeping for 7.6-7.9.  Every quantity is K^e; an inequality 'A << B' is recorded as e(A) <= e(B) - margin
(margin 1 absorbs absolute constants and factors 1/2, 1/100 ..., because K is large).
Logarithmic factors (log Lambda, log T, log K) and M (= K^{1/2}) are listed separately."""
c1, c2, c3, c4, c5, c6 = 310, 3600, 7300, 7400, 95000, 950100
phi, nu, eta, m0 = -50, -50, -20, 44
Y0, LL1, D1, m, Lam, T = c1, c2, c3, c4, c5, c6          # LL1 = Lambda*L_1
L1 = LL1 - Lam
xd = Y0 - Lam
epsA = Y0 - LL1
epsA1 = epsA + Y0 - 2 * phi
w0 = 10 - Lam / 2
varpi2 = 60 + m - Lam
eps = 70 + m - Lam
beta0 = -2 * c2
Delta = T - 60
checks = []


def lt(name, a, b, margin=1):
    checks.append((name, a, b, b - a >= margin))


# Lemma 22
lt("Z1 area: M K Lam^2/w0^2/Lam", 0.5 + 1 - 20, 0)
lt("Z2 area m0 phi", m0 + phi, 0)
lt("Z3 area m0 nu", m0 + nu, 0)
lt("Z4: Lam l_1 >> K", 1, Lam - 10)
lt("Z4 cells: K^-12 M << l_1", -12 + 0.5, -10)
lt("Z4: number of pieces * K/l_2 << Lam", (-5 - phi) + 1 - (phi - 5), Lam)
lt("Z4: number of pieces * phi^2 << 1", (-5 - phi) + 2 * phi, 0)
lt("Z4: total area 45 + phi", 45 + phi, 0)
# (hf)
lt("hf: 6K^2/|y|^1/2 << phi", 2 - Y0 / 2, phi)
# step 1,2,3 of Lemma 24
lt("step2: K^{3/2}L_1 << x_d^{1/2}", 1.5 + L1, xd / 2)
lt("step2: Lam L_1 << D_1", LL1, D1)
lt("step2: K^5 L_1 << beta_0", 5 + L1, beta0)
lt("step2: beta_0 D_1 >= K", 1, beta0 + D1)
lt("step2: L_1/D_1 << K^-c2/Lam", L1 - D1, -c2 - Lam)
lt("step2: 2 c2 >= 2 (time from 10L_1)", 2, 2 * c2)
lt("step3: K^5 L_1 << eps_A", 5 + L1, epsA)
lt("step3: K^3 x_d << eps_A", 3 + xd, epsA)
lt("step3: delta^2 = K eps_A Y_0 << phi^2", 1 + epsA + Y0, 2 * phi)
lt("step3: K Y_0/(Lam L_1) << phi", 1 + Y0 - LL1, phi)
lt("exit: Y_0/D_1 << phi", Y0 - D1, phi)
lt("exit: K^3 K^-70 << phi", 3 - 70, phi)
lt("exit: |y| >= D_1/3 >> K^4/phi^2", 4 - 2 * phi, D1)
# sign
lt("sign: K^20 w_0 << phi", 20 + w0, phi)
lt("sign: K^9 w_0 << phi/Y_0", 9 + w0, phi - Y0)
lt("sign: K^4 w_0^2 << eta^2/K^2", 4 + 2 * w0, 2 * eta - 2)
lt("sign: (7.17) needs K^15 w_0 <= K^-20", 15 + w0, -20)
lt("S after exit phase: K^4 w_0 << K^-70", 4 + w0, -70)
lt("S: x_d << K^4 w_0", xd, 4 + w0)
# errors type A
lt("7.22 hf: K^2 (phi Y_0)^-1/2 << K^-50", 2 - (phi + Y0) / 2, -50)
lt("7.22 sl: Y_0 epsA'/phi << K^-50", Y0 + epsA1 - phi, -50)
lt("7.23 P1: K^90 Y_0^-1/2 << K^-46", 90 - Y0 / 2, -46)
lt("7.23 P2: Y_0^8 K^360 eps_A << K^-46", 8 * Y0 + 360 + epsA, -46)
lt("packing: 2 m0 + ... <= K^50", m0, 50)
# type B
lt("D_1 << m", D1, m)
lt("m >= K^1000 Y_0^2", 1000 + 2 * Y0, m, 0)
lt("m_j <= 2m: K^44 m^{3/4} << m", m0 + 0.75 * m, m)
lt("localisation: nu Lam varpi_2 = K^10 m", 60 + nu, 11, 1)
lt("7.26 with the stated error m^2K^100 Lam^-3/2", 2 * m + 100 + Lam / 2, 2 * Lam / 3)
lt("7.26 with the sharp error K^62 Y_0^1/2 m Lam^-3/2", 62 + Y0 / 2 + m + Lam / 2, 2 * Lam / 3)
lt("Lam eps varpi_2 << 1", Lam + eps + varpi2, 0)
lt("eps varpi_2 << 1/Lam", eps + varpi2, -Lam)
lt("Lam^{2/3} varpi_2 << 1", 2 * Lam / 3 + varpi2, 0)
lt("Im y_j: K Y_0/m << phi", 2 + Y0 - m, phi)
lt("varsigma: K^5 (Y_0/m)^2 << K^-61/m", 5 + 2 * (Y0 - m), -61 - m)
lt("varsigma: K^5 eps << K^-61/m", 5 + eps, -61 - m)
lt("varsigma: K^{3/2} x_d^{1/2} << K^-61/m", 1.5 + xd / 2, -61 - m)
lt("exit side kappa b<0: K^-134 Lam >> K^60 m", 60 + m, Lam - 134)
lt("exit side kappa b<0: K^3 D_1 << K^-132 Lam", 3 + D1, Lam - 132)
lt("exit phase contains N_j: K^63 m/Lam << K^-70", 63 + m - Lam, -70)
lt("E1: K^310/m << K^-50", 310 - m, -50)
lt("E2: K^420/m << K^-50", 420 - m, -50)
lt("E3: K^560/Y_0^2 << K^-50", 560 - 2 * Y0, -50)
lt("cross: K^460/m << K^-46", 460 - m, -46)
lt("disjoint: delta_p << K^-61 m^-1/4", 33 + (Y0 - m) / 2, -61 - m / 4)
lt("r<0, type B: m log Lam << Lam rho_0", m + 0.5, Lam - 5)
# T
lt("exp(Lam^10) <= G^{1/1000}", 10 * Lam, Delta)
lt("r_a >> M Lam", 0.5 + Lam, Delta)
bad = [c for c in checks if not c[3]]
for n, a, b, ok in checks:
    print(f"{'ok ' if ok else 'BAD'} {n:60s} {a:12.1f} <= {b:12.1f}")
print("\nconstants C_1',...,C_6' =", (c1, c2, c3, c4, c5, c6), " violated:", [b[0] for b in bad])
print("Lambda >= m^10 K^1000 ?", c5 >= 10 * c4 + 1000, ";  Lambda >= m^12 K^600 (needed for (7.26) with the stated error)?", c5 >= 12 * c4 + 606)
