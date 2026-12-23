Curated by Paata Ivanisvili

# Sketch (target heat-smoothing-p4, problem N213, p > 2), constructor A

STATUS 22 December 2026, 06:40 PT: two results ready (constructor_A.md, constructor_A2.md; both under review), leads in ADDENDUM_A2.md.
The conjecture for p > 2 stays open on the cube and in Gauss space.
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

## 06:00 PT. Dimension-free sum-of-squares certificates (p = 4, Gauss space) - main lead now
f = sum f_n <-> symmetric tensors A_n; E f_a f_b f_c f_e = sum over pairing patterns k = (k_ij) of N(k) C_k, C_k = contraction of the four tensors.
E f^3 Lf - lambda E f^4 has weights (K/2 - lambda) N(k), K = number of pairings. A PSD form in the "s-channel" (vertices 1,2 | 3,4):
|| sum_I beta_I Pi_{l,j}(A_a x_k A_b) ||^2, Pi_{l,j} = projection on the Young shape (l-j, j) (kernel on subsets, exact formula in code_A/sos_young.py).
Matching coefficients orbit by orbit (S_4) gives certificates valid in EVERY dimension m. Numerical SDP (Clarabel):
  window [d,D]:       [1,3]    [1,5]    [1,7]    [2,4]    [2,6]    [3,5]    [3,7]    [4,6]
  lambda_dimfree:     0.92091  0.89257  0.86776  1.76407  1.68622  2.57382  2.43328  3.36736
  one-variable inf:   0.92226  0.89402  0.87482  1.76625  1.68920  2.59101  2.45583  3.42039
  (only symmetric channel j=0: 0.784, 0.637, -, 1.436, 1.056, 1.871, 1.275, 2.137: too weak, decays with d.)
In the plane the full SOS (all channels) is tight at the one-variable value for [1,3], [2,4] (code_A/sos_pairing.py, sos_test.py).
In dimensions 3, 4 the true infimum for [1,3], [2,4] is still the one-variable value (dim_check.py).
=> A uniform analytic certificate with lambda >= c d for all d and D would prove the heat smoothing conjecture for p = 4 in Gauss space, all dimensions.
To do: structure of the certificates; exact rational certificates for small windows.

## 06:35 PT. Structure of uniform certificates (p = 4, Gauss space) - KEY LEAD
Weights: P(k) (labelled pattern, s-channel vertices 1,2 | 3,4) must satisfy  P_s + P_t + P_u = 3(K/2 - lambda) on all patterns with n_i >= d,
and P must be a PSD kernel in I = (n1, n2, k12) (j = 0 part) and in the channels j >= 1.
Notation: L = cross edges k13+k14+k23+k24 = n1+n2-2k12; sigma_I = (n1+n2)/2; K = sigma_I + sigma_J.
(a) lambda = 0: P = (3/4) L (rank one, ||grad f^2||^2) works.
(b) First order in lambda, EXACT identity: for g(n1,n2,k12) = -(3/4) k12 (1/n1 + 1/n2) + psi(n1) + psi(n2) - 3 k12 (psi(n1)/n1 + psi(n2)/n2), psi arbitrary,
    sum over the six pairs of vertices = -3 (since sum_j k_ij = n_i). So P = (3/4)L + lambda (g(I) + g(J)) satisfies the equations exactly.
    With psi = -3/8: g = -(3/16) [L(n1+n2) - (n1-n2)^2]/(n1 n2), |g| <= (3/(4d)) L  (|n1-n2| <= L): g is O(L), also for small L.
(c) Remaining: positivity: (3/4)L 1x1 + lambda(g+g) = (3/4)L Phi x Phi - (lambda^2/(3L/4)) g x g: second order, negative; needs a zero-sum PSD correction
    (numerics: small j = 1 terms with a != b, and slightly smaller off-diagonal j = 0 terms do it; j <= 1 is enough at lambda = 0.6 d for d <= 8).
Product form: prod_i (1 - lambda/(4 n_i)) x 2K = 2K - 4 lambda - (lambda/4) sum_{i<j} (n_i-n_j)^2/(n_i n_j) + O(lambda^2).

## 06:45 PT. RETRACTED: "exact zero-sum kernels from logarithms"
The first test (log_test.py) normalized every pattern to the same K; then k_kl = K - n_i - n_j + k_ij is a function of the pair {i,j} and every
kernel looks like a sum of pair functions. The test was meaningless. Repeated without normalization: see below.
