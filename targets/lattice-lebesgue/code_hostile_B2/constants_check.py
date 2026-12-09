"""Hostile audit B2: arithmetic of the constants in constructor_B2.md (Theorems 1-4, B2-8).
Exact sums are computed with mpmath where cheap. Usage: python3 constants_check.py
"""
import math
import mpmath as mp

mp.mp.dps = 30


def bh(x):
    x = mp.mpf(x)
    if x == 0:
        return mp.mpf(1)
    y = mp.pi * x / 8
    return (mp.sin(y) / y) ** 2


print("== Lemma 1.2: total variation of betahat on R and the constant 11/6")
# TV on [0, inf): 1 (decrease on [0,8]) + sum_j 2 * (max of the lobe on [8j, 8j+8])
lobes = []
for j in range(1, 400):
    xs = mp.findroot(lambda x: mp.diff(bh, x), 8 * j + 4)
    lobes.append(bh(xs))
tv_half = 1 + 2 * sum(lobes) + 2 * mp.mpf(1) / (mp.pi ** 2) * mp.mpf(1) / 400  # tail <= 2 sum_{j>400} 1/(pi j)^2
print("  TV(betahat) on R <=", float(2 * tv_half), " (claimed bound 8/3 =", 8 / 3, ")")
print("  (max + TV)/2 =", float((1 + 2 * tv_half) / 2), " vs 11/6 =", 11 / 6)

print("== Theorem 1 constants")
L1 = 8
print("  32/(3 L1) at L1=8:", 32 / (3 * L1), "<= 1.34")
for c in [1.0, 0.5, 0.1]:
    G = 4 * (28 + 1.34) / c ** 2
    print(f"  c={c}: Gamma(Lambda=1)={G:.3f} (claimed 117.4/c^2={117.4 / c ** 2:.3f}); per-b tall count K*(44/(3c)+2)={44 / (3 * c) + 2:.3f}")
# per-b tall count check: 4 K rho_b L2 with rho_b = (11/(3c) + 1/2)/L2
for c in [1.0, 0.1]:
    print(f"  4*(11/(3c)+1/2) at c={c}: {4 * (11 / (3 * c) + 0.5):.4f}")

print("== Lemma W (a),(d),(e) exact values at several L (sum of betahat^2, |j| betahat^2, j^2 betahat^2)")
for L in [8, 16, 64]:
    J = 200000
    s0 = sum(float(bh(mp.mpf(j) / L)) ** 2 for j in range(-2000, 2001))
    print(f"  L={L}: sum bh^2 (|j|<=2000) = {s0:.5f}, 16L/3 = {16 * L / 3:.5f}")

print("== Theorem 2 constants")
print("  (16/3)^2 =", (16 / 3) ** 2, "<= 28.45")
print("  sqrt(2*47*16/3) =", math.sqrt(2 * 47 * 16 / 3), "<= 22.4")
print("  2*6.485*8 =", 2 * 6.485 * 8, "<= 104")
print("  2*sqrt(2)*sqrt(14.23*6) =", 2 * math.sqrt(2) * math.sqrt(14.23 * 6), "<= 26.2")
print("  Hoeffding exponent 2*14.23/28.45 =", 2 * 14.23 / 28.45, ">= 1")
print("  (2*26.2)^2 =", (2 * 26.2) ** 2, "<= 2746")
print("  4*sqrt(pi) =", 4 * math.sqrt(math.pi), "<= 7.1 ;  4 e^{-4} =", 4 * math.exp(-4), "< 0.08")
print("  1/(2 sqrt 2) =", 1 / (2 * math.sqrt(2)), "> 1/4")
# betahat(xi) <= 6.485 xi^-2 : sup xi^2 betahat(xi) = 64/pi^2 sup sin^2 = 64/pi^2
print("  sup xi^2 betahat(xi) = 64/pi^2 =", 64 / math.pi ** 2, "<= 6.485")
for e in [12, 13, 16, 20, 30]:
    N = 2 ** e
    ns = e - 2
    M = math.ceil(6 * math.pi * N)
    calN = 2 * e ** 2 * (5 * N + 1) ** 2 * M ** 2   # uses log2^2 N >= n_s^2
    print(f"  N=2^{e}: 4*calN / N^6 = {4 * calN / N ** 6:.4f}  (needs <= 1)")

print("== Theorem 3 constants")
print("  3*(2*sqrt2)^(1/2) =", 3 * (2 * math.sqrt(2)) ** 0.5, "<= 5.05")
print("  21*64 =", 21 * 64, "; 192*9 =", 192 * 9, "; 12*16 =", 12 * 16)
for m in [1, 2, 3, 5]:
    for C in [1, 4]:
        # q <= m(5.05 sqrt C N^{1-1.5 delta} + 1) + 1 <= 7 m sqrt C N^{1-1.5delta} needs m+1 <= 1.95 m sqrt C N^{1-1.5delta}
        # worst delta = 1/3, N^{1/2}; N >= (1344 m sqrt C)^{4*3^{m+1}}
        logN = 4 * 3 ** (m + 1) * math.log(1344 * m * math.sqrt(C))
        ok = math.log(m + 1) <= math.log(1.95 * m * math.sqrt(C)) + logN / 2
        print(f"  m={m}, C={C}: ln N_0 = {logN:.1f}; check m+1 <= 1.95 m sqrtC N0^(1/2): {ok}")

print("== Theorem 4 constants")
eps_num = 7e-6
print("  2*log2(1/7e-6) =", 2 * math.log2(1 / eps_num), " (+1 for integer count) ->", 2 * math.log2(1 / eps_num) + 1, "<= 35.3")
for m in [2, 3, 10, 100]:
    ep = eps_num / m
    T = 8 / ep
    d = 2 * (16 / 3) * (m - 1) * ep + 2 * (16 / 3) * 28.04 * (1 + 3 / T) * ep ** 3
    print(f"  m={m}: delta bound = {d:.4e} (< 7.47e-5), sqrt = {math.sqrt(d):.5f} (< 0.00865), T >= {T:.3e}")
print("  0.1321^2 =", 0.1321 ** 2, "> 0.0174")
print("  (0.0174-0.00865)/4 =", (0.0174 - 0.00865) / 4, "> 0.00218")
print("  0.00218/ln(2)^2 =", 0.00218 / math.log(2) ** 2, " (claimed 0.0045 - o(1))")
print("  0.00218/4/ln(2)^2 =", 0.00218 / 4 / math.log(2) ** 2, " (claimed > 0.0011)")
print("== B2-8 robust version")
ep = 3.5e-6
print("  2*(16/3)*3.5e-6 =", 2 * (16 / 3) * ep, "< 3.74e-5")
print("  total with E: 3.74e-5 + 3.6e-5 =", 3.74e-5 + 3.6e-5, "<= 7.5e-5; sqrt =", math.sqrt(7.34e-5))
print("  bad a per gap with eps'=3.5e-6/m: 2 log2 m +", 2 * math.log2(1 / ep) + 1)
print("  16/(3*1.5e5) =", 16 / (3 * 1.5e5), "< 3.6e-5")
