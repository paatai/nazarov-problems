"""Remark 8.5 (rem:b3): the example b = 6/5, L = 3,
w = (0, (7-24i)/25, (-7-24i)/25, (4-3i)/5), claimed:
    I_1(Y)^2 = 286049569/1008189504 * (1 - 1/b)^{2(L-1)} * I_1(w)^{2L}
by exact rational arithmetic over the 2^8 switching sequences of Y = Y_{3,6/5}(w) (q = 9).
Everything below is exact (Fractions on squared distances)."""
from fractions import Fraction as Fr
from common import (all_switching, numerator_sq, denominator_sq, dp_min_sq, brute_min_sq,
                    d2_pairs, stack_exact)

w = [(Fr(0), Fr(0)), (Fr(7, 25), Fr(-24, 25)), (Fr(-7, 25), Fr(-24, 25)), (Fr(4, 5), Fr(-3, 5))]
b = Fr(6, 5)
L = 3
N = len(w) - 1

ok = True
for t in range(1, N + 1):
    assert w[t][0] ** 2 + w[t][1] ** 2 == 1, "w_t not on T"
dw = d2_pairs(w)
assert all(dw(s, t) != 0 for s in range(1, N + 1) for t in range(s + 1, N + 1)), "w_t not distinct"
print("hypotheses of Lemma 8.4: w_0 = 0, |w_t| = 1, w_t pairwise distinct: OK")

# I_1(w)^2, all 2^{N-1} = 4 switching sequences
den_w = denominator_sq(N, dw)
assert den_w == 1
vals_w = {pts: numerator_sq(N, dw, pts) for pts in all_switching(N)}
I1w2 = min(vals_w.values())
print("I_1(w)^2 over", len(vals_w), "switching sequences =", I1w2, "~", float(I1w2) ** 0.5, "(I_1(w))")
for pts, v in sorted(vals_w.items()):
    print("   n =", (0,) + pts, " R^2 =", v)

Y = stack_exact(w, b, L)
q = len(Y) - 1
assert q == L * N == 9
dY = d2_pairs(Y)
denY = denominator_sq(q, dY)
seqs = list(all_switching(q))
assert len(seqs) == 2 ** 8
vals = {pts: numerator_sq(q, dY, pts) / denY for pts in seqs}
I1Y2 = min(vals.values())
argmins = [pts for pts, v in vals.items() if v == I1Y2]
target = (1 - 1 / b) ** (2 * (L - 1)) * I1w2 ** L
ratio = I1Y2 / target
claimed = Fr(286049569, 1008189504)
print("number of switching sequences of Y:", len(seqs))
print("I_1(Y)^2 =", I1Y2, "~", float(I1Y2))
print("(1-1/b)^{2(L-1)} I_1(w)^{2L} =", target, "~", float(target))
print("ratio =", ratio, "~", float(ratio), "  sqrt ~", float(ratio) ** 0.5)
print("claimed ratio =", claimed, "  equal:", ratio == claimed)
print("optimal switching points (n_1..n_m):", argmins)
ok &= ratio == claimed and ratio < 1

# cross-check with the DP and brute-force helpers
F, pts = dp_min_sq(q, dY, track=True)
B, bpts = brute_min_sq(q, dY)
print("DP min:", F / denY == I1Y2, "optimal points", pts, "| brute force:", B / denY == I1Y2, bpts)
ok &= (F / denY == I1Y2) and (B / denY == I1Y2)

# consequence in Lemma 8.4(b) form: I_1(Y) < (1-1/b)^{L-1} I_1(w)^L
print("Lemma 8.4(b) inequality fails for b = 6/5:", I1Y2 < target)
ok &= I1Y2 < target
print("RESULT check_b65:", "PASS" if ok else "FAIL")
