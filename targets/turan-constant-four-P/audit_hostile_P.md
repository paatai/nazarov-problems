Curated by Paata Ivanisvili

# N129, line P (blocks of one progression, disconjugate symmetric lists): hostile audit

Text audited: `n129_P_audit_version.md` (md5 2e60f565fbd8a3c292616623998de4e2); programs `n129_P_code/`; Theorem W and M1-M5: `n129_M2_audit_version.md` (md5 1e27d451d0295fe12bbcaf90a794c885).
Audit of 30 December 2026, 3:43 AM - 4:00 AM PT. No blind reconstruction and no other report on this text was read. My programs: `n129_P_audit_code/`.

## 1. Verdicts

| claim | verdict |
|---|---|
| Proposition 2.1 (all complex points) | **VALID WITH A FIX**: the quoted theorem does not cover the case h = 0 that is used; the right source and a complete new text are in issue 1. The inequality is true |
| Corollary 2.2, Lemma 2.3 | **VALID** |
| Lemma 3.1, Proposition 3.2 | **VALID** |
| Lemmas 4.1, 4.2 | **VALID** |
| Theorem L | **VALID**, with the constants 8, 15 and 4(k-1); for k = 1 it is not new (Theorem P of constructor A) |
| Corollary L1 | **VALID**; one wrong sentence in the bracket (issue 3) |
| Theorem L+ | **VALID** |
| Theorem D | **VALID**, first part and examples |

No fatal error. To be fixed: the reference in Proposition 2.1 (issue 1) and the description of the open lists in Section 8.1 of the text, which is too narrow (issue 2). The rest is cosmetic.

**Main points in one paragraph.** The proof of Theorem L does not depend on Theorem W or on M1-M5: Proposition 2.1 is proved from published theorems, and everything after it is elementary. The zero of the Wronskian at w = 0 is harmless, because all
points lie on the unit circle; it only shortens the admissible distance eps. With resonance (h|I| > 2 pi)
one only has |E*| >= h|E|/ceil(h|I|/2 pi) for the image E* of E on the circle, but this still gives sin(|E*|/4) >= delta/2, which is exactly what the constant 4 needs.

## 2. Table of steps

| step | what I checked | result |
|---|---|---|
| 2.1, quoted theorems | read in the originals: [KMT] Theorems 2.5 and 4.1 are stated for all complex h_i, z_s and t; [MTV] Theorem 7.1 is proved for DISTINCT exponents only (its Sections 3.1, 4.1); the text uses h_1 = ... = h_k = 0 | reference to be fixed, issue 1 |
| 2.1, algebra | (2.2), the derivative rule, (2.3), Taylor and Cauchy-Binet; gamma = 1 from lambda = 0; v is one fixed vector of an eigenspace of the whole algebra, which contains the operators for all t | ok; (2.4) tested, residual 4e-15 |
| 2.1, norm | UXU* - tau is normal for complex diagonal X, so its norm is max abs(x_l - tau) | ok; 1529 hill climbing runs: ratio < 1 |
| 2.2, 2.3 | c(x) is a polynomial, the bound holds on all of C^k by continuity; Schwarz lemma for g(zeta) on abs(zeta) <= 1/(eps Sigma): (e+1)/8 = 0.465 < 1/2; the points alpha+zeta(x_l-alpha) leave the circle, so complex points are really needed | ok |
| 3.1 | orders a_j and degrees e_j are different, so the lowest and highest terms of the Wronskian do not cancel; coefficients at the ends of a block may vanish; min A = 0 is used | ok |
| 3.2 | Cramer; the zero 0 contributes N_0 to Sigma and the factor 1 to all products, because all points have modulus 1; 2e^{1/8} = 2.266 < 2.3 | ok |
| 4.1 | cases z in I, z near I, z far from I (then the factor is < 1/cos(5/4) = 3.17 < 4 <= B on all of I); Polya's inequality | ok; adversarial search |
| 4.2 | each factor <= 1/abs(sin); capacity of a lemniscate set and of a subset of the circle | ok; adversarial search |
| L, dropping empty blocks | N-k and the last factor do not increase; k = 1 has the smaller bound | ok |
| L, case A | sum of the three exceptional sets <= (1-eta)abs(E); points x_l with gaps >= abs(l-j) theta r/k; Q; 1800 and 14 | ok |
| L, case B | covering by m = ceil(h abs(I)/2 pi) periods; pi/6 < X_0 <= pi/2 for all h abs(I) > 5/2, also just above 5/2 and 2 pi m; (5.1); 1300 and 15; 2.3 e^{1.2} = 7.64 < 8 | ok; 4*10^6 parameter sets |
| L+, Lemma 6.1 | Re g' and Im g' have <= 2nu terms and spread <= 2S, so <= 2nu-1+S abs(I)/pi zeros; Chebyshev; the case Re g' = 0 | ok |
| L+, iteration | removal lowers the multiplicity of sigma_i by one; abs(F_i) >= (1-1/(2(N+1)))abs(E); telescoping sum; the factor e | ok |
| D, (a)-(e) | reduction to real functions; interpolation; m sign changes of an extremal function; w injective, so Y has a fixed sign; both cases of the moving gap | ok |
| D, (f) | L_2 is real because the list is symmetric; Polya factorisation on compact parts of J; Rolle | ok; 420 lists |

## 3. Issues, with the complete text of each fix

**Issue 1 (to be fixed: source and text of the proof of Proposition 2.1).** Theorem 7.1 of [MTV] assumes different exponents h_1..h_k, but Proposition 2.1 uses h_1 = ... = h_k = 0. [KMT] states the result for all h (Theorem 2.5), with a reference to
[MTV] only. For h = 0 the complete source is [KP] = S. N. Karp, K. Purbhoo, arXiv:2309.04645, Theorem 1.3 (iv), (v) (all complex zeros; see also [KMT], Corollary 8.4(ii), for all complex t). With it neither the matrix derivatives nor the series (2.2) are
needed. *New text:*
"*Quoted theorem.* Let tau_1..tau_d in C. For a partition lambda and t in C let beta_lambda(t) = sum_{K in {1..d}, |K| = |lambda|} prod_{s not in K}(t-tau_s) sum_{sigma in S_K} chi^lambda(sigma) sigma in C[S_d]; it acts on (C^k)^{tensor d} by permutations of the
factors. [KP]: all these operators commute, and if V is a k-dimensional space of polynomials with Wronskian prod(z-tau_s), then there are a partition nu of d with at most k parts and a vector v != 0 in the Specht module M^nu which is a common eigenvector of all
beta_lambda(t), such that for every t the eigenvalues are the numbers Delta_lambda(V(t)), up to one common factor. By Schur-Weyl duality M^nu occurs in (C^k)^{tensor d}; we take v there, |v| = 1.
*Proof of (2.4).* Let kappa = 1 and t not in {tau_s}. As beta_0(t) = prod(t-tau_s) = Wr(f_1..f_k)(t) = Delta_0(V(t)) is not 0, we have beta_lambda(t)v = Delta_lambda(V(t))v for all lambda. Let y in C^k, Y = diag(y). The operator
int_{U(k)}(UYU*)^{tensor r}dU commutes with U(k) and S_r. By Schur-Weyl duality it is sum_{|lambda| = r}(s_lambda(y)/s_lambda(1^k))P_lambda, P_lambda = (f^lambda/r!) sum_{sigma in S_r}chi^lambda(sigma)sigma. Expanding the tensor product we get
  int tensor_s(t-tau_s+UYU*)dU = sum_lambda ( f^lambda s_lambda(y)/(|lambda|! s_lambda(1^k)) ) beta_lambda(t),   f^lambda/(|lambda|! s_lambda(1^k)) = prod_{j<k}j!/prod_l m_l!.
This is (2.3). With y_j = x_j-t, Taylor's formula and the Cauchy-Binet formula (2.4) follows as before, for all x in C^k." The rest of the proof (norms) is unchanged. I tested exactly this formula (`test_identity.py`: 72 spaces, k = 2, 3, d = 2, 3, 4,
complex zeros and points; common eigenvector with residual 4e-15). In Theorem W of line M the exponents i mu_j are different, so there the quotation of [MTV] is correct.

**Issue 2 (to be fixed: Section 8.1, description of the open lists).** The text says that the open lists have a positive proportion of frequencies "which are neither in groups of diameter o(n/|I|), nor in small-gap runs, nor in o(n/log n) blocks of one progression".
This is too narrow: a list can consist completely of such pieces and still be open, because the theorems do not allow a mixture. *New text:* "(T4) is open for lists that are, up to the exceptional sets allowed in the theorems, neither (i) a union of groups as in
M2-M5, nor (ii) ONE small-gap run (total length of the gaps > 2.19/|I| equal to o(n/|I|)), nor (iii) a union of o(n/log n) blocks of ONE progression, nor (iv) symmetric and disconjugate as in Theorem D. Pieces of different types, or two small-gap runs that are not
blocks of one progression, at a distance comparable with n/|I|, are open; so is one run with irregular gaps, a positive proportion of them > 2.19/|I|." See Section 6 below.

**Issue 3 (cosmetic: Corollary L1).** "n-1 gaps of the length h, and in addition k-1 arbitrary long gaps" is wrong. *New text:* "For fixed h|I| and k full blocks the list has n different frequencies, n-k gaps of the length h and k-1 longer gaps, which can be
any multiples of h."

**Issue 4 (cosmetic: credit).** Add after Theorem L: "For k = 1 this is Theorem P of `turan-measurable-sharp/constructor_A2.md` (third paper, with the better factor (1/2)(4|I|/|E|)^{N-1})." Add after Theorem D: "Theorem S (symmetric lists with gaps < pi/|I|) is a
special case, by the zero count for lists with gaps <= h in strips of width pi/h."

**Issue 5 (cosmetic: programs).** `wpol_check.py`, `wtrig_check.py`, `wtrig2.py` and `search_exact.py` are cited but are not in `n129_P_code/`. My `test_prop21.py` replaces the first one; the numbers in 8.2 and 8.6 I could not reproduce.

## 4. The decisive points, own derivation

**4.1 Complex points.** (2.4) is an identity between polynomials in x_1..x_k, so real and complex points make no difference, and UXU*-tau is normal for every complex diagonal X. Complex points are really needed: in Lemma 2.3 the points alpha+zeta(x_l-alpha) leave
the circle. With c(alpha,..,alpha) = prod(alpha-tau_s) and |c| <= |c(alpha,..,alpha)|e^{|zeta|eps Sigma} the Schwarz lemma on |zeta| <= 1/(eps Sigma) gives |c(x)-c(alpha,..,alpha)| <= (e+1)eps Sigma |c(alpha,..,alpha)|. This replaces the doubling
condition of line M: only the values of P at k points of E enter.

**4.2 The zero at w = 0.** Its order N_0 can be as large as kR = kS/h, much larger than N. On T it contributes the factor 1 to every product. Only in Lemma 2.3 the points leave T, |alpha+zeta(x_l-alpha)| <= 1+1/Sigma with Sigma >= N_0, and
(1+1/N_0)^{N_0} <= e. The price is eps <= 1/(8N_0), so the k points of E must lie within r = eps/h of about 1/(8kS). This is the origin of the factor S|I| in (15(N+S|I|)|I|/|E|)^{4(k-1)}. There is no exponential loss.

**4.3 Resonance.** Let l = h|I| > 5/2, m = ceil(l/2 pi), y = l/(4m). A point of the circle has at most m preimages in I (up to end points), so |E*| >= h|E|/m = 4 delta y. By Lemma 4.2 the growth per zero is at most 2/sin(|E*|/4).
If m = 1, then y > 5/8 > pi/6; if m >= 2, then l > 2 pi(m-1) >= pi m and y > pi/4; always y <= pi/2. So sin(|E*|/4) >= sin(delta y) >= delta sin y >= delta/2, and the growth per zero is <= 4/delta. For l -> infinity y -> pi/2, and the base becomes
2/sin(pi delta/2) <= 2|I|/|E|. So resonance makes the constant smaller, not larger. This agrees with the exact constants for one progression on the sheet.

**4.4 Constants.** N-k is the number of non-zero zeros of the Wronskian (Lemma 3.1), so the exponent of 4|I|/|E| is N-k. The power 4(k-1) comes from Q <= (const/(theta eps))^{k-1} with 1/theta of order N/delta and l/eps (case A) or 1/eps (case B) of order N S|I| + N^3/delta. All numerical
inequalities were checked for 4*10^6 parameter sets, including h|I| just above 5/2 and just above 2 pi m (`test_constants.py`): no violation, and 8 and 15 are correct.

## 5. Attempts to refute the statements numerically

* (2.1) at complex points and on the circle: 1529 hill climbing runs over spaces (generic, block type, wide range of coefficients) and points, k = 2, 3, 4: largest ratio 0.9999999. (2.4): see issue 1.
* Lemma 4.1: largest measure 0.54 of the bound; Lemma 4.2: 0.82 of the bound (320 adversarial runs, up to 8 zeros).
* Theorem L: largest growth of k = 1, 2, 4 blocks, h|I| = 1, 3, 8, 20, N <= 28, sets of one to three intervals and sets adapted to the period (500 to 3000 bits): always inside the bound; for h|I| = 8, 20 the rate per zero is smaller than log(4|I|/|E|) by about 1.
* Theorem D: 420 lists (one or two symmetric progressions, steps < 2 pi/|I|, n <= 7): never an extra real zero, and the extremal value for a union of 2 or 3 intervals was never larger than for the interval of the same measure. Control with steps > 2 pi/|I|:
  extra zeros, and the comparison fails by a factor up to 7.6. So the condition on the steps is natural.

## 6. With C2, M1-M5 and P: for which lists is (T4) open?

Let |I| = 1 and delta = |E| fixed. (T4) is known for a sequence of lists if one of the following is true.
1. *Small spread:* S <= kappa_0 n (constructor B, Theorem C).
2. *Few frequencies or groups:* k = o(n) different frequencies with k log(2+S/n) = o(n) (M2), or k = o(n^{1/3}) and any spread (M3); S = O(n) and all weak limits of (1/n) sum delta_{lambda/n} purely atomic (M4); S <= s_0n and at most kappa_*(s_0,delta)n different frequencies (M5).
3. *One small-gap run:* the gaps > 2.19 have total length o(n) (Theorem F); symmetric lists with gaps <= pi (Theorem S).
4. *One progression:* o(n/log n) blocks after o(n) insertions and o(n/log n) deletions, S = n^{O(1)} (Theorems L, L+).
5. *Symmetric and disconjugate* on an interval longer than I (Theorem D).
6. *Large spread without a core:* there are K(delta) and theta(delta) > 0 such that no interval of length K(delta)n contains more than theta(delta)n of the frequencies. This follows by combining earlier results. Remove extreme frequencies (maximum point x_j of |p_j|, base function
   log sup_I|p_j| - mean of log|p_j| over E) as long as S_j >= K m_j. By C2, Lemma 2.2, or constructor B, Proposition E1, one step costs at most r(delta)+eta, r(delta) = min{(log 2)/delta, c(delta)} < log(4/delta). The m' remaining frequencies lie in an interval of length Kn and cost
   at most log(21/delta) each (Theorem U). So (T4) holds if m' <= theta n with any theta < g/(g+log(21/4)), g = log(4/delta)-r(delta). This number is 0.30 for delta = 0.5 and 0.9, 0.14 for delta = 0.3 and never smaller than 0.046 (`theta_large_spread.py`).
7. *Conditions on E instead of the list:* |E| close to 1 (N234) or |E| <= delta_0 (constructor B, Theorem D); E dense on all scales >= r (C2, Theorem H, H2); two intervals with |E| >= 3/4 (C2, Theorem L2).

**What a list in an open case must look like** (delta between delta_0 and the threshold of N234, E on one scale): more than theta(delta)n frequencies in an interval of length K(delta)n; if S = O(n), more than kappa_* n different frequencies and a limit
distribution with a continuous part; gaps > 2.19 of total length >= cn; not a union of o(n/log n) blocks of one progression; not covered by Theorem D.

**The simplest open lists (|I| = 1).**
* (a) *One irregular run:* gaps independent and random between 3 and 6. Even lambda_j = 3j+eps_j with |eps_j| <= 0.01, not symmetric, is open: Theorem L needs exactly one progression, Theorem F needs gaps <= 2.19, and Theorem S needs symmetry.
* (b) *Two different pieces at a distance >= cn:* one frequency of multiplicity n/2 and a run of n/2 frequencies with gaps 1; two runs with gaps 1 and 2^{1/2}; two progressions with the same step 1 and an offset that is not an integer (if they have
  the same number of elements, the list is symmetric; Theorem D still does not apply if their distance is > 2 pi n, because cos(lambda x) then has more than n-1 zeros in I for each lambda of the centred list). Here every piece alone is known, but no
  theorem allows the mixture (Theorem F pays for the long gap, M2-M5 need few different frequencies or atoms, Theorem L needs a common progression).
* (c) *A progression with a positive proportion of holes and large gaps:* for example a block of 3Z from which a random third of the elements is removed (not symmetric). Filling the holes costs cn factors 4|I|/|E|, and the number of blocks is >= cn.
* (d) *Large spread with a core:* S/n -> infinity, but more than theta(delta)n frequencies in an interval of length O(n) that form a list of type (a)-(c).

The cleanest next test case is (b) with one multiple frequency and one run with gaps 1: it contains no resonance and no irregularity, only the mixture of two known types. For a general open list the best constant known is 21 (Theorem U).

## 7. Comparison with earlier theorems; literature

* *Contained in earlier results:* Theorem L for k = 1 (Theorem P, all steps, factor 1/2 on the sheet); Theorem L with h|I| <= 2.19 if the long gaps have total length o(n/|I|) (Theorem F); the limit h -> 0 of Corollary L1 (Theorem M2, which needs only k = o(n) and k log(2+S|I|/n) = o(n)); in Theorem D the single progressions (Theorem P) and all symmetric lists with gaps < pi/|I| (Theorem S).
* *New:* Theorem L for k >= 2 blocks whose long gaps have total length >= cn/|I|, and for all steps > 2.19/|I| including resonance; Theorem L+ with arbitrary exceptional frequencies; Theorem D for unions of symmetric progressions with steps up to 2 pi/|I|, also with multiplicities.
* *Literature* (short search, 30 December 2026). One progression on a full period: S. Tikhonov, P. Yuditskii, Constr. Approx. 52 (2020), Theorem 1.2 (sharp), before it Andrievskii and Ganzburg. Arbitrary integer frequencies on the circle: F. Nazarov 1993, Theorem 1.4 (base 16e/pi relative to the normalised measure),
  and 2000 (sets close to the circle). For few blocks of one progression with the exponent N-k I found nothing; related but without followed constants: D. Batenkov, G. Goldman, arXiv:2107.09326 (clusters of nodes). For (2.1) I found no earlier statement; the corresponding non-vanishing statement for real spaces is the
  disconjugacy theorem of Karp and Purbhoo (arXiv:2309.04645, Theorem 1.9, a conjecture of A. Eremenko).

## 8. Not checked; a correction to my C2 report

* Not checked: Theorem W and M1-M5 (not used in the proofs of this text; in Section 6 I quote their statements); Theorem 1.3 of Karp and Purbhoo itself (quoted from the article, tested for k = 2, 3 and d <= 4); the exact interval theorem used in Theorem D and Theorem U used in item 6 of Section 6 (both audited
  earlier in this project); Sections 8.2-8.6 of the text (false statements and numerical evidence, no claims).
* The combination in item 6 of Section 6 is mine. It is short, but it needs one more reader before it is used.
* **Correction to `n129_C2_audit_hostile.md`.** In its program `test_theoremL.py` the kernel K_Lambda(y;E) in the gaps of E was evaluated at -y instead of y (an index slip), so the weight W was too large and the test was weaker than stated. I corrected the program and repeated the test: 7068 random cases,
  largest K_Lambda(0;E)/kappa = 1.0000 (2 is allowed). In the table of Section 4 of that report the entry "4715 random cases" should be replaced by "7068 random cases". The proof of Theorem L of C2 was checked by hand and does not use the test; all verdicts of that report are unchanged.
