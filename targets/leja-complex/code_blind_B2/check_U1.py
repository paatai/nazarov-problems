"""Evidence for U1: I_1(beta^(q)) = 2^{s(q-1)} (and I_tau(beta^(q)) = tau^{-1} 2^{s(q-1)}).

Run: python3 check_U1.py
"""

import math
import time
from fractions import Fraction

from mpmath import mpf, mpc, log as mlog, fabs, expjpi

from itau import (s2, beta_mp, beta_exact, logI_brute, prefix_logF_mp, I_sq_exact,
                  v_mp)

LOG2 = mlog(2)


def main():
    t0 = time.time()

    # 1. Exact rational arithmetic for q <= 4 (all points are 0, +-1, +-i).
    for q in range(1, 5):
        val, seq = I_sq_exact(beta_exact(q))
        assert val == Fraction(4) ** s2(q - 1), (q, val)
    print("exact (Fractions), q=1..4: I_1(beta^(q))^2 == 4^{s(q-1)}  OK")

    # 2. Brute force over all 2^(q-1) switching sequences, q <= 16.
    worst = 0.0
    for q in range(1, 17):
        lb, seq = logI_brute(beta_mp(q))
        worst = max(worst, abs(lb - s2(q - 1) * math.log(2)))
        for tau in (0.5, 0.8):
            lbt, _ = logI_brute(beta_mp(q), tau)
            worst = max(worst, abs(lbt - (s2(q - 1) * math.log(2) - math.log(tau))))
    print(f"brute force, q=1..16, tau in (1, 0.8, 0.5): max |log I - log(tau^-1 2^s(q-1))| = {worst:.2e}")
    assert worst < 1e-9

    # 3. Dynamic programming in 50-digit arithmetic for all prefixes q <= Q.
    #    beta^(q) is a prefix of beta^(Q) and its denominator equals 1, so F(q) = log I.
    Q = 1025
    y = beta_mp(Q)
    for tau in (1, mpf("0.5")):
        F = prefix_logF_mp(y, tau)
        dev = max(fabs(F[q] - (s2(q - 1) * LOG2 - mlog(mpf(tau)))) for q in range(1, Q + 1))
        print(f"DP (50 digits), q=1..{Q}, tau={tau}: max |log I_tau - log(tau^-1 2^s(q-1))| = {mp_str(dev)}")
        assert dev < mpf(10) ** -40

    # 4. The polynomial omega_a(z) = prod_{k<a} (z - v_k): |omega_a(v_a)| = 2^{s(a)} and
    #    max over a fine grid of the circle <= 2^{s(a)}.
    worst_eq, worst_max = mpf(0), -1.0
    vs = [v_mp(k) for k in range(130)]
    grid = [complex(math.cos(2 * math.pi * t / 4096), math.sin(2 * math.pi * t / 4096))
            for t in range(4096)]
    for a in range(1, 129):
        val = mpf(1)
        for k in range(a):
            val *= abs(vs[a] - vs[k])
        worst_eq = max(worst_eq, fabs(val - 2 ** s2(a)))
        pts = [complex(vk) for vk in vs[:a]]
        m = max(math.prod(abs(z - p) for p in pts) for z in grid)
        worst_max = max(worst_max, m / 2 ** s2(a))
    print(f"a=1..128: max | |omega_a(v_a)| - 2^s(a) | = {mp_str(worst_eq)}; "
          f"max_grid |omega_a| / 2^s(a) = {worst_max:.12f} (must be <= 1)")
    assert worst_eq < mpf(10) ** -40 and worst_max <= 1 + 1e-12

    print(f"U1 checks passed in {time.time() - t0:.1f} s")


def mp_str(x):
    return f"{float(x):.2e}"


if __name__ == "__main__":
    main()
