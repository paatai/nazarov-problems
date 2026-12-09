"""Independent recheck (paper audit 1, version 2) of the numerical constants of Section 9 and Remark 10.1.

Exact rational arithmetic where possible; floating point only for kappa and logarithms.
"""
from fractions import Fraction as Fr
from math import log, log2, ceil, sqrt


def kappa(a):
    return log((2 + a) / (1 - a)) / log((4 - a) / (2 + a))


out = []
p = out.append

# kappa: kappa(0)=1, increasing on [0,1), kappa(a) <= 1 + 3.99 a on [0, 4/33]
N = 200000
amax = 4 / 33
worst = max((kappa(amax * i / N) - 1) / (amax * i / N) for i in range(1, N + 1))
p(f"kappa(0) = {kappa(0.0):.12f}")
p(f"max_(0,4/33] (kappa(a)-1)/a = {worst:.6f}  (<= 3.99: {worst <= 3.99})")
grid = [0.999 * i / N for i in range(N + 1)]
p(f"kappa increasing on a grid of [0,0.999]: {all(kappa(x) < kappa(y) for x, y in zip(grid, grid[1:]))}")

# Theorem E(c): a_theta = 4 theta/(1+theta) equals 4/33 at theta = 1/32; 3.99*4 = 15.96
th = Fr(1, 32)
p(f"a_theta at theta=1/32: {4 * th / (1 + th)} (= 4/33: {4 * th / (1 + th) == Fr(4, 33)})")
p(f"4 * 3.99 = {4 * Fr(399, 100)}")

# Lemma 9.7: 63^2(1+Lambda^2) <= 3970+128L+4096L^2 <= 65^2(1+L^2); C <= 2*(65/63)*(64/63)(1+L^2)
p(f"discriminant of 129L^2-128L+255: {128**2 - 4 * 129 * 255} (< 0)")
C = 2 * Fr(65, 63) * Fr(64, 63)
p(f"2*(65/63)*(64/63) = {C} = {float(C):.6f} (== 8320/3969: {C == Fr(8320, 3969)}; < 2.1: {C < Fr(21, 10)})")

# Theorem F: theta = (8320/3969)(1+L^2) beta <= 8320/(3969*68) < 1/32; beta(1+Lambda) < 0.02
t = Fr(8320, 3969 * 68)
p(f"8320/(3969*68) = {float(t):.6f} (< 1/32 = 0.03125: {t < Fr(1, 32)})")
m = (1 + sqrt(2)) / 2  # max of (1+L)/(1+L^2), attained at L = sqrt(2)-1
p(f"max (1+L)/(1+L^2) = {m:.6f}; 64*max/(63*68) = {64 * m / (63 * 68):.6f} (< 0.02)")
cF = Fr(1596, 100) * Fr(8320, 3969)
p(f"c_F = 15.96*8320/3969 = {float(cF):.6f} (< 33.46: {cF < Fr(3346, 100)}; <= 34: {cF <= 34})")

# Corollaries F.1 and 9.5
p(f"c_F/log 2 = {float(cF) / log(2):.4f} (< 48.3 < 49)")
p(f"3.99/log 2 = {3.99 / log(2):.4f} (< 5.76)")

# Lemma 9.9: I = ceil(log2(10L+46)), so 2^I >= 10L+46
for L in (0, 0.5, 1, 3, 10, 100):
    I = ceil(log2(10 * L + 46))
    p(f"L={L}: I={I}, 2^I={2**I} >= 10L+46={10 * L + 46}")

# Remark 10.1: exponent log2(1+15.96 b) at b = 1/32
p(f"Remark 10.1 exponent at b=1/32: log2(1+15.96/32) = {log2(1 + 15.96 / 32):.6f}")

print("\n".join(out))
