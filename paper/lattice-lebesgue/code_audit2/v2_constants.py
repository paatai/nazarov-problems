"""Independent check of the numerical constants of Section 9 (version 2), audit 2.

Single-threaded; run with  OMP_NUM_THREADS=1 python3 -B v2_constants.py
"""
import math

pi = math.pi


def bhat(xi):
    if xi == 0:
        return 1.0
    x = pi * xi / 8
    return (math.sin(x) / x) ** 2


A = (8 / pi) ** 4


def m(xi):
    return 1.0 if xi == 0 else min(1.0, A * xi ** -4)


print("A = (8/pi)^4 = %.5f (< 42.05), 2A/3 = %.4f (< 28.04)" % (A, 2 * A / 3))
x0 = 9 * pi / 64
print("x0 cot x0 = %.9f (paper: >= 0.93408, which fails in the 7th decimal); 8/(9 pi) = %.9f; "
      "product = %.6f (>= 0.2642 holds); 0.93407*0.28294 = %.6f"
      % (x0 / math.tan(x0), 8 / (9 * pi), x0 / math.tan(x0) * 8 / (9 * pi), 0.93407 * 0.28294))

# bhat^2 <= m on a fine grid
worst = max(bhat(k / 100) ** 2 - m(k / 100) for k in range(1, 200000))
print("max(bhat^2 - m) on (0, 2000] step 0.01: %.3e (<= 0)" % worst)

# Lemma 9.5 (a), (c)-(e): direct sums and the analytic right sides, for a grid of L >= 8
def direct(L, J):
    s0 = s1 = s2 = sa = 0.0
    for j in range(-J, J + 1):
        mj = m(j / L)
        s0 += mj
        s1 += mj * abs(j)
        s2 += mj * j * j
        sa += bhat(j / L) ** 2
    return s0, s1, s2, sa


def analytic(L):
    X = A ** 0.25 * L
    c = (2 * X + 1 + 2 * A / 3 * L ** 4 * (X - 1) ** -3) / L
    d = (X * (X + 1) + A * L ** 4 * (X - 1) ** -2) / L ** 2
    e = (2 / 3 * X ** 3 + X ** 2 + X + 2 * A * L ** 4 / (X - 1)) / L ** 3
    return c, d, e


maxc = maxd = maxe = 0.0
for k in range(0, 2001):
    L = 8 * 1.005 ** k
    c, d, e = analytic(L)
    maxc, maxd, maxe = max(maxc, c), max(maxd, d), max(maxe, e)
print("analytic bounds (c),(d),(e): max over L in [8, %.0f]: %.4f (<7.2), %.4f (<14), %.4f (<47)"
      % (8 * 1.005 ** 2000, maxc, maxd, maxe))
print("analytic bounds at L = 8: (c) %.4f (d) %.4f (e) %.4f" % analytic(8))

for L in (8, 8.5, 9, 12, 16, 33.3, 64):
    J = int(4000 * L)
    s0, s1, s2, sa = direct(L, J)
    # tails beyond J: sum_{|j|>J} A L^4 j^{-4} |j|^p
    t0 = 2 * A * L ** 4 / (3 * J ** 3)
    t1 = A * L ** 4 / J ** 2
    t2 = 2 * A * L ** 4 / J
    print("L=%6.2f: sum bhat^2/L = %.6f (16/3 = %.6f); sum m/L = %.4f; sum m|j|/L^2 = %.4f; "
          "sum m j^2/L^3 = %.4f (+tails %.1e)" % (L, sa / L, 16 / 3, (s0 + t0) / L, (s1 + t1) / L ** 2,
                                               (s2 + t2) / L ** 3, t2 / L ** 3))

# outside-ball constant: (16/3) * 28.04 * (1 + 3/T) for T >= 424
print("(16/3)*28.04*(1+3/424) = %.3f (<= 151)" % (16 / 3 * 28.04 * (1 + 3 / 424)))
# Theorem 9.4
print("(0.0174 - sqrt(7.5e-5))/4 = %.6f (> 0.00217)" % ((0.0174 - math.sqrt(7.5e-5)) / 4))
# Corollaries 9.7-9.9, Proposition 10.1
print("302*(4.9e-3)^3 = %.4e (<3.6e-5); 16/(3*1.5e5) = %.4e (<3.6e-5)" % (302 * 4.9e-3 ** 3, 16 / 4.5e5))
print("3.4e-3 vs 4.9e-3/sqrt2 = %.5f; log2(1.5e5/3.4e-3) = %.4f (<25.4); 460/ln2 = %.2f (>663)"
      % (4.9e-3 / math.sqrt(2), math.log2(1.5e5 / 3.4e-3), 460 / math.log(2)))
print("0.00217*0.96^2/ln^2 2 = %.5f (>0.004)" % (0.00217 * 0.96 ** 2 / math.log(2) ** 2))
print("302*(3*sqrt2*1e-3)^3 = %.4e (<2.31e-5 <2.5e-5); 16/(3*2.2e5) = %.4e; 28/1.2e6 = %.4e; 94*2.6e-7 = %.4e"
      % (302 * (3 * math.sqrt(2) * 1e-3) ** 3, 16 / 6.6e5, 28 / 1.2e6, 94 * 2.6e-7))
print("7.2^2 = %.2f (<51.9); 51.9*7e-7 = %.4e (<3.64e-5)" % (7.2 ** 2, 51.9 * 7e-7))
# Proposition 10.3
c = (96 * math.sqrt(2)) ** (1 / 3)
print("(96 sqrt2)^(1/3) = %.5f (<5.14); N threshold 21(N-1) >= 4*5.14 N: N >= %.2f"
      % (c, 21 / (21 - 4 * 5.14)))
# Corollary 8.2
print("0.0318*0.13 = %.6f (> 0.0041); ln^2(0.0041 N) > 2.41 iff N > %.2f; 0.0041*343 = %.4f (> 1)"
      % (0.0318 * 0.13, math.exp(math.sqrt(2.41)) / 0.0041, 0.0041 * 343))
