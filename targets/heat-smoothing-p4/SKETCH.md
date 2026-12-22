Curated by Paata Ivanisvili

# Sketch (target heat-smoothing-p4, problem N213, p > 2), constructor A

Started 22 December 2026, 04:20 PT. Main problem of this folder: (HS_4), i.e. E f^3 Nf >= c d E f^4 for f in T_d (no terms of degree < d), all n >= d.
Known: rate c d/log^2 d for all p >= 2 (preprint of December 2026, two logarithms from one lemma on signed measures); no rate above (2/p + o(1)) d in the
form with constant one. Earlier target heat-smoothing-p-above-2: equivalent forms, product moduli, Theorem C.

## Identities for p = 4 (checked by hand)
(a) For real a, b: (a^3 - b^3)(a - b) = (3/4)(a^2 - b^2)^2 + (1/4)(a - b)^4.
    Hence E f^3 Nf = (3/4) E F NF + sum_i E (d_i f)^4, F = f^2, d_i f = (f - f(x^(i)))/2 up to sign.
    Also E f^2 Gamma(f) <= E f^3 Nf <= 3 E f^2 Gamma(f), Gamma(f) = sum_i (d_i f)^2.
(b) Gauss space: E f^3 Lf = 3 E f^2 |grad f|^2 = (3/4) E |grad (f^2)|^2. So (HS_4) in Gauss space says: the Dirichlet energy of f^2 is >= c d E f^4.
(c) Norming form, equivalent to (HS_4): for g of degree <= k, u = sgn(g)|g|^{1/2} has L^4 distance >= c ||u||_4 from T_{Ck}
    (dual: some Q of degree <= Ck with ||Q||_{4/3} <= 1 has E Qu >= c||u||_4).
(d) Proportional levels d = n - k for p = 4 are equivalent to E g^3 Ng <= (1-c) n E g^4 for deg g <= k; this follows from
    sum_i E (d_i g)^4 <= (1-c) n E g^4 for deg g <= eps n (not proved). The odd-power trick of the sheet (p = 6, 10, ...) fails at p = 4.

## Plan and kill tests
1. Computation (decides the direction): inf of R(f) = E f^3 Lf / (d E f^4) over tails in Gauss space of dimension m = 1, 2, 3 (exact quadrature) and over
   symmetric functions on the cube (Krawtchouk). Kill test for "true": R stays above a fixed constant as d grows and does not drop when m grows.
   Kill test for "false": a family with R decreasing in d, or lower in dimension 2 than in dimension 1 by a growing factor.
2. Counterexample mechanisms: sign changes placed outside the L^4 bulk; multi-scale moduli; f^2 close to a low-degree polynomial.
3. Proof mechanisms: dips of f^2 at the zero set (Gauss), sign flips (cube), level-set decomposition of |g| in (c).

## 05:25 PT. Computation in Gauss space (code_A/gauss1d.py, gauss2d.py, gauss_nd.py; exact quadrature, L-BFGS, several random starts)
R(f) = E|f|^{p-2} f Lf / (d E|f|^p), f with Hermite degrees in [d, D]:
- one variable, p = 4: d = 1, 2, 4, 8, 16: inf R = 0.834, 0.796, 0.729, 0.665, 0.617 (D = 3d+16); decreasing, compatible with the limit 2/p = 1/2.
- OBSERVATION (1D reduction): in dimension 2 (p = 4, d = 2, 4, 8; p = 6, d = 3) and 3 (p = 4, d = 2) the infimum equals the one-variable infimum
  for the same truncation D, to 6 digits, also from random starts. The minimizers found are functions of one linear form.
=> Conjecture (1D): for p >= 2 the infimum over Gaussian tail spaces of any dimension is attained by functions of one variable.
   With the known one-variable theorem (Eskenazis-Ivanisvili, Israel J. Math. 2022) this would settle Gauss space for every p > 2, in all dimensions.
   It cannot hold for 1 < p < 2 (counterexamples in high-dimensional Gauss space).
Possible reason (to test): for f = sum f_n (chaos components) the array E f_a f_b f_c f_e / E h_a h_b h_c h_e is a moment array of a positive measure
   (then every inequality for level multipliers on L^4 reduces to one variable).

## 05:40 PT. State
SEMIGROUP FORM of the reduction, p = 4 (code_A/semigroup_nd.py): sup ||e^{-tL}f||_4/||f||_4 over degrees [d,D] in the plane = value in one variable to 1e-16
  for (d,D,t) = (2,8,.05), (2,8,.3), (3,9,.1), (4,12,.02), (4,12,.2); the same for p = 2.5, 3 (fine quadrature). For p = 4/3 the plane value is LARGER
  (0.0645 against 0.0623, d=2, D=6, t=.2, quadrature converged to 1e-4), in agreement with the known failure for p < 2.
=> Conjecture (1D_p), p >= 2: this supremum does not depend on the dimension.
THEOREM (proved, to be written): (1D_p) implies the heat smoothing conjecture in Gauss space, every dimension, every p > 2, with the constant of the
  known one-variable theorem (decay with constant 2 in one variable -> all dimensions by (1D_p) -> tensor powers remove the 2).
Dead ends for proving (1D_p):
- moment representation of the four-fold correlations by one-variable ones: false (levels {1,3}, numerical, moment_test.py);
- projection onto one direction: false at p = 4. Exact example f = y(6 - x^2 - y^2): R_4(f) = 49/15, every projection is sin(theta)(5t - t^3)
  with R_4 = 89/27 > 49/15 (checked by hand). Also false at p = 2 (exact certificate, projection_exact.py).
Norming form (N_p) (cube, proved equivalent to the conjecture): signed powers sgn(g)|g|^{2/p} of polynomials g of degree <= k stay at L^p distance
  >= c |g|_2^{2/p} from the tail space T_{Ck}.
