"""Evidence for U3: w = beta^(2^p), lam = 3, Y = Y_{L,3}(w), q = L 2^p.
  (a) I_1(Y) = (2/3)^{L-1} 2^{pL}; (D, Delta) = (1, 3^{1-L} 2^{-p}) is admissible in def:ckl;
  (b) I_tau(Y) >= I_1(Y) beats C (D/Delta)^A for large p;
  (c) for L = p, log I_1 >= c (log(D/Delta))^2 with c = 1/(2 log(6)^2).

Run: python3 check_U3.py
"""

import math
import time
from fractions import Fraction

from mpmath import mpf, log as mlog, fabs

from itau import beta_mp, beta_exact, stack, logI_mp, logI_brute, I_sq_exact, R_sq_exact

LOG2, LOG3 = mlog(2), mlog(3)


def claimed_log(p, L):
    return (L - 1) * (LOG2 - LOG3) + p * L * LOG2


def block_seq(N, L):
    return [k * N for k in range(L + 1)]


def main():
    t0 = time.time()

    # Exact arithmetic for p = 1, 2 (points in Q(i)).
    for p in (1, 2):
        N = 2 ** p
        w = beta_exact(N)
        for L in range(1, 9):
            Y = stack(w, L, Fraction(3))
            val, seq = I_sq_exact(Y)
            target = (Fraction(2, 3) ** (L - 1) * 2 ** (p * L)) ** 2
            assert val == target, (p, L, val, target)
            assert R_sq_exact(Y, block_seq(N, L)) == target
    print("exact (Fractions), p=1,2, L=1..8: I_1(Y)^2 == ((2/3)^(L-1) 2^(pL))^2, "
          "attained by n = (0, N, 2N, ..., LN)  OK")

    # Brute force over all switching sequences, q <= 16.
    worst = 0.0
    for p, Lmax in ((1, 8), (2, 4), (3, 2), (4, 1)):
        for L in range(1, Lmax + 1):
            Y = stack(beta_mp(2 ** p), L, mpf(3))
            lb, seq = logI_brute(Y)
            worst = max(worst, abs(lb - float(claimed_log(p, L))))
    print(f"brute force, q = L 2^p <= 16: max |log I_1(Y) - claimed| = {worst:.1e}")
    assert worst < 1e-9

    # 50-digit DP, p <= 5, L <= 6; separation and D.
    print(" p  L    q   log I_1 (DP)        claimed             |diff|     minsep/Delta  max|y_i-y_0|")
    for p in range(1, 6):
        N = 2 ** p
        w = beta_mp(N)
        for L in range(1, 7):
            Y = stack(w, L, mpf(3))
            q = len(Y) - 1
            lI, seq = logI_mp(Y)
            diff = fabs(lI - claimed_log(p, L))
            assert diff < mpf(10) ** -35
            Delta = mpf(3) ** (1 - L) / 2 ** p
            sep = min(abs(Y[i] - Y[j]) for i in range(q + 1) for j in range(i + 1, q + 1))
            D = max(abs(Y[i] - Y[0]) for i in range(1, q + 1))
            assert sep >= Delta and fabs(D - 1) < mpf(10) ** -40
            print(f"{p:2d} {L:2d} {q:4d}  {float(lI):18.12f}  {float(claimed_log(p, L)):18.12f}"
                  f"  {float(diff):9.1e}  {float(sep / Delta):11.4f}  {float(D):.6f}")

    # tau < 1: I_tau(Y) >= I_1(Y).
    print("tau = 1/2:")
    for p, L in ((1, 3), (2, 3), (3, 2), (2, 5)):
        Y = stack(beta_mp(2 ** p), L, mpf(3))
        lt, _ = logI_mp(Y, mpf("0.5"))
        l1, _ = logI_mp(Y)
        assert lt >= l1
        print(f"   p={p} L={L}: log I_(1/2)(Y) - log I_1(Y) = {float(lt - l1):.12f} "
              f"(L log 2 = {L * math.log(2):.12f})")

    # (c): L = p.
    c = 1 / (2 * math.log(6) ** 2)
    print(f"L = p, c = 1/(2 log(6)^2) = {c:.6f}:")
    print(" p    q     log I_1        log(D/Delta)   log I_1/(log(D/Delta))^2   DP check")
    for p in range(1, 13):
        N = 2 ** p
        lI_formula = float(claimed_log(p, p))
        lDD = (p - 1) * math.log(3) + p * math.log(2)
        ratio = lI_formula / lDD ** 2
        assert ratio >= c
        chk = ""
        if p <= 7:
            Y = stack(beta_mp(N), p, mpf(3))
            lI, _ = logI_mp(Y)
            assert fabs(lI - claimed_log(p, p)) < mpf(10) ** -35
            chk = "DP agrees"
        print(f"{p:2d} {p * N:5d}  {lI_formula:14.6f}  {lDD:14.6f}  {ratio:22.6f}      {chk}")

    # (b): an explicit failure of C (D/Delta)^A for sample (A, C).
    print("first p (with L = p) where (2/3)^(p-1) 2^(p^2) > C (D/Delta)^A:")
    for A, C in ((1, 1), (2.25, 2), (5, 100), (10, 1e6)):
        p = 1
        while True:
            lhs = (p - 1) * math.log(2 / 3) + p * p * math.log(2)
            rhs = math.log(C) + A * ((p - 1) * math.log(3) + p * math.log(2))
            if lhs > rhs:
                break
            p += 1
        print(f"   A={A}, C={C}: p = {p}  (q = p 2^p = {p * 2 ** p})")

    print(f"U3 checks passed in {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()
