"""Rigorous brackets for E(r) = r^{-s} P(|A+B| <= r) for pairs with a badly
approximable ratio alpha = log a / log b, using constructor A's exact pruned
enumeration corr_bb (code_A/bb.py, imported, not modified).

b is irrational here; we use a 40-digit rational approximation b~ of b and
report the brackets for the pair (a, b~).  The digits (1-b)b^k change by a
relative amount < k*1e-38, far below the bracket tolerance for r >= 1e-30,
so the numbers describe the intended pair up to that perturbation; they are
[numerical] evidence only.

usage: python3 golden_E.py CASE n1 n2      (r = a^n, n = n1..n2)
"""
import sys
import os
from fractions import Fraction as F

import mpmath as mp

sys.dont_write_bytecode = True   # code_A is read-only for this script
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "code_A"))
from bb import corr_bb, dims  # noqa: E402

mp.mp.dps = 50


def rat(x, digits=40):
    return F(int(mp.nint(x * mp.mpf(10) ** digits)), 10 ** digits)


def pair(a, alpha):
    """b with log a / log b = alpha, i.e. b = a^(1/alpha)."""
    return rat(mp.power(mp.mpf(a.numerator) / a.denominator, 1 / alpha))


PHI = (1 + mp.sqrt(5)) / 2
CASES = {
    # alpha = 1/phi = [0;1,1,1,...]
    "golden8": (F(1, 8), 1 / PHI),
    # alpha = sqrt2 - 1 = [0;2,2,2,...]
    "silver8": (F(1, 8), mp.sqrt(2) - 1),
    # alpha = 1/phi with a = 1/20
    "golden20": (F(1, 20), 1 / PHI),
}


def main():
    key = sys.argv[1]
    n1, n2 = int(sys.argv[2]), int(sys.argv[3])
    a, alpha = CASES[key]
    b = pair(a, alpha)
    da, db, s = dims(float(a), float(b))
    print(f"# {key}: a={float(a):.6g} b={float(b):.10g} alpha={float(alpha):.10f} "
          f"d_a={da:.6f} d_b={db:.6f} s={s:.6f}")
    print("# n  r=a^n  E_lo  E_hi  peak_survivors")
    for n in range(n1, n2 + 1):
        r = a ** n
        try:
            lo, hi, peak = corr_bb(a, b, r)
        except MemoryError as exc:
            print(f"# stop at n={n}: {exc}")
            break
        rf = float(r)
        print(f"{n:4d} {rf:.3e} {lo / rf ** s:9.4f} {hi / rf ** s:9.4f} {peak:9d}")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
