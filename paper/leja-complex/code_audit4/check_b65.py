"""Remark 8.5 of main.tex: for b = 6/5, L = 3, w = (0, (7-24i)/25, (-7-24i)/25, (4-3i)/5),
    I_1(Y)^2 = 286049569/1008189504 * (1 - 1/b)^{2(L-1)} I_1(w)^{2L},
so Lemma 8.4(b) fails without a lower bound on b. Exact rational arithmetic over all 2^8 switching sequences.
"""
from fractions import Fraction as Fr

from lib4 import switching_sequences

b, L = Fr(6, 5), 3
w = [(Fr(0), Fr(0)), (Fr(7, 25), Fr(-24, 25)), (Fr(-7, 25), Fr(-24, 25)), (Fr(4, 5), Fr(-3, 5))]
assert all(x * x + y * y == 1 for x, y in w[1:])
N = len(w) - 1
Y = [(Fr(0), Fr(0))]
for k in range(1, L + 1):
    r = b ** (k - L)
    Y += [(r * x, r * y) for x, y in w[1:]]


def R2(pts, n):
    sq = lambda i, j: (pts[i][0] - pts[j][0]) ** 2 + (pts[i][1] - pts[j][1]) ** 2
    num = Fr(1)
    for l in range(len(n) - 1):
        for j in range(n[l], n[l + 1]):
            num *= sq(n[l + 1], j)
    den = Fr(1)
    for j in range(1, len(pts)):
        den *= sq(0, j)
    return num / den


seqs = list(switching_sequences(len(Y) - 1))
assert len(seqs) == 2 ** 8
I1Y2 = min(R2(Y, n) for n in seqs)
I1w2 = min(R2(w, n) for n in switching_sequences(N))
ratio = I1Y2 / ((1 - 1 / b) ** (2 * (L - 1)) * I1w2 ** L)  # I1w2, I1Y2 are already squares
print("number of switching sequences:", len(seqs))
print("I_1(w)^2 =", I1w2, " I_1(Y)^2 =", I1Y2)
print("ratio =", ratio, "=", float(ratio), "; matches 286049569/1008189504:", ratio == Fr(286049569, 1008189504))
print("ratio is a square:", ratio.numerator == 16913 ** 2 and ratio.denominator == 31752 ** 2,
      "-> I_1(Y) / [(1-1/b)^(L-1) I_1(w)^L] = 16913/31752 =", float(Fr(16913, 31752)))
best = [n for n in seqs if R2(Y, n) == I1Y2]
print("minimizing switching sequence(s):", best)
