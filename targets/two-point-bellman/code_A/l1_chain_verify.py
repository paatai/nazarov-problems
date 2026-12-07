"""Exact (40-digit) evaluation of the finite dyadic martingale g^(T) built from the 7-state ratio chain found by
l1_chain.py (k = 4, m = 6).  g^(T): first increment +-1 (lands at x = +-1, S = 1, ratio state r_4 = 1); in ratio state
r_i (0 < i < 6) the next increment is +-a_i * S_current; in state r_0 = 0 it is +-a_0 * S_current; stop on reaching
r_6, and stop everything after T further steps.  Prints E|g|, E S(g), their ratio, and the margin over sqrt(pi/2).
"""
import mpmath as mp
from l1_chain import tune_r1, complete

mp.mp.dps = 40
k, m = 4, 6
r1 = tune_r1(k)
r, a = complete(r1, m)
c = [mp.sqrt(1 + x ** 2) for x in a]
print("r_i =", [mp.nstr(x, 12) for x in r])
print("a_i =", [mp.nstr(x, 12) for x in a])


def evaluate(T):
    # A_t(i) = E|x_end| / q_now, B_t(i) = E q_end / q_now, with t steps left
    A = [abs(x) for x in r]
    B = [mp.mpf(1)] * (m + 1)
    for _ in range(T):
        A2, B2 = A[:], B[:]
        A2[0], B2[0] = c[0] * A[1], c[0] * B[1]
        for i in range(1, m):
            A2[i] = c[i] / 2 * (A[i - 1] + A[i + 1])
            B2[i] = c[i] / 2 * (B[i - 1] + B[i + 1])
        A2[m], B2[m] = r[m], mp.mpf(1)
        A, B = A2, B2
    return A[k], B[k]


lam = mp.sqrt(mp.pi / 2)
for T in [10, 30, 100, 300, 1000]:
    EA, EB = evaluate(T)
    print(f"T={T:5d}: E|g| = {mp.nstr(EA, 15)}, E S(g) = {mp.nstr(EB, 15)}, ratio = {mp.nstr(EA / EB, 15)}, "
          f"ratio - sqrt(pi/2) = {mp.nstr(EA / EB - lam, 6)}", flush=True)
