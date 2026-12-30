Curated by Paata Ivanisvili

# N189 / N190: hostile audit A of "Sums of central Cantor sets with algebraic ratios" (constructor A)

Audited file: `targets/cantor-sums-algebraic/constructor_A.md`, md5 c0c19ad639745a671029135bc7d45270 (1130 lines, Sections 0-12). Claims: `blind_statements_A.md`, md5 8baaf89368d349b5f068eaba7c2a1903 (Theorem 1, Corollary 2(a), 2(b)).
Compared with: S. Hokanson, `papers/cantor-two-bases` and `papers/cantor-several-bases`, public repository shok-ing/maths-2026, commit c0dc6d1b50.
Start: see `n189_audit_started.txt`. No other report on this target was read.

## 0. Verdicts

| claim | verdict |
|---|---|
| Theorem 1, condition (Alg) | **VALID** |
| Theorem 1, condition (NP) (every real lambda != 0) | **VALID** |
| Corollary 2 (a) (lambda algebraic, in particular lambda = 1; Leb(C_a + lambda C_b) > 0) | **VALID** |
| Corollary 2 (b) (every real lambda != 0 if one of 1/a, 1/b is not an integer, Pisot or Salem number) | **VALID** |
| the text constructor_A.md | mathematically complete as it stands; before it becomes a paper the credits must be corrected (C1-C3 in Section 3, full texts given there), and two references are wrong (C4) |

All sections (0-12) were read line by line; the lemmas on which the validity depends (Sections 3, 4, 8.4-8.7, 9) were re-derived, the others checked estimate by estimate. The quoted theorem of Evertse and Ferretti was compared with its source text, the transfer from [H] and [H2] was compared lemma by lemma. No fatal error, no gap and no wrong constant that matters was found.

## 1. Table: step - what was checked - result

### Sections 0-4 (read line by line; first pass)

| step | what I checked | result |
|---|---|---|
| Reductions (Section 1) | symmetry (beta,gamma,lambda) -> (gamma,beta,1/lambda), sign of lambda | correct |
| Theorem 2.2 | compared with the source text of Evertse-Ferretti, arXiv:1008.2340, Theorem 1.2, (1.3a), (1.5)-(1.7): normalisation of the absolute values, the forms, sum_i c_iv = 0, sum_v max_i c_iv <= 1, 0 < delta <= 1, m, omega, the range [1, n^{1/delta}), T defined over K and given by disjoint sets I_1,...,I_p with p = n - dim T >= 1 | quoted correctly |
| Lemma 3.1 | surjectivity modulo every prime, also when f mod p has a zero at 0 or smaller degree | correct |
| Lemma 3.2 | (b) QA M_L in M_L; (d) dual basis, h(pi(k)); (e), (f) | correct |
| Lemma 3.3 (a) | rho_v = log‖A‖_v - theta log‖B‖_v, product formula, discreteness of the S-units | correct |
| Lemma 3.3 (b), (c) | Matveev with g_3 = zeta, exponent 1, A_3 = D r; nonvanishing from (a) | correct |
| Lemma 4.2, 4.3 | sign and size of the prefixes, h(zeta), geometric chain of intervals | correct |
| Lemma 4.4 | terms are S-integers, (4.2), (4.3), vanishing subsums (Cases 1, 2), n = 1, 2, profiles, twisted height, number of dyadic levels | correct (own derivation in Section 2, Point 1) |
| Prop. 4.5 | tree, default child, count of non-default levels, choice of K | correct |

### Sections 5, 6 (first pass)

| step | what I checked | result |
|---|---|---|
| Lemma 5.1 | v/u = lambda_d A^h B^{-k(h)}, range of j in the natural time c_A(s-i), factor 4 | correct |
| Lemma 5.3 (a) | all h with 2^j <= s-i < 2^{j+1} lie in one interval of length 2^j; Prop. 4.5 with alpha = lambda_d, uniform in d | correct |
| Lemma 5.3 (b) | record determines v/u up to C n^{-a_1-3}; separation by Lemma 3.3 (c); number of records | correct |
| Lemma 5.4 | failure is tested for every lattice point q; claim M > m; schedule from the right; prefix-free; induction of the decoder; number of steps <= 2E/m; bits per step <= eps'(n) M | correct |
| Lemma 6.1 - 6.3 | separation of the values from beta > 2; Fourier coefficients >= 0; x^{1-kappa} <= kappa + (1-kappa)x; free digits | correct; p_* = 2 - 2 gamma^{-2L} (gamma the larger base) |
| Lemma 6.4 - 6.6 | index bookkeeping; positive-definite majorant; cells; energies | correct |

### Sections 7, 8.0-8.5 (first pass)

| step | what I checked | result |
|---|---|---|
| Lemma 7.1 | Gibbs identity, reduction to paid points, weights by Lemma 6.5 (c), sign of the bracket in (7.6), uniformity in d | correct |
| Prop. 7.2 | two uses, exponents 1/240 < 1/200 < 1/60, final exponent 1/30 | correct, given (7.7) |
| Lemma 8.1 | places of Q(delta), Pisot/Salem/integer = no second expanding place | correct |
| 8.1 contact point | w is a maximum over finitely many pairs, integral of -w'/(w log^2 w), mean energy <= W y^2 with y = log W, conditioning on E <= 2Wy^2 | correct |
| 8.2, Lemmas 8.3, 8.4 | (8.5)-(8.11); word constant between discontinuities; weights by Lemma 6.5 (b) | correct |
| 8.3 | Gamma(3T_0) <= exp(C y^{1/2}); window argument (8.13); reduction to (8.15) | correct |
| Lemma 8.5 | symmetry of the lifts with random ties, fourth order inequality (8.19) re-derived, choice of K among >= y^4 powers of 2 | correct |
| Lemma 8.6, 8.7 | (8.22)-(8.27), visible/invisible summaries, choice of rho, covering with multiplicity 2 | correct |

### Sections 8.6, 8.7 (first pass)

| step | what I checked | result |
|---|---|---|
| Reduction to (Det) | chain rule, stages before I_in are 0..i_-, reports with the side of the nearest point of Z - rho | correct |
| (8.30)-(8.35) | upper and lower bound for \|u\|, Q P_iota = N P_{iota-1} from equal corrections, eigencoordinate relation pi(P_iota) = A pi(P_{iota-1}), nonvanishing and height O(r) | correct |
| Lemma 8.8 (Alg) | zeta = lambda p/q > 0, h(zeta) <= C_7 r with C_7 independent of C_3, conditions h >= d_0, C_7 r <= a_0 h from l <= sqrt j, contradiction for C_3 large | correct |
| Lemma 8.9 (NP) | finite and archimedean second place, pi^{sigma_1}(phi(x)) = 0, (H1), no condition on lambda | correct |
| Lemma 8.10 | growth factor 1 + 1/(2+2DD), initial mass >= K^{-40}/DD, number of steps >= c y^13 also for huge h_i, contradiction c y^6 <= C y^4 | correct |
| end of 8.7 | summary, last C_8 stages, kept stages in the quiet window (8.13) | correct |

### Sections 9, 10 (first pass)

| step | what I checked | result |
|---|---|---|
| Lemma 9.2 | T_j with atom at 0 of mass A^{-2}, conditional probabilities, Gaussian majorant | correct |
| choice of L_0, (9.3) | e_L >= s_beta + s_gamma - 1 - C/L; L_0 depends on beta, gamma only | correct; the only use of s_beta + s_gamma > 1 |
| Lemma 9.3, 9.4 | substitution w = lambda B^y\|z\|; dyadic sum 2^{-i e_L}; split R R' = G_1 G_2(A^{-n} .) | correct |
| Prop. 9.1 | subadditive cocycle over the rotation by theta, uniform Weyl theorem, Jensen, comparison with P_{d,n,0} | correct |
| Section 10 | p_* = 2 - 2 gamma^{-2L_0}; integral over [-A^n, A^n]; density via Plancherel and Hausdorff-Young | correct |

First pass: no error found. Second pass (comparison with the sources [H], [H2], attacks on the single lemmas, numerics) below.

### Interim verdict on the Subspace Theorem (Theorem 2.2, Lemma 4.4, Prop. 4.5): VALID (source checked)

I compared with the source text of arXiv:1008.2340. (1) Theorem 1.2 there has exactly the hypotheses (1.5), (1.6), 0 < delta <= 1 and the conclusion used. (2) The structure of T is proved there for *all* real c_iv (Lemma 15.3 of the arXiv version, for forms among X_1,...,X_n, X_1+...+X_n): T = {sum_{j in I_i} x_j = 0, i = 1,...,p} with nonempty pairwise disjoint I_i, p = n - dim T >= 1; T depends only on the forms and the c_iv (not on delta, not on the point). So "no vanishing nonempty subsum => x not in T" is right. (3) The number field is K_0 = Q(beta,gamma), the places are the finite set S of Section 3, and all coordinates are S-integers of K_0, so the factor over v not in S is <= 1. (4) The parameter is Q_EF = e^{C_6 d} with d = h - h', and the exceptional set of Q (one initial interval and m intervals [Q_h, Q_h^omega)) depends only on the profile; hence the exceptional dyadic levels X_K do not depend on alpha. (5) delta^{-1} = 4 n C_6/sigma_* = O(n), so m <= e^{Cn}, omega <= C n^2, and with exp(C n log 2n) profiles and n <= 2(K+1)^2 + 1 one gets |X_K| <= exp(C K^2 log 2K).

### Comparison with the sources of the method (credit) - first part

- All lemma numbers of [H] cited in the text were checked against the PDF: they are correct, except "[H, Section 8.4]" in the proof of Proposition 9.1: [H, Section 8] has only the subsections 8.1-8.3, and the proof meant is the "Proof of Proposition 8.1" at the end of [H, Section 8.3] (cosmetic). [H2, Section 7.2] (phase vectors), [H2, Lemma 8.6], [H2, Lemma 8.10], [H2, Lemma 8.11] are correct.
- **Credit issue C1 (to be fixed).** Lemma 3.1 (extreme powers generate M_L) is marked "(new)". It is already contained, with the same proof idea (surjectivity of h -> middle coefficients of f h modulo every prime p, because f is primitive), in a third text of the same author, same repository and same commit: S. Hokanson, *Sharp L^s densities for algebraic digit series*, folder `papers/algebraic-digit-laws`, **Lemma 7.1 ("Reserved digits")**: for d <= k < u the power q^k is an integer combination of q^0,...,q^{d-1} and q^u,...,q^{u+d-1}; with u = L - r this is exactly Lemma 3.1. The use (free digits at both ends of a block, so that the tilt controls the whole lattice M_L) is also in the spirit of the "reserved digits" there.
- **Credit issue C2 (to be fixed).** The condition (NP) is the condition (H1) "M(lambda) > lambda" (Mahler measure) of the same text; there it is stated that it fails exactly for integers, Pisot and Salem numbers (= Lemma 8.1 (b)), and the product-formula argument in its Lemma 10.2, case (H1), which replaces every condition on the digits, is the single-series analogue of the growth step at a second expanding place (Lemma 8.9). Both should be cited.
- For pairs in which both bases have a power in Z and one of them is irrational, e.g. (sqrt 10, 3), the conclusion for *every* real lambda != 0 is already in [H2, Theorem 1.1 (B2), (B3)] with the condition (Dio) (digits 0, 1, sqrt 10, 1 + sqrt 10 in base 10). Section 11.4 says this for the pairs, but the table 11.1 ("every (Pow)") and the remark after Lemma 8.9 should say that these cases are not new.

### Numerical tests (first part; code in /tmp, summarised here)

| lemma | test | result |
|---|---|---|
| Lemma 3.1 | exact integer linear algebra (HNF) for 39 polynomials (degree 1-4, leading coefficients 1, 2, 3, 4, 6, 8, 9, 12, also f = 0 mod p partially), L = 2r+1,...,2r+8: the lattice of the 2r extreme powers equals M_L | holds in every case; the r lowest powers alone have index a_r^{L-r} |
| Lemma 3.2 (b), (d) | exact Q, N, dual basis, D for the same fields | holds (errors < 10^-37) |
| Lemma 3.3 (a) | rho_v at all places of K_0 with PARI for 9 pairs, by hand for (5/2,5) (v_* = 2, rho = L log 2) and (7/3,9) (v_* = 3, rho = L log 7) | sum rho_v = 0, a place with rho_v > 0 exists; for two units, e.g. (2+sqrt 3, (5+sqrt 21)/2), v_* is archimedean, as the text says |
| Lemma 5.4 (coding) | full implementation (predictors, failures, schedule from the right, decoder from the left) for (5/2,5), (7/3,9), (3,2+sqrt 3), (3,sqrt 10), ((5+sqrt 3)/2,5), with lattices of rank 1, 2, 3, all z in Z_n (up to 47683 values), small block length and small threshold m (the constant C_0 only enters the bound for D_*) | no violation of (i), of the Claim (M > m, stage of D(s_{b+},U) in B_a), of (iii), in about 3*10^5 coded values |
| Prop. 4.5 (count) | branch and bound for the least energy of a witness for each h, alpha = 1 and alpha = e^{1/2}, natural time c_A \|J\| | see below |

Counts of h with a witness of energy <= M through natural time c_A |J| (alpha = 1; |J| = 20, 40, 80 give T = 9-11, 17-22, 34-44 nats). M = 1/4: for |J| = 20, 40, 80 the counts are 19, 2, 0 for (5/2,5); 18, 0, 0 for (7/3,9); 6, 3, 3 for (3,2+sqrt 3); 2, 0, 0 for (3,sqrt 10); 11, 9, 9 for (3,4). M = 1/2, |J| = 20, 40: 20, 24; 20, 32; 19, 11; 19, 1; 20, 19 (for |J| = 20 nearly every h is admissible at M = 1/2, so these first values are saturated). This is consistent with Prop. 4.5 (a bound exp(G(M)) independent of |J| and of alpha; alpha = e^{1/2} gave similar or smaller counts), but the range is far from the asymptotic regime and the test only excludes gross errors. For the bases 5/2 and 7/3 the counts tend to 0, as they must: a run of l consecutive stages without corrections forces Q^l k_{j+l} = N^l k_j, i.e. the lattice point k_j, of size about A^j, is divisible by Q^l (Q = 2 resp. 3 for L = 1), so corrections occur at least at geometrically spaced times, and the energy through time T is at least c log T - C. This is the mechanism of Lemma 8.9 at a finite place.

### The L^2 integrals of table 11.5, extended

I(N) = int_0^N |mu_a^ mu_b^|^2 (midpoint rule, step 1/8, own program). The values of table 11.5 were reproduced for (5/2,5) (n = 12-16) and (sqrt 10,3) (n = 9-12). For (5/2,5) I continued to N = (5/2)^22 = 5.7 * 10^8: I = 0.4185, 0.4195, 0.4197, 0.4243, 0.4247, 0.4279 for n = 17, ..., 22. The increments over the ranges ((5/2)^{n-1}, (5/2)^n] that contain a power of 5 are 0.0181 (5^7), 0.0140 (5^8), 0.0002 (5^9), 0.0010 (5^10), 0.0046 (5^11), 0.0032 (5^12); the other increments for n = 13, ..., 22 are at most 0.0019. So the arithmetic spikes seen by the constructor persist, but with decreasing size over this range. This is consistent with the bounded integral that the theorem gives; no test of this size can decide the statement.

## 2. The points that decide the validity, with my own derivation

**Point 1 (Lemma 4.4: exceptional levels that do not depend on alpha).** Let h > h' have witnesses (u,v,m), (u',v',m') for the same alpha, d = h - h', e = m - m', R = A^d B^{-e} with |e - theta d| <= 2H. Then R u v' = u' v; alpha has disappeared. Let s = sigma_* d/(C(K+1)^2), and suppose that u, u' (base A) and v, v' (base B) have at most K corrections each at times in (s,d]. Each prefix at time d is the prefix at time s plus <= K terms b^{-j} Q^{-1} pi(c_j) of modulus <= C e^{-s}. Expanding R P(u)P(v') - P(u')P(v), which has modulus <= C e^{-d}, gives a list of at most N = 2(K+1)^2 nonzero numbers z = eps pi_1(w_1) pi_2(w_2) with eps an S-unit of K_0 = Q(beta,gamma) and w_i nonzero integer vectors with |w_i| <= C e^s. Since D_i pi_i(w_i) is an algebraic integer whose conjugates are D_i pi_i^sigma(w_i), the product formula gives 0 <= sum_{v in S} log‖z‖_v <= 2s + C. The two "main" terms x = R P_s(u)P_s(v'), y = -P_s(u')P_s(v) have modulus between c and C at the real place iota; at the place v_* with rho_* = log‖A‖_{v_*} - theta log‖B‖_{v_*} > 0 (it exists because sum_v rho_v = 0 and, if all rho_v vanished, the S-units A^m B^{-n} would have the non-discrete log vectors (m theta - n) l(B)) we have log‖x‖_{v_*} >= rho_* d - C s - C and log‖y‖_{v_*} <= C s + C.
Now remove vanishing subsums that do not contain x. If x is in no vanishing subsum, the remaining total Sigma != 0 has modulus <= C e^{-d}, and replacing the coordinate x by X_1+...+X_n at iota gains (d - C)/[K_0:Q]. Otherwise take a minimal vanishing subsum through x; it contains y (all other terms are small), and without y it is a vector without vanishing subsums whose total is -y; replacing x by the total at v_* gains rho_* d - C s - C. So in both cases a vector **x** in K_0^n, 3 <= n <= N+1, without vanishing subsums, satisfies sum_{v in S, i} log‖L_i^{(v)}(**x**)‖_v <= -sigma_* d/2, where only the coordinate of x is replaced at one place. Round the numbers log‖L_i^{(v)}(**x**)‖_v / d to a grid of step sigma_*/(8n|S|): at most e^{Cn log n} profiles. For a fixed profile the data (K_0, S, forms, c_iv, delta = sigma_*/(4 n C_6)) of the theorem of Evertse and Ferretti are fixed, H_{Q}(**x**) <= Q^{-delta} for Q = e^{C_6 d}, and **x** is not in T because no subsum vanishes. Hence d lies in the union of one initial interval and m = e^{O(n)} intervals [d_h, omega d_h), omega = O(n^2), that depend only on the profile. This is at most e^{C K^2 log 2K} dyadic levels, for all alpha at once. The uniformity in alpha, which the whole proof needs (alpha = lambda_d runs through [lambda, lambda B)), holds because alpha entered only through the identity R u v' = u' v. **Correct.**

(In Point 1 the length n = 1 is impossible, because x would be of size <= C e^{-d} or equal to -y; for n = 2 the coordinate z is split into l z, (1-l) z with l in {2,3,4}, which changes the totals by at most 2s + C.)

**Point 2 (Section 8.6-8.7: growth, the only place where lambda or (NP) enters).** Fix sigma and one copy; let z != z' be two values with equal states at stage i_-, equal boundary reports at a stage tau in I_in where their states differ, and equal corrections at the stages of I_fut = [i+5r, i+l]. Put u = R_{1,i}(z) - R_{1,i}(z'), v = R_{2,i}(z) - R_{2,i}(z') = lambda A^h B^{-k(h)} u. Equal states at i_- give |u| <= C A^{r+1}. Different states with equal reports give a coordinate difference >= eta at tau, so |u| >= c eta A^{-r} >= A^{-2r}/C if r >= C log(1/eta). The state differences P_iota in Z^{r_1} satisfy Q_1 P_iota = N_1 P_{iota-1} on I_fut (equal corrections), hence pi_1(P_{i+l}) = A^{l'} pi_1(P_{iota_0}), l' = l - 5r + 1; moreover |P_iota - phi_1(A^{iota-i} u)| <= 4/3, so P_{iota_0} != 0, |P_{iota_0}| <= e^{Cr} and h(pi_1(P_{iota_0})) <= C r. The same for the second base with kappa_iota in place of iota - i.
*(NP):* let v_1 be a second expanding place of beta. Then ‖pi_1(P_{i+l})‖_{v_1} <= C: at a finite place because D_1 pi_1(P) is an algebraic integer; at an archimedean place, given by an embedding sigma_1 != id, because sigma_1(pi_1(P)) = pi_1^{sigma_1}(P) = pi_1^{sigma_1}(P - phi_1(x)) for every real x (the functional pi_1^{sigma_1} vanishes on the line phi_1(R)). So ‖pi_1(P_{iota_0})‖_{v_1} <= C ‖A‖_{v_1}^{-l'}; but a nonzero number of height <= C r has ‖.‖_{v_1} >= e^{-C r}. Hence l <= C r, for every lambda. (For beta = 5/2: 2^{L l'} divides P_{iota_0}, while 0 < |P_{iota_0}| <= e^{Cr}.)
*(Alg):* p = A^{-(5r-1)} pi_1(P_{iota_0}), q = B^{-kappa_{iota_0}} pi_2(P'_{iota_0}) satisfy |p - u|, |q - v| <= C A^{-l}; so zeta = lambda p/q > 0 has h(zeta) <= C r and |zeta A^h B^{-k(h)} - 1| <= e^{C r - l log A}. Since h(zeta) <= C r <= a_0 h, the number zeta A^h B^{-k(h)} is not 1 (its height is >= rho_* h - C), and Matveev's theorem with three factors gives |zeta A^h B^{-k(h)} - 1| >= e^{-C r log 2h}. Hence l <= C r log(2h).
So for l = ceil(Lambda r), Lambda = C_3 (NP) or C_3 log(2h) (Alg), the states on I_in are functions of the earlier states, the reports on I_in and the corrections on I_fut; this gives (1/2) a(I_in) <= V(I_fut). For a kept stage i at distance j > R_* = e^{y^14} from the cut, the mass (a+V)([i-r_k, i+r_k]) therefore grows by a factor 1 + 1/(2+2DD) at each of k_1 >= c log j/(y + log log j) >= c y^13 steps (for (NP) even >= c y^14), starting from >= K^{-40}/DD and staying below (1+DD) C K W y^2. With DD <= C y^7 and log K <= 2y^4 this gives c y^6 <= C y^4, a contradiction for large W. So every kept stage lies within R_* of the cut, where sum mu_i <= e^{-y^14}. **Correct.** The constants C_3 are chosen after all other constants (C_7, C_4, a_1), and none of them depends on the offset d, on n, N, W or K.

**Point 3 (the lattice of block values and the free digits; the step from integers to algebraic bases).** For a base with leading coefficient q >= 2 the values of blocks of length L generate the lattice M_L, which contains Z + ... + Z beta^{r-1} with index q^{L-r} (checked exactly). The mask S_1 is a function on the torus of M_L, and Section 8 needs an upper bound of the cost by the tilt: -log F <= C E for the support bound (8.4), and E|u_k|^2 <= C p_f in Lemma 8.5. This is false in general if only the r lowest digits of a block are free (in [H] the single lowest digit is free, and this suffices there because M_L = Z for integer bases): for beta = 5/2, L = 3 the lattice is M_3 = (1/4)Z, and with only the digit of exponent 0 free the core digits have the exponents 1, 2; at u = 1 the mask vanishes because of the factor (1 + e(5/2))/2 = 0, so its cost is 2 log A, while the tilt Phi(1) of the free digit is 0. With the free digits of exponents 0 and L-1 = 2 the tilt at u = 1 is Phi(1) + Phi(25/4) = 1. In general Lemma 3.1 gives calT >= c ‖.‖_T^2 on the torus of M_L, and then all estimates of [H, Sections 6-8] carry over with the vector form of the masks ([H2, Lemma 8.6]); the only other use of integrality in [H], the state relation N_i = M_i N_{i-1} + c_i, is replaced by n_i = (Q^{(i)})^{-1}(M_i n_{i-1} + c_i), and only this is used (each state is a function of the previous state and the correction, corrections are bounded, quiet stages have no corrections). **Correct.**

*Other questions of the task.* (a) p_* = 2 - 2 max(beta,gamma)^{-2 L_0}, with L_0 the least L >= 2 max(r_1,r_2) + 1 satisfying (9.3); L_0 depends on beta, gamma only (degrees, s_beta, s_gamma, the separation constants (beta-2)/(beta-1) and (gamma-2)/(gamma-1)). lambda enters only the constants C_*, C_6, W_*, that is, the bound for the norm. For (5/2, 5) I recomputed L_0 = 35 from (9.3) (34.54 < L). (b) s_beta + s_gamma > 1 is used once, in (9.3), i.e. for the exponential decay 2^{-i e_L} in Lemma 9.3. (c) From L^{p_*} to the density: nu^ in L^{p_*} and |nu^| <= 1 give nu^ in L^2, so nu = f dx, and Hausdorff-Young with exponent p_* <= 2 gives f in L^{p_*'}, p_*' > 2. (d) The factor (1-a): (1-a) a^j = (beta-1) beta^{-(j+1)}, so mu_a is the law of (beta-1) X and lambda becomes lambda (gamma-1)/(beta-1), which is algebraic with lambda; (NP) does not involve lambda. (e) Multiplicatively independent but non-coprime bases, e.g. (5/2, 5) or (6, 10): only rho_{v_*} > 0 is needed, and this follows from the irrationality of theta (Lemma 3.3 (a)); coprimality is not used. (f) Different fields: everything is in K_0 = Q(beta, gamma), whose real place iota is the given one.

## 3. Issues

No fatal error and no error in the mathematical argument was found. The following changes concern credit and references; none of them affects the validity of the proof.

**C1 (to be fixed, credit).** Lemma 3.1 is marked "(new)". It is contained in S. Hokanson, *Sharp L^s densities for algebraic digit series* (same repository and commit, folder `papers/algebraic-digit-laws`), Lemma 7.1, with the dual form of the same proof. Text of the fix:
- in "Source of the method" add: "and a third text of the same author and commit, *Sharp L^s densities for algebraic digit series*, folder `papers/algebraic-digit-laws`, cited as **[H3]** (one series with an algebraic ratio)."
- replace the heading by "**Lemma 3.1 (extreme powers generate; [H3, Lemma 7.1], in a dual form).**" and add after the proof: "The statement (every power beta^m, r <= m < L - r, is an integer combination of the r lowest and the r highest powers) and the proof by reduction modulo every prime are those of [H3, Lemma 7.1], where the low digits of every group of digits are kept as 'reserved' digits for the same reason."
- in "What has to be changed", (2), replace "by Lemma 3.1 these 2r powers of beta generate M_L" by "by Lemma 3.1 (see [H3, Lemma 7.1]) these 2r powers of beta generate M_L", and in 11.4 delete "(Lemma 3.1)" from the list of new points or write "the free digits at both ends of a block (the lemma behind this is [H3, Lemma 7.1])".

**C2 (to be fixed, credit).** The condition (NP) and its use. Text of the fix: in Section 0, after "(NP) says that ... there is a place v ... with ‖delta‖_v > 1", add: "Equivalently, the Mahler measure satisfies M(delta) > delta. This is the hypothesis (H1) of [H3], where it is noted that it fails exactly for rational integers, Pisot and Salem numbers." In Remark (2) after Lemma 8.9 add: "For one series, an argument with the product formula under the same condition M(lambda) > lambda is in [H3, Lemma 10.2, case (H1)]."

**C3 (to be fixed, credit).** For pairs in which both bases have a power in Z and at least one of them is irrational, the conclusion for every real lambda != 0 (density in L^{2+eps}, and nu^ in L^{2-eta}) is already in [H2, Theorem 1.1 (B2), (B3)] under (Dio): group k digits of beta into one digit of the integer base beta^k; the digits 1 and beta have the irrational algebraic ratio beta. Text of the fix: in the table 11.1, rows (sqrt 10, 3) and (3 * 2^{1/3}, 3), write "every (Pow); already in [H2]"; in 11.4 write "[H2] treats integer bases and real digits; this contains, for every real lambda != 0, the pairs for which powers of beta and of gamma are integers and at least one of them is irrational, for instance (sqrt 10, 3)."

**C4 (cosmetic).** "[H, Section 8.4]" (proof of Proposition 9.1) should be "[H, end of Section 8.3, proof of Proposition 8.1]"; "[H, (local)]" (introduction of Section 8) should be "[H, (14)]". The commit c0dc6d1b50 has the date 22 December 2026, 18:07 Pacific time (23 December UTC); the sheets give the Pacific date.

### Further tests of the bookkeeping (lattice masks, prefixes, states)

| statement | test | result |
|---|---|---|
| (6.1), Lemma 6.2, Lemma 6.3 | \|nu^(xi)\|^{p_*} against F_{0,n,1/4}(xi) with the lattice coordinates of the block values, 6 runs for the pairs (5/2,5), (7/3,9), (3,2+sqrt 3), (3,sqrt 10), ((5+sqrt 3)/2,5), L = 3 or 5, 3000 random xi each, also integers | no violation; the block identity (6.1) holds to rounding |
| Lemma 4.2 (a), (d) | quiet readings give correction 0; telescoping of prefixes; 120-digit arithmetic; 7 bases, ranks 1-4, L = 2r+1 | no violation; b^J \|w - P(w,T)\| <= C_pi/2 (e.g. 13.42 for 7/3 with L = 4, where C_pi = 27) |
| (8.6)-(8.10) | n_i = Q^{-1}(N n_{i-1} + c_i) with integer result for each single base (the state for two bases is the direct sum), random shifts rho in [1/3,2/3] | no violation |

## 4. Order of the constants (checked against Section 12)

beta, gamma, lambda -> r_1, r_2, s_beta, s_gamma, g_beta, g_gamma, N_beta, N_gamma -> L = L_0 from (9.3) (beta, gamma only) -> A, B, M_L, bases **e**, Q_i, N_i, C_pi, D_i, calT_i -> masks, C_V, kappa = B^{-2}, p_* -> S, v_*, rho_*, a_0, a_1, d_0 (fields K_0 and K_0(lambda), H = 1, 2) -> a_*, c_1, C_1, c_A -> constants of Section 4, X_K, G -> C_0, C_J, n_1 -> varpi (Section 9) -> C_6 (Section 7) -> rho_lo, rho_hi, MM, c_0, C_8, C_2, C_4, C_5, C_7, C_9 and last C_3 -> W_* -> then N; the contact point gives t, d, n, W, y; then R_*, T_0, eps_*, T, K, eta, DD, rho; sigma, the kept stages and r_k, l_k last. I found no circular choice: C_3 (Lemmas 8.8, 8.9) is chosen after a_1, C_4, C_7 (respectively C_9), and W_* after all of these; p_* is fixed at the third step and depends on beta and gamma only.

## 5. What remains open in N189 and N190

*N189 and N190 (a) as asked (lambda = 1, all 0 < a, b < 1/2 with d_a + d_b > 1 and log b/log a irrational).* The theorem answers both questions with yes for **all pairs of algebraic numbers** a, b. By P. Shmerkin (GAFA 2014, Theorem 1.3) the answer is also yes, for every real scaling, if a or b lies outside his set E of Hausdorff dimension 0. So what is open is exactly: pairs with both a, b in E of which at least one is transcendental (for N190 (a), moreover, only pairs with (1/a-2)(1/b-2) > 1). It is not known to me whether E contains a transcendental number at all; if it did not, both questions would be settled. The theorem does not say anything about real ratios that are not algebraic, and its method (finitely generated groups of block values, heights) does not extend to them. For the scalings, with a, b algebraic: for every real lambda != 0 the conclusion holds if one of 1/a, 1/b is not an integer, Pisot or Salem number; for Pisot pairs (integers included) it fails for a dense G_delta set of (transcendental) lambda (Nazarov-Peres-Shmerkin, Theorem 4.1); if a Salem number is involved and the other base is an integer, a Pisot or a Salem number, nothing is known for transcendental lambda. N190 (b) (null sums C_a + lambda C_b for Pisot pairs) stays open in general; new information is only that every such lambda is transcendental if d_a + d_b > 1. Not addressed: intervals in C_a + lambda C_b, exponents t beyond p_*/(p_*-1), quantitative bounds.

## 6. Novelty and credit

Literature search of 30 December 2026 (arXiv, web, the public repository shok-ing/maths-2026): I found no earlier theorem on absolute continuity of mu_a * (mu_b o S_lambda^{-1}) for a named pair of algebraic, not integral ratios with irrational log b/log a (Shmerkin's theorem applies outside E; only a computable, not an explicit, number outside E is known, see the N189 sheet). For positive measure of C_a + lambda C_b, known explicit pairs of this kind below the thickness line are only those near Pourbarat's pair, e.g. (a, b) = (0.2826, 0.3755) of Theorem A in the N190 sheet; Corollary 2 (b) contains this pair as well (1/a = 5000/1413, 1/b = 2000/751 are not algebraic integers) and gives a density for every real lambda. The method is that of S. Hokanson's preprint for integer bases; the structure (count of near-coincidences by Evertse-Ferretti and Matveev, coding lemma, local bound, transport with K copies, initial estimate) is correctly attributed step by step. What is really new: algebraic, in particular non-integral, bases for two independent series, with the relation Q phi(Au) = N phi(u) on the lattice of block values, and the growth step at a second expanding place, which gives every real lambda without Diophantine conditions. Missing credit: the lemma on the extreme powers and the condition M(beta) > beta come from a third text of the same author (issues C1, C2), and the case of integer powers for every real lambda is in his second text (C3). Related: Jiang-Xi, arXiv:2612.30267 (one base, algebraic slope, L^2), Cheng-Fang-Ma-Zhang, arXiv:2612.33422 and arXiv:2612.39357 (one series with a rational, respectively algebraic non-Salem ratio).

