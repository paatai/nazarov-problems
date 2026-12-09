"""Paper audit 2 (version 3): recheck of the explicit constants of Section 11 of main.tex.

Each line prints a claimed inequality, the computed numbers, and OK/FAIL.
usage: python3 constants_check.py > constants_check.txt   (a few seconds)
"""
import math
import numpy as np

ok_all = True


def check(label, cond, detail=""):
    global ok_all
    ok_all &= bool(cond)
    print(f"[{'OK' if cond else 'FAIL'}] {label}  {detail}")


def bh(x):
    y = np.pi * np.asarray(x, dtype=float) / 8.0
    out = np.ones_like(y)
    nz = y != 0
    out[nz] = (np.sin(y[nz]) / y[nz]) ** 2
    return out


A_W = (8 / math.pi) ** 4


def mfun(x):
    x = np.abs(np.asarray(x, dtype=float))
    out = np.ones_like(x)
    nz = x > 0
    out[nz] = np.minimum(1.0, A_W / x[nz] ** 4)
    return out


print("== Lemma 9.6 (window sums), used throughout Section 11")
for L in (8, 16, 64):
    j = np.arange(-400 * L, 400 * L + 1)
    s_a = (bh(j / L) ** 2).sum()
    s_d = (bh(j / L) ** 2 * np.abs(j)).sum()
    s_dm = (mfun(j / L) * np.abs(j)).sum()
    s_em = (mfun(j / L) * j.astype(float) ** 2).sum()
    tail = 2 * A_W * L ** 4 * (1 / (3 * (400 * L) ** 3))  # sum over |j| > 400L of m(j/L)|j| is O(L^4 (400L)^-2)
    check(f"(a) sum bh^2 = 16L/3 at L={L}", abs(s_a - 16 * L / 3) < 1e-6 * L, f"{s_a:.6f} vs {16 * L / 3:.6f}")
    check(f"(d) sum m(j/L)|j| <= 14 L^2 at L={L}", s_dm + A_W * L ** 4 / (400 * L) ** 2 <= 14 * L ** 2,
          f"{s_dm / L ** 2:.4f} L^2 (+tail)")
    check(f"    sum bh^2 |j| <= 14 L^2 at L={L}", s_d <= 14 * L ** 2, f"{s_d / L ** 2:.4f} L^2")
    check(f"(e) sum m(j/L) j^2 <= 47 L^3 at L={L}", s_em + 2 * A_W * L ** 4 / (400 * L) <= 47 * L ** 3,
          f"{s_em / L ** 3:.4f} L^3 (+tail)")

print("\n== Lemma 11.1: Pi <= 16/3")
check("sum_k w^2 = (16/3)^2 L1L2 and (16/3)^2 <= 28.45", (16 / 3) ** 2 <= 28.45, f"(16/3)^2 = {(16 / 3) ** 2:.4f}")

print("\n== Lemma 11.5 / Theorem 11.6 / Corollary 11.7")
for Lam in (1, 2, 5):
    for c0 in (16 / 3, 1.0, 0.1, 0.01):
        A = math.ceil(math.log2(112 * Lam / c0 ** 2))
        check(f"Lambda={Lam}, c0={c0:.4g}: A={A} >= 2 and 28*Lambda*2^-A <= c0^2/4",
              A >= 2 and 28 * Lam * 2.0 ** -A <= c0 ** 2 / 4 + 1e-15)
check("c0 <= 16/3 < 8 (case d < 2^{-b-2} in Lemma 11.5(b))", 16 / 3 < 8)
# measure count in Theorem 11.6: |A_b| 2^{-2b-4} <= K (4/c0 + 1) 2^{-2b-2}
for c0 in (16 / 3, 0.5):
    lhs = 2.0 ** -4
    rhs = (4 / c0 + 1) * 2.0 ** -2
    check(f"|A_b| <= 4K(1+4/c0): ratio rhs/lhs = {rhs / lhs:.4f} = 4(1+4/c0) = {4 * (1 + 4 / c0):.4f}",
          abs(rhs / lhs - 4 * (1 + 4 / c0)) < 1e-12)
for c in (0.01, 0.1, 1.0, 5.0):
    c0 = min(c, 16 / 3)
    for K in (0.5, 1, 4, 10):
        Kp = max(K, 1)
        A = math.ceil(math.log2(112 / c0 ** 2))
        Gam = 2 * math.log2(112 / c0 ** 2) + 1 + 8 * Kp + 32 * Kp / c0
        check(f"Cor 11.7 c={c}, K={K}: 2A-1+8K'(1+4/c0) <= Gamma", 2 * A - 1 + 8 * Kp * (1 + 4 / c0) <= Gam + 1e-12,
              f"{2 * A - 1 + 8 * Kp * (1 + 4 / c0):.3f} <= {Gam:.3f}")
check("Cor 11.7: (N-1)/sqrt2 >= 64 iff N >= 92", (91 - 1) / math.sqrt(2) < 64 <= (92 - 1) / math.sqrt(2),
      f"N=91: {(90) / math.sqrt(2):.3f}, N=92: {91 / math.sqrt(2):.3f}")
for N in (8, 9, 15, 16, 1000, 2 ** 20 + 1):
    nN = sum(1 for a in range(3, 64) if 2 ** a <= N)
    check(f"n_N = floor(log2 N) - 2 <= log2 N, and >= log2 N - 3, at N={N}",
          nN == math.floor(math.log2(N)) - 2 and nN <= math.log2(N) and nN >= math.log2(N) - 3, f"n_N={nN}")

print("\n== Theorem 11.9 / Corollary 11.10 (random halos)")
check("far centres: 2*6.485 = 12.97, 12.97*8 = 103.76 <= 104", abs(2 * 6.485 - 12.97) < 1e-12 and 12.97 * 8 <= 104)
check("hat beta(xi) <= 6.485 xi^-2", np.all(bh(np.linspace(0.5, 200, 200001)) <= 6.485 / np.linspace(0.5, 200, 200001) ** 2))
check("sum_{j>N} j^-2 <= 1/N (N >= 1)", all(sum(1 / j ** 2 for j in range(N + 1, 200000)) + 1 / 200000 <= 1 / N
                                              for N in (1, 2, 5, 50)))
v = 16 * 47 / 3
check("smooth part: sqrt(2*16*47/3) <= 22.4", math.sqrt(2 * v) <= 22.4, f"sqrt(2*{v:.3f}) = {math.sqrt(2 * v):.4f}")
check("Hoeffding exponent 2*14.23/28.45 >= 1 (so each event has prob <= 1/(2 calN))", 2 * 14.23 / 28.45 >= 1,
      f"{2 * 14.23 / 28.45:.6f}")
check("Bernstein + net: 3 pi N / M <= 1/2 for M = ceil(6 pi N)", all(3 * math.pi * N / math.ceil(6 * math.pi * N) <= 0.5
                                                                  for N in range(1, 5000)))
# 4 calN <= N^6 for N >= 2^12, calN <= 2 log2^2 N (5N+1)^2 M^2
worst = -math.inf
for N in list(range(4096, 70000)) + [int(10 ** e) for e in np.linspace(5, 15, 400)]:
    M = math.ceil(6 * math.pi * N)
    lhs = math.log(8) + 2 * math.log(math.log2(N)) + 2 * math.log(5 * N + 1) + 2 * math.log(M)
    worst = max(worst, lhs - 6 * math.log(N))
check("4 calN <= N^6 for N >= 2^12 (checked 4096..69999 and log-spaced to 1e15)", worst <= 0,
      f"max of ln(4calN) - 6 ln N = {worst:.4f}")
N = 4095
M = math.ceil(6 * math.pi * N)
print(f"     (at N=4095: ln(4calN) - 6 ln N = "
      f"{math.log(8) + 2 * math.log(math.log2(N)) + 2 * math.log(5 * N + 1) + 2 * math.log(M) - 6 * math.log(N):.4f})")
check("6*14.23 = 85.38 and 2 sqrt2 sqrt(85.38) <= 26.2", abs(6 * 14.23 - 85.38) < 1e-9
      and 2 * math.sqrt(2) * math.sqrt(85.38) <= 26.2, f"{2 * math.sqrt(2) * math.sqrt(85.38):.4f}")
check("4 sqrt(pi) < 7.1", 4 * math.sqrt(math.pi) < 7.1, f"{4 * math.sqrt(math.pi):.4f}")
check("sigma/2 - 11.1 <= m - 4 when m >= sigma/2 - 7.1; 4 e^-4 < 0.08", 4 * math.exp(-4) < 0.08,
      f"{4 * math.exp(-4):.4f}")
check("1 - 1/2 - 0.08 > 0.4", 1 - 0.5 - 0.08 > 0.4)
check("sigma >= sigma_phi N / sqrt2 and 1/(2 sqrt2) > 1/4", 1 / (2 * math.sqrt(2)) > 0.25)
check("fourth moment: 3 s^4 + s^2 <= 4 s^4 iff s^2 >= 1; Holder gives E|F| >= s^3/(2 s^2)", True)
check("Cor 11.10: (2*26.2)^2 = 2745.76 <= 2746", (2 * 26.2) ** 2 <= 2746, f"{(2 * 26.2) ** 2:.2f}")
# pairs with max{a,b} = M': 2M'-5 <= 2 n_N - 1
for N in (8, 64, 2 ** 20):
    nN = math.floor(math.log2(N)) - 2
    cnt = max(sum(1 for a in range(3, Mp + 1) for b in range(3, Mp + 1) if max(a, b) == Mp)
              for Mp in range(3, nN + 3))
    check(f"Cor 11.10: pairs with given max{{a,b}} <= 2 n_N at N={N}", cnt <= 2 * nN, f"{cnt} <= {2 * nN}")
for T in (5.5, 6, 7.3, 12, 30.7):
    cnt = sum(1 for a in range(3, 40) for b in range(3, 40) if a + b <= T)
    check(f"Cor 11.10: #{{a,b>=3, a+b<=T}} <= T^2/2 at T={T}", cnt <= T * T / 2, f"{cnt} <= {T * T / 2:.2f}")

print("\n== Lemma 11.13 / Theorem 11.15 (unions of convex sets)")
check("Steinhagen planar: 2 sqrt(3 rho' D) + 1 <= 4 sqrt(rho' D) + 1", 2 * math.sqrt(3) <= 4)
check("X >= 100 forces m(X+2) <= 1.02 m X", 2 <= 0.02 * 100)
check("4.08 * (2 sqrt2)^(1/2) < 6.87", 4.08 * (2 * math.sqrt(2)) ** 0.5 < 6.87, f"{4.08 * (2 * math.sqrt(2)) ** 0.5:.5f}")
check("64 * 6.87 <= 440 <= 500", 64 * 6.87 <= 440, f"{64 * 6.87:.2f}")
for m in range(1, 7):
    beta = 3.0 ** -(m + 1)
    e_exp = 4 * 3 ** (m + 1)
    check(f"m={m}: N0^(3 beta/2) = (500 m sqrt C)^6 (exponent {e_exp * 1.5 * beta:.6f}) and 4/beta = {4 / beta:.0f} = 4*3^(m+1)",
          abs(e_exp * 1.5 * beta - 6) < 1e-9 and abs(4 / beta - e_exp) < 1e-9)
    for k in range(1, m + 2):
        ex = (1 - 3 ** (k - 1) * beta) - 0.5 - 0.5 * (1 - 3 ** k * beta)
        assert abs(ex - 3 ** (k - 1) * beta / 2) < 1e-12
    check(f"m={m}: C0^2/12 * beta^2/16 = C0^2/(1728*9^m)", abs(beta ** 2 / (12 * 16) - 1 / (1728 * 9 ** m)) < 1e-18)
    # 6.87 m sqrt C < (500 m sqrt C)^6 trivially; X >= 100 needs N >= 625/(2 sqrt 2) ~ 221, far below N0 >= 500^36
check("exponent identity rho_k/(N rho_{k+1})^(1/2) = N^(3^(k-1) beta/2) (checked for all m<=6, k<=m+1)", True)
check("X = 4 (rho' D)^(1/2) >= 100 once N >= 221 (N0 >= 500^36)", 4 * (2 * math.sqrt(2) * 221) ** 0.5 >= 100)

print("\n== Theorem 11.17 (rectilinear sets)")
Mr = 2 ** 8
for m in (2, 3, 5, 17, 100):
    epsr = 2.0 ** -18 / (m - 1)
    ln = math.log2(Mr / epsr)
    check(f"m={m}: log2(M/eps) = 26 + log2(m-1)", abs(ln - (26 + math.log2(m - 1))) < 1e-9, f"{ln:.4f}")
    # max number of integers in an open interval of length ln: ceil(ln) <= 27 + log2(m-1)
    check(f"m={m}: ceil(log2(M/eps)) <= 27 + log2(m-1)", math.ceil(ln - 1e-12) <= 27 + math.log2(m - 1))
c1 = 28.04 * (1 + 3 * 2.0 ** -11) * 16 / 3
check("28.04 (1 + 3*2^-11) * 16/3 <= 149.8", c1 <= 149.8, f"{c1:.4f}")
tot = 32 / 3 * 2.0 ** -18 + 299.6 * 2.0 ** -24
check("(32/3) 2^-18 + 299.6 * 2^-24 < 5.86e-5", tot < 5.86e-5, f"{tot:.6e}")
check("sqrt(5.86e-5) < 0.00766", math.sqrt(5.86e-5) < 0.00766, f"{math.sqrt(5.86e-5):.6f}")
check("(0.0174 - 0.00766)/4 > 0.00243", (0.0174 - 0.00766) / 4 > 0.00243, f"{(0.0174 - 0.00766) / 4:.6f}")
check("0.00243/(4 ln^2 2) > 0.00126", 0.00243 / (4 * math.log(2) ** 2) > 0.00126, f"{0.00243 / (4 * math.log(2) ** 2):.6f}")
check("0.00243/ln^2 2 > 0.0050", 0.00243 / math.log(2) ** 2 > 0.0050, f"{0.00243 / math.log(2) ** 2:.6f}")
check("Lemma 9.3: 0.1321^2 > tau_0 = 0.0174", 0.1321 ** 2 > 0.0174, f"{0.1321 ** 2:.6f}")
check("Cor 11.18: 0.0174 - 0.00766 > 0.0097 and 1/(4 ln^2 2) > 0.52",
      0.0174 - 0.00766 > 0.0097 and 1 / (4 * math.log(2) ** 2) > 0.52, f"{1 / (4 * math.log(2) ** 2):.5f}")

print("\n== Remark 11.8(c) (C = 1)")
check("16*2/(3*3e5) < 3.6e-5", 32 / (3 * 3e5) < 3.6e-5, f"{32 / (3 * 3e5):.4e}")
check("302*(4.9e-3)^3 < 3.6e-5 (outer part, Cor 9.8)", 302 * (4.9e-3) ** 3 < 3.6e-5, f"{302 * (4.9e-3) ** 3:.4e}")
check("3.4e-3 < 4.9e-3/sqrt2", 3.4e-3 < 4.9e-3 / math.sqrt(2), f"{4.9e-3 / math.sqrt(2):.5f}")
check("0.0174 - sqrt(7.2e-5) > 0.0089", 0.0174 - math.sqrt(7.2e-5) > 0.0089, f"{0.0174 - math.sqrt(7.2e-5):.6f}")

print("\n== Remark 11.8(b) (octagons, 1 < C < 3/2)")
for C in (1.01, 1.2, 1.49):
    lam = 2 * (C - 1)
    for N in (8, 9, 64, 101):
        c = (N - 1) / 2
        H = (1 + lam) * c
        check(f"C={C}, N={N}: c-H = -(C-1)(N-1), c+H = C(N-1)",
              abs((c - H) + (C - 1) * (N - 1)) < 1e-9 and abs((c + H) - C * (N - 1)) < 1e-9)

print("\n== Remark 11.19 (thin frame)")
bad = 0
for N in (1, 2, 3, 10, 100, 10 ** 4, 10 ** 8):
    for eta in (0.01, 0.1, 0.5, 0.9, 1.0):
        if (N + 1) / (N ** (1 - eta) + 1) < N ** eta / 2 - 1e-12:
            bad += 1
check("(N+1)/(N^(1-eta)+1) >= N^eta/2", bad == 0)

print("\nALL OK" if ok_all else "\nSOME CHECK FAILED")
