"""Independent spot check of E(a^n) = r^{-s} P(|A + B| <= r), r = a^n, for the pairs of constructor_C section 3.

Method (different from code_C/golden_fixed.py): enumerate all atoms of A_J = (1-a) sum_{j<J} e_j a^j and of
B_K = (1-b) sum_{k<K} e'_k b^k (digits -1, 0, 1 with weights 1/4, 1/2, 1/4), sort B_K with cumulative weights,
and for every atom of A_J read off the B-mass of a window.  With T = a^J + b^K (tail bounds),
    P(|A_J + B_K| <= r - T) <= C(r) <= P(|A_J + B_K| <= r + T).
Double precision suffices for the shallow depths used here (r >= 1e-10, sums of size <= 2).
Standard library only.

Usage: check_E_small.py golden8|silver8|golden20 n_max
"""
import math
import sys
from bisect import bisect_left, bisect_right
from itertools import accumulate

PHI = (1 + 5 ** 0.5) / 2
PAIRS = {
    "golden8": (1 / 8, (1 / 8) ** PHI),
    "silver8": (1 / 8, (1 / 8) ** (1 + 2 ** 0.5)),
    "golden20": (1 / 20, (1 / 20) ** PHI),
}


def atoms(c, depth, start=0):
    """Atoms of (1-c) sum_{start<=j<start+depth} e_j c^j as a list of (value, weight)."""
    out = [(0.0, 1.0)]
    for j in range(start, start + depth):
        step = (1 - c) * c ** j
        out = [(v + e * step, w * (0.5 if e == 0 else 0.25)) for v, w in out for e in (-1, 0, 1)]
    return out


def bracket(a, b, r, extra_a=3):
    J = 1
    while a ** J > r * a ** extra_a:
        J += 1
    K = 1
    while b ** K > r * a ** extra_a:
        K += 1
    T = a ** J + b ** K
    xb = sorted(atoms(b, K))
    vals = [v for v, _ in xb]
    cw = [0.0] + list(accumulate(w for _, w in xb))
    J1 = min(J, 6)
    head = atoms(a, J - J1)
    tail = atoms(a, J1, start=J - J1)
    rlo, rhi = r - T, r + T
    lo = hi = 0.0
    for vh, wh in head:
        for vt, wt in tail:
            x = vh + vt
            w = wh * wt
            lo += w * (cw[bisect_right(vals, -x + rlo)] - cw[bisect_left(vals, -x - rlo)])
            hi += w * (cw[bisect_right(vals, -x + rhi)] - cw[bisect_left(vals, -x - rhi)])
    return lo, hi, J, K


def main():
    key, nmax = sys.argv[1], int(sys.argv[2])
    a, b = PAIRS[key]
    s = math.log(2) / math.log(1 / a) + math.log(2) / math.log(1 / b)
    print(f"# {key}: a={a:.6g} b={b:.12g} s={s:.6f}")
    print("# n  r  E_lo  E_hi  J  K")
    for n in range(1, nmax + 1):
        r = a ** n
        lo, hi, J, K = bracket(a, b, r)
        print(f"{n:3d} {r:.3e} {lo / r ** s:9.4f} {hi / r ** s:9.4f} {J:3d} {K:3d}")


if __name__ == "__main__":
    main()
