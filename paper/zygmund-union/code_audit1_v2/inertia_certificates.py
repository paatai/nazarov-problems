"""Paper audit 1 (version 2): independent check of the eigenvalue claims of Proposition 10.3(b) and Remark 10.4.

Method (different from both scripts in code/): Sylvester's law of inertia.  For the real symmetric matrix
    M_S = (chi_J^(t - s))_{s,t in S},  J = [-1/8, 1/8],  chi_J^(0) = 1/4,  chi_J^(r) = sin(pi r/4)/(pi r),
and a rational shift t, the number of negative pivots of an LDL^T factorization (no pivoting) of M_S - t I equals the
number of eigenvalues of M_S below t, provided no pivot vanishes.  The factorization is computed in interval
arithmetic, so a pivot whose enclosure excludes 0 has a certified sign.  sin(pi r/4) is taken exactly from
{0, +-1, +-sqrt2/2} (by r mod 8), sqrt2 and pi as rigorous enclosures.  Two interval libraries are used
(mpmath.iv and python-flint arb); both must certify the same counts.

For each claim we certify  #{eigenvalues < lo} = 0  and  #{eigenvalues < hi} = 1,  i.e.  lo < lambda_min < hi,
and (where needed)  #{eigenvalues < hi2} = 1, so that lambda_2 > hi2.
Also: R-values, disjointness, and the padding of Lemma 10.1(a), re-implemented here, in exact integer arithmetic.
Usage: python3 inertia_certificates.py > inertia_certificates.txt
"""
from fractions import Fraction
from itertools import combinations
from collections import Counter

import mpmath
from mpmath import iv
import flint
from flint import arb

iv.dps = 90
flint.ctx.prec = 320


def R(S):
    c = Counter(y - x for x, y in combinations(sorted(S), 2))
    return max(c.values(), default=0)


SIN8 = {0: (0, 0), 1: (0, 1), 2: (1, 0), 3: (0, 1), 4: (0, 0), 5: (0, -1), 6: (-1, 0), 7: (0, -1)}  # a + b*sqrt2/2


class IVLib:
    name = "mpmath.iv (90 digits)"
    sqrt2 = iv.sqrt(2)
    pi = iv.pi

    @staticmethod
    def num(x):
        if isinstance(x, Fraction):
            return iv.mpf(x.numerator) / iv.mpf(x.denominator)
        return iv.mpf(x)

    @staticmethod
    def sign(x):
        if x.a > 0:
            return 1
        if x.b < 0:
            return -1
        return 0


class ArbLib:
    name = "python-flint arb (320 bits)"
    sqrt2 = arb(2).sqrt()
    pi = arb.pi()

    @staticmethod
    def num(x):
        if isinstance(x, Fraction):
            return arb(x.numerator) / arb(x.denominator)
        return arb(x)

    @staticmethod
    def sign(x):
        if x > 0:
            return 1
        if x < 0:
            return -1
        return 0


def gram(S, lib):
    n = len(S)
    M = [[None] * n for _ in range(n)]
    quarter = lib.num(Fraction(1, 4))
    for i in range(n):
        for j in range(n):
            r = S[j] - S[i]
            if r == 0:
                M[i][j] = quarter
            else:
                a, b = SIN8[r % 8]
                M[i][j] = (lib.num(a) + lib.num(b) * lib.sqrt2 / 2) / (lib.pi * lib.num(r))
    return M


def neg_count(S, t, lib):
    """Number of eigenvalues of M_S below the rational t, certified by interval LDL^T; None if a pivot is undecided."""
    M = gram(S, lib)
    n = len(S)
    tt = lib.num(t)
    A = [[M[i][j] - (tt if i == j else 0) for j in range(n)] for i in range(n)]
    neg = 0
    for k in range(n):
        d = A[k][k]
        s = lib.sign(d)
        if s == 0:
            return None
        if s < 0:
            neg += 1
        for i in range(k + 1, n):
            l = A[i][k] / d
            for j in range(k + 1, n):
                A[i][j] = A[i][j] - l * A[k][j]
    return neg


def pad(S1, S2):
    """Lemma 10.1(a), re-implemented: M = max(1, |s|), x_j = -M 4^j <-> b_j, a_j <-> y_j = M 4^j."""
    S1, S2 = sorted(S1), sorted(S2)
    M = max([1] + [abs(s) for s in S1 + S2])
    X = [-M * 4 ** j for j in range(1, len(S2) + 1)]
    Y = [M * 4 ** j for j in range(1, len(S1) + 1)]
    A, B = sorted(S1 + X), sorted(S2 + Y)
    i = {x: b - x for x, b in zip(X, S2)}
    i.update({a: y - a for a, y in zip(S1, Y)})
    ok = (R(A) <= 1 and R(B) <= 2 and min(i.values()) >= 1 and len(set(a + i[a] for a in A)) == len(A)
          and set(a + i[a] for a in A) == set(B) and not set(A) & set(B) and set(i) == set(A))
    return ok, A, B


def certify(label, S, lo, hi, hi2=None, S1=None, S2=None):
    print("==", label)
    print("   #S = %d, R(S) = %d, min S = %d, max S = %d" % (len(S), R(S), min(S), max(S)))
    if S1 is not None:
        ok, A, B = pad(S1, S2)
        print("   R(S1) = %d, R(S2) = %d, disjoint = %s, #S1 + #S2 = %d; Lemma 10.1(a) padding is a test-case pair: %s"
              % (R(S1), R(S2), not set(S1) & set(S2), len(S1) + len(S2), ok))
    for lib in (IVLib, ArbLib):
        c_lo = neg_count(S, lo, lib)
        c_hi = neg_count(S, hi, lib)
        line = "   %-28s #eig < %s: %s ; #eig < %s: %s" % (lib.name, float(lo), c_lo, float(hi), c_hi)
        if hi2 is not None:
            line += " ; #eig < %s: %s" % (float(hi2), neg_count(S, hi2, lib))
        print(line)
    ok = all(neg_count(S, lo, lib) == 0 and neg_count(S, hi, lib) == 1 for lib in (IVLib, ArbLib))
    print("   certified: %s < lambda_min < %s : %s" % (float(lo), float(hi), ok))


if __name__ == "__main__":
    F = Fraction
    JA = [1, 5, 6, 8, 14, 24, 35, 49, 61]
    JB = [2, 3, 4, 7, 10, 12, 16, 23, 33, 47, 59]
    S = sorted(JA + JB)
    certify("Proposition 10.3(b): S = J_A u J_B", S, F(212110, 10 ** 20), F(212111, 10 ** 20),
            hi2=F(307, 10 ** 14), S1=JA, S2=JB)
    print("   hence c_test(1/4) <= lambda_min < 2.12111e-15 < 2.1212e-15, and C(J, A u B) > 1/2.12111e-15 = %.6e > 4.714e14"
          % (1 / 2.12111e-15))
    print("   #eig < 3.07e-12 = 1 certifies lambda_2 > 3.07e-12; #eig < 3.08e-12 = 2 (below) certifies lambda_2 < 3.08e-12")
    for lib in (IVLib, ArbLib):
        print("   %-28s #eig < 3.08e-12: %s" % (lib.name, neg_count(S, F(308, 10 ** 14), lib)))
    S26a = [-10, 0, 1, 4, 6, 13, 21, 40, 58, 83, 107]
    S26b = [-8, -4, 2, 3, 5, 7, 8, 15, 23, 32, 49, 71, 91, 105, 119]
    certify("Remark 10.4(3): 26-element configuration", sorted(S26a + S26b), F(138881, 10 ** 21), F(138882, 10 ** 21),
            S1=S26a, S2=S26b)
    print("   hence c_test(1/4) < 1.38882e-16 < 1.3889e-16")
    O1 = [0, 1, 4, 6, 13, 21, 31, 50, 64]
    O2 = [-4, 2, 3, 5, 7, 8, 15, 23, 32, 36, 46]
    certify("Remark 10.4(3): 20-element configuration", sorted(O1 + O2), F(16939, 10 ** 19), F(16940, 10 ** 19),
            S1=O1, S2=O2)
    certify("Remark 10.4(2): progression [0,9)", list(range(9)), F(11770, 10 ** 15), F(11771, 10 ** 15),
            S1=[0, 1, 4, 6], S2=[2, 3, 5, 7, 8])
    certify("Remark 10.4(2): progression [0,12) (single set, R = 11)", list(range(12)), F(8585, 10 ** 19), F(8586, 10 ** 19))
    # the 40-element padded union of certificate_exact.py (points -L 8^j and L^2 8^j, L = 1211)
    L = 10 * (61 + 59 + 1) + 1
    A2 = sorted(set(JA) | {-L * 8 ** j for j in range(1, len(JB) + 1)})
    B2 = sorted(set(JB) | {L * L * 8 ** j for j in range(1, len(JA) + 1)})
    print("== cross-check: padded union of certificate_exact.py, L = %d, #A' = %d, #B' = %d, R(A') = %d, R(B') = %d, disjoint = %s"
          % (L, len(A2), len(B2), R(A2), R(B2), not set(A2) & set(B2)))
    full = sorted(A2 + B2)
    for lib in (IVLib, ArbLib):
        print("   %-28s #eig < 2.12110777e-15: %s ; #eig < 2.12110778e-15: %s" % (
            lib.name, neg_count(full, F(212110777, 10 ** 23), lib), neg_count(full, F(212110778, 10 ** 23), lib)))
    print("   (paper: 2.1211078e-15 in 90-digit arithmetic)")
