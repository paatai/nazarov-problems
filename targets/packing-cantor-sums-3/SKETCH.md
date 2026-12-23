Curated by Paata Ivanisvili

# SKETCH — packing-cantor-sums-3 (N191), constructor

Started 09:00 PT, 22 December 2026 (files written from 11:15 PT). Main (and only) problem: N191, the two items of "Still open":
(A) positivity of P^s(C_a+C_b) for an explicitly given pair with irrational ratio; (B) a pair with irrational ratio, s<1 and
zero packing measure. Notation of `targets/packing-cantor-sums` and `-2`: s = d_a+d_b, alpha = log a/log b, nu = mu_a*mu_b,
E(r) = r^{-s} C_nu(r), M_n(p) = overlap count, A, B = difference variables, h_a, h_b as in (F3) of constructor A.
Read first: sheet N191, constructors A, B, C of the first target, constructor A, SKETCH and NOTE of the second, sweep2_G block.

## Idea 1 (coordinator's idea (1)): transversality along the curve of FIXED ratio

Fix alpha (golden, or any irrational) and vary a, with b = a^{1/alpha}; use the subcopy C_a + b^m C_b, parameter t = log(1/a).
For leading digit indices J = j, K = k the near-coincidence function is phi = a^j h_a + b^{m+k} h_b = a^j psi(t),
psi(t) = h_a + e^{-t theta} h_b, theta = (m+k)/alpha - j.
- Good news [checked]: for fixed j only O(1) values of k can give a near-coincidence (b^{m+k}/a^j must stay in a compact range for
  all a in the parameter interval), so the sum over k that forced the factor 1/(m+K) in Theorem A disappears. If every
  configuration had Leb{t : |psi(t)| <= eps} <= C eps^beta with beta > s, then sum_j (a^j/r)^s (r/a^j)^beta = O(1), the
  integral of r^{-s(t)} C(r) over the parameter interval is bounded, and P^s > 0 for a.e. a ON THE GOLDEN CURVE.
- Bad news: d/dt log(a^j) and d/dt log(b^{m+k}) differ only by theta, and on the near-coincidence set
  e^{-t theta} = h_a/(-h_b) is within O(a) of 1, so |theta| <= 2a/log(1/a) for EVERY relevant configuration. Hence
  psi'(t) = theta + O(a + b/alpha) with both terms of the same order: no uniform transversality. Expanding h_a, h_b around
  the extreme digit strings, psi' is a sum of terms c i_0 a^{i_0} and c' (i_0'/alpha) b^{i_0'} (i_0, i_0' = first non-extreme
  digit positions) which cancel for resonant pairs a^{i_0} ~ b^{i_0'}; and the closure of the family contains psi = 0
  identically (theta = 0, all digits extreme: the identity 1 + 0 = 0 + 1 in C_a + C_b). A compactness argument away from that
  point gives tangencies of some bounded but unknown order k, i.e. beta = 1/(k+1), and nothing near it.
- Status: blocked at an averaged sublevel-set lemma (stated in NOTE.md as (FR)). Not proved.

## Idea 2 (coordinator's idea (2)): explicit algorithms
A computable badly approximable ratio with P^s > 0 is already on the sheet (constructor C, C1'''); the Lebesgue version with
the localized bound of `-2` Lemma 5.1 gives a computable b with all constants computable. This is a small extension of an
existing item and does not give a closed-form pair. Liouville ratios: at scales n <= log(1/|alpha - p/q|) the pair is
indistinguishable from the rational pair with ratio p/q, whose E grows; bounding E at one scale per convergent needs the
near-coincidence structure below scale a^q, the same problem as before. Dropped.

## Idea 3 (coordinator's idea (3), opposite direction): zero packing measure, Baire category, exact overlaps
- A dense G_delta of pairs with zero packing measure is impossible [proved, NOTE.md item 1]: Kuratowski-Ulam plus the
  comeager positivity for every a (sheet item (10)).
- Exact overlaps cannot be forced by rational approximation: for irrational alpha a signed-digit identity
  a^j(1-a)P(a) = b^k(1-b)Q(b) holds at one position (j,k) only, and the block coincidence 1-a^q = 1-b^p of the convergent p/q
  is only a near-coincidence; it acts on scale a^n only for the multiples iq in the last log_{1/a}(q q'/i) levels.
  For a transcendental pair all exact signed-digit relations are consequences of one algebraic relation G(a,b) = 0
  (two coprime relations force (a,b) algebraic); for algebraic pairs the relations with t terms are finite for each t
  (S-unit theorem). No mechanism for many exact overlaps at every scale was found [heuristic].
- Near-overlaps: zero packing measure needs M_n -> infinity at a.e. point at EVERY scale (Corollary 2 of `-2`). For the main
  corner, M-fold coverage of scale n needs M orbit points j < n with ||j alpha - x_*|| <= c a^{n-j}; any two of them give a
  denominator D < n with ||D alpha|| <= 2c a^{depth}. The passages of the progressions mod q_k near x_* are spaced about
  q_{k+1} apart and give M-fold coverage only for about q_k q_{k+1} a^{M q_k} scales after each passage; so the corner leaves
  gaps for every irrational alpha [heuristic, not written as a proof]. In Orponen's self-similar example a near-overlap
  regenerates at every level (the relative configuration repeats); in C_a + C_b the relative configuration at level (j,k) is
  b^k/a^j, which follows the rotation, so a near-coincidence lives only along orbit visits. This is the structural reason why
  the known zero-measure mechanism does not transfer.

## Idea 4: small s and the support of the direction measure kappa
For s(1 + log 3/log 2) < 1 the support of kappa (constructor B, section 3) has box dimension D < 1 - s, and for a "random"
orbit the long-lived part is O(N^D). The orbit of a badly approximable alpha is 1/N-separated, which bounds the number of orbit
points within t of supp kappa by C t^{-D} only for t >= N^{-1/D}; closer approaches are sparse near-relations again, and
transcendence measures (pair a = 1/8, b = 8^{-phi}: Gelfond-type bounds exp(-C j^3)) are far too weak. Blocked at the same
arithmetic point as constructors B and C.

## Decision
No theorem that settles (A) or (B). Write NOTE.md (one page): the decision of idea (3), the exact point where the fixed-ratio
transversality fails, and the smallest missing lemma (FR), whose proof would give positivity for almost every pair with ANY
prescribed irrational ratio (golden ratio included).
