Curated by Paata Ivanisvili

# N203, hostile audit A of trace-reconstruction-window-2/constructor_A.md (Theorem M, Proposition S)

Work: Tuesday 29 December 2026, 19:13-19:54 PT. Programs with outputs: `n203_audit_code/`. EX/n203_blind_reconstruction.md was not opened.

## 0. Which file was audited
The task and MAIN_READY.txt name md5 9cf725e8faa42a6d26a7a58ca86f586c (frozen 18:47 PT). The file at the path has md5
57480c988c995082aa3d41b98272e7e0; it was last changed at 18:52 PT, after the freeze. The version committed to the repository at 19:20 PT
(8e4a4ea4e) is identical to 57480c98... So the registered md5 is out of date, and this report is about 57480c98... I do not have the
frozen version and cannot say what was changed. The claims (Theorem M, Prop. S, Prop. 5.1) agree with blind_statements_A.md, whose md5
is still the registered one.
*Independence:* before I read UB2 I had read the record catalog/recheck/deep_check_N203_C.md (an earlier reader's check of UB2). So my check of UB2
is my own derivation, but it is not blind to that record. No other report on the constructor's text was opened.

## 1. Verdicts
**No fatal error. Theorem M is correct, and its proof is complete once the parts of UB2 that it uses are accepted. I read these parts
in the TeX source, derived them again, and found no gap in them.** UB2 is not refereed; this is a check by an automated reader.

| claim | verdict |
|---|---|
| (W1), (W2), (W3): quotations from UB2 | VALID: same statements, right places, proofs correct |
| (W4): UB2's contour conversion with a general T | VALID (a correct modification, not a quotation) |
| Lemma 5.2, Lemma 5.3, Lemma 5.4, Prop. 5.1 (cost 5.84) | VALID |
| Lemma 6.1 (transfer without a factor n per letter) | VALID |
| Prop. S, Theorem M (exponent 1.55 = log2(5.84) - 1 + small losses) | VALID |
| numerical facts (code_A/constants.py) | VALID: a real interval computation; confirmed by exact rational arithmetic |
| Section 8, "floor 2", thresholds 5.49 and 4.40 | numbers reproduced; the floor is a heuristic remark, not a theorem |
| Section 9 (credit) and Section 12 (sheet text) | VALID WITH FIXES: Issues 1-5 below; none of them touches a proof |

## 2. Table: step - what I checked - result

**Parts of UB2 that are used unchanged** (each step derived again from the TeX source; the tests are evidence, not proof)

| step | what I checked | result |
|---|---|---|
| evaluation at y as functional | moments m_J = prod(2y_i - 1), matrix v v^T, every order; prefix fixed; Delta[f_j] = 0 for j < d | OK |
| (2.3): X <= Y <= 2X, QY <= C log n | q >= 1/n: Y = X; q < 1/n: Y < 2; QY = Q + log n <= 1 + 2 log n | OK |
| (W1), (3.6)-(3.9) | W(l) E e^{Vl} = 1; for l <= delta s sigma^2/2 the tilted tail is <= e^{-delta^2 s^2 sigma^2/8}; s sigma >= beta K sqrt(E)/eta_0; 2.002/0.9999 < 2.0023 | OK; tail formula in 20000 cases (at most 0.40 of the bound) |
| (W2), (3.10) | the periodized Cauchy density is the Poisson kernel at e^{-s_1+iw}; log\|P\| is subharmonic; P is not 0; log(2U) <= 0.001E | OK; 300 pairs of words |
| (W3), Lemma 3.2 | e_j + e_{j+1} = w_j; the residue at the centre is >= 0 (Fourier series); mass; c decreasing | OK; brute force; a dual certificate shows that the mass is optimal |
| (W4), Sections 3.4-3.5 | entire integrand, decay on the connecting segments; (3.23); telescoping (3.25); sector beta S' <= s' <= S', \|Omega\| <= 2.002 s'; ties; distinct-edge lemma (the incidence matrix of a tree is invertible); height; K, beta depend on m <= 4 and 2.002 only, not on T or C_3 | OK; bent-contour identity for m = 1,...,4 and the full identity (3.29) for m = 3 to 10^-15 |
| last display with T = 5.8 | e^{0.01E}(e^{(0.005-5.84)E} + e^{0.01E-20E}) = e^{-5.825E} + e^{-19.98E} < e^{-5.8E} for E >= 80 | OK |
| (4.2)-(4.8) with mu = 5.84 | t_{J*} <= 1, S_h <= 1/n, (4.5), log H <= C 4^j A_0; the bracket of (3.1) needs only mu > 4 | OK; 224 cases, log n up to 10^300 |
| (4.9), number of factors, Lemma 4.1 | N_h + 1 = (4^h+2)/3 <= D_*; T >= (gamma/2) min(1,psi^2); own constant c_3 = 0.096 | OK; 300000 adversarial cases (min 0.868) |
| (4.11)-(4.14), (4.20) | F(Z*) = z_0^d S_f; W_* <= log H_f + log(1+1/s); trace identity; left line | OK; tested on pairs of words |

**New parts of the constructor**

| step | what I checked | result |
|---|---|---|
| (5.1) | g + q <= (Lambda + log 2)/E also at zeros and with the caps; needs E >= 694, so take C_0 >= 700 | OK |
| Lemma 5.2 | marginals after t = w + s_1 v, y < 0; removed mass <= mu(outside), largest at \|w\| = 2.0023 s_1: 0.000245; c(r) >= c(2.12); case G = 0 | OK |
| Lemma 5.3 | (5.3) on [0,R], [R,T'/2], beyond; int_W g <= G; R > T'/2; minimum exact: 178171617/176000000 | OK; independent linear program: 1.01236 |
| Lemma 5.4 | every product: factors <= 4, frequencies <= 2600.3 S, signed sum in [-b,b]; lambda <= b; J >= 2 otherwise; all divisions; B_x = 0 is excluded by \|A\|^2; constants 8, 80J, 160J+8 | OK; 558000 random instances; 7618 real pairs of words |
| Prop. 5.1 | (W4) with T = 5.8; output identical in form with Prop. 3.1, so the induction can be iterated | OK |
| Lemma 6.1 | (i) p^2-\|Z-q\|^2 = p(1-\|Z\|^2) - q\|1-Z\|^2; (ii) injective exponents, p^{-k} cancels; (iii); (iv); R' > 0 may be tiny (q < 1/n) or of order Y^alpha/p | OK; 3.7 million points, n <= 9 |
| Section 7, Prop. S | mu^h <= mu^{H+1} Y^{log2 mu}; (1+log Y) Y^{-0.0002} is bounded; k <= n automatically | OK |
| Theorem M | Hoeffding with eps/2 for 2^n - 1 comparisons: failure <= 1/3; q = 0; n = 2 | OK |

**Order of the constants** (no circle): rho_0 = 1/2.002 and m <= 4 -> C_4 -> K -> beta -> C_3 = 2601 (from rho = 2.12 and the loss 0.0005) -> C_1 ->
eta_0 -> C_0 (>= 700, and finitely many conditions "... <= 0.00xE") -> alpha = 0.001, J_* = 3000, H = 3003 -> eta -> c_2, c_3 -> C_5 -> C. The new
C_3 changes only C_1 and c_2. T = 5.8 and mu = 5.84 enter only after K and beta, and mu > 4 is all that the induction needs.

## 3. Issues
No issue is fatal, and no issue concerns a proof step that fails.

**Issue 1 (to be fixed: credit).** Section 9 and the sheet text call the transfer without a factor n per letter new. Its device is in the last
section of UB1: there the points are moved to the region where the ratio (1-|z|^2)/|1-z|^2 of the products is >= 2q/p, the identity
p^2-|y-q|^2 = p(1-|y|^2) - q|1-y|^2 gives 1-|lambda_e| >= (1-|z_e|^2)/(4p), and the gaps that are fixed to be 1 ("exact edges") are summed as geometric
series. UB1 still counts n for each of the other gaps. New is the use for ALL letters together with UB2's bound for W_*.
*Fix, Section 9:* replace "Lemma 6.1, which removes the cost log n per letter" by "Lemma 6.1: UB1 sums the exact gaps as geometric series at points
strictly inside the trace disc; we do this for all letters and bound the product by UB2's height W_*, which removes the cost log n per letter".
*Fix, sheet text, "Credit":* "The induction, the contour conversion and the transfer to traces are from \cite{UB2}. The chain of pairs, the
normalization by values and the quadratic minimization are from the phase test of \cite{UB1}. Geometric sums strictly inside the disc are used in
\cite{UB1} for the gaps that are fixed to be $1$; their use for all letters, with the bound for the product from \cite{UB2}, and the combination of
the two methods are new as far as we can tell."

**Issue 2 (to be fixed: sheet text, "Limits").** "so this method cannot give a power below 2" is not proved. 4 is an upper bound for the growth of the
number of letters, and uniform deficits g = T/4 only show that the average bound (5.1) does not exclude T <= 4; no pair of words with such deficits
is known here. *Fix:* "\emph{Limits (a remark, not a theorem).} One step may multiply the number of letters by $4$, and the average bound alone
does not exclude that a link of four factors costs the factor $4$. So in its present form the method does not give a power below $2$."

**Issue 3 (to be fixed: sheet text).** For q = 0 the formula for X is not defined. *Fix:* after the display add "($\mathcal X=1$ for $q=0$)".

**Issue 4 (to be fixed: sheet text).** The line "Literature status" should keep the bound of the literature, C_q (log n)^3. The bound 2.55 belongs to
"Our progress" and to "What remains open". *Fix:* do not replace the number in "Literature status"; append "; in this project:
$\log T(n)\le C_{q,\delta}(\log n)^{2.55}$, see Section~\ref{sec:ours}".

**Issue 5 (cosmetic: sheet text).** "which allows only the normalization by differences" says more than is shown. *Fix:* "for which the proof there
normalizes by the differences; our step uses that $y$ is a word, so the decoding algorithm of \cite{UB2} is not improved".

**Issue 6 (cosmetic: Lemma 5.4(b)).** The constant 8 needs a line. *Text:* |r(u)| >= 1/2 gives ||r(u)|-1| = ||r(u)|^2-1|/(|r(u)|+1) <= (8/3) eps e^{2g(u)E}.
So ||P_i|-1| <= |r(t_i)| ||r(t_i')|-1| + ||r(t_i)|-1| <= (2+1)(8/3) eps e^{2RE} = eta, and ||P_i|^2-1| <= eta(2+eta) <= 20 eps e^{2RE}.

**Issue 7 (cosmetic: Lemma 5.3).** The monotonicity of beta(u) is not needed: phi(R) is affine in mu(W) with the slope T'-2R >= 0, so
mu(W) = 0.4615 is the worst case for every R in [0,T'/2].

**Issue 8 (record).** Register the md5 57480c98... in MAIN_READY.txt in place of 9cf725e8...

## 4. The points that decide the validity (own derivations)

**4.1 The factor 5.84.** Notation: |B_x|,|B_y| <= m = U e^{-gE}, |B_y - B_x| = 2m e^{-qE}, eps = e^{-TE}, a = T' = 5.79, kappa = c'/2 = 0.3575 (mass of the pairs),
nu = mu(W) >= 0.4615, G = int g dmu.
(a) *What a chain costs.* If all balanced products of x and y agree up to eps, a link of two pairs fixes the phase up to eps/(product of its four values)
<= C eps e^{2RE}, where R = G/kappa bounds g(t)+g(t') for a good pair. The witness link costs C eps e^{(g(lambda)+R)E}. So |r(lambda)-1| <= C J eps
e^{max(2R, g+R)E}. As |r(lambda)-1| >= 2e^{-qE}, this is a contradiction if q + max(2R, g+R) <= a. The moduli |r| = 1 + small need 2g <= a. The factor
160J+8 is at most e^{0.002E} by (H), because J is of the order 1/S'. This uses that evaluation at a word is multiplicative; it fails for general functionals.
(b) *What an adversary pays.* If no lambda in W is a witness, then at each point g > a/2 or q > h(g), where h = a-2R on [0,R] and h = a-R-g on [R,a/2]. The
largest convex function below this is (a-2R)(1-2g/a)^+. By Jensen int_W q dmu >= (a-2R)(nu - 2G/a). With G = kappa R:
  int (g+q) dmu >= a nu - (2nu+kappa)R + (4kappa/a)R^2 >= a[nu - (2nu+kappa)^2/(16 kappa)] = 5.79 * 0.174843 = 1.01234 > 1.002.
For R > a/2 already G > kappa a/2 = 1.03496. The linear program gives the same value, so for constant R the lemma is sharp (threshold 5.7307).
(c) The conversion back to a feature loses 0.04E. So one step costs 5.84.

**4.2 The transfer.** For Re w >= 2q/p: p^2-|Z-q|^2 = |1-Z|^2 (p Re w - q) >= (p/2)(1-|Z|^2). So u = (Z-q)/p has 1-|u| >= (1-|Z|)/(4p), and one letter costs
at most |Z| p^{-1} sum_m |u|^m <= 4/(1-|Z|). The factor p^{-1} per letter from the trace identity is cancelled, and n does not occur; ranks close to n
are only a part of the geometric sum. On the right line 1-|Z_r(v)| >= (1-|Z_r*|)/(2(1+|v|)^2), so k letters cost W_* + k log 8 + 2k log(1+|v|), and
(2+v)^{2k} removes the last term. The strip [-1/2, R'] with R' = 2q/(p c_3 gamma) gives the factor 2R'+1 <= C Y^alpha/p, once for all letters. For fixed q the
sum over k ~ Y^2 letters is therefore W_* + O(k) = O(Y^2 A_0) and not k log n.
Limits: q -> 0 (q < 1/n): R' -> 0 is harmless, the right line then gives almost everything; q -> 1: only the factor 1/p.

**4.3 The exponent.** h = log2 Y + O(1) steps give E_h = C_5 A_0 5.84^h <= C A_0 Y^{2.54597}; the transfer multiplies by Y^{0.001}/p; W_* and k are O(A_0 Y^2).
With A_0 = Q + log Y and QY <= C log n one power of Y is absorbed: A_0 Y^{2.54697} <= C (log n) Y^{1.54697}(1 + log Y). So the exponent is
log2(5.84) - 1 = 1.54597, plus 0.001, plus any positive number for the logarithm; 1.55 leaves room. Checked numerically: sup of
A_0 Y^{0.001} 5.84^{h-H}/((log n) X^{1.55}) over 224 cases is about 554. For small n nothing special happens: all constants are absolute, but they are huge
(5.84^{3004} alone), so the bound says nothing about realistic n. The manuscript does not claim more.

**4.4 UB2 itself.** The result needs from UB2: Section 3.1 (window, Poisson bound), Lemma 3.2, Sections 3.4-3.5 (contour, interleavings), Sections 4.1-4.2
(schedule, damping) and from 4.3-4.4 the trace identity and the left line; together about 13 of its 29 pages, all of it elementary analysis.
*Recommendation:* a paper on Theorem M should contain these proofs, so that the result does not depend on an unrefereed manuscript.

## 5. Attempts to refute
- *Exact small cases* (small_n_pairs.py): all pairs x != y, n = 2,...,10, q = 10^-6, 10^-3, 0.01, 0.1, 1/4, 1/2, 3/4, 0.9, 0.99, 0.999, integer arithmetic (floating point only
  pre-selects the 20 closest pairs, integers decide): the constant C that Prop. S would need is at most 0.5875 (n = 2, q = 1/2). An absolute constant cannot be refuted by finitely many n; this excludes only gross errors.
- *Lemma 6.1 with explicit constants* (transfer_lemma.py), including k = n, ranks near n, words that differ only in the last or the last but one letter, q = 10^-6 and
  q = 0.999: no violation.
- *Lemmas 5.2-5.4 as a whole on real words* (step_on_words.py). For every E the proofs give the explicit form: with E = (int Lambda dmu + log 2)/1.002, the
  largest |Delta[Pi]| over the balanced products of the chain is >= e^{-5.79E} min(1/16, 2/(160J+8)). Tested for 7618 cases with n <= 10, k = 1, 2, half of them with
  y = reversal of x and a wide window (for k = 1 then |B_x| = |B_y| everywhere, so the squared moduli |A(t)|^2 do not see the difference): a pair and a witness were always found,
  no violation; largest observed cost 2.49 E (for E > 3). So real short words are far from the worst case 5.79 E.
- *Known lower bounds.* n^{c log log n} (fixed q): no conflict. Retention p = n^{-a}: the theorem on the sheet with alpha = 1, beta = 2.55 gives
  kappa(n) <= C sqrt(n) (log 2n)^{1.275} for the deck problem, weaker than the known C sqrt(n): no conflict. Statistics of few letters: the
  lower bound on the sheet is for k <= log n/(100 log log n); here k is of the order (log n)^2: no conflict.
- *Degenerate cases.* The feature vanishes on x (B_x = 0): then |A|^2 is a balanced product with a large difference. D has zeros on the window: q = 50 there, so
  such a point is not a witness, and this is allowed. All ratios r(t) = e^{iat} with tiny a: the links see ab, the witness a lambda, and lambda/b
  is polynomial in 1/S'. d = n; k = n; q < 1/n; p < 1/n: covered.
- *Hidden circle of constants.* None (order of the constants at the end of Section 2).

## 6. Does the theorem answer the question of the sheet?
The source asks how many samples are needed for fixed q and delta, that is, for the order of growth of T(n). Theorem M is only an upper bound. It lowers the
exponent in log T(n) <= C_{q,delta}(log n)^3 to 2.55. The order stays open between c (log n) log log n and C (log n)^{2.55}, and also whether
log T(n) = (log n)^{1+o(1)}. So the label stays "partially solved", and the result belongs to "Our progress" as a partial result. The definition of T(n,q,delta)
(worst case over x, any function of the traces, success >= 1-delta) is the one of the source (arXiv:1612.03599v1, p. 1, read). The estimator of Theorem M compares all pairs of words; no
efficient algorithm is claimed.

## 7. Novelty and credit (short search, 29 December 2026)
Searched: the arXiv listing for "trace reconstruction" (newest first), two web searches, the public source folder of the manuscripts UB1, UB2, QLB (UB1 and UB2 have one
version each; no further manuscript on this problem), a community page with comments on them (no objection, no note). The best upper bound found is
exp(C_q (log n)^3) (UB2's proof). So the exponent 2.55 is new as far as I can tell. The components are not new: the value deficits, the chain and
the quadratic minimization are UB1's phase test (its table already has the value 5.79 for pivot ratio 2); conversion and schedule are UB2's; the
geometric sums inside the disc are UB1's for exact gaps (Issue 1). New are the combination and the use of the geometric sums for all letters.

## 8. Not checked
UB2's decoder (its Section 5, not used); the manuscript QLB (quoted only for the lower bound); the statements about earlier targets in Section 0;
the heuristic guess (log n)^{1+o(1)}; what changed in the file between 18:47 and 18:52 PT.

## 9. Work log
- 19:18 PT: UB2 obtained from the public source folder that is named in the DOI record (fixed commit). PDF md5 f69078be61b3b9ab551ffb272f3d2bdb,
  TeX: separation 5d4743c7..., multiscale 6267be78..., contour 350e52a7..., setup d9319478... (the same files as in the records
  deep_check_N203_B/C). Read completely: setup, multiscale, contour, separation. First pass by hand through Sections 4-7 of the
  constructor's text: no gap found so far. Next: equation numbers and quotations, constants with a second method, small n.
- 19:20 PT: Quotations. All statements that Section 4 of the constructor's text attributes to UB2 are in UB2 with the same content and at
  the stated numbers ((2.4)-(2.5), Prop. 3.1 with (3.1)-(3.4), (3.5)-(3.10), Lemma 3.2 with (3.12), Lemmas 3.3-3.5, (3.19)-(3.30), (4.2)-(4.8),
  Lemma 4.1 with (4.9), (4.12), (4.13), (4.14), (4.16), (4.20)-(4.22)). (W4) is a modification, not a quotation. A search in the TeX confirms:
  7.98 occurs only in (3.2), in the last display of the contour section and as mu in (4.2); 7.94 only in Lemma 3.5 and that display;
  n^k only in (4.16), (4.21), (4.22) and the final comparison. md5 of blind_statements_A.md is still the frozen one, and its
  statements of Theorem M, Prop. S and Prop. 5.1 agree with the file audited here.
- 19:20 PT: Constants. n203_audit_code/constants_rational.py (exact rational arithmetic, own bounds for pi, arctan, exp; no interval
  library) confirms every number: c(2.12) = 0.715537..., mu(W) = 0.461540..., tail 0.000244854, min phi = 178171617/176000000 = 1.0123387,
  c'T'/4 = 1.034963, log2 5.84 < 2.5461. The constructor's constants.py is a real interval computation and reproduces constants.txt.
- 19:24 PT: Lemma 3.2 of UB2 and Lemma 5.3 (n203_audit_code/matching_and_witness.py): the edge weights are >= 0, mass c(r) reproduced, and a
  dual certificate shows that the pair mass is even optimal. An independent linear program (401 values of R, five centres) gives the cheapest pair (g,q) without a
  witness: 1.01236 at centre 2.0023 (needed > 1.002); threshold T' = 5.7307. Lemma 5.3 holds.
- 19:24 PT: Small n, exact (small_n_pairs.py, transfer_lemma.py). All pairs x != y, n <= 10, ten values of q from 10^-6 to 0.999 (integers): the constant
  C that Prop. S needs is at most 0.5875 (n = 2, q = 1/2). Lemma 6.1 with the explicit constants of its proof: 3.68 million points Z*, n <= 9,
  k <= n, q from 10^-6 to 0.999: no violation (smallest slack 5.60 in the exponent); the inequality |F| <= eps 4^k prod 1/(1-|Z_r|) of step (ii):
  no violation (slack log 4); identity (4.14) of UB2 to 10^-13.
- 19:28 PT: Contour conversion (W4) (contour_conversion.py): bent-contour identity for m = 1,...,4 factors to 5*10^-16; (3.23) and the output sector
  without violation in 1.6 million cases; the combinatorial part (merged gaps, factor count, height) in 4000 random interleavings with ties;
  the complete identity (3.29) for two words, three factors, k = 1 and 2, to 2*10^-15.
- 19:28 PT: Phase chain and bookkeeping (chain_and_schedule.py): the inequality of step (c) of Lemma 5.4 in 558,000 admissible instances
  (largest left/right 0.006, so the constants 80J, 160J+8 are generous); UB2's schedule with mu = 5.84 in 224 cases (log n up to 10^300, q from
  exp(-5*10^300) to 1-10^-12): (4.4), (4.5) hold, and the two terms of the final bound are at most 555 resp. 18 times (log n) X^1.55,
  up to the absolute factors 5.84^H, 4^H, C_5 and 1/p. The numerical remarks of Section 8 (thresholds 5.49 and 4.40) are reproduced.
- 19:29 PT: Search (29 December 2026): arXiv listing "trace reconstruction", newest first (30 entries, back to 2022), two web searches, the public
  source folder of the three manuscripts (no fourth manuscript on this problem among 795 folders), a community page with comments on
  these manuscripts (no note, no objection for UB2). No later or better upper bound for worst-case trace reconstruction was found.
- 19:31 PT: Credit check against UB1 (TeX, md5 911049984866d60293bcba3df7efc9cf). (a) UB1's phase test has the same g, q (also the cap 50), the same
  alternative q >= (T-2R)max(0,1-2g/T) and the same minimum T[J-(1+2J/M)^2 M/16] (with M = c'/2, J = mu(W)); its table gives 5.79 for pivot ratio 2.
  The constructor credits this. (b) NOT credited: the device of Lemma 6.1, (i)+(ii) (stop at Re w >= 2q/p, so 1-|u| >= c(1-|Z|)/p, and sum the
  gaps as geometric series) is in the last section of UB1, there for the "exact" gaps only; the other gaps cost n each. See Issue 1.
- 19:32 PT: UB2's remaining analytic steps (ub2_window_poisson_damping.py): (3.9), (3.10), Lemma 4.1, (4.20), (4.11), number of factors: no violation.
- 19:54 PT: Stress test of Lemmas 5.2-5.4 on real words (step_on_words.py, 17 minutes): 7618 cases, no violation. Question of the source read in
  arXiv:1612.03599v1, p. 1; it agrees with the quotation on the sheet. Report completed.
