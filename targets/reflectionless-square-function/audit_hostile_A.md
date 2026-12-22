Curated by Paata Ivanisvili

# Hostile audit A: reflectionless measures for the s-Riesz transform (N052(a), N047, N055)

Audited file: `constructor_A.md`, md5 5b7bfee3ee863cacacdef634796fd4ee. Sources read for the check: Jaye–Nazarov I, arXiv:1409.8556 [JN18] (Sections 3–5, 7, 8); Jaye–Nazarov II, arXiv:1507.08329 [JN19] (Sections 1–3, 10); Eiderman–Nazarov, arXiv:1701.04500 [EN18] (complete); Prat–Tolsa, arXiv:1502.01483; Jaye–Nazarov 2016, arXiv:1604.02014 [JN16].
Work: 22 December 2026, 02:42–03:05 PT. No `blind_reconstruction_*` file and no file of the second auditor was opened. Every estimate was derived again by hand; own scripts and their output are in `code_audit_A/`.

## 0. Verdicts

**Overall: VALID.** I tried to break every step and found no gap. No estimate, constant or hypothesis has to be changed. The required changes (Section 9) are one credit and wording.

| Claim | Verdict |
|---|---|
| Theorem 4 (cubic identity, diagonalization, positivity) | **VALID** |
| Theorem 1 (N052(a) for 1 < s < 4/3, every d >= 3) | **VALID** |
| Theorem 5 (a) (also s = 4/3 and 4/3 < s < 4/3 + eta_d, eta_d not explicit), (b) | **VALID** |
| Theorem 3 (maximum principle N047 for the same s, constant depending only on d and s) | **VALID** |
| Theorem 2 (growth and dimension, N055) | **VALID** |
| Remarks 10.1, 10.2 (k-planes; failure of the lower bound at kappa_c) | correct; they are not used |
| Proposition 10.1 | correct as a conditional statement; nothing is claimed from it |

All three problems stay **partial**: N052(a) for non-integer s in [4/3+eta_d, d-1), N047 for s = 1 and s in [4/3+eta_d, d-1), N055 for the s listed in Section 8.

## 1. The multiplier (Section 3)

- **(a)** The term with w(y)-w(x) is antisymmetric, everything converges absolutely (s < d, s' < d). Correct.
- **(b)** In y = e^tau omega the form is int f_tau H with f = alpha*H; the weight e^{(1-kappa/2)tau} cancels exactly because 1-s'+sigma = 1-kappa/2. alpha and alpha_t decay at both ends for 0 < kappa < 2 only (rates kappa/2 and 1-kappa/2). Formula (3.2) is the Riesz composition formula with C_1 = gamma_0(a_1)pi^{a_1}; I recomputed the constant. The continuation from Re theta < s'-1 to Re theta = sigma: for l >= 1 no pole is crossed; for l = 0 the pole at s'-1 is exactly the term removed by w(x). So (3.1) holds for all l.
  Own quadrature of the kernel in dimensions 3, 4, 5, 7 for l = 0,...,3 agrees with -(C_1/(s'-1))k_l to a relative error of 10^{-11}–10^{-15} (below 10^{-3} in two cases with slow decay, where the truncation of the t-integral is visible).
- **Positivity.** (3.4) and (3.5) are correct. theta_l > 0 needs M = (s+1)/2 > 1 for the term n = 0 when u is in [-1/2,0); this is s > 1. theta_l < pi: T(a)+T(a+1) <= pi for a >= -1/2, and E_l > 0 if M <= 2 or N <= 2, because A_eta is increasing. **For s <= 3 this works for every d, every l and every kappa in (0,2) with s+kappa < d; Theorems 1, 3 and 5 need only this case.**
  The case M, N > 2, d <= 11 (Theorem 2 only): the monotonicity lemma (Chebyshev) and (3.5a) are correct, g(11) = 0.1048.
- **(3.6), uniformity in kappa in (0,kappa_1].** At infinity theta_l = MN/eta + O(eta^{-2}) and |k_l| = eta^{-(d+1-s')}, so beta_l >= c|xi|^{s'-d-1} >= c|xi|^{-d}. At 0: for l >= 1 the term n = 0 gives theta_l >= c eta; pi-theta_l >= E_l >= c eta with a positive limit L_l(kappa) on the closed interval; for l = 0 theta_0 tends to pi uniformly, since a_0 stays in a compact part of (-1,0). Correct, also at kappa = 0. This uniformity is what makes the induction possible.
  Numerically (50680 parameter sets, d <= 60, l <= 60, kappa from 10^{-6} to 1.999, xi from 10^{-4} to 10^3) 0 < theta_l < pi always, with the expected order at both ends.
- **(3.7), (3.8).** The Mellin transform of phi vanishes at 0 by the moment condition; Plancherel; all beta_l >= 0, so single degrees may be used. The constant is uniform in kappa.
- End-to-end test: J_kappa(rho) for 1250 random mixtures of Gaussians in R^3 and after a search that tries to make it negative stays above 0.72 times int|R^s rho||R^{s'} rho|d rho.

## 2. What is taken from [JN18] (4.1)

- *Sense of "reflectionless".* The definition in the file is that of [JN18, Section 4] and [JN19, Section 2.3]: only <R(f mu),1> = 0 for f in Lip_0 with int f dmu = 0; boundedness on L^2(mu) is not assumed. This is the sense of Question 1.2.
- *The additive constant.* T-bar_{mu,delta}(1) is normalized by <T~(f mu),1> = 0 for **all** f in Lip_0; for a reflectionless mu this does not depend on the balancing function eta ([JN18], text before (4.1)). So (4.1) holds for all f, not only for f with mean zero, and by Lemma 5.2 with phi = 1 the pairing is O(delta). This is (F3), and it is needed for f = chi_R^2 F, which does not have mean zero. Correct.
- (F1) is Lemma 7.1: a bound at **every** point of R^d, for every non-trivial nice reflectionless measure, with a constant depending on d, s, Lambda. I checked its proof. (F2) is (3.16) and (3.18); the sign is right.

## 3. The upper bound (4.2–4.5)

- **4.2.** The symmetrization in (a,b,v) is correct, so (4.2) holds. Region |a-b| >= 4 eps: the kernel k(t,r) and the Schur test with a_kappa = 1+kappa/2-2 lambda are correct (all exponents checked on a grid). The error decays like (eps/r)^{a_kappa} with a_kappa - kappa >= 2 lambda; this is used twice in Section 6. Regions (ii), (iii): s > 1 is used in int|a-b|^{1-s}dnu.
- **4.3, boundary terms after the cut-off.** V_delta(x)-V_delta(z) is, exactly, the far part plus the near part plus (chi_R(z)-chi_R(x))[S_rho(z) - int_{near}K_rho(z-y)dmu(y)]: the two terms with S_delta(z) cancel. I verified this by hand and numerically on random measures (relative error 3*10^{-15}). So (4.5) holds uniformly in delta <= |x-z|. The pairs with |x-z| < delta give O(delta^s log(1/delta)).
- **4.4.** The Cauchy–Schwarz step needs 2-kappa > 0, the tail needs s+kappa > 1. With eta = 1: |J^0| <= C{(H_kappa(eps) m R^{-kappa})^{1/2} + m R^{-kappa}}. Correct.
- **4.5** (only for Theorem 2(b)). S_T -> 0 along doubling radii, then at every point; Hardy's inequalities with weights r^{2-kappa}, r^{-kappa}; correct.

## 4. The lower bound (Section 5)

- **5.1.** Homogeneity about each point of the support, no atoms unless the support is one point, translation invariance from the composition of two dilations. Correct.
- **5.3.** Uniform in kappa in [0,kappa_1] because (NI) is required on the **closed** interval. The limit measure is an atom or a multiple of H^sigma on a sigma-plane; (NI) excludes the second, condition (iii) the first. Correct.
- **5.4.** The weights 1/2 in the definition of bad pairs make both sums converge; (5.2) replaces doubling. For good pairs with r >= N eps all scales r/N <= t <= Nr are above eps. H_kappa(eps) < infinity allows the absorption. Correct.
- (NI) at kappa = 0 is the place where "s is not an integer" enters: for s = 1 and a line the constant blows up as kappa -> 0, and the induction cannot start. So the proof does not prove too much.

## 5. The induction (Section 6) and Theorems 1, 2

- **Lemma 6.1** correct: H_kappa(0+) < infinity makes the error integrable in d eps/eps, so it tends to 0 along a sequence.
- **Lemma 6.2.** The constant C_0 is the same for all kappa in (0,kappa_1]. Integration of (6.1) against eps^{gamma-1} gives gamma^{-1}Z on the left and at most 2C_0(2+1/(2 lambda))Z on the right with the same finite Z > 0; contradiction for gamma <= gamma_0. Start: Phi <= m and kappa = gamma_0/2. Steps of length gamma_0. Correct; no information on small scales is assumed.
- **7.1.** For 1 < s < 4/3 one can choose s < kappa_1 < 2(2-s) < 2; then s+kappa_1 < 3 <= d, s+t/2 in [s,2) for t <= kappa_1, and M < 2. The left side of 6.3(a) is bounded below by a positive constant independent of R, the right side is at most C R^{s-kappa_1}. So mu = 0. **Correct.**
- **7.2, 7.3.** Exponents recomputed: (kappa+sp)/(1+p) = (kappa+2s)/(s+3-kappa), limit 2k/(3s+3-2k); (b): 3g < 2s+kappa and the iteration with factor 4^{-s-1}; thresholds 1.8081, 2.5616, 3.2885. Correct.

## 6. The endpoint and beyond (7B)

- **Lemma A.** With the centre x (not y) both linear terms have the right sign because c >= 0 and nu >= 0, and both vanish on L; so q_t(0) <= iint k_t dT dT for every plane and every c >= 0. The factor 1/tau comes from 1-2^{-tau}. Correct (also tested numerically).
- **Lemma B.** Constants depend only on d and the family; s and tau enter only through (B.1). I checked in particular: (B.3)–(B.5); the exclusion of atoms in Step 3; Step 4 (a) (the set |y''| >= eta has measure o(delta_k^2)), (b) (y''/delta_k converges in L^2), (c) the structure of tau_infinity; (d): rho_0 constant and h linear, by degrees 0, 1 and 3; h(0) = 0 because the centre is kept in (B.2). Step 5: the tails with T^{1/4}delta_k small and large; and (c): for g with |d^alpha g| <= C t^{2-|alpha|} the mean over y in B(p',8t) and (B.5) give C t delta_k. So tau_k converges uniformly on the class F, and (B.9) holds. Correct.
- **Lemma C.** The loss 1/tau of Lemma A is beaten by the factor tau^2 from the change of the moment condition. The bound of J^0 is uniform for kappa < kappa_c by using 6.3(a) at one fixed kappa' in (2 kappa_c-2, kappa_c). Correct.
- **B.4.** For s = 4/3 = kappa_c the integral of delta_mu^2 is finite and scale invariant; blow-downs are multiples of H^2 on a plane and nice, hence 0; so the right side of (B.12) tends to 0. Correct.
- **B.5.** The set of s with only the zero measure is open: the limit of normalized reflectionless measures for s_n -> s is reflectionless for s and not zero. The listed uniform facts are what the proofs of Lemmas 8.2 and 8.4 of [JN18] need. Correct.

## 7. Theorem 3 from Theorem 1

- The Cotlar-type inequality 8.1 is proved for all x off the support with a constant depending on d, s. Correct.
- Upper bound of the density: [EN18, Lemma 2.2] for s < d-1 (flux through spheres; div K_s = (d-s-1)|x|^{-s-1} > 0). Lower bound: 8.1. The rescaled measures are uniformly nice and do not vanish in the limit.
- [JN18, Lemma 8.4] is quoted correctly. Its hypothesis holds with gamma_n = C R_n^{s+1}/n: for f in Lip_0(B(0,R_n)) with Lipschitz constant < 1, <R(f nu_n),1> = -int f R^s nu_n dnu_n.
- The sequence mu_n runs over all measures of the class, so the constant depends only on d and s. This is **Conjecture 1.1** of [EN18] ("C = C(d,s)" in the abstract) for these s, for the class stated there (non-negative, compact support, continuous density). In [EN18] boundedness on L^2(nu) is also checked, because Prat–Tolsa assume it; Theorem 1 does not need it.
- Consistency: the project's lower bounds for the best constant (sheet N047) blow up only as s tends to an integer m >= 1 from below, so for 1 < s < 4/3+eta_d there is no conflict.

## 8. Comparison with the printed questions

| Sheet | Question | Answered | Left open |
|---|---|---|---|
| N052(a) | [JN19, Question 1.2(a)]: all s in (0,d) not an integer, mu(B(x,r)) <= r^s | yes for 1 < s < 4/3+eta_d, d >= 3 (known before: (0,1) and (d-1,d)) | non-integer s in [4/3+eta_d, d-1) |
| N047 | [EN18, Conjecture 1.1], open for 1 <= s < d-1 | yes for 1 < s < 4/3+eta_d | s = 1; s in [4/3+eta_d, d-1) |
| N055 | [JN19, Question 10.4]: s in (1,d-1), integers included, "for all sufficiently large R" | yes for 1 < s < 1.808..., 2 < s < 2.561..., and 3 < s < 3.288... if d <= 11 (for s < 4/3+eta_d because mu = 0). Along a sequence of radii: all non-integer s with s <= 3, or s >= d-3, or d <= 11 | all large R for the other non-integer s; integer s; the stronger form eps = s/2 |
| N050 | integer dimension | not concerned | – |

## 9. Required changes

- **F1 (credit).** The scheme of Section 5 (comparison of square functions with densities by "bad pairs" and a compactness argument that ends with a classification of the limit measures) is close to B. Jaye, F. Nazarov, *On the boundedness of non-integer dimension Calderón–Zygmund operators with antisymmetric kernels*, arXiv:1604.02014, Sections 5–9, and to Jaye–Nazarov–Tolsa, Adv. Math. 339 (2018). Cite both. New is that only the s-Riesz transform is used, through a positive form.
- **F2 (sheet text).** Remove references to unaudited notes and to target names (Sections 11 and 14.2), and the words "claimed, audit pending" after the blind check. In N055 say that for s < 4/3+eta_d the answer is vacuous, because there is no non-zero measure.
- **F3 (sheet text, N052).** State the union of the known ranges: (a) holds for s in (0,1), (1,4/3+eta_d), (d-1,d). For s in (0,1) the source [Prat–Tolsa] assumes that the Riesz transform is bounded on L^2(mu).

## 10. Literature

Searched on 22 December 2026: arXiv (reflectionless with Riesz; Riesz transform with maximum principle, non-integer, Wolff energy; all titles with "Riesz transform(s)" from 1 November to 21 December 2026; Eiderman since 2020), Zenodo, and the web. Newest related items: arXiv:2609.32179 (Chen–Liu–Liu, special classes, integer dimension), Tolsa's ICM survey 2026, Eiderman's abstract of 7 December 2026 (quoted on sheet N047). All describe the range 1 < s < d-1 as open. No overlap found.
**Novelty:** Theorems 1, 2, 3, 5 and the identity of Theorem 4 with kappa > 0 are new as far as I can tell. The reduction of N047 to N052(a) is due to Eiderman and Nazarov. The case kappa = 0 of the identity is the earlier result of this project.

## 11. Accepted wording

> **N052(a).** Let d >= 3. There is eta_d > 0 (from a compactness argument, not explicit) such that for 1 < s < 4/3 + eta_d the only measure mu on R^d with mu(B(x,r)) <= C r^s for all balls that is reflectionless for the s-Riesz transform is mu = 0. For 1 < s < 4/3 the proof is direct. So the answer to Question 1.2(a) is yes for these s. It is open for non-integer s in [4/3 + eta_d, d-1).
>
> **N047.** Let d >= 3 and 1 < s < 4/3 + eta_d. There is C = C(d,s) with sup_{R^d}|R^s mu| <= C sup_{supp mu}|R^s mu| for all mu = rho dx, rho >= 0 continuous with compact support. This follows from the previous statement by the compactness argument of Eiderman and Nazarov. Open: s = 1 and 4/3 + eta_d <= s < d-1.
>
> **N055.** Let s in (1,d-1) be not an integer, k = ceil(s), and s <= 3, or s >= d-3, or d <= 11. If mu != 0 is reflectionless for the s-Riesz transform with mu(B(x,r)) <= C r^s (so s >= 4/3 + eta_d), then R^{-g}mu(B(0,R)) tends to infinity as R -> infinity for every g < 2k/(3s+3-2k), and its upper limit is infinite for every g < 2k/3; moreover mu(B(x,r)) = o(r^t) as r -> 0 for mu-almost every x and every t < k. Since 2k/(3s+3-2k) > s/2 exactly for s < (1+sqrt 97)/6 if k = 2, s < (1+sqrt 17)/2 if k = 3, and s < (5+sqrt 217)/6 if k = 4, Question 10.4 has a positive answer for these s, and since 2k/3 > s/2 it has a positive answer along a sequence of radii for all s as above. Open: all large R for the other non-integer s, integer s, and the stronger form eps = s/2.
