"""Paper audit 2 (version 2): independent rigorous check of the eigenvalue claims of Proposition 10.3(b),
Remark 10.4 and "The computations", by Sylvester's law of inertia.

For J = [-1/8, 1/8] and finite S, M_S = (chat_J(t - s)), chat_J(0) = 1/4, chat_J(r) = sin(pi r/4)/(pi r).
For a real t, an LDL^T factorization of M_S - t I without pivoting is computed in Arb ball arithmetic (python-flint,
640 bits). If no pivot ball contains 0, the exact pivots are nonzero with the signs of the balls, and the number of
negative pivots is the number of eigenvalues of M_S below t. So
    neg(t_lo) = j - 1 and neg(t_hi) = j   <=>   t_lo < lambda_j(M_S) < t_hi   (rigorously).
This is independent of both certificate scripts (no eigenvector, no Rayleigh quotient, no Rump enclosure).
Also checked: R-values, sizes and ranges of the witness sets, and the two paddings of the 20-element witness.
Usage: python3 check_inertia.py > check_inertia.txt
"""
from collections import Counter
from itertools import combinations

from flint import arb, ctx

ctx.prec = 640


def R(S):
    return max(Counter(y - x for x, y in combinations(sorted(S), 2)).values(), default=0)


def gram(S):
    n = len(S)
    M = [[None] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            r = S[j] - S[i]
            M[i][j] = arb(1) / 4 if r == 0 else arb.sin_pi(arb(r) / 4) / (arb.pi() * r)
    return M


def neg_count(M, t):
    """number of eigenvalues of M below t, or None if some pivot ball contains 0"""
    n = len(M)
    L = [[arb(0)] * n for _ in range(n)]
    d = [arb(0)] * n
    for k in range(n):
        s = M[k][k] - t
        for j in range(k):
            s -= L[k][j] * L[k][j] * d[j]
        d[k] = s
        if not (s > 0 or s < 0):
            return None
        for i in range(k + 1, n):
            u = M[i][k]
            for j in range(k):
                u -= L[i][j] * L[k][j] * d[j]
            L[i][k] = u / s
    return sum(1 for x in d if x < 0)


def bracket(S, j, lo, hi, label):
    """lo, hi: strings 'x' or 'x+-e' (meaning x - e resp. x + e, computed in ball arithmetic)"""
    def val(s, sign):
        if "+-" in s:
            x, e = s.split("+-")
            return arb(x) + sign * arb(e)
        return arb(s)
    M = gram(S)
    a, b = neg_count(M, val(lo, -1)), neg_count(M, val(hi, 1))
    ok = (a == j - 1 and b == j)
    print("  %-52s lambda_%d in (%s, %s): %s  [neg counts %s, %s]" % (label, j, lo.replace("+-", " - "),
                                                                       hi.replace("+-", " + "), ok, a, b))
    return ok


JA = [1, 5, 6, 8, 14, 24, 35, 49, 61]
JB = [2, 3, 4, 7, 10, 12, 16, 23, 33, 47, 59]
S = sorted(JA + JB)
S20a = [0, 1, 4, 6, 13, 21, 31, 50, 64]
S20b = [-4, 2, 3, 5, 7, 8, 15, 23, 32, 36, 46]
S26a = [-10, 0, 1, 4, 6, 13, 21, 40, 58, 83, 107]
S26b = [-8, -4, 2, 3, 5, 7, 8, 15, 23, 32, 49, 71, 91, 105, 119]
S26 = sorted(S26a + S26b)
S20 = sorted(S20a + S20b)

print("witness sets")
print("  J_A: R = %d; J_B: R = %d; disjoint: %s; #S = %d; R(S) = %d; min S = %d, max S = %d" % (
    R(JA), R(JB), not set(JA) & set(JB), len(S), R(S), S[0], S[-1]))
print("  26-element: R(S1) = %d, R(S2) = %d, disjoint: %s, #S = %d, R(S) = %d" % (
    R(S26a), R(S26b), not set(S26a) & set(S26b), len(S26), R(S26)))
print("  20-element (Remark 10.4(3)): R(S1) = %d, R(S2) = %d, disjoint: %s, #S = %d" % (
    R(S20a), R(S20b), not set(S20a) & set(S20b), len(S20)))
print("  [0,9) = {0,1,4,6} u {2,3,5,7,8}: R = %d, %d; [0,12): R = %d" % (
    R([0, 1, 4, 6]), R([2, 3, 5, 7, 8]), R(list(range(12)))))


def pad_lemma(S1, S2):
    M = max([1] + [abs(s) for s in S1 + S2])
    return sorted(S1 + [-M * 4 ** j for j in range(1, len(S2) + 1)]), \
        sorted(S2 + [M * 4 ** j for j in range(1, len(S1) + 1)])


def pad_exact_script(S1, S2):
    L = 10 * (max(abs(a) for a in S1) + max(abs(b) for b in S2) + 1) + 1
    return sorted(set(S1) | {-L * 8 ** j for j in range(1, len(S2) + 1)}), \
        sorted(set(S2) | {L * L * 8 ** j for j in range(1, len(S1) + 1)})


A1, B1 = pad_lemma(JA, JB)
A2, B2 = pad_exact_script(JA, JB)
for name, (s1, s2) in (("J_A, J_B", (JA, JB)), ("26-element", (S26a, S26b)), ("20-element", (S20a, S20b))):
    for tag, pad in (("Lemma 10.1(a) padding", pad_lemma), ("padding of certificate_exact.py", pad_exact_script)):
        A, B = pad(s1, s2)
        disp = [b - a for a, b in zip(A, B)]
        print("  %s of %s: #A = %d, #B = %d, R(A) = %d, R(B) = %d, disjoint: %s, min i (sorted matching) = %d,"
              " S1 in A: %s, S2 in B: %s" % (tag, name, len(A), len(B), R(A), R(B), not set(A) & set(B), min(disp),
                                             set(s1) <= set(A), set(s2) <= set(B)))

print("rigorous eigenvalue brackets (Sylvester inertia, Arb LDL^T)")
res = []
c1 = "2.12110835654325221e-15+-1e-33"
c26 = "1.3888146263431505520e-16+-1e-34"
res.append(bracket(S, 1, c1, c1, "J_A u J_B, stated value, error < 1e-33"))
res.append(bracket(S, 1, "0", "2.1212e-15", "J_A u J_B, threshold of Prop. 10.3(b)"))
res.append(bracket(S, 2, "3.065e-12", "3.075e-12", "J_A u J_B, lambda_2 stated 3.07e-12"))
res.append(bracket(S26, 1, c26, c26, "26-element, stated value, error < 1e-34"))
res.append(bracket(S26, 1, "0", "1.3889e-16", "26-element, threshold of Remark 10.4(3)"))
res.append(bracket(S20, 1, "1.69385e-15", "1.69395e-15", "20-element, stated 1.6939e-15"))
res.append(bracket(list(range(9)), 1, "1.1765e-11", "1.1775e-11", "[0,9), stated 1.177e-11"))
res.append(bracket(list(range(12)), 1, "8.585e-16", "8.595e-16", "[0,12), stated 8.59e-16"))
res.append(bracket(sorted(A2 + B2), 1, "2.12110775e-15", "2.12110785e-15",
                   "40-elt padded union of certificate_exact.py, 2.1211078e-15"))
res.append(bracket(sorted(A1 + B1), 1, "0", c1, "40-elt padded union of Lemma 10.1(a), <= lambda_min(S)"))
neg_controls = [bracket(S, 1, "2.1212e-15", "2.1213e-15", "negative control (must be False)"),
                bracket(list(range(9)), 1, "1.1775e-11", "1.18e-11", "negative control (must be False)")]
print("negative controls rejected:", not any(neg_controls))
print("ratio lambda_min[0,9) / 2.1212e-15 = %.1f ; / lambda_min(S) = %.1f" % (1.1770120783819084e-11 / 2.1212e-15,
                                                                         1.1770120783819084e-11 / 2.1211083565432522e-15))
print("all brackets verified:", all(res))
