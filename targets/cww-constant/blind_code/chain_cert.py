"""Rigorous (ball arithmetic, python-flint arb) certificate for the anchor-chain lower bound.

Uses only non-computer-assisted facts from the paper:
  (P1) Bellman inequality B(M[u,v]) >= (B(u)+B(v))/2 for all real u,v  (Sec. 2.3);
  (P2) B(1) >= 1/2  (test function h_I);
  (P3) B = c Phi on [sqrt3, inf)  (Sec. 2.6);
  (P4) B/Phi nondecreasing, hence B <= c Phi everywhere  (Sec. 2.4).
Chain: a_1 = 1, a_k = M[a_{k-1}, y_k] with rational y_k >= sqrt3.  Then
  B(a_m) >= 2^{-m} + c * sum_{k=2}^m 2^{k-m-1} Phi(y_k)  and  B(a_m) <= c Phi(a_m)
  ==>  c >= 2^{-m} / D_m,  D_m = Phi(a_m) - sum_{k=2}^m 2^{k-m-1} Phi(y_k)  (if D_m > 0).
"""
from fractions import Fraction
from flint import arb, ctx

ctx.prec = 256
SQRT_PI_2 = (arb.pi() / 2).sqrt()
SQRT2 = arb(2).sqrt()


def Phi(x):
    return SQRT_PI_2 * (x / SQRT2).erfc()


def M(a, b):
    return (a + b) / (4 + (a - b) ** 2).sqrt()


# optimiser output (chain.py, m = 9), rounded to rationals
Y_FLOAT = ["2.64385025", "1.99926818", "1.79695936", "1.74586858", "1.73472176",
           "1.73267513", "1.73220387", "1.73208450", "1.73205916"]


def certify(ystrs):
    ys = [Fraction(s) for s in ystrs]
    for y in ys:
        assert y * y >= 3, "y_k must be >= sqrt3"
    a = arb(1)
    acc = arb(0)
    best = None
    rows = []
    for m, y in enumerate(ys, start=2):
        ya = arb(y.numerator) / y.denominator
        a = M(a, ya)
        acc = acc / 2 + Phi(ya) / 2
        D = Phi(a) - acc
        assert D > 0
        L = arb(2) ** (-m) / D
        rows.append((m, a, L))
        if best is None or L.lower() > best.lower():
            best = L
    return rows, best


def floor_decimal(x, digits):
    """decimal string <= x (x an exact arb, e.g. a ball endpoint), truncated to `digits` decimals."""
    man, exp = x.man_exp()
    q = Fraction(int(man)) * Fraction(2) ** int(exp)
    k = (q.numerator * 10 ** digits) // q.denominator
    s = str(k).rjust(digits + 1, "0")
    return s[:-digits] + "." + s[-digits:]


if __name__ == "__main__":
    rows, best = certify(Y_FLOAT)
    for m, a, L in rows:
        print(f"m={m:2d}  a_m in {a.str(20)}   c >= {floor_decimal(L.lower(), 19)}")
    print("CERTIFIED: c >=", floor_decimal(best.lower(), 15))
