"""Pruned enumeration of C(r) = P(|A+B| <= r) in exact fixed-point integer
arithmetic, for pairs (a, b~) with b~ a 160-digit rational approximation of
b = a^(1/alpha).  [numerical] evidence only.

All digit constants (1-a)a^j, (1-b~)b~^k are rounded to integer multiples of
2^-PREC (error <= 2^-(PREC+1) each); partial sums are exact integers, so a
partial sum over D digits is within D*2^-(PREC+1) of the true one.  With the
tail bound T = a^j' + b~^k' of the unprocessed digits, the returned bracket
    P(|S| <= r - T - err) <= C(r) <= P(|S| <= r + T + err)
is rigorous for the pair (a, b~), up to floating-point summation of the
weights (positive numbers, relative error < 1e-12).

usage: python3 golden_fixed.py CASE n1 n2      (r = a^n)
"""
import sys
from fractions import Fraction as F

import mpmath as mp

mp.mp.dps = 170
PREC = 600                      # binary digits of the fixed-point grid
ONE = 1 << PREC
PHI = (1 + mp.sqrt(5)) / 2
CASES = {
    "golden8": (F(1, 8), 1 / PHI),
    "silver8": (F(1, 8), mp.sqrt(2) - 1),
    "golden20": (F(1, 20), 1 / PHI),
    # controls: rational alpha = convergents of 1/phi (P^s = 0 for these)
    "rat12": (F(1, 8), mp.mpf(1) / 2),
    "rat23": (F(1, 8), mp.mpf(2) / 3),
    "rat35": (F(1, 8), mp.mpf(3) / 5),
    "rat58": (F(1, 8), mp.mpf(5) / 8),
}


def rat(x, digits=160):
    return F(int(mp.nint(x * mp.mpf(10) ** digits)), 10 ** digits)


def fix(fr):
    """nearest integer to fr * 2^PREC"""
    return (fr.numerator * ONE * 2 + fr.denominator) // (2 * fr.denominator)


def corr_fixed(a, b, r, tol=F(1, 1000)):
    """a, b, r Fractions. Returns (C_lo, C_hi, peak survivors)."""
    sums = {0: 1.0}             # partial sum (integer) -> total weight
    ja = kb = 0
    ta, tb = F(1), F(1)          # a^ja, b^kb (exact)
    peak = 1
    rr = fix(r)
    D = 0
    while ta + tb > tol * r:
        if (1 - a) * ta >= (1 - b) * tb:
            c = fix((1 - a) * ta)
            ta *= a
            ja += 1
        else:
            c = fix((1 - b) * tb)
            tb *= b
            kb += 1
        D += 1
        bound = rr + fix(ta + tb) + D + 1
        new = {}
        for s, w in sums.items():
            for d, p in ((-c, 0.25), (0, 0.5), (c, 0.25)):
                t = s + d
                if -bound <= t <= bound:
                    new[t] = new.get(t, 0.0) + p * w
        sums = new
        peak = max(peak, len(sums))
    slack = fix(ta + tb) + D + 1
    lo = sum(w for s, w in sums.items() if abs(s) <= rr - slack)
    hi = sum(w for s, w in sums.items() if abs(s) <= rr + slack)
    return lo, hi, peak


def main():
    key = sys.argv[1]
    n1, n2 = int(sys.argv[2]), int(sys.argv[3])
    a, alpha = CASES[key]
    b = rat(mp.power(mp.mpf(a.numerator) / a.denominator, 1 / alpha))
    da = mp.log(2) / mp.log(1 / mp.mpf(a.numerator / a.denominator))
    db = mp.log(2) / mp.log(1 / (mp.mpf(b.numerator) / b.denominator))
    s = float(da + db)
    print(f"# {key} (fixed point 2^-{PREC}): a={float(a):.6g} b={float(b):.12g} "
          f"alpha={float(alpha):.10f} d_a={float(da):.6f} d_b={float(db):.6f} s={s:.6f}")
    print("# n  r=a^n  E_lo  E_hi  peak_survivors")
    for n in range(n1, n2 + 1):
        r = a ** n
        lo, hi, peak = corr_fixed(a, b, r)
        rs = float(mp.power(mp.mpf(r.numerator) / r.denominator, s))
        print(f"{n:4d} {float(r):.3e} {lo / rs:9.4f} {hi / rs:9.4f} {peak:9d}")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
