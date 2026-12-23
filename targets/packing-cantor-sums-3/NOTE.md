Curated by Paata Ivanisvili

# NOTE — packing-cantor-sums-3 (N191): no theorem; the exact obstruction

Constructor, 22 December 2026, 09:00–11:25 PT. Neither open item of the sheet is settled: (A) no explicit irrational pair is
proved to have P^s(C_a+C_b) > 0; (B) no irrational pair with s < 1 and zero packing measure is found. Ideas and failures:
`SKETCH.md`. Notation of `targets/packing-cantor-sums` and `-2`; s = d_a + d_b, alpha = log a/log b.

**1. The coordinator's idea (3) is decided: no** [proved]. *No dense G_delta subset of the open region
Omega = {(a,b) in (0,1/2)^2 : d_a + d_b < 1} (or of any open subset of Omega) consists of pairs with zero packing measure.*
Proof: let D be such a set, dense G_delta in an open box U = I x J. D is Borel and comeager in U, so by the Kuratowski–Ulam
theorem (Oxtoby, *Measure and Category*, Chapter 15: a set with the Baire property in I x J is comeager if and only if its
sections are comeager for comeager many a) the section D_a = {b : (a,b) in D} is comeager in J for comeager many a.
But for every a the set of b with P^{d_a+d_b}(C_a+C_b) = 0 is meager in (0, b^*(a)) (sheet item (10); `-2`, Theorem 5), hence
meager in J, which contains D_a; a comeager subset of the interval J is not meager (Baire). Contradiction. So no Baire category
argument can produce zero packing measure (a short corollary of sheet item (10)); a single exceptional pair with a very well
approximable ratio is not excluded.

**2. Where the coordinator's idea (1) breaks: transversality along a curve of fixed ratio.** Fix an irrational alpha, put
a = e^{-t}, b = e^{-t/alpha}, and use the subcopy C_a + b^m C_b as in Theorem A. On {J = j, K = k} (first nonzero digits of the
difference variables, opposite signs) the near-coincidence function is a^j psi(t) with
psi(t) = h_a(e^{-t}) + e^{-t theta} h_b(e^{-t/alpha}), theta = (m+k)/alpha - j, h_a in [1-2a,1], -h_b in [1-2b,1].
(i) For fixed j only O(1) values of k matter, so the factor 1/(m+K) of Theorem A is not needed.
(ii) But on {|psi| <= eps} one has e^{-t theta} = h_a/(-h_b) + O(eps), hence |theta| <= 2max(a,b)/((1-2max(a,b)) log(1/a)) + O(eps)
for EVERY relevant configuration, while psi'(t) = -a h_a'(a) - theta e^{-t theta} h_b - (b/alpha) e^{-t theta} h_b'(b): all terms
are O(a + b/alpha). There is no uniform lower bound for |psi'|; the terms coming from the first non-extreme digit positions
i_0 (for a) and i_0' (for b), of sizes about i_0 a^{i_0} and (i_0'/alpha) b^{i_0'}, cancel for resonant pairs a^{i_0} ~ b^{i_0'}.
(iii) The closure of the family contains psi = 0 identically (theta -> 0 along convergents, all digits extreme: the identity
1 + 0 = 0 + 1 in C_a + C_b). Away from that point compactness gives tangencies of bounded but unknown order only.

**Smallest missing lemma (FR, localized averaged transversality).** There are beta > max_T s and C such that for all j, k, all
intervals T' in T with |T'| >= 1/(j+1) and all eps in (0,1],
E[ Leb{t in T' : |psi(t)| <= eps} | J = j, K = k ] <= C eps^beta |T'|  (expectation over the later digits).
*Consequence [implication checked in outline only, not audited]:* following the proof of Theorem A (dyadic decomposition of
T according to the size of a(t)^j/r, intervals of length about 1/j), (FR) bounds the integral over T of r^{-s(t)} C_{nu_t}(r)
uniformly in r; then P^s(C_a + C_{a^{1/alpha}}) > 0 for Lebesgue-almost every a with e^{-t} in the range of T. With alpha the
golden ratio this would show that the golden ratio itself is not an obstruction (all known positive results for badly
approximable ratios are for almost every RATIO). It would still not decide a = 1/8.

**3. Why (B) looks false [heuristic, not claimed].** Zero packing measure needs M_n(p) -> infinity at almost every point and at
every scale (`-2`, Corollary 2). In Orponen's self-similar example a near-overlap regenerates at every level, because the
relative configuration of two cylinders repeats. In C_a + C_b the relative configuration of the pieces of generation (j,k) is
b^k/a^j, which follows the rotation by alpha, so a near-coincidence acts only along orbit visits. For the main corner the
passages of the progressions mod q_k near the target are about q_{k+1} apart and give M-fold overlaps only for about
q_k q_{k+1} a^{M q_k} scales after each passage; the block coincidences of the convergents have weight 2^{1-p-q} and act only
in windows of depth. Exact overlaps cannot fill the gaps: an identity a^j(1-a)P(a) = b^k(1-b)Q(b) holds at one position only,
for a transcendental pair all such identities follow from one algebraic relation, and for an algebraic pair those with t terms
are finitely many (S-unit theorem).

**4. For (A).** Every explicit pair needs a lower bound for |a^j X - b^k Y| over sparse signed-digit polynomials X, Y that is
uniform in the number of digits; for a = 1/8, b = 8^{-phi} transcendence measures give only exp(-C j^3), and for algebraic
pairs the continued fraction of the ratio is unknown. Unchanged from constructor C of the first target.
