"""Finding M1 (Corollary Q-prog): 'm <= n/c_d gives m-1 <= (n-1)/c_d' is false for c_d < 1.

Counterexample: c_d = 1/2, s = 1, m = 4, P = h_0 + e^{3iDt} h_3 with h_0 = 1, h_3 = 1, h_1 = h_2 = 0.
Then n(P) = 2, c_d*m*s = 2 <= n (density holds), but m-1 = 3 > (n-1)/c_d = 2.
The fix kappa' = 2/c_d works: m <= n/(c_d s) <= n/c_d and n/c_d - 1 <= 2(n-1)/c_d for n >= 2.
"""
from fractions import Fraction as Fr
import itertools

c_d = Fr(1, 2)
s, m = 1, 4
freqs = {0, 3}  # active frequencies of P in units of D
n = len(freqs)
print(f"counterexample: n={n}, c_d*m*s={c_d*m*s} <= n: {c_d*m*s <= n}, "
      f"m-1={m-1}, (n-1)/c_d={(n-1)/c_d}, violated: {m-1 > (n-1)/c_d}")

bad_1, bad_2 = 0, 0
for cd_num, cd_den in [(1, 1), (1, 2), (1, 3), (2, 5), (1, 10)]:
    cd = Fr(cd_num, cd_den)
    for m, s in itertools.product(range(1, 60), range(1, 20)):
        for n in range(2, m * s + 1):
            if n < cd * m * s:
                continue
            bad_1 += (m - 1 > (n - 1) / cd)
            bad_2 += (m - 1 > 2 * (n - 1) / cd)
print(f"brute force over admissible (c_d, m, s, n): violations of kappa'=1/c_d: {bad_1}, of kappa'=2/c_d: {bad_2}")
