"""Proposition 10.3: independent checks, without ball arithmetic.

(1) Brute force over all 2^l labelings of {0..l-1} (bitmasks): does {0..l-1} split as Sidon u (R <= 2)?
    Also counts all valid splittings.
(2) The witness S_* = J_A u J_B: R(J_A) <= 1, R(J_B) <= 2, disjoint.
(3) A padding different from the one of Lemma 10.1, built explicitly:
    A' = J_A u {-L 8^j : j <= #J_B}, B' = J_B u {L^2 8^j : j <= #J_A}, L = 10(max|J_A| + max|J_B| + 1) + 1;
    checks R(A') <= 1, R(B') <= 2, A' n B' = {}, #A' = #B', and that the sorted matching gives displacements
    i(a) >= 1 with B' = {a + i(a)}.
(4) An exact certificate of the Rayleigh quotient: for J = [-1/8, 1/8] the Gram entries are
    sin(pi r/4)/(pi r) with sin(pi r/4) in {0, +-1, +-sqrt2/2}, so for a rational vector v
        <T_J v, v>/|v|^2 = 1/4 + (alpha + beta sqrt2) / (pi |v|^2),   alpha, beta, |v|^2 in Q (exact Fractions),
    evaluated with mpmath interval arithmetic.
(5) lambda_min of T_J on the full padded set A' u B' (40 frequencies, some ~1e14), 90 digits: must be <= (4).
(6) Steps (3) and (4) for the independent 26-element witness of Remark 10.4(3).
Usage: python3 certificate_exact.py > certificate_exact.txt   (a few seconds; needs mpmath)
"""
from fractions import Fraction
from itertools import combinations
import mpmath as mp


def Rmax(S):
    """max over d > 0 of #{(x, y) in S^2 : x - y = d} (= R(S) of the paper)."""
    cnt = {}
    for x, y in combinations(sorted(S), 2):
        cnt[y - x] = cnt.get(y - x, 0) + 1
    return max(cnt.values()) if cnt else 0


def splits_brute(l):
    good = []
    for mask in range(1 << l):
        JA = [j for j in range(l) if mask >> j & 1]
        JB = [j for j in range(l) if not mask >> j & 1]
        if Rmax(JA) <= 1 and Rmax(JB) <= 2:
            good.append((JA, JB))
    return good


print("(1) splittings of {0..l-1} as Sidon u (R<=2), brute force over 2^l labelings")
for l in range(1, 13):
    g = splits_brute(l)
    print("  l = %2d: %5d valid labelings%s" % (l, len(g), ("  e.g. " + str(g[0])) if g else ""))
JA9, JB9 = [0, 1, 4, 6], [2, 3, 5, 7, 8]
print("  stated splitting of [0,9): R(J_A) = %d, R(J_B) = %d, disjoint = %s, union = [0,9): %s" % (
    Rmax(JA9), Rmax(JB9), not set(JA9) & set(JB9), sorted(JA9 + JB9) == list(range(9))))

JA = [1, 5, 6, 8, 14, 24, 35, 49, 61]
JB = [2, 3, 4, 7, 10, 12, 16, 23, 33, 47, 59]
S = sorted(JA + JB)
print("(2) witness: R(J_A) = %d, R(J_B) = %d, disjoint = %s, #S = %d, R(S) = %d, diam = %d" % (
    Rmax(JA), Rmax(JB), not set(JA) & set(JB), len(S), Rmax(S), S[-1] - S[0]))


def pad(A, B):
    """A' = A u {-L 8^j : j <= n_B}, B' = B u {L^2 8^j : j <= n_A}, L > 10(max|A| + max|B| + 1)."""
    mA = max((abs(a) for a in A), default=0)
    mB = max((abs(b) for b in B), default=0)
    L = 10 * (mA + mB + 1) + 1
    A2 = sorted(set(A) | {-L * 8 ** j for j in range(1, len(B) + 1)})
    B2 = sorted(set(B) | {L * L * 8 ** j for j in range(1, len(A) + 1)})
    return L, A2, B2


def report_padding(JA, JB, tag):
    L, A2, B2 = pad(JA, JB)
    disp = [b - a for a, b in zip(A2, B2)]
    print("%s padding with L = %d: #A' = %d, #B' = %d, R(A') = %d, R(B') = %d, disjoint = %s, min i = %d, "
          "B' = {a + i(a)}: %s, J_A in A': %s, J_B in B': %s" % (
              tag, L, len(A2), len(B2), Rmax(A2), Rmax(B2), not set(A2) & set(B2), min(disp),
              sorted(a + d for a, d in zip(A2, disp)) == B2, set(JA) <= set(A2), set(JB) <= set(B2)))
    return A2, B2


A2, B2 = report_padding(JA, JB, "(3)")


def gram_mp(T, m):
    n = len(T)
    M = mp.matrix(n, n)
    for i in range(n):
        for j in range(n):
            r = T[i] - T[j]
            M[i, j] = m if r == 0 else mp.sin(mp.pi * r * m) / (mp.pi * r)
    return M


def exact_certificate(S, tag, threshold):
    mp.mp.dps = 60
    E, Q = mp.eigsy(gram_mp(S, mp.mpf(1) / 4))
    k = min(range(len(S)), key=lambda i: E[i])
    print("%s 60-digit lambda_min on L^2_S (#S = %d): %s" % (tag, len(S), mp.nstr(E[k], 20)))
    # rational vector: round the eigenvector to 30 decimal digits
    v = [Fraction(int(mp.nint(Q[i, k] * mp.mpf(10) ** 30)), 10 ** 30) for i in range(len(S))]
    SIN = {0: (0, 0), 1: (0, 1), 2: (1, 0), 3: (0, 1), 4: (0, 0), 5: (0, -1), 6: (-1, 0), 7: (0, -1)}
    # sin(pi r/4) = a + b*sqrt2/2 with (a, b) = SIN[r mod 8]
    alpha, beta2, nv = Fraction(0), Fraction(0), Fraction(0)
    for i in range(len(S)):
        nv += v[i] * v[i]
        for j in range(len(S)):
            r = S[i] - S[j]
            if r == 0:
                continue
            a, b = SIN[r % 8]
            alpha += v[i] * v[j] * Fraction(a, r)
            beta2 += v[i] * v[j] * Fraction(b, 2 * r)
    iv = mp.iv
    iv.dps = 80
    num = iv.mpf(alpha.numerator) / alpha.denominator + iv.mpf(beta2.numerator) / beta2.denominator * iv.sqrt(2)
    q = iv.mpf(1) / 4 + num / (iv.pi * (iv.mpf(nv.numerator) / nv.denominator))
    print("    exact-rational v (30 digits), interval Rayleigh quotient: [%s, %s]" % (
        mp.nstr(mp.mpf(q.a), 25), mp.nstr(mp.mpf(q.b), 25)))
    print("    upper end < %s: %s ; 1/upper end = %s" % (
        threshold, q.b < mp.mpf(threshold), mp.nstr(1 / mp.mpf(q.b), 8)))
    return q


exact_certificate(S, "(4)", "2.1212e-15")

mp.mp.dps = 90
full = sorted(A2 + B2)
w = mp.eigsy(gram_mp(full, mp.mpf(1) / 4), eigvals_only=True)
print("(5) lambda_min of T_J on the padded test-case union (#=%d, max |freq| = %.3e), 90 digits: %s" % (
    len(full), float(max(abs(x) for x in full)), mp.nstr(min(w), 20)))

JA26 = [-10, 0, 1, 4, 6, 13, 21, 40, 58, 83, 107]
JB26 = [-8, -4, 2, 3, 5, 7, 8, 15, 23, 32, 49, 71, 91, 105, 119]
S26 = sorted(JA26 + JB26)
print("(6) 26-element witness: R(J_A) = %d, R(J_B) = %d, disjoint = %s, #S = %d, R(S) = %d, diam = %d" % (
    Rmax(JA26), Rmax(JB26), not set(JA26) & set(JB26), len(S26), Rmax(S26), S26[-1] - S26[0]))
report_padding(JA26, JB26, "   ")
exact_certificate(S26, "   ", "1.3889e-16")
