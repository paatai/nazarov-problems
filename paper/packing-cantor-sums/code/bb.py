"""Pruned exact enumeration of C(r) = P(|A + B| <= r) (numerical evidence only).

Digits of A and B are processed in order of decreasing size. A partial sum S
is discarded as soon as |S| > r + T, where T = a^{j'} + b^{k'} bounds the
unprocessed tails. The loop stops once T <= tol * r, and returns exact bounds
    P(|S| <= r - T) <= C(r) <= P(|S| <= r + T).
Partial sums are kept in double-double arithmetic (about 1e-32 relative), so
radii far below 1e-16 are reliable. Digit constants are exact Fractions split
into two doubles.
Output: E(r) = r^{-s} C(r) (lower/upper) and the survivor count.
"""
import sys
from fractions import Fraction as F
import numpy as np


def two_sum(x, y):
    s = x + y
    bb = s - x
    return s, (x - (s - bb)) + (y - bb)


def dd_add(xh, xl, yh, yl):
    s, e = two_sum(xh, yh)
    e = e + (xl + yl)
    hi = s + e
    return hi, e - (hi - s)


def split(fr):
    hi = float(fr)
    return hi, float(fr - F(hi))


def corr_bb(a, b, r, tol=1e-3, cap=6e7):
    """a, b, r are Fractions. Returns (C_lo, C_hi, max survivors)."""
    ev = []
    ja = kb = 0
    sh = np.zeros(1)
    sl = np.zeros(1)
    w = np.ones(1)
    peak = 1
    fa, fb = float(a), float(b)
    rf = float(r)
    while True:
        ta = fa ** ja
        tb = fb ** kb
        if ta + tb <= tol * rf:
            break
        if (1 - fa) * ta >= (1 - fb) * tb:
            c = (1 - a) * a ** ja
            ja += 1
        else:
            c = (1 - b) * b ** kb
            kb += 1
        ch, cl = split(c)
        h1, l1 = dd_add(sh, sl, -ch, -cl)
        h3, l3 = dd_add(sh, sl, ch, cl)
        sh = np.concatenate((h1, sh, h3))
        sl = np.concatenate((l1, sl, l3))
        w = np.concatenate((0.25 * w, 0.5 * w, 0.25 * w))
        T = fa ** ja + fb ** kb
        keep = np.abs(sh) <= rf + T + 1e-300
        sh, sl, w = sh[keep], sl[keep], w[keep]
        peak = max(peak, sh.size)
        if sh.size > cap:
            raise MemoryError(f"survivors {sh.size} exceed cap")
    T = fa ** ja + fb ** kb
    v = sh + sl
    lo = float(w[np.abs(v) <= rf - T].sum())
    hi = float(w[np.abs(v) <= rf + T].sum())
    return lo, hi, peak


def dims(a, b):
    da = np.log(2) / np.log(1 / a)
    db = np.log(2) / np.log(1 / b)
    return da, db, da + db


def run(a, b, base, n1, n2, label, step=1):
    af, bf = float(a), float(b)
    da, db, s = dims(af, bf)
    print(f"# {label}: a={af:.6g} b={bf:.6g} s={s:.6f} theta={np.log(bf)/np.log(af):.8f}")
    print("# n  r  E_lo  E_hi  peak_survivors")
    n = n1
    while n <= n2 + 1e-9:
        r = F(base) ** int(n) if float(n).is_integer() else F(float(base) ** n)
        try:
            lo, hi, peak = corr_bb(a, b, r)
        except MemoryError as exc:
            print(f"# stop at n={n}: {exc}")
            break
        rf = float(r)
        print(f"{n:6.2f} {rf:.3e} {lo / rf ** s:9.4f} {hi / rf ** s:9.4f} {peak:9d}")
        sys.stdout.flush()
        n += step


CASES = {
    "irr1": (F(1, 10), F(13, 100), F(1, 10)),
    "irr2": (F(3, 20), F(27, 100), F(3, 20)),
    "irr3": (F(1, 20), F(7, 100), F(1, 20)),
    "irr4": (F(1, 5), F(1, 4), F(1, 5)),
    "irr5": (F(1, 10), F(1, 5), F(1, 10)),
    "irr6": (F(3, 20), F(1, 5), F(3, 20)),
    "rat2": (F(1, 9), F(1, 3), F(1, 3)),
    "near": (F(1, 100), F(1001, 10000), F(1001, 10000)),
    "crit": (F(1, 5), F(2 ** (-1 / (1 - np.log(2) / np.log(5)))), F(1, 5)),
}

if __name__ == "__main__":
    key = sys.argv[1]
    n1, n2 = float(sys.argv[2]), float(sys.argv[3])
    step = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
    a, b, base = CASES[key]
    run(a, b, base, n1, n2, key, step)
