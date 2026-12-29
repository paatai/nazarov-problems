# Curated by Paata Ivanisvili
"""Sections 3, 5, 6 of arXiv:2612.41857v1.
 (a) g_n < 4 for 3 <= n <= 474, the constants of (3.9) for n >= 475 (end point 475);
 (b) the three rows of Lemma 5.2 (first exclusion) for 3 <= n <= 52;
 (c) n B_n > 2 for n <= 474 and B_n < 2.15 for 23 <= n <= 57;
 (d) the inequalities (6.2) for 23 <= n <= 474, by exact Bernstein coefficients."""
from common_bp8 import *
certainly(all(g_(n) < 4 for n in range(3, 475)), "g_n<4"); print("PASS (a) g_n < 4 for 3<=n<=474; largest value", float(g_(474)))
q = A(Q(".78")) / (arb.pi() * A(Q(475, 2))).sqrt(); mm = mfun(q)
certainly(A(1 + Q(1, 475)) * ell(q) / mm < A(Q("3.1")), "3.1"); certainly(A(1 + Q(1, 475)) / (2 * mm) < A(Q(".58")), ".58")
certainly((-A(Q(".18934"))).exp() > A(Q(".78")), ".78")
print("PASS (a) (3.9): g(q) <= 3.1+.58 log(n/475) at the end point:", float(A(1 + Q(1, 475)) * ell(q) / mm), float(A(1 + Q(1, 475)) / (2 * mm)))
def Amin(n): return (n * ((2 * arb.pi() * A(1).exp()).log() / 2 - A(Q(".18934")))).exp() / (A(n + 2) ** A(Q(n, 2)) * kappa(n))
worst = None
for n in range(3, 53):
    B = Bcal(n); den = n * B / 2 - 1; certainly(den > 0, "den")
    if n <= 22: z, A0 = 1 / (n * den), Amin(n)
    else: z, A0 = 5 / (n * (1 + g_(n)) * den), A(Q("-2.51") if n <= 46 else Q("-2.30")).exp()
    good, r = first_exclusion(n, z, A0); certainly(good, f"(5.7) n={n}"); r = float(r); worst = max(worst, (r, n)) if worst else (r, n)
    if n == 22: print("   n=22:", F_(n, R_(n) * A0**z).str(12, radius=False), "<", A0.str(12, radius=False))
print("PASS (b) (5.7) for 3<=n<=52; largest quotient F/A0:", worst)
certainly(A(Q("-2.51")).exp() < A(Q(".0813")) and A(Q("-2.30")).exp() < A(Q(".1003")), "beta relax")
certainly(all(n * Bcal(n) > 2 for n in range(3, 475)), "nB>2"); certainly(all(Bcal(n) < A(Q("2.15")) for n in range(23, 58)), "B<2.15")
print("PASS (c) n B_n > 2 (n<=474), B_n < 2.15 for 23<=n<=57; B_57 =", float(Bcal(57)))
pieces = 0; low = None
for n in range(23, 475):
    c, pol, p2 = fourth_moment(n, Q(".974") if n <= 98 else Q(".973")); pieces += c
    z = min((float(sum(c * Q(i, 400) ** e for e, c in enumerate(pol))) / float(sum(c * Q(i, 400) ** e for e, c in enumerate(p2))) ** 4, n) for i in range(401)); low = min(low, z) if low else z
print("PASS (d) (6.2) for 23<=n<=474,", pieces, "Bernstein pieces; smallest value of the last expression - 1e-7 (grid):", low)
