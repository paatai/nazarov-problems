"""Proposition 10.3(b): rigorous certificate for an explicit test-case pair and an arc J of length 1/4.

Given S = S1 u S2 with S1 Sidon, R(S2) <= 2, S1, S2 disjoint (here S1 = J_A, S2 = J_B or other witnesses),
  (1) build an explicit test-case pair A ⊇ S1, B ⊇ S2 by the padding construction of Lemma 10.1 and verify it;
  (2) compute in high precision (mpmath, 100 digits) the bottom eigenvector v of
          M_S = (chi_J^(y - x))_{x,y in S},   J = [-1/8, 1/8],   chi_J^(r) = sin(pi r/4)/(pi r), chi_J^(0) = 1/4,
      round v to a vector of exact dyadic rationals, and enclose the Rayleigh quotient
          q(v) = v^T M_S v / v^T v
      with ball arithmetic (python-flint / Arb, 512 bits).  By the min-max principle and monotonicity of
      C(J, .) in the spectrum,  c_test(1/4) <= lambda_min(T_J on L^2_{A u B}) <= lambda_min(M_S) <= q(v),
      and  C(J, A u B) >= C(J, S) >= 1/q(v).
  (3) independently, enclose all eigenvalues of M_S with Arb's rigorous eigenvalue routine.
Finally, for comparison (Remark 10.4(2)), enclose lambda_min(M_S) for the single set S = {0..11}, R(S) = 11.
Usage: python3 certificate_arb.py > certificate_arb.txt   (a few seconds; needs python-flint and mpmath)
"""
import sys
from itertools import combinations
from collections import Counter
from fractions import Fraction

import mpmath
import flint
from flint import arb, arb_mat, acb_mat, fmpq

flint.ctx.prec = 512
mpmath.mp.dps = 100


def R(S):
    c = Counter(y - x for x, y in combinations(sorted(S), 2))
    return max(c.values(), default=0)


def pad_to_test_case(S1, S2):
    """Padding construction of Lemma 10.1: A = S1 u X, B = S2 u Y, i : A -> N, B = {a + i(a)}."""
    S1, S2 = sorted(S1), sorted(S2)
    M = max(abs(t) for t in S1 + S2) or 1
    X = [-M * 4 ** j for j in range(1, len(S2) + 1)]   # matched with S2
    Y = [M * 4 ** j for j in range(1, len(S1) + 1)]    # matched with S1
    A = sorted(S1 + X)
    B = sorted(S2 + Y)
    disp = {}
    for x, b in zip(X, S2):
        disp[x] = b - x
    for a, y in zip(S1, Y):
        disp[a] = y - a
    return A, B, disp


def check_test_case(A, B, disp):
    assert R(A) <= 1, "A not Sidon"
    assert R(B) <= 2, "R(B) > 2"
    assert set(disp) == set(A)
    assert all(d >= 1 for d in disp.values()), "displacement not in N"
    img = [a + disp[a] for a in A]
    assert len(set(img)) == len(A) and set(img) == set(B), "B != {a + i(a)} or #B != #A"
    assert not set(A) & set(B), "A, B not disjoint"
    return True


def chi_mp(r):
    if r == 0:
        return mpmath.mpf(1) / 4
    return mpmath.sin(mpmath.pi * r / 4) / (mpmath.pi * r)


def chi_arb(r):
    if r == 0:
        return arb(1) / 4
    return (arb(r) / 4).sin_pi() / (arb.pi() * r)


def certify(S1, S2, label, verbose=True):
    S1, S2 = sorted(S1), sorted(S2)
    assert not set(S1) & set(S2)
    assert R(S1) <= 1 and R(S2) <= 2
    A, B, disp = pad_to_test_case(S1, S2)
    check_test_case(A, B, disp)
    S = sorted(S1 + S2)
    n = len(S)
    Mmp = mpmath.matrix(n, n)
    for a in range(n):
        for b in range(n):
            Mmp[a, b] = chi_mp(S[b] - S[a])
    E, Q = mpmath.eigsy(Mmp)
    idx = min(range(n), key=lambda k: E[k])
    lam_mp = E[idx]
    v = [Q[a, idx] for a in range(n)]
    # exact dyadic rationals, 200 significant bits
    vq = []
    for t in v:
        man, exp = mpmath.frexp(t)
        num = int(mpmath.nint(man * mpmath.mpf(2) ** 200))
        vq.append(Fraction(num, 1) * Fraction(2) ** (int(exp) - 200))
    va = [arb(fmpq(t.numerator, t.denominator)) for t in vq]
    Ma = [[chi_arb(S[b] - S[a]) for b in range(n)] for a in range(n)]
    num = arb(0)
    for a in range(n):
        for b in range(n):
            num += va[a] * Ma[a][b] * va[b]
    den = sum((t * t for t in va), arb(0))
    q = num / den
    Cl = den / num
    ok_c = q < arb("2.1212e-15")
    ok_C = Cl > arb("4.7e14")
    # independent rigorous enclosure of all eigenvalues
    try:
        ev = acb_mat(arb_mat(Ma)).eig(algorithm="rump")
        ev_re = sorted((e.real for e in ev), key=lambda z: float(z.mid()))
        lam_encl = ev_re[0]
        lam2 = ev_re[1]
    except Exception as exc:  # pragma: no cover
        lam_encl, lam2 = None, None
        print("eig enclosure failed:", exc)
    if verbose:
        print(f"== {label}")
        print("  S1 (Sidon part)   =", S1, " R =", R(S1))
        print("  S2 (R<=2 part)    =", S2, " R =", R(S2))
        print("  R(S1 u S2) =", R(S), "  #S =", n)
        print("  padded test case: #A = #B =", len(A), " max|elt| =", max(abs(t) for t in A + B))
        print("  A =", A)
        print("  B =", B)
        print("  lambda_min (mpmath, 100 digits) =", mpmath.nstr(lam_mp, 20))
        print("  Rayleigh quotient ball q(v)     =", q.str(20, radius=True))
        print("  1/q(v) ball (lower bd for C)    =", Cl.str(20, radius=True))
        print("  q(v) < 2.1212e-15 rigorously:", ok_c, "  1/q(v) > 4.7e14 rigorously:", ok_C)
        if lam_encl is not None:
            print("  Arb enclosure of lambda_min      =", lam_encl.str(20, radius=True))
            print("  Arb enclosure of lambda_2        =", lam2.str(10, radius=True))
    return dict(lam=lam_mp, q=q, C=Cl, ok_c=ok_c, ok_C=ok_C, A=A, B=B, disp=disp)


if __name__ == "__main__":
    JA = [1, 5, 6, 8, 14, 24, 35, 49, 61]
    JB = [2, 3, 4, 7, 10, 12, 16, 23, 33, 47, 59]
    res = certify(JA, JB, "witness of Proposition 10.3(b): S1 = J_A, S2 = J_B")
    # independent witness found by a greedy search (window [-4, 64], start = a splitting of {0..8}, 20 elements)
    OA = [0, 1, 4, 6, 13, 21, 31, 50, 64]
    OB = [-4, 2, 3, 5, 7, 8, 15, 23, 32, 36, 46]
    res_own = certify(OA, OB, "independent witness, 20 elements (greedy search)")
    # larger independent witness (greedy search, window [-20, 120], 26 elements)
    certify([-10, 0, 1, 4, 6, 13, 21, 40, 58, 83, 107],
            [-8, -4, 2, 3, 5, 7, 8, 15, 23, 32, 49, 71, 91, 105, 119],
            "independent witness, 26 elements (greedy search, window [-20,120])")
    # also the 9-term progression {0..8} with a splitting found by splittings.py, and {0..7}
    certify([0, 1, 4, 6], [2, 3, 5, 7, 8], "9-term progression {0..8}")
    certify([0, 1, 4, 6], [2, 3, 5, 7], "8-term progression {0..7}")
    print("\ndisplacements of the padded pair for J_A, J_B:")
    print(" ", sorted(res["disp"].items()))
    print("displacements of the padded pair for the independent 20-element witness:")
    print(" ", sorted(res_own["disp"].items()))
    S12 = list(range(12))
    M12 = arb_mat([[chi_arb(t - s) for t in S12] for s in S12])
    ev12 = sorted((e.real for e in acb_mat(M12).eig(algorithm="rump")), key=lambda z: float(z.mid()))
    print("\nfor comparison, the single set {0..11} (R = %d):" % R(S12))
    print("  Arb enclosure of lambda_min      =", ev12[0].str(20, radius=True))
