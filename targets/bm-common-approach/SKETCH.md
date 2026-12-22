Curated by Paata Ivanisvili

# N150: one construction for the two Beurling-Malliavin theorems. Sketch (written 23:39 PT, 21 December 2026)

Main problem chosen: N150. N058 only if this one is blocked.

Independence: at 23:38 PT a folder `beurling-malliavin-common-method` of another worker appeared. Nothing in it was opened
before this sketch was written; only its file list was seen.

Normalization: D*(Z) = 1; type pi r = spectrum in an interval of length 2 pi r. Omega = log(1/omega), P(x) = 1/(pi(1+x^2)).

## Ideas

### Idea 1 (survives, main route): give every zero its own scale
Let G_M(s) = log((M + sqrt(M^2-s^2))/|s|) for |s| < M and 0 for |s| >= M (Green function of the plane with the two half-lines
|x| >= M removed, pole at 0). Then G_M >= 0 and |D| G_M = pi delta_0 - (pi times harmonic measure of |x| >= M).
Average over M in [L, 2L] with a smooth weight: k(s/L) >= 0, supported in |s| <= 2L, log(L/|s|) near 0, and
|D| k(./L) = pi delta_0 - (1/L) b(./L), b >= 0, integral of b = pi, b(u) = O(1/(1+u^2)).
For a positive measure m on R (zeros to be prescribed) and a scale function L(t) > 0 put

    Omega_1(x) = integral k((x-t)/L(t)) dm(t).                                         (*)

Omega_1 >= 0, and the function v = pi r|y| - (Poisson extension of Omega_1) has Riesz measure
    m + [ r - (1/pi) integral (1/L(t)) b((x-t)/L(t)) dm(t) ] dx.
If the bracket is >= 0, v is subharmonic, its measure is >= m, v <= 0 on R. Atomize the bracket: entire function of type pi r,
zeros at the prescribed points, bounded up to a power. NO multiplier is needed for BM2, and no function of Cartwright class with
large values appears on the way.
 * BM2: m = counting measure of Lambda, L >> length of the intervals of the short family where Lambda is too dense.
 * BM1: m = kappa dx (small uniform density of extra zeros), L >= C Omega/kappa.
 * both: m = n_Lambda + kappa dx, one scale function L for both.
The only lemma: for a short family {I_k} and eps > 0 there is a scale function L >= |I_k|/eps on I_k with integral of L dP finite and
(1/pi) integral (1/L(t)) b((x-t)/L(t)) dt <= 1 + eps for all x. Explicit choice:
    L = 1/eps + sup_k A|I_k| (1 + |x-c_k|/(A'|I_k|))^{-2} min(1, |x|/|c_k|)^2.
The exponent 2 (any exponent > 1 works) gives L(x+s) <= 9 L(x) + small * |s|^{2/3} L(x)^{1/3}, and this kills the logarithmic divergence
that makes the naive sum over the short family unbounded. This replaces the "regularized systems of cells" of the source.

### Idea 2 (opposite direction; survives as a remark): BM2 implies BM1
Is a proof of the hard half of BM2 "without BM1" possible at all in a strict sense? The hard half of BM2 implies BM1 by Jensen's formula: put on
the intervals J_n of a short family (where Omega <= delta |J_n|) zeros with density C r, larger than the type pi r allows; the family is short,
so (after splitting each J_n into N parts, N fixed) the density D* of these zeros is < r and BM2 gives a bounded F of type pi r with these zeros;
Jensen's formula with centre x gives log|F(x)| <= -c r|J_n| on J_n. So BM1 and the hard half of BM2 are equivalent by elementary arguments, and a
proof of BM2 cannot be "weaker" than BM1; it can only avoid quoting it. In Idea 1 the order is reversed: BM2 directly, BM1 from it or by (*).

### Idea 3 (duality / extremal problem; works as a criterion, not as a proof)
Smallest Omega_1 >= Omega with |D| Omega_1 >= pi m - pi r. Dual problem: sup over closed E in R of
 int Omega d(harm. measure of E) + int G_E (dm - r dx). It is a criterion for arbitrary pairs (Omega, m), linear in the two obstacles.
Proving finiteness directly meets the sums sum_k |I_k|^2/((x-c_k)^2+|I_k|^2), unbounded for a general short family. Idea 1 solves the primal
problem explicitly, so duality is not needed.

### Idea 4 (route of the task: Lipschitz majorant for the positive part of log|G|, then a lemma for short systems)
Works, but it contains the multiplier theorem for special majorants. Dropped in favour of Idea 1.

## Complement planned (structure theorem)
For an ARBITRARY omega: R -> [0,1]: admissible for all types > pi r if and only if for every r' > r
 omega(x) >= c e^{-l(x)} prod_{lambda in Lambda, |x-lambda| < l(x)} |x-lambda|/l(x)
with l Lipschitz, integral of l dP finite, and D*(Lambda) <= r'. So the two classes of the question generate all admissible majorants.
Proof of necessity: Jensen's formula and maximal dyadic intervals J with average of log(1/|F|) at least |J|.

## Points to check
Kernel identity; sup of tails lemma (integrability, growth); rising sun lemma with atoms; atomization with bounded density;
exceptional finite set of intervals; easy half by averaging Jensen's formula over centres.

---
*Added 00:14 PT, 22 December:* all points to check were settled as planned, see `constructor_A.md`. New compared with the sketch: the multiplier theorem with prescribed zeros (Theorem H), the criterion on the integers (Theorem E), and arbitrary weights (Theorems F, G; statements taken from the statements file of the parallel target).
