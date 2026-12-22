Curated by Paata Ivanisvili

# N118 (Koldobsky–Paouris–Zymonopoulou): obstruction note, second attack

Times (PT): started 21 December 2026, 22:25; this note 22 December, 01:40. Main problem of the task: N118, first open case (n,k) = (5,2).
**Status: OBSTRUCTION.** No new case of the conjecture is proved here. Recorded are: (A) a new mechanism, convexity in k, which would prove the
conjecture for all real 0<k<n/2 at once and which survives every numerical test, with its exact reduction to one missing inequality (CV);
(B) a proof that the natural complex interpolation with the exact constants cannot work; (C) other failed routes and the smallest missing lemma.
Tags: [proved], [conditional on (CV)], [numerical], [failed].

Notation (as in paper/busemann-k-intersection): n >= 3; sigma is the normalized measure on S = S^{n-1}; T_z f is the restriction to S of the
Fourier transform of |x|^{-n+z} f(x/|x|); lambda_n(z) = T_z 1; Lambda_z = T_z/lambda_n(z), which acts on the spherical harmonics H_{2j} by
m_j(z) = (-1)^j prod_{i=0}^{j-1} (2i+z)/(2i+n-z). For a star body K with smooth positive even rho_K, normalized by int rho_K^n dsigma = 1, put
U_s = Lambda_s[rho_K^{n-s}],  Psi_K(s) = log || U_s ||_{L^{n/s}(sigma)},  0 < s <= n/2.  (Without the normalization, Psi_K(s) is the logarithm of
|| U_s ||_{n/s} / || rho_K^{n-s} ||_{n/(n-s)}, which does not change under dilations of K.)
The conjecture for K and k (when I_kK exists) says Psi_K(k) <= 0, with equality iff K is an ellipsoid.

## 1. The convexity mechanism

**Lemma 1 [proved].** Psi_K is C^2 on (0,n/2), continuous on (0,n/2], Psi_K(n/2) = 0 and Psi_K(s) -> 0 as s -> 0+. With
mu_s = |U_s|^{n/s} dsigma / int |U_s|^{n/s} dsigma, U' = d/ds U_s and U'' = d^2/ds^2 U_s,
(1)  Psi_K''(s) = int (U_s''/U_s - (U_s'/U_s)^2) dmu_s + (n/s) Var_{mu_s}( U_s'/U_s - (1/s) log|U_s| ).
*Proof.* For s in (0,n/2] all factors of m_j(s) are <= 1 in modulus, and rho_K^{n-s} has rapidly decreasing harmonic coefficients, locally
uniformly in s; so U_s is a C^infty(S)-valued real-analytic function of s. x -> |x|^q is C^2 for q > 2 and its q-derivatives |x|^q log|x|,
|x|^q log^2|x| are continuous, so N(s) = int |U_s|^{n/s} is C^2 on (0,n/2); N > 0 because int U_s = int rho_K^{n-s} > 0.
At s = n/2, m_j = (-1)^j, so Lambda_{n/2} is unitary and Psi(n/2) = log||rho_K^{n/2}||_2 = 0. As s -> 0+, |m_j(s)| <= s/(n-s) for j >= 1,
hence U_s -> int rho_K^n = 1 uniformly, and ||U_s||_1 <= ||U_s||_{n/s} <= ||U_s||_infty gives Psi -> 0. For (1) write Psi = (s/n) log N, put
q = n/s, W = log|U_s|, and differentiate: with s q = n one gets Psi' = (s/n)(log N)' + (1/n) log N, Psi'' = (s/n)(log N)'' + (2/n)(log N)',
(log N)' = q E_mu[W' - W/s], (log N)'' = q E_mu[2W/s^2 - 2W'/s + W''] + q^2 Var_mu(W' - W/s); the terms with W and W' cancel. All integrands
are continuous up to the zeros of U_s, since q >= 2 and |U|^q W'^2 = |U|^{q-2} U'^2, |U|^q W'' = |U|^{q-2}(U U'' - U'^2). []

**Consequence [conditional on (CV)].** Consider for a fixed K the statement
(CV)  Psi_K''(s) >= 0 for all 0 < s < n/2.
Then Psi_K is convex on (0,n/2] and vanishes at both ends, so Psi_K <= 0: the KPZ inequality holds for K for every real k in (0,n/2), in particular
for every integer k < n/2 for which I_kK exists (for merely continuous rho_K by approximation, Lemma 2.4 of the paper). Strict convexity for
non-ellipsoids gives the equality cases. For ellipsoids Psi_K = 0 and both terms in (1) vanish. If U_s > 0 on S, (CV) follows at s from
(H)  int U_s^{n/s - 2} ( U_s U_s'' - (U_s')^2 ) dsigma >= 0 ,
because the variance in (1) is nonnegative.

**Lemma 2 (meaning of (H)) [proved].** Let U_s > 0. (a) The left side of (H), divided by int U_s^{n/s}, equals
-d^2/dtau^2 at tau = 0 of log || Lambda_{s+i tau}[ rho_K^{n-s-i tau} ] ||_{L^{n/s}(sigma)}: (H) says that on the vertical line through s the normalized
norm has a local maximum (to second order) at the real point. (b) For 0 < s < 1 (then U_s > 0 always), let L be the star body with rho_L^s = U_s, let xi have
the normalized cone measure of K, and let eta be a random point of the boundary of L such that (xi, eta) has density proportional to |xi.eta|^{-s} with
respect to the product of the normalized cone measures of K and L. Then the marginal of eta is the cone measure of L, and (H) says
(H')  E[ Var( log|xi.eta| | eta ) ] >= Var_0 ,
where Var_0 is the variance of log|omega_1| for omega with density proportional to |omega_1|^{-s} on S (the value for balls).
*Proof.* (a) Lambda_{s+i tau}[rho_K^{n-s-i tau}] = U_s + i tau U_s' - (tau^2/2) U_s'' + O(tau^3) uniformly (analyticity), so its modulus to the power
q = n/s is U_s^q (1 + (q/2) tau^2 (U_s'^2 - U_s U_s'')/U_s^2 + O(tau^3)).
(b) For 0<s<1 the kernel of Lambda_s is |omega.theta|^{-s}/E|omega_1|^{-s}, so U_s(theta) = E|xi.theta|^{-s} / E|omega_1|^{-s} (xi with the cone measure)
and (log U_s)''(theta) is the variance of log|xi.theta| under the law of xi tilted by |xi.theta|^{-s}, minus Var_0; for eta = rho_L(theta)theta the
conditional law of xi is this tilted law, the density of eta with respect to the cone measure of L is constant, and mu_s = rho_L^n dsigma (normalized). []

**Lemma 3 (exact facts at s = n/2) [proved].** At s = n/2 the first term of (1) is 0, so Psi''(n/2-) = 2 Var_mu(U'/U - (2/n) log|U|) >= 0.
With g = rho_K^{n/2} (so ||g||_2 = 1) and G = Lambda_{n/2} g, and the operator Gamma acting on H_{2j} by sum_{i<j} 4/(4i+n),
(2)  Psi'(n/2-) = <g, Gamma g> - (1/n) [ int g^2 log g^2 dsigma + int G^2 log G^2 dsigma ].
So near k = n/2 the conjecture requires the entropic uncertainty principle int g^2 log g^2 + int G^2 log G^2 <= n <g, Gamma g> for the unitary
involution Lambda_{n/2} (equality for g = rho_E^{n/2}); this is necessary for the real-parameter version; we know no proof.
*Proof.* ||Lambda_{n/2+i tau} h||_2 = ||h||_2 for all tau and h (|m_j| = 1), so the norm in Lemma 2(a) is constant in tau at s = n/2
(for the exponent 2 no positivity is needed).
For (2), Psi'(n/2) = int U U' - (1/n) int U^2 log U^2, U' = Lambda'g - Lambda[g log rho_K] with Lambda' = dLambda_s/ds at n/2; Lambda_{n/2} is
self-adjoint and Lambda_{n/2}^2 = I, and Lambda_{n/2} Lambda' = Gamma. []

**Lemma 4 (second order at the ball) [proved].** Let rho_K = 1 + eps Y, Y = sum_j Y_{2j}, Y_{2j} in H_{2j}. Then
Psi_K(s) = (eps^2/2) sum_j f_j(s) ||Y_{2j}||^2 + O(eps^3),  f_j(s) = s(n-s)(P_j(s)^2 - 1),  P_j(s) = prod_{i=1}^{j-1} (2i+s)/(2i+n-s),
and each f_j is convex on [0,n/2]; hence f_j < 0 on (0,n/2) for j >= 2, while f_1 = 0 (linear images of the ball).
*Proof of convexity.* On (0,n/2], P_j <= 1. Put g = s(n-s)P_j^2, A = 1/s - 1/(n-s) >= 0, b_i = 1/(2i+s) + 1/(2i+n-s), B = 2 sum_i b_i. Then
(log g)' = A + B and (log g)'' = -1/s^2 - 1/(n-s)^2 - 2 sum 1/(2i+s)^2 + 2 sum 1/(2i+n-s)^2. Since (A+B)^2 >= A^2 + B^2,
A^2 = 1/s^2 + 1/(n-s)^2 - 2/(s(n-s)) and B^2 >= 4 sum b_i^2 >= 4 sum 1/(2i+s)^2, we get g''/g >= -2/(s(n-s)), so g'' >= -2P_j^2 >= -2 and
f_j'' = g'' + 2 >= 2(1 - P_j^2) >= 0. (The expansion of Psi_K is the usual second variation; see code_A/check_formulas.py for a numerical check.) []
This reproves the spectral inequality behind Yaskin's local theorem and shows the convexity to second order at the ball.

**Numerical evidence for (CV) [numerical].** (i) n = 3, 4, 5, 6, 8, 11, 80 random zonal bodies each (log rho_K with up to 9 harmonics,
amplitude up to 1.5, for n > 5 up to 7.5/n): Psi_K'' > 0 on [0.05n, 0.5n] in every case, also in the 14-43 cases per dimension in which U_s changes sign for some s, and
Psi_K < 0 inside. When U_s > 0, also (H) held in every case; when U_s changes sign, the first term of (1) (with |U_s|) was sometimes negative and only the
sum in (1) was positive. (code_A/convexity_zonal.py.) (ii) n = 3, 68 random non-zonal bodies (all harmonics up to degree 8): Psi_K'' > 0 and (H) > 0.
(code_A/convexity_S2_full.py.) (iii) For the fixed pair (K, L = I_{k0}K), k0 random with U_{k0} > 0, s -> log int Lambda_s[rho_K^{n-s}] rho_L^{n-s} was convex on the
whole interval in every case. (iv) The same convexity in the exponent holds numerically for the Hardy-Littlewood-Sobolev quadratic form on S^d
(d = 1,2,3,4,6, lambda in (0,d), code_A/model_hls.py), for critical hypercontractivity in Gauss space with conjugate exponents
1/(1-kappa), 1/kappa and e^{-t} = kappa/(1-kappa), and for its complex-time version, which is the limit n -> infinity of the present problem
(code_A/model_gauss.py, model_gauss_complex.py). In these models the sharp inequality is a theorem; the convexity in the exponent seems not to be
recorded there.
Limits of the mechanism: Psi_K is not convex on (n/2,n); the bilinear version with two unrelated bodies fails (numerically, already for n = 3).
(v) Pointwise (in theta) convexity of log U_s cannot be the reason: if for a convex body K every one-dimensional marginal of the cone measure of K is a
scale mixture of the corresponding marginal of the sphere (which would make log U_s(theta) convex in s for every theta and 0<s<1), then K is an
ellipsoid. *Proof.* The marginal in direction theta is R_theta omega_1 with R_theta >= 0 independent of omega_1 and R_theta <= h_K(theta), so
E(xi.theta)^2 <= h_K(theta)^2/n. After a linear map E xi xi^T = I, so h_K >= sqrt n, K contains sqrt n B, |xi| >= sqrt n, and E|xi|^2 = n forces
|xi| = sqrt n almost surely, that is, K = sqrt n B. [] So (H) has to come from averaging over directions.

## 2. Complex interpolation with the exact constants cannot work [proved]

The interpolation behind Theorem 3 of the paper uses the analytic family z -> T_z rho_K^{n-z}. To get the sharp constant one would need, on a line
Re z = s < n/2 (s = n/m, m even), the bound || T_z rho_K^{n-z} ||_{n/s} <= |lambda_n(z)| || rho_K^{n-z} ||_{n/(n-s)} for all K and Im z.
**Proposition 5.** Let 0 < s < n/2, j >= 2, Y in H_{2j} real with ||Y||_2 = 1 and rho = 1 + eps Y. Then for z = s + i tau
log( || T_z rho^{n-z} ||_{n/s} / ( |lambda_n(z)| || rho^{n-z} ||_{n/(n-s)} ) ) = (eps^2/2) D_j(tau) + O_tau(eps^3),
D_j(tau) = |z P|^2 + (n/s - 2)(Re zP)^2 - s(n-s) - tau^2,  P = prod_{l=1}^{j-1} (2l+z)/(2l+n-z),
and D_j(tau) -> (n-2s) S_j (s+S_j)/s > 0 as |tau| -> infinity, S_j = sum_{l=1}^{j-1} (4l+n).
So for large |tau| the bound fails for all small eps. This cannot be repaired by another normalizing function: if Lambda(z) is analytic, zero-free, of
admissible growth, with Lambda(k) = lambda_n(k), and if |Lambda| is at least the true norms on the two boundary lines (which are at least |lambda_n(z)|,
as constants show), then log|Lambda/lambda_n| is harmonic, >= 0 on the boundary and 0 at k, so |Lambda| = |lambda_n| on both lines.
*Proof.* rho^{n-z} = 1 + (n-z) eps Y + binom(n-z,2) eps^2 Y^2 + ...; Lambda_z preserves the mean, so with alpha = (n-z) m_j(z) = (-1)^j zP the
second-order part of log||Lambda_z rho^{n-z}||_{n/s} is Re binom(n-z,2) + |alpha|^2/2 + (n/(2s) - 1)(Re alpha)^2, and that of
log||rho^{n-z}||_{n/(n-s)} = ((n-s)/n) log int rho^n is (n-1)(n-s)/2; this gives D_j. For the limit, (2l+z)/(2l+n-z) = -(1 - i(4l+n)/tau + O(tau^{-2})),
so zP = (-1)^{j-1}(i tau + s + S_j + O(1/tau)), and |P|^2 = 1 - (n-2s)S_j/tau^2 + O(tau^{-4}) gives |zP|^2 = tau^2 + s^2 - (n-2s)S_j + o(1). []
(Numerical check: code_A/vertical_lines.py.)

## 3. Other routes tried [failed]

- **Dual form of the first open case.** For (5,2) the conjecture is equivalent to: among star bodies L in R^5 for which I_3L exists (all smooth convex
  L with positive curvature), int_{S^4} (-A''_{L,xi}(0))^{5/3} dxi is minimal for ellipsoids at given volume (A_{L,xi} the parallel section function;
  Lemma 2.6 of the paper and the formula of Gardner, Koldobsky and Schlumprecht). Quick tests far from ellipsoids: B^4 x [-1,1] gives 1.033 times
  the value of the ball, the cube 1.099 (Monte Carlo): both consistent with the conjecture [numerical].
- **Counterexample search.** In zonal optimization, also for signed f and for real k, the best ratio found was always 1, at ellipsoids of
  revolution [numerical]. For k = 2 a corner of A_xi at 0 would make rho_{I_2K}(xi) infinite; for convex K this happens only for a null set of xi (the
  boundary points with a normal cone of dimension >= 2 form a countably (n-2)-rectifiable set), and for a double cone the blow-up is only logarithmic.
- **Auxiliary multilinear forms** (for example int (T_2 f)^2 T_1 g with T_1 g chosen as (T_2 f)^{1/2}): every variant needs an upper bound for an
  auxiliary function in terms of its image, that is, a reversed Busemann inequality. The formal limit of the three-factor inequality with
  exponents n/2-eps, n/2-eps, 2eps is weaker than what (2) requires.
- **Tensor powers.** F(x)G(y) on R^n x R^m is a power of the right degree only if n/k is unchanged, and it is not in the critical L^p space.
- **Second variation at an extremizer (the method of Frank and Lieb).** The operator that decides is (1-k)/(n-k)(Lambda_k - Lambda_{k-2}); because of the
  signs (-1)^j it is spectrally indefinite, so the argument of the sharp Hardy–Littlewood–Sobolev inequality does not transfer.

## 4. Smallest missing lemma and evidence

**Missing lemma.** (CV), that is Psi_K''(s) >= 0, for every smooth K and every 0 < s < n/2 (or only for maximizers of Psi(k) at given k, together
with a compactness argument); (H) when U_s > 0.
For the first open case one needs (CV) for all smooth bodies K in R^5.
*For it:* Lemma 4 (second order at the ball), Lemma 3 (exact at s = n/2), all numerics above, and the analogous convexity in two model problems where the
sharp inequality is a theorem (HLS, hypercontractivity). *Against it:* it fails for bilinear forms with unrelated bodies and on (n/2,n), so a proof has to
use that the second factor is the dual maximizer, or the averaging over eta in (H'). A proof for Gauss space would be a natural first test.

Code (one core, a few seconds each; outputs in the .out files): code_A/check_formulas.py (formulas of Lemmas 1, 3, 4), code_A/vertical_lines.py
(Proposition 5), code_A/convexity_zonal.py, code_A/convexity_S2_full.py, code_A/model_hls.py, code_A/model_gauss.py, code_A/model_gauss_complex.py.

Literature: the sweep of December 2026 (catalog/recheck/sweep2_D.md) and one more web search (sharp inequalities for Fourier transforms of
homogeneous functions, 22 December 2026) found no result on the open pairs.
