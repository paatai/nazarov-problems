"""Exact check of R1: beta_{k,l} = 2 pi k l [P_{k+l-2}(0) - P_{k-1}(0) P_{l-1}(0)].

Prints beta_{k,l}/(2 pi) as exact rationals and checks, for all k,l <= KMAX:
  * beta_{1,l} = beta_{k,1} = 0 (every l, k);
  * for odd k,l >= 3: beta_{k,l} != 0 and sign = (-1)^((k+l-2)/2);
  * the closed form  beta_{k,l}/(2 pi k l) = (-1)^(a+b) 4^-(a+b) [C(2a+2b,a+b) - C(2a,a) C(2b,b)],
    k = 2a+1, l = 2b+1, and positivity of the bracket (Vandermonde).
P_n(0) is computed independently from the Legendre recursion (n+1)P_{n+1} = (2n+1) x P_n - n P_{n-1} at x = 0.
"""
from fractions import Fraction
from math import comb

KMAX = 61


def legendre_at_zero(nmax):
    p = [Fraction(1), Fraction(0)]
    for n in range(1, nmax):
        p.append(Fraction(-n, n + 1) * p[n - 1])
    return p


P0 = legendre_at_zero(2 * KMAX + 2)


def beta_over_2pi(k, l):
    return k * l * (P0[k + l - 2] - P0[k - 1] * P0[l - 1])


def main():
    out = []
    bad = 0
    for l in range(1, KMAX + 1):
        if beta_over_2pi(1, l) != 0 or beta_over_2pi(l, 1) != 0:
            bad += 1
            out.append(f"FAIL beta_1,{l} or beta_{l},1 nonzero")
    nodd = 0
    minabs = None
    for k in range(3, KMAX + 1, 2):
        for l in range(3, KMAX + 1, 2):
            b = beta_over_2pi(k, l)
            a_, b_ = (k - 1) // 2, (l - 1) // 2
            bracket = comb(2 * a_ + 2 * b_, a_ + b_) - comb(2 * a_, a_) * comb(2 * b_, b_)
            closed = k * l * Fraction((-1) ** (a_ + b_) * bracket, 4 ** (a_ + b_))
            sign_expected = (-1) ** ((k + l - 2) // 2)
            ok = (b != 0) and ((b > 0) == (sign_expected > 0)) and (b == closed) and bracket > 0
            if not ok:
                bad += 1
                out.append(f"FAIL k={k} l={l} beta/2pi={b}")
            nodd += 1
            r = abs(b) / (k * l)
            minabs = r if minabs is None or r < minabs else minabs
    out.append(f"checked beta_1,l = beta_k,1 = 0 for 1 <= k,l <= {KMAX}")
    out.append(f"checked {nodd} odd pairs 3 <= k,l <= {KMAX}: nonzero, sign (-1)^((k+l-2)/2), closed form, bracket > 0")
    out.append(f"min over these pairs of |beta_kl|/(2 pi k l) = {float(minabs):.3e}")
    out.append("failures: %d" % bad)
    out.append("")
    out.append("table beta_{k,l}/(2 pi) (exact), odd k,l <= 9:")
    for k in range(1, 10, 2):
        out.append("  k=%d: " % k + ", ".join(f"l={l}: {beta_over_2pi(k, l)}" for l in range(1, 10, 2)))
    out.append("examples: beta_33 = 2pi*%s = 9pi/4 ; beta_35 = 2pi*%s = -15pi/4"
               % (beta_over_2pi(3, 3), beta_over_2pi(3, 5)))
    out.append("even/mixed examples (formula holds for all k,l; R1 only concerns odd): beta_22/2pi = %s, beta_23/2pi = %s, beta_24/2pi = %s"
               % (beta_over_2pi(2, 2), beta_over_2pi(2, 3), beta_over_2pi(2, 4)))
    print("\n".join(out))


if __name__ == "__main__":
    main()
