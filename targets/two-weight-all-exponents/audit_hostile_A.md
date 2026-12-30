Curated by Paata Ivanisvili

# Hostile audit of n017_A_audit_version.md (N017, two-weight inequality for Calderon-Zygmund operators)

Started: 30 Dec 2026 07:12 PST. Target md5 b27c3016fc2c19a5d4e824c12681b69d (checked: agrees).

## 0. Verdicts

| Claim | Verdict |
|---|---|
| (1) Theorem 2: smooth non-degenerate kernels, all n, all 1 < p < infinity, all pairs of measures: uniform boundedness of the truncations <=> quadratic tests on indicators of cubes in both directions | **VALID** |
| (2) Theorem 1: every smooth kernel: quadratic A_p (with holes) + quadratic tests on indicators => boundedness; p = 2: one-tailed A_2 + the two T1 tests on cubes | **VALID** |
| (3) Theorem 3: the core, all tails, induction over the degree, tests on indicators only | **VALID** |

Every step of Sections 1-9 was checked by re-derivation, by one reader who knew the text; no gap was found. No counterexample was found, and in the dyadic model the proof of 5.0 excludes one (Steps 1, 5, 8 explain why). This is a strong claim, so an independent proof (blind reconstruction) remains necessary. Section 5.0 (model): correct. The tests in all three claims are GLOBAL tests (T1_R is measured on all of R^n, not only on R).
No fix is needed for the proofs. Six remarks (credits, wording of the sheet text, one checked improvement: for p = 2 derivatives up to order n+1 suffice) with complete texts: Step 11.
Main points that decide the validity: Step 8 (a)-(d). Question of the sources and novelty: Step 12.
Not checked: proofs of quoted classical theorems (Doob, Burkholder, Riesz-Thorin, Marcinkiewicz-Zygmund, separation and weak compactness). Numerics (Steps 3, 5, 9) are evidence only.

## 1. Log of the audit (appended step by step)

### Step 1. The dyadic model (Section 5.0), own derivation; why a counterexample of the wanted kind cannot exist there

Model: a finite dyadic tree, leaves l at Q(l), masses r_l, one coordinate (D = 1), g_l = v_l, a_l = g_l^2 r_l,
y^S_l = kappa_l + g_l * sum_{S >= P > Q(l)} mu_P, (N) mu_P^2 sum_{l in P} 2^{d(l,P)} a_l <= sigma(P), (LT) sum_{l in S} r_l |y^S_l|^2 <= sigma(S).

Attempt at a counterexample. The indicator tests are (LT). The test on "linear function times indicator" is the dual test with g:
sum_{S < S_0} |beta_S|^2/sigma(S) <= C a(S_0), beta_S = sum_{l in S} r_l g_l y^S_l = a(S) n_S, n_S = a-mean of y^S/g on S.
(LT) gives only |beta_S|^2 <= sigma(S)a(S) for each S; if equality held on m consecutive levels, the linear test would fail by a factor m.
To break the theorem one therefore needs |n_S| ~ (sigma(S)/a(S))^{1/2} on many levels with "independent" values.
What excludes it: for a child S of P one has y^P - y^S = g mu_P on S, so
   n_P = sum_S (a(S)/a(P)) n_S + mu_P + (leaves at P),
and (N) gives |mu_P| (a(P)/sigma(P))^{1/2} =: rho_P <= mean_a 2^{-d(l,P)/2}, hence sum_{P in S} a(P) rho_P <= C a(S).
So n_S is, up to errors that are summable in the a-mean, an a-martingale. If n were an exact a-martingale with n_S^2 a(S) <= sigma(S), then
sum_S delta_S n_S 1_S = n f - (paraproduct with symbol n), and sum_{S in S_0} |n_S-n_{S^}|^2 a(S) <= sum_{l in S_0} n_l^2 a_l <= sigma(S_0); both parts are bounded.
So the freedom that a counterexample needs (n_S varying freely with the level) is not there. The stopping argument of 5.0 makes this precise
(sum of rho_P bounded on EVERY chain between the stops, stops sparse for a). I checked all lines of 5.0 (Jensen, Chebyshev, Carleson for sigma from the chain bound,
orthogonality of the f^{(T)}, (N) and (LT) for the new leaves c, v_c^1 = 0): correct.

- 07:21: step 1 saved

### Step 2. Section 5 (the class C_m, Steps A and B), line by line; everything re-derived

| Step | What I checked | Result |
|---|---|---|
| (P1)-(P3) | Case F: third integral of (4.1); case B: w(P°)² <= nu(P°)v^{-1}(P°) and Lemma 4.1(a) for the <= 2^n cubes of D that cover P | correct |
| (P4) | F: <u>_S >= c<u>_{S1} gives 2^{-(B-n)j}; B: w(S°)/w(S1°) <= 2^{-(B+n)j}, then (2.4) with theta: 2^{(2n-theta(B+n))j} <= 2^{-j} | correct; this is where B = (2n+1)/theta is needed |
| (5.2), (5.3) | binomial formula; for v in Q*_m and e = k_{m+1} all monomials below (x-c)^e have smaller degree, so v kills them; g_l = v_l(x^e) does not depend on the base point | correct; the order by degree is really needed |
| (5.4), (5.5) | exponents |k| - gamma'(n+|k|) >= 3/4, N_1 = N+3/4; (S_1,P) inside if (S,P) is | correct |
| Lemma 5.1 | not-inside case: only (K1) for Q with lambda(Q) >= (gamma'/gamma) i - i'; sum over i' of 2^{-max(i',16(N+1)i)}, and 16(N+1) > 2N_1 | correct |
| (5.7) | rho_P^2 <= C E 2^{d/2} / E 2^d <= C (E 2^d)^{-1/2} <= C (E 2^{-d/4})^2 (Cauchy-Schwarz, Jensen) | correct |
| stopping | sum of a over st(T) <= a(T)/2; on every chain of Reg(T) the sum of rho is <= 3C_2, also on chains without a-mass (there rho = 0) | correct |
| E_T, (5.10) | Cauchy-Schwarz with weights rho_P; Carleson condition for alpha: integrate the chain bound over P_0 | correct |
| V_T - E_T in C_{m+1} | v'(x^{k_i}) = 0, i <= m+1; X - g m_P = v'(p_{P,Q}) + X^r in both cases (inside or not); (K1)-(K3) | correct |
| (5.9) => (5.6) | (f^{(T)})_S = f_S - f_T on S_T; each S < S_0 lies in exactly one S_T minus {T}; orthogonality in alpha by Lemma 2.1(b),(c); sum a(T) <= 2a(S_0) | correct |
| V_2 | telescoping inside S down to {l}; V^nat f(c) and the data (v_c, kappa_c, X_c); v_c(x^e) = 1-1 = 0; (K1) by (5.11) and sum_{i<=d} 2^i; (K2) by Lemma 5.1; (K3) from the variance | correct |
| V_1 | f_T term by 2.1(a); differences by |beta_S|^2 <= K alpha(S)a(S); paraproduct: theta_P with test functions h_P, (5.6), 2.1(c), Carleson for a | correct |
| order of induction | D steps, C(K) grows a finite number of times; the hypothesis for m+1 is used for all K and all stopped trees, with the same functions F_{P,P'} | correct |
- 07:24: step 2 saved

### Step 3. Section 6 (base case) and numerical control of the core

| Step | What I checked | Result |
|---|---|---|
| (6.1) | chain S < P_1 < ... of light cubes, all exponents add up; second claim is (P4) | correct |
| (6.2) | t telescoping terms, each sum <= C||f||^2 | correct |
| II | exactly one P for fixed i; (K2) for the children of P, (P2), (6.1): 2^{-2N_1 i - t} t^2 | correct |
| I, (6.3) | cubes between Q and S in L_R are light and lie in L_R; Carleson condition for ALL nodes S_0 (for S_0 below R not in L_R the sum is empty, for S_0 above R use alpha(R)) | correct |
| III | P_* = Q_* for Q < P <= Q_*; heaviness A_P <= 2^{Bi}A_{G}, gain N_1-B >= 3/4; Carleson on the tree of heavy cubes | correct |

Remark: the base case needs only the size bound (K2), no structure. So smoothness of order N+1 > B is used exactly to beat heaviness.

*Algebra test* (`n017_A_audit_hostile_code/core_identities.py`): random non-doubling sigma, true tails of 1/(x-y), Taylor polynomials of degree 4 at c_S, random inside/not-inside pairs, 150 leaves, e = 1, 2, 3:
the two formulas for V, ||V_2||^2 = sum a(c)|V^nat f(c)|^2, v_c and v' kill all monomials up to e, (K3) for the new leaves, V_T - E_T = operator of the stated data: all hold up to rounding errors (at most 1e-14). This tests the algebra only, not the estimates.
- 07:31: step 3 saved

### Step 4. Section 1 (common point masses, finiteness) and Section 2 (weights on trees)

| Step | What I checked | Result |
|---|---|---|
| (1.1) | (0.2) for one cube centred at t, side -> 0, sigma(R minus {x}) >= sigma_t for x != t; only used if sigma_t > 0 (resp. w_t > 0) | correct |
| (1.2) | product of the two inequalities = (K A)^2 (l_s l_t)^n / A^2 | correct; M = K^{1/n} |
| Lemma 1.1 | induction (1.3): among the s in D(y) with l_s < l_t the largest exists (ratios >= M^2/4); N_s(y) >= m-1; |y-t| >= |s-t|/2; l_s^{np'} F_{m-1}(s) <= (2^n/K)^{p'(m-1)} K^{-p'} sigma_s; Hoelder with 2^{+-N_t/p'} | correct; N_t(y) < infinity a.e. follows from F_m -> 0 |
| 1.3 | T - T~ is dominated by the positive operator N; k~ is smooth in y at the scale |x-y|+h(x); no smoothness in x is claimed, and none is used where h(x) matters | correct |
| 1.4 | w_t sigma_t^p l_t^{-np} = (K A)^p sigma_t | correct |
| Lemma 1.2 | three cases (no heavy point; heavy point, x != t; x = t with w_t <= or > w(G minus {t})) | correct |
| Lemma 2.1(a),(d) | M f <= A_0 M^{alpha sigma}(alpha^{-1}M^mu h); level sets are unions of maximal nodes | correct |
| Lemma 2.1(b) | identity for sqrt(t/s) (verified symbolically by hand), the inequality for (t-1)^2/t in both cases b >= 1/2, b < 1/2, telescoping of sigma(S)B_S and of sigma(S)/x_S with points of R_S as children | correct; no doubling is used; agrees with the known theorem of Thiele, Treil and Volberg |
| Lemma 2.1(c) | duality, condition symmetric in alpha, 1/alpha | correct |
| Lemma 2.2, (2.4) | iteration with the maximum of two maximal functions; 1 < s < r | correct |
| Lemma 2.3, first family | linear in u: separation from the cone {s_i <= 0}, weak compactness | correct |
| Lemma 2.3, second family | u -> int A^2/u is convex and weakly l.s.c.; min over the ball = square of the L^{p'} norm (equality checked); the perturbation (1-eta)u_lambda + eta u' makes all g_i finite, so the hyperplane argument is legitimate although g_i may be +infinity | correct |
- 07:34: step 4 saved

### Step 5. Attack on the dyadic model: the factor 2^{d(l,P)} in (N) is the whole point

*Without the factor 2^{d(l,P)} the model theorem is false* (own example, D = 1). Leaves: the 2^m bottom cubes, g = 1, r = a = 2^{-m} each. R(top) = 1, R = 3/2 R(P) and 1/2 R(P) on the two children of P;
sigma(S) = R(S)a(S). For the children S of P let M(S) = M'(P) := (R(P)/2)^{1/2}, M(top) = 0, mu_P = M'(P)-M(P), kappa_l = -M(Q(l)). Then y^S = -M(S) on S, so
(LT): a(S)M(S)^2 <= a(S)R(S) = sigma(S); and mu_P^2 a(P) <= sigma(P). But Vf = -sum_S M(S)delta_S 1_S and the test on g gives
   ||V*1||^2 = sum_P M'(P)^2 sum_{S in ch(P)} sigma(S)(1/R(S)-1/R(P))^2 = sum_P a(P)/6 = m/6.
So all indicator tests and "A_2" hold with constant 1 and the test on the linear function fails by the factor m (checked numerically, m <= 10: `explicit_example.py`).
Here all a-mass lies m levels deep, and mu_P is of the maximal size allowed by A_2 on every level. For a smooth kernel this is impossible: the linear coordinate of a
mean-zero function on J is <= l(J) w(J)^{1/2}, that is 2^{-d(J,P)} l(P) w(J)^{1/2}, so (N) holds with the factor 2^{d} (even 2^{(2-eps)d}), and each leaf can "use" A_2 of P only on O(1) levels P. In this example the constant in (N) with the factor is 2^{m-1}.

*Numerical search* (gradient ascent, 2-3 starts, all parameters free, quantity = ||V||^2 / max(C_N, C_LT)):
| depth m | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| D = 1, factor 2^{d} (the text) | 1.91 | 2.65 | 3.22 | 3.64 | 3.96 | 4.17 | 4.35 | 4.49 |
| D = 2, factor 2^{d} | 2.00 | 2.98 | 3.87 | 4.60 | 5.16 | 5.59 | 5.79 | 6.08 |
| D = 1, factor 2^{d/2} | 1.97 | 2.88 | 3.70 | 4.44 | 5.10 | 5.65 | 6.15 | 6.57 |
| D = 1, no factor (false theorem, calibration) | 2.00 | 2.98 | 3.92 | 4.82 | 5.65 | 6.32 | 7.09 | 7.75 |
All numbers are lower bounds for the supremum (local maxima of a non-convex search). At depth 9 (D = 1, factor 2^{d}) the search gave only 4.28, less than at depth 8, so it is not converged there.
With the factor 2^{d} the increments fall from 0.75 to 0.14, without it from 0.98 to about 0.7. This is consistent with the theorem, but it proves nothing; the example above and the proof decide.
- 07:36: step 5 saved

### Step 6. Sections 3, 4 and 7

| Step | What I checked | Result |
|---|---|---|
| 3.1, 3.2 | null boundaries for a.e. omega; nodes J°, {t}: J° = union of C° and at most one new singleton (by (1.2)); Pi_j, Pi'_j are conditional expectations, uniform convergence in omega | correct |
| (3.2) | number of translates of an interval of length l(J)+2rho that meet a window of length L/8, period 2^{-i}L: the bound 8*2^i(l(J)+2rho)/L holds (for i = 1, 2 use: one translate, or the bound is >= 1) | correct |
| (3.3) | goodness at the level of the child of P: loss 2^{-gamma(i-1)}/2; second inequality needs 2^{kappa/2} >= 8 sqrt n | correct |
| (4.1)-(4.4) | order v_0 -> v (depends on g, D') -> u_0 -> u; (4.1), (4.2) are monotone in u; p = 2: u = v = 1; the pairs (|T~1_R|, 1_R) etc. fulfil the hypothesis of Lemma 2.3 with H = C Lambda (split into kinds) | correct |
| shrinking R to {t} | Fatou; T~1_R -> T~1_{t} pointwise because the kernel is bounded | correct |
| Lemma 4.1 (a)-(c) | (b): the pair x != y at distance ~ l lies in S' x S with dist(S',S) >= 2 sqrt n l, so holes play no role; (c): near part by (b), far part by (4.2)/(4.1) | correct; t in Q_0 or Q_0' is not even needed |
| Lemma 4.2 | constants 2, 2B_0, N(r)Psi_+(r) <= B_0^2 by letting rho decrease to r | correct |
| Lemma 4.3 | cubes S of J with t not in S, parent contains t: disjoint, union J minus {t}; those that meet B(y,|y-t|/2) have side >= c|y-t|, so at most C of them (volume); remaining pairs have |x-y| >= m(x,y)/4, x != y; atoms of w inside S are harmless, only the test on S is used | correct |
| 7.1 | adjoint of Delta'_J in L^2(nu); (7.3) | correct |
| 7.2, (K1) | D_S >= lambda(S) - C_kappa: J in S in S', (S',P) not inside => dist(J, P minus P[S']) <= C 2^{-gamma' d} l(P), goodness => d(l,P) >= (gamma'/gamma)d - C_kappa | correct; this is the only use of lambda |
| 7.2, (K2), (K3) | inside: Taylor; not inside: i' <= C_kappa and mean zero; (K3): Bessel in L^2(nu) by 2.1(b) and the GLOBAL (even the local) test on S | correct |
| (7.5) | A_2 at one scale, Lemma 4.1(a), geometric sums in q and j-k; case 2^q l_k > L | correct |
| 7.3 | (7.6); P° minus P'° contains t in P' with l(P)/2 <= l_t < l(P), k~(t,.) is smooth at scale l(P), so (5.1) holds; (ii) w_t^2 = nu(t)w_t/v(t), sum over t by the martingale differences; (iii) d'_k = 0 where h >= 2l_k, therefore cubes of side >= 2l_k | correct |
- 07:38: step 6 saved

### Step 7. Sections 8 and 9, the exponent p, truncations

| Step | What I checked | Result |
|---|---|---|
| 8.1 | bad part = martingale transform with multipliers 0/1 for every omega'; interpolation of the linear map f -> f^bad(x,omega') between L^2 (norm^2 <= delta_kappa) and L^{2p} (norm C_{2p}, independent of kappa); for g between 2 and (1+p')/2 < p' | correct; C_3 does not depend on kappa |
| 8.2 splitting | pairs |i-i'| <= kappa; i' > i+kappa; i > i'+kappa: complete and disjoint; Pi_j f^good = sum over good I of level < j, Pi'_j Delta'_J g = 0 for level(J) >= j because Delta'_J g vanishes on the old singletons | correct |
| 8.2 top, (I) | near pairs by the GLOBAL tests on the children of I (no weak boundedness property needed); far pairs by mean zero and Lemma 4.1(a), d' vanishes on J_1 minus J_1° | correct |
| 8.2 (II), (III) | (7.1) for f^good, (7.2) for g^good, for every fixed pair of grids; the weights depend on g and on the grids, but the constant does not | correct |
| 8.3 | uniform convergence in omega, then N <= C_kappa Lambda + C_3 eps_kappa N, N < infinity by Lemma 1.2 | correct |
| constants | n,p -> r,s,theta,B,N,gamma',N_1,gamma -> K (Section 1) -> c_*,A_0 -> C, C_3 -> kappa -> C_kappa -> C(K), m = D,...,0; no circle | correct |
| truncations | derivatives of the two cut-offs are O(|x-y|^{-j}) uniformly in a, b; a, b enter only in Lemma 1.2 (finiteness), never in a constant | correct |
| p < 2 | by duality, A and the pair of tests are symmetric | correct |
| (9.1) | |x-c_R| >= Lambda_0 l(R): k(x,.) differs from k(x,c_R) by at most c_0/2 |x-c_R|^{-n}, so no cancellation, also for vector or complex k; one truncation serves the whole finite family | correct |
| (9.2) | maximal dyadic subcubes S of R with |x-c_S| >= Lambda_0 l(S) cover R minus {x}, at most C of each size, factor 2^{-ln}; triangle inequality in L^p(l^2) | correct; this gives quadratic A_p with holes, both halves, for all p and n |
| necessity | Marcinkiewicz-Zygmund for one fixed T_{a,b} | correct |
| Remark (1) of Section 10 | one-tailed A_2 with holes => (0.2) for p = 2 (pairs x != y sorted by the smallest common dyadic cube, sum 2^{-jn}) | correct |
- 07:39: step 7 saved

### Step 8. The points that decide the validity, in my own words (p = 2, no common point masses, h_J = Haar function of w on J)

**(a) Reduction.** On good J of generation j+kappa: <T Pi_j f, h_J> = sum_{S >= Q(J)} delta_S <T1_S, h_J> + harmless far terms. After the summation by parts the coefficient of f_P is
<T1_{P minus P'}, h_J> = int F_{P,P'} h_J dw, F = tail, |d^k F| <= C A_P l(P)^n dist^{-n-|k|}. Taylor at c_Q up to degree N: v_J(q) = int q h_J dw is a functional on polynomials with v_J(1) = 0,
|v_J((x-c_S)^k)| <= l(S)^{|k|} 2^{-d(J,S)} w(J)^{1/2}. Hence sum_{J in S} 2^{d(J,S)} ||v_J||_S^2 <= C w(S): this is (K1). The global (or local) tests on S give (K3), Taylor's formula (K2).

**(b) Why the degree drops.** Let e be the first monomial with g_J = v_J(x^e) != 0; since v_J kills all lower ones, g_J is independent of the base point. a = sum |g_J|^2 is the "energy measure". From (K1) and A_P^2 w(P) <= C sigma(P)
the e-part of the tail of P has size rho_P with a(P)rho_P <= C sum_{J in P} 2^{-d(J,P)/4} a_J, so sum_{P in S} a(P)rho_P <= C a(S): a typical path *with respect to a* meets only O(1) cubes P with non-small rho_P.
Stop when sum rho_P > 2C. The stopping cubes are a-sparse, and between them sum rho_P <= 3C on every path, which is a Carleson condition for sigma. So between the stops the e-part is bounded by itself and can be subtracted
from the indicator tests; what remains has degree > e in the ordering and is bounded by induction. Pairing with g and adding over the sparse family gives the "polynomial test" with g: |<Vf, g1_{S_0}>| <= C||f|| a(S_0)^{1/2}.
**(c) Why this is enough.** Split y^S = g n_S + (y^S - g n_S). The first part is a perfect dyadic operator L^2(sigma) -> L^2(a) with symbol n_S; its two tests are |n_S|^2 a(S) <= C sigma(S) and (b). In the second part
divide by g and expand into martingale differences for a: the new functionals are differences of a-means of v/g, and v(x^e)/g = 1 is constant, so x^e is killed. The class is preserved, the number of monomials went down by one.
**(d) Base case.** Only remainders with gain 2^{-N_1 d}. If sigma(S)l(S)^{-n} is not much smaller than for all ancestors (heavy), the whole outer tail of order N_1 > B is <= C A_S and T1_T may be used instead of T1_S on S;
for light S the A_2 product decays like 2^{-j}, and the terms are summable one by one. (This is the idea of the "regular cubes" in Section 3 of arXiv:2612.32079.)

I re-derived (a)-(d) after reading the text (so this is a check of the author's route, not an independent proof); the estimates agree. No step uses a sign, ellipticity, convolution structure, doubling, energy or n = 1.
- 07:40: step 8 saved

### Step 9. Numerical attack on Theorem 1 (p = 2) with free kernels (evidence only)

Model (`separated_T1_search.py`): Cantor-type point sets, b groups per node, ratio 1/4, one atom of sigma and one of w in each of the b^m end groups; between two groups a != b of P the kernel is l(P)^{-n} times an arbitrary
polynomial of degree <= deg in x and in y with coefficients in [-1,1] (general smooth kernel, no structure). All masses and all coefficients are optimized; quantity: ||T||^2/(A_2 + T^2 + T*^2), tests on the groups only.
| depth m | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| n = 1, b = 2, deg 1 | 0.47 | 0.84 | 0.95 | 1.10 | 1.21 | 1.34 | 1.40 | 1.47 |
| n = 1, b = 2, deg 2 | – | – | 1.10 | 1.27 | 1.44 | 1.54 | 1.65 | 1.66 |
| n = 2, b = 2, deg 1 | 0.53 | 0.69 | 0.92 | 1.06 | 1.11 | 1.15 | 1.10 | 1.14 |
| n = 2, b = 3, deg 1 | 0.81 | 1.31 | 1.43 | 1.66 | 1.81 | | | |
| n = 2, b = 4, deg 1 | 0.96 | 1.88 | 2.49 | 2.99 | | | | |
| n = 2, b = 4, deg 2 | 1.27 | 2.69 | 3.59 | 3.98 | | | | |
| n = 1, b = 2, NO smoothness (calibration) | 0.49 | 0.82 | 1.17 | 1.54 | 2.12 | 2.95 | 3.85 | 4.84 |
| n = 2, b = 4, NO smoothness (calibration) | 0.63 | 1.18 | 2.11 | 3.34 | | | | |
Reading: compare only the trend inside a row. The rows have different normalizations (a polynomial with q^2 coefficients in [-1,1] can be q^2 times larger than the rough kernel, and A_2 does not scale with the kernel), so 3.98 against 3.34 at n = 2, b = 4 means nothing.
For smooth kernels the increments are small and decrease on the whole (not monotonically; 2-3 starts, local maxima only, so lower bounds); without smoothness they increase. No sign of a counterexample, but the depths are small, in the plane at most 4-5 levels.
Two runs (n = 2: b = 3 at depth 6, b = 4 with deg 1 at depth 5) were stopped unfinished. The model has separated groups, so it does not test goodness, boundaries of cubes, common point masses or p != 2; these were checked only by reading.
`lemma21b.py`: Lemma 2.1(b) on random non-homogeneous trees, optimized: sum/A_0^2 = 1.27, 1.58, 1.95, 2.24, 2.41, 2.50 for depth 2..7 (increments 0.31, 0.37, 0.29, 0.17, 0.09).

### Step 10. The author's "Points to attack"

1. Step A: the chain bound for rho holds on every chain because the stopping rule is applied to all cubes, also to those without a-mass; Carleson for alpha follows by integration. Holds.
2. (5.9) => (5.6): g is fixed, f^{(T)} are sums of D_P f over disjoint sets Reg(T); 2.1(b),(c) give almost orthogonality in alpha. Holds.
3. V^nat in C_{m+1}: pairs not inside: Lemma 5.1 with lambda; the exponent lambda(S) is inherited because the new location S_1 contains the old ones and ||.||_S is the same norm. Holds.
4. Heavy/light: (P4) uses B > n (p = 2) resp. theta B > 2n; N_1 > B. Holds.
5. v has (A_1) on J and on J° (two nested families, one maximal function each), u is chosen after v, (4.1), (4.2) are monotone in u. Holds.
6. Lemma 4.3: other common atoms inside S do no harm, since only (4.2) for the cube S is used; pairs outside S(y) satisfy |x-y| >= m/4 and x != y. Holds.
7. t in P' with l(P)/2 <= l_t < l(P): k~(t,.) is smooth at scale l_t, (5.1) holds with dist(y,P minus P') <= C l(P). Holds.
8. eps_kappa -> 0 with C_3 independent of kappa: norm of the 0/1 multipliers does not depend on kappa. Holds.
9. Section 9 needs the lower bound only for |x-c_S| >= Lambda_0 l(S). Holds.
- 07:46: steps 9, 10 saved

### Step 11. List of issues, with the complete text of each fix

No fatal issue and no gap was found. The following points do not touch the validity of the proofs.

**I1 (credit, to be fixed).** Section 6 and the rearrangement in 7.2 are close to Section 3 of arXiv:2612.32079: the coefficients a_{P,Q} and formula (3.5) there, the "regular cubes" (here: heavy cubes), and the splitting f_P = f_{R(P)} + (f_P - f_{R(P)}) in (3.13).
Add to "Ideas from the literature": "The summation by parts that leads to Sum_P f_P X_l(P), and the treatment of the terms with a large gain by a splitting at cubes that are not much lighter than their ancestors (Section 6), follow Li, Shen, Volberg and Wick (arXiv:2612.32079, Section 3, where these cubes are called regular); there they are used for averages against functions that are orthogonal to all polynomials of degree at most n. New is the induction in Section 5, which removes the polynomials."

**I2 (credit, to be fixed).** The case p = 2 is a well-known conjecture and this should be said. Text: "For p = 2 the implication 'A_2 and tests on indicators imply boundedness' for general Calderon-Zygmund operators and arbitrary measures was conjectured by Lacey, Sawyer and Uriarte-Tuero (arXiv:0807.0246v8, Conjecture 1.17, with local tests; Remark 1.18 suggests to strengthen the A_2 condition) and is called the general T1 conjecture by Alexis, Sawyer and Uriarte-Tuero (arXiv:2111.06277v5), who write that no counterexample is known. Theorem 1 proves it for smooth kernels, with the one-tailed conditions with holes and with tests in the whole space." (For p != 2 the scalar form of Conjecture 1.17 is false; the quadratic form is needed.)

**I3 (statement for the sheet, to be fixed).** On the sheet the tests T are LOCAL (output on the cube), here they are GLOBAL. Add after (i): "Here T_{a,b}1_{R_i} is integrated over all of R^n (global tests); for n >= 2 the corresponding statement with the factors 1_{R_i} on the left is not claimed." In (ii) the quadratic A_p condition must be written out, that is formula (0.2) and its dual.

**I4 (credit).** "Alexis, Sawyer and Uriarte-Tuero" for doubling measures: add "(weakened by a corrigendum: one of the two tests on cubes is replaced by the weak type inequality or by tests on all measurable subsets)" (as stated on the sheet; I checked only the abstract of arXiv:2111.06277v5).

**I5 (optional improvement, checked).** For p = 2 derivatives up to order n+1 suffice, i.e. the class K(C_0) of the sheet. Since u = v = 1, (P4) holds with 2^{-(B-n)j} in both cases. Take B = n+1/2, N = n, gamma' = 1/(4(2n+1)), N_1 = n+3/4 > B. Then (P4), (6.1) hold with 2^{-j/2} instead of 2^{-j}, which is enough in II and (6.3) (sums of t^2 2^{-t/2} and 2^{-t/2}); N_1-B = 1/4 > 0 is enough in III; Lemma 5.1 and 5.4 do not involve B.

**I6 (cosmetic).** (a) The constants depend also on chi. (b) Only cubes with null boundaries (also of their dyadic subcubes) are needed: in 1.2 take cubes that contain t in general position; so tests on closed cubes suffice. (c) (1.1) is meant for sigma_t > 0, respectively w_t > 0. (d) In 3.2 say that sets of measure zero are omitted from the families in 2.2. (e) Letters with two meanings: N (degree in 3.3 and Section 5; norm of T~ in Sections 1 and 8), K (Section 1; Section 5), script T (tests; family of tops in 5.4), B (exponent in 3.1; ball in 2.3; B_S, B_P(f)); rename before printing. (f) In "Meaning for the printed question" the claim that tests alone do not suffice for degenerate kernels is proved on the sheet only for p = 2.
- 07:47: step 11 saved

### Step 12. The question of the sources; novelty

**(1) Does the theorem answer the question?** Sources: Nazarov-Treil-Volberg 2008, Section 0 ("For such operators no 'real variable' necessary and sufficient condition is known") and Nazarov-Reznikov-Treil-Volberg 2013, Section 1.1 ("find a necessary and sufficient condition on the
weights u and v such that a Calderon-Zygmund operator T: L^p(u) -> L^p(v) is bounded").
*Yes for a large class:* for every smooth non-degenerate kernel (Hilbert transform, vector of Riesz transforms, Beurling-Ahlfors transform, ...), all 1 < p < infinity, all n, all pairs of measures (sigma = u^{1-p'}dx, w = v dx in the source), Theorem 2 is a real-variable criterion of Sawyer type; boundedness means uniform boundedness of the smooth truncations.
For the question as printed one should add one sentence with a reference that this is equivalent to the existence of a bounded operator with the kernel k (standard; for measures without common atoms see Liaw-Treil, arXiv:1010.6184, Rev. Mat. Iberoam. 29 (2013): the bound for f, g with separated supports implies uniform bounds for smooth regularizations).
The new information compared with the sheet is the item "for n >= 2 and arbitrary measures, whether indicators suffice in (a)": yes, for global tests (N ~ B_0 in the notation of the sheet), and the same for all p with quadratic tests.
*Still open:* (i) degenerate kernels, for example one Riesz transform: Theorem 1 is only sufficient, because A_p is not necessary there; (ii) local tests (output only on the test cube) for n >= 2 and kernels other than the Riesz vector: not claimed; (K3) uses only the output on the test cube, so for p = 2 and measures without common point masses the usual surgery with a third random grid for pairs of comparable cubes looks sufficient, but this was not carried out; (iii) kernels with less than about n+1 derivatives (p = 2), respectively N+1 derivatives (p != 2), e.g. standard kernels with a Hoelder condition; (iv) an analogue of the Cotlar-Sadosky criterion.

**(2) Novelty (short search, 30 December 2026).** arXiv (the 600 most recent math.CA entries, 12 November to 29 December 2026, filtered by keywords in title and abstract; several keyword searches). Of the two December preprints I read the introductions, Section 3 of the first one, Sections 5.6 and 7.5 of the second one, and searched the rest by keywords; the older papers only through abstracts, quotations and the sheet:
- arXiv:2612.32079 (Li, Shen, Volberg, Wick, 19 Dec 2026): Theorem 1.1 Riesz vector, p = 2, local tests on indicators; Theorem 3.1 general kernels with n+1 derivatives, A_2 and tests on POLYNOMIALS of degree <= n. The passage from indicators to polynomials (Sections 6-10) uses the normal component of the Riesz kernel. No statement for indicators and general kernels.
- arXiv:2612.37913 (Li, Sawyer, Shen, Wick, 22 Dec 2026): Riesz vector, all p, local quadratic tests; Corollary 5.5: general real kernels, p = 2, only n = 1; the authors say that for n >= 2 their proof uses the normal component.
- Doubling measures: Sawyer 2022; Alexis-Sawyer-Uriarte-Tuero (with corrigendum); Sawyer-Wick. Hytonen, Lacey, Lacey-Sawyer-Shen-Uriarte-Tuero: Hilbert transform. Conjecture for general kernels: arXiv:0807.0246v8, Conjecture 1.17; still called open in arXiv:2111.06277v5 (2024).
So, as far as this search shows, Theorem 1 for n >= 2 (also for p = 2) and Theorem 2 for n >= 2 and kernels other than the Riesz vector are new, and so is the induction over the degree in Theorem 3. The quotations of the literature in the text are correct, up to I1, I2, I4.
- 07:47: step 12 saved

- 07:56: audit finished; logs of the searches in `n017_A_audit_hostile_code/logs.txt`.
