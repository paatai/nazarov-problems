Curated by Paata Ivanisvili

# N189 / N190(a): second, independent reading of Hokanson's preprint

**Text.** Silas Hokanson, *Sums of missing-digit Cantor sets in independent bases at algebraic ratios*, public repository `shok-ing/maths-2026`, folder `papers/cantor-two-bases`, commit c0dc6d1b50 (23 December 2026, 02:07 UTC). Second text: `papers/cantor-several-bases` (same commit).

**Status of this file.** Started 29 December 2026, 11:55 AM PT. Sections 1-3 were written before the report of the first reader (`../check_N189_N190.md`) was opened. This is a check by an automated reader, not a human referee report.

## 1. Verdict on the main theorem (Task 1)

**CONFIRMED.** I read the LaTeX source of all ten sections line by line and re-derived every estimate. I found no gap. The proof of Theorem 1.1 (iv), (v) and Corollary 1.3 is complete, given two published theorems, which are quoted correctly:

- Matveev's lower bound for linear forms in logarithms (used at three places, always with at most three logarithms; any Baker type bound that is linear in the height of one of the numbers and logarithmic in the exponents would do);
- Evertse-Ferretti, Ann. of Math. 177 (2013), Theorem 1.2 with formula (1.7) (compared with the source of arXiv:1008.2340: hypotheses (1.5), (1.6), the numbers m and omega, the range Q >= 1, one exceptional space T, and the description of T by sums over nonempty pairwise disjoint index sets, which is Lemma 15.3 there, are all as stated in the preprint).

Consequences for the sheets: with lambda = 1 and with the normalization of our sheets, mu_{1/3} * mu_{1/m} is absolutely continuous with a density in L^r for some r > 2, and Leb(C_{1/3} + C_{1/m}) > 0, for m = 4, 5, 6. The same holds with C_{1/m} replaced by lambda C_{1/m} for every real algebraic lambda != 0.

The only defects are harmless (Section 2.8). I could not break the proof at the places named in the task; the reasons are in Section 2.

## 2. Line-by-line check

Notation of the preprint: A = a^L, B = b^L (block length L), theta = log A / log B, k(h) = floor(h theta); F_{d,n,t} is the product of the periodic masks at offsets d+1..d+n with tilt e^{-t Phi}, Z = sum of F over the integers |z| <= A^n, P = log Z ("pressure").

### 2.1 Quoted theorems

- *Matveev.* The form of Ddamulira-Gomez-Luca, Theorem 2, is the standard one (Bugeaud-Mignotte-Siksek, Theorem 9.4). Used in Lemma 3.3 with gamma_1 = A, gamma_2 = B, gamma_3 = gamma in a real field K of degree D: D h(A) = D log A, D h(B) = D log B, and |log gamma| <= D h(gamma) holds because K is embedded in R. Lambda != 0 is proved first, by comparing the l_*-adic size of A^d B^{-e} (which is e^{rho_* d + O(1)}) with h(gamma) <= a_0 d. The result |gamma A^d B^{-e} - 1| >= exp(-a_1 r log 2d) for h(gamma) <= r is correct.
- *Evertse-Ferretti.* Used only in Lemma 4.4, over Q, S = {infinity} and the primes dividing AB. I checked (1.5): sum_i c_iv = 0 and sum_v max_i c_iv <= |S| 2(C_h+1)/C_6 <= 1; (1.6): at one place one coordinate is replaced by the total sum, at the others the coordinates are used, so the forms are independent; 0 < delta = sigma/(4 n C_6) <= 1; H_Q(x) <= Q^{-delta} with Q = e^{C_6 d}. The exceptional space T and the intervals depend only on the *profile* (n, the case, the replaced coordinate, the rounded exponents), hence not on alpha or lambda. This uniformity is what the method needs, and it is there.

### 2.2 Sections 3-4 (near-coincidences)

- Lemma 4.2: k_j = beta k_{j-1} unless ||beta^{j-1} w|| >= 1/(2(beta+1)); so corrections are charged to different readings. Correct, also (c), (d).
- Lemma 4.3 (diameter): the relation R u v' = u' v, R = A^d B^{-e}, eliminates alpha. On a time interval (t,T] without corrections of the four numbers the prefixes give a rational gamma > 0 with h(gamma) <= 4t + C and |gamma R - 1| <= C e^{-T}; Lemma 3.3 (b) gives T <= C t log 2d. So there are >= c log d / log log d corrections, and their number is O(M). Correct.
- Lemma 4.4 (exceptional levels). The products of prefixes at time d are expanded at time s = d/Upsilon_K, Upsilon_K = 1000 (K+1)^2/sigma; at most N_0 = 2(K+1)^2 terms, each an S-unit times an integer <= C e^{2s}. In Case 1 the total sum has modulus <= C e^{-d}, and it is not 0 because otherwise it would be a vanishing subsum containing x. In Case 2 the minimal vanishing subsum contains y (all other terms are O(e^{-s}) while |x| >= c), and the sum of the remaining vector is -y, whose l_*-adic size is <= e^{2s+C} against e^{rho_* d - 2s - C} for x. The book-keeping (N_0+1)(2s+C) + 2s + C - sigma d + 4s <= - sigma d/2 is right for d >= C_5 (K+1)^3. "No vanishing subsum" implies "not in T" by (1.7). The count |X_K| <= exp(C K^2 log 2K) is right.
- Proposition 4.5: the tree has at most 3 children per node; a correction at time tau lies in at most log_2 Upsilon_K + 2 windows W_j, so an integer h has at most J = C M log(2K)/K non-default levels; with K = (log M)^{1/3} the logarithm of the count is O(M (log log M)^2 (log M)^{-1/3}) + M^{o(1)} = o(M). The bound is uniform in the real number alpha. Correct. (The quantitative form of the Subspace Theorem is really needed: K must grow faster than log log M, so |X_K| must be controlled.)

### 2.3 Section 5 (coding lemma)

- Lemma 5.1: the clock k(n-i) is counted from the end of the path, so the difference of two paths has the ratio lambda_d A^h B^{-k(h)} with lambda_d independent of the stage; this is exactly a witness for alpha = lambda_d. The energy is only needed up to natural time c_A (s-i), c_A = (log A)/2, and all required terms occur at stages of [i,s] because x/2 <= floor(x) for x >= 1. The factor 4 is right.
- Lemma 5.3 (a) is Proposition 4.5 on dyadic ranges of s-i. (b): two stages of D_* with the same record would have ratios that differ by O(n^{-a_1-3}), against (2n)^{-a_1} from Lemma 3.3 (c) (only the two integers A, B enter, not lambda). The count of records is right, also when C'm > N.
- Lemma 5.4. The four points that could go wrong are correct. (1) A failure is tested for *every* integer q within 2/3 of the reading at the left end of the block, so the decoder's value is covered whatever it is. (2) If a is a failure for b with energy M, then M > m, because otherwise the first separating stage i lies in D_* and the block is automatic; here i + r <= s_{a+1} <= s_{b^+} and i <= n - r hold since a <= P-2. (3) The decoder knows b and U before it reads the position in the list of blocks meeting D(s_{b^+}, U), so the header is prefix-free. (4) Each stage lies in at most two charged ranges, so the recorded energies add up to at most 2 E_z([1,n]). A recorded step costs O(log log n) + G(16M)/log 2 bits = o(M), because M > (log n)^beta.
- All objects of the lemma (words, paid blocks, predictors) are deterministic: they do not depend on the random labels. This is essential for the union bound in Lemma 6.7, and it is true.

### 2.4 Section 6 (local bound, Proposition 6.8)

- Reductions (digits, order of the bases, sign of lambda) and Lemmas 6.1-6.6 are correct. In Lemma 6.3 the weighted inequality x^{1-kappa} <= kappa + (1-kappa) x with kappa = B^{-2} <= A^{-2} gives the masks V = A^{-2} + (1-A^{-2})|Q^|^2. In Lemma 6.5 the products are characteristic functions with nonnegative coefficients; this gives the comparison with the central interval.
- Lemma 6.7. For a fixed word w the pressures P_{I_a,v}, a in Pay(w), are independent, and Markov's inequality with exponent a_* gives the tail exp(-a_* z - a_* zeta (M-1) + ...) for the words with minimal energy in (M-1,M]; there are at most 2^{C + eps M + 1} of them. The conditions eps log 2 <= a_* zeta/4 and 2 Q_n/m_n <= zeta/4 make the sum over M converge. The entropy half (Gibbs variational identity, chain rule along the paid integers, comparison weights on intervals of length 3A^{|B_a|}) is correct; the gain (t-v)/C_E per unit of energy beats eps + zeta + 2C/m_n with zeta = (t-v)/(8C_E).
- Proposition 6.8: first use with m_n = delta_0 log n (exponent chi, tilts 0 -> s/4) gives n^{1/200}; second use with m_n = (log n)^{1/60} (exponent b_1 < chi, tilts s/4 -> s/2) gives exp(C (log n)^{1/30}); the exponents satisfy 1/200 < 1/60 as needed. H_0 is the supremum over d, n of U_{d,n} - (2/b_1) log((2+d)(2+n)), and E e^{a_3 H_0} < infinity for a_3 < b_1. The bound holds for every environment, and lambda is arbitrary here. Correct.

### 2.5 Section 7 (transport; the only place where lambda must be algebraic)

- *Contact point.* w(t) = max over d >= 0, n <= N of P_{d,n,t} - log^2(2+d) is convex and nonincreasing; since the integral of -w'/(w log^2 w) over [s/2,s] is <= 1/log w(s) <= s/2, there is t with -w'(t) <= w log^2 w. At a maximiser (d,n) this gives W = P_{d,n,t}, mean energy <= W y^2 (y = log W), log(2+d) <= sqrt(W), H_0 < W/(1+delta_t). Correct.
- *Cut and suffix.* T in [T_0, 2T_0], T_0 = exp(y^15), with sum of mu_i over the 2R+2 stages before the cut o(1), R = exp(y^14). The suffix costs c(suffix) + H_0 + o(W), because Gamma(2T_0) = exp(O(y^{1/2})) = W^{o(1)}. Short paths n <= 3T_0 are excluded in the same way. Correct.
- *Sum of K copies (Lemma 7.6).* The normalisation P_{d+T,n_1,t} <= CW is paid once and divided by K. The fourth order inequality (tr:fourth) is right (I re-derived it: G is even in both variables and vanishes on both axes), and a dyadic K with log K in [y^4, 2y^4] makes sum_f min(K p_f^2, 1/K) <= 16 W/y^2. Correct.
- *Records (Lemma 7.7).* Invisible stages: a nonzero correction of one copy forces a second copy with a reading >= c_0/(4K) from the integers, which has probability O(K^6 p_i^2). Since p_i < K^{-12} there, the entropy is <= C p_i K^{-5}. Visible stages: U_i >= c/K for every realisation. The boundary reports are averaged over the rounding shift rho; the summary contains N_0 and so depends on rho, but the codes used for the bound do not depend on it, or the bound holds for each rho, so the average is legitimate. Correct.
- *Growth (Lemma 7.9).* This is the heart. If two realisations have the same states before the window [i-r,i+r], the same boundary reports in it and the same corrections on [i+5r,i+l], but different states in the window, then the differences (u,v) of the two readings of one copy satisfy v/u = lambda A^h B^{-k(h)}, c eta A^{-r} <= |u|,|v| <= C A^{r+2}, and they are approximated by rationals p, q of height O(r) up to O(A^{-l}). So |gamma A^h B^{-k(h)} - 1| <= exp(C_4 r - l log A) with gamma = lambda p/q, h(gamma) <= h(lambda) + O(r). Matveev's bound in Q(lambda) contradicts this for l = C_3 r log 2h. The conditions C_5 r <= a_0 h, h >= d_0 follow from r <= sqrt(h). Correct.
- *Position of the kept stages (Lemma 7.10).* log(2h) <= e^{y/2} + y^15 + log(2+j) + C, so there are >= c y^13 windows, each with logarithmic gain >= c/D, D = O(y^7), against a total range O(y^4). Contradiction for large W. The threshold W_* depends on delta_t, C_6 and the fixed data only. Correct.
- *End.* K H(prefix) <= H(S) + CK + (not kept: o(KW)) + (kept: o(K)). With H(X) >= W + E[-log F] - log 2 this gives W <= H_0 + o(W). Correct.

### 2.6 Section 8 (initial moment, Proposition 8.1)

- Lemma 8.2: T_j lies in an interval of length 4 given v, T_1, ..., T_{j-1}, hence at most 3 points of aZ, each of conditional mass <= 2^{-l}/pi_l. Correct.
- Lemma 8.3: E rho^chi <= C(1+L) A^{-chi h_a(Q)}, where the factor 1+L is the number of labels. Correct.
- Lemma 8.4: the average over the slope b^y, y in [0,1], decouples the two lists on each dyadic shell; the exponent is e_L = chi(delta_Q - 1) - log(C(1+L)) (1/(L log a) + 1/(L log b)) > 0 for L >= L_0(Q). Correct. This is the only place where delta_Q > 1 is used.
- Lemma 8.5 and the end: subadditivity along the rotation by theta, unique ergodicity with a function that is continuous on [0,1) with a limit at 1, and Jensen twice. The bound is uniform in the offset d. Correct.

### 2.7 Section 9 (conclusion) and Section 2 (necessity)

- F_{0,n,s} consists of factors of the majorant, so the integral of |sigma_omega^|^{p_*} over R is at most 2 C_* exp(sup_n P_{0,n,s}), p_* = 2 - 2B^{-2} < 2. Hausdorff-Young (exponent p_*' > 2) and interpolation with the L^1 norm give ||f_omega||_r <= I_omega^{1-1/r}; the moment condition is 1 - 1/r < chi = 1 - 1/Q, that is r < Q.
- *q = 1:* choose Q > 1 with delta_Q > 1 (continuity of the Renyi entropy at Q = 1); any r in (1, min(Q, p_*')) works. *q = 2:* choose Q > 2 with delta_Q > 1; then r in (2, min(Q, p_*')) is not empty because p_*' > 2. The mixture nu_lambda = E sigma_omega has a density in L^r by duality. Correct.
- *Positive measure:* nu_lambda is a probability measure with a density and is carried by the compact set K_D + lambda K_E, so the set has positive Lebesgue measure (by Hoelder's inequality at least ||f||_r^{-r/(r-1)}). Correct.
- The parts (i)-(iii) (necessity) are correct as well, including the case of equality: the semicontinuity argument along the rotation and the coincidence of two cylinders (Lemma 2.1). They are not needed for N189 and N190.
- Order of the parameters (Section 10): data, q, Q, chi, then L, then A, B, the masks and all arithmetic constants, then phi, then a_3 < b_1 < chi, delta_0, C_6 and H_0, then delta_t, C_2, C_3, W_*. I found no circular dependence. In particular L is chosen before the masks and before p_*, and the last exponent r is chosen after p_*.

### 2.8 Harmless defects

1. Lemma 4.4: for j outside X_K^0 one only has d > C_5 (K+1)^3 / 2. Replace C_5 by 2 C_5.
2. Lemmas 4.3 and 4.4 use Lemma 3.3 with 2H in place of H (allowed, the constants change).
3. Lemma 4.3: "T <= C_3 t log 2d if there is no correction in (t,T]" gives a correction in (t, C_3 t log 2d] only after C_3 is increased.
4. Lemma 7.7: it should be said that the summary depends on the shift rho (through N_0) and that the averaged bound is applied to a fixed code; see 2.5.
5. The statement (tr:spanbound) uses P_{.,.,t} <= P_{.,.,s/2} for t >= s/2; this is only said in passing.

### 2.9 A numerical test of the conclusion (no part of the proof)

For lambda = 1 and the pair (1/3, 1/4) I computed the integral of |mu_{1/3}^ mu_{1/4}^|^2 over [0, 3^n] (midpoint rule, step 0.1). The values for n = 5, ..., 15 are 0.399, 0.430, 0.451, 0.455, 0.460, 0.474, 0.496, 0.506, 0.507, 0.509, 0.515. This is consistent with an L^2 density; the total over R must be at least 1/2 (the support has length 2), and the increments are irregular because of near-coincidences of powers of 3 and 4.

## 3. Comparison with the two sheets

**Normalization.** The sheets define C_a = {(1-a) sum_{j>=0} omega_j a^j : omega_j in {0,1}} and mu_a = the law of this series with independent fair bits. For a = 1/m one has (1-1/m) m^{-j} = (m-1) m^{-(j+1)}, so C_{1/m} is the set K_{{0,m-1}} of the preprint in base m, and mu_{1/m} is the law of the series with fair digits 0, m-1. So nu_lambda of the preprint (a = 3, b = m, digit sets {0,2} and {0,m-1}, uniform weights) is exactly nu^lambda_{1/3,1/m} = mu_{1/3} * (mu_{1/m} o S_lambda^{-1}) of the sheet N189, and K_D + lambda K_E = C_{1/3} + lambda C_{1/m}. The value lambda = 1 is allowed (it is algebraic); after the reduction to the digits {0,1} it becomes lambda' = (m-1)/2.

**Which pairs.** Let 1/a = p < 1/b = q be integers >= 3 (the sheets need a, b < 1/2). For p >= 4 one has d_{1/p} + d_{1/q} < 1/2 + 1/2 = 1. For p = 3 the condition log 2/log 3 + log 2/log q > 1 means log q < log 2/(1 - log_3 2) = 1.878..., q < 6.55. So q = 4, 5, 6, with sums 1.1309, 1.0616, 1.0178. All three ratios log 3/log q are irrational. (For p = q the ratio is 1.) So Corollary 1.3 covers *all* pairs of reciprocals of integers to which the two questions apply. (If a, b with 1/a, 1/b integers but digit sets are changed, Theorem 1.1 covers many more cases, but these are not central Cantor sets.)

**N189.** Question: "Let 0 < a,b < 1/2 with d_a + d_b > 1 and log b/log a irrational. Is mu_a * mu_b absolutely continuous?" The preprint answers YES for {a,b} = {1/3,1/4}, {1/3,1/5}, {1/3,1/6}, with a density in L^r for some r > 2 (in particular in L^2), and also for nu^lambda with every real algebraic lambda != 0. It says nothing about other pairs (a,b). So the main example (1/4, 1/3) of the source is settled. As far as the preprint goes, the question for all other pairs with a, b in the exceptional set E, in particular for 1/a, 1/b Pisot numbers that are not both integers, remains open; but see Sections 4 and 5 (pairs with a^k = 1/p from the second text, and algebraic-integer bases from my extension).

**N190 (a).** Question: "Is Leb(C_a + C_b) > 0?" for the same pairs. The preprint answers YES for the same three pairs, and Leb(C_a + lambda C_b) > 0 for every real algebraic lambda != 0. Other pairs: not covered. This also settles (positively, for these digit sets and for every algebraic slope) the corresponding cases of Hochman's Problem 4.10 quoted on the sheet.

**N190 (b).** Not changed (the existence of lambda with Leb = 0 for integers is Branch's theorem; the introduction of the preprint gives a short proof for (3,4)). New information: for the three integer pairs every such lambda is transcendental.

**Statements on the sheets that would have to be changed.** N189: "Among the pairs (a,b) of the question that are given in closed form we know of none for which mu_a * mu_b is proved to be absolutely continuous" and "we know of no lambda in closed form"; the last bullet of the previous results (example a = 1/4, b = 1/3). N190: "part (a) for two integers 1/a, 1/b is a case of this question that remains open"; "It is not known which of the two is true" for Leb(C_3 + C_4) > 0 (it is true, because 1 is algebraic). The constants of the theorem depend on lambda, so it gives no lower bound for #(A_k + B_m)/3^k = Leb(C_3 + tau C_4)/Leb(C_3 + C_4), tau = 4^m/3^k, that is uniform in k, m; the question on the upper density of A + B remains open. All changes with the label "unrefereed preprint, checked by automated readers".

## 4. The second text (Task 2)

**Text.** Hokanson, *Sums of digit series in several independent bases at the dimension threshold*, `papers/cantor-several-bases`, same commit, 12 sections (about 210 KB of source). Read: all statements; Sections 1, 2 (necessity for q > 1), 7 (masks, local bound), 8 (transport), 10 (conclusion) completely; Section 9 (initial estimate) completely but not every constant; Section 3 (necessity for sets) and Sections 4-6 only by comparison with the first text (4-6 are its Sections 3-5 with new notation).

**Statements.** k >= 2 pairwise multiplicatively independent integer bases b_i, arbitrary finite *real* digit sets D_i (overlaps allowed), positive weights, X_i = sum_j d_{i,j} b_i^{-j}, nu_t = law of sum t_i X_i, K_t = sum t_i K_i. (A1)-(A3): if the sum of the actual dimensions (Hausdorff of K_i, Hausdorff of mu_i, D_q(mu_i)) is <= 1, the corresponding property fails for every t. (B1)-(B3): if the sum is > 1 and either (Alg) some ratio t_i Delta_i/(t_j Delta_j) of digit differences of two different clocks is algebraic, or (Dio) one alphabet has two differences with an irrational ratio of finite irrationality exponent (then every t is allowed), then K_t has positive measure, nu_t is absolutely continuous, and has an L^{q+eps} density for 1 < q <= 2.

**What changes in the proof.** (1) Real digits are lifted to integer vectors: a digit c_m becomes the unit vector e_m, the phase vector v = (c_1, ..., c_R) turns the masks into trigonometric polynomials on T^R evaluated at u v; since the bases are integers, multiplication by the block base is a *scalar* on the lift, so rounded states and corrections remain integral. (2) Under (Dio) the state vector contains the two coordinates e_* r and e'_* r of one clock; two realisations with the same future corrections give integers P, Q with |alpha P/Q - 1| <= exp(C r - l log A), against the irrationality measure of alpha (Lemma 8.10). I checked this lemma; it is correct and simpler than the (Alg) version (no log h, no Matveev). (3) The initial estimate for k >= 3 clocks uses an ergodic argument on the phase torus and Shmerkin's inverse theorem (Theorem 9.6 = Shmerkin 2019, Theorem 2.1, quoted in the standard form); for k = 2 the direct argument of the first text suffices. (4) Dimensions of real alphabets: Rapaport's exact overlaps theorem (not needed for central Cantor sets, whose dimensions are classical).

I found no error in the parts I read. I did not check Sections 3 and 9 at the level of Section 2 of this report, so for the second text my status is: **statements read, main new steps checked, no gap found, not a complete check.**

**What it adds for N189 and N190 (a).** The central Cantor set C_a with a^k = 1/p (p integer, k >= 1) is a base-p digit series with the 2^k real digits (1-a) sum_{i<k} eps_i a^i. If a is irrational, two digit differences have the ratio a, an algebraic irrational (irrationality exponent 2 by Roth, at most k by Liouville), so (Dio) holds. Hence, if the second text is right: **for all pairs (a,b) with a^k = 1/p, b^l = 1/q, p, q multiplicatively independent integers and d_a + d_b > 1, the answer to N189 and N190 (a) is yes; for every real lambda != 0 if a or b is irrational, and for every algebraic lambda if both are reciprocals of integers.** Examples below the thickness line (where the gap lemma gives nothing) and inside the exceptional set E of N189 (because a^{-k} and b^{-l} are integers):

| (1/a, 1/b) | d_a + d_b | (1/a - 2)(1/b - 2) |
|---|---|---|
| (sqrt 10, 3) | 1.233 | 1.162 |
| (sqrt 11, 3) | 1.209 | 1.317 |
| (sqrt 12, 4) | 1.058 | 2.928 |

Beyond the sheets it gives sums of three Cantor sets such as C_{1/5} + lambda C_{1/6} + lambda' C_{1/7} (lambda algebraic, lambda' arbitrary).

These pairs are also covered by the extension in Section 5 below, whose addendum gives every lambda != 0 in this case by the same (Dio) argument.

## 5. Beyond reciprocals of integers (Task 3)

**Result: the method extends to all pairs for which 1/a and 1/b are algebraic integers.** Full proof in `extension_algebraic_integers.md` (35 KB; my own work, not checked by a second reader). Statement (Theorem E and Corollary E there):

> Let 0 < a, b < 1/2 with 1/a, 1/b real algebraic integers, log b / log a irrational and d_a + d_b > 1. Then for every real algebraic lambda != 0, in particular lambda = 1, the measure mu_a * (mu_b o S_lambda^{-1}) has a density in L^2 (indeed its Fourier transform is in L^{2-eta}), and Leb(C_a + lambda C_b) > 0. If moreover 1/a (or 1/b) is not an integer but has an integer power, this holds for every real lambda != 0.

This contains the three integer pairs, all pairs with a^k = 1/p (which the second text also gives), and **all pairs of reciprocals of Pisot numbers**, the case named in N190: for instance (1/a, 1/b) = (2+sqrt 3, 3), (2+sqrt 3, 4), ((3+sqrt 13)/2, 2+sqrt 5), ((5+sqrt 21)/2, 3), (1+sqrt 2, q) with 5 <= q <= 25, all below the thickness line and in Shmerkin's exceptional set. For the Pisot pairs of Theorem B (i) of N190 (null sets for a dense G_delta set of lambda) it shows that every null scaling is transcendental and that lambda = 1 is not one.

**How.** Write the values of digit blocks in Z[beta] and lift them to Z^r by the power basis: u w = **w** . phi(u) with phi(u) = (u, u beta, ..., u beta^{r-1}). Masks become trigonometric polynomials on T^r; multiplication by beta acts on the lift by the integer companion matrix N, so rounded states and corrections stay integral (with matrix instead of scalar multipliers); prefixes are b^{-J} pi(k_J), where pi is the beta-eigencoordinate, an element of Q(beta) of height O(T). The prime l_* becomes a place v_* of Q(beta, gamma), possibly archimedean (S-unit theorem); Evertse-Ferretti and Matveev are used over Q(beta, gamma) and Q(beta, gamma, lambda). The free last digit is replaced by r free digits. Uniform digits give a single label, so the environment is deterministic and the local bound loses its random constant.

**Which steps use integer bases, and the analogue over the ring of integers of a number field** (table in E.11 of the extension):

| step | analogue |
|---|---|
| integer frequencies z | unchanged (only a discretisation of the integral) |
| periodic masks | masks on T^r through the lattice Z[beta]: needs beta algebraic integer |
| corrections / rounded states (Lemma 4.2, coding lemma 5.4, Lemma 7.3) | integer vectors with the integer matrix N^L: needs a finitely generated Z-module stable under beta^L, i.e. beta algebraic integer |
| prefixes and heights (4.2 (c)) | eigencoordinate pi(k) in f'(beta)^{-1} Z[beta]: any algebraic integer |
| prime l_* (3.3, 4.4) | place v_* from the S-unit theorem: any multiplicatively independent algebraic numbers |
| Evertse-Ferretti interval result | the same theorem over a number field (it is stated in that generality) |
| Matveev | over Q(beta, gamma, lambda) |
| integer values separated (8.2) | strong separation of {0,1}-expansions for beta > 2 |

**First failing step.** For algebraic a with 1/a not an algebraic integer (e.g. a = 2/5): the lift, i.e. integral rounded states and corrections; there is no finitely generated Z-module containing the digit values and stable under multiplication by (1/a)^L (integrality criterion). The arithmetic parts would survive. For transcendental a or b, the arithmetic parts fail as well.

**Why lambda must be algebraic for Pisot bases but not for sqrt 10.** The (Dio) argument of the second text needs two coordinates of one clock that are multiplied by the *same scalar*; for beta = p^{1/k} one has N^L = beta^L I when k divides L, but for a Pisot number of degree >= 2 no power of N is scalar. This matches Theorem B (i) of N190 (null sets at transcendental lambda for Pisot pairs).

## 6. Comparison with the first reading

I opened `../check_N189_N190.md` after Sections 1-3 were written. The first reader also found no gap; our checks of the quotations (Evertse-Ferretti from arXiv:1008.2340, Matveev from Ddamulira-Gomez-Luca) agree. Differences: the first reader read only the statements of the second text and did not note that its real alphabets cover the pairs a^k = 1/p (e.g. (sqrt 10, 3)) for all lambda; and the list of out-of-date sentences in Section 3 here should be extended by the Pisot pairs if Theorem E is accepted. Our numerical integrals agree (the first reader integrates over |xi| <= T, I over [0, T]).

## 7. Status

Task 1: CONFIRMED (no gap). Task 2: second text read in its main parts, no error found, adds the pairs a^k = 1/p. Task 3: extension to algebraic integer bases written out; it is a proof by an automated reader and should be checked by another reader before it is used on the sheets.
