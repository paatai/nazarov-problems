Curated by Paata Ivanisvili

# N148, hostile audit A of `constructor_A.md`

Audited file: `targets/beurling-constructive/constructor_A.md`, md5 `01ab6959ccebb53d1e9fe9a3ce8f2540` (unchanged during the audit). Monday 21 December 2026, started 16:16 PT; first version with verdicts saved 16:28 PT. Blind reconstruction not opened.

---

## 1. Verdicts

| Item | Verdict | Novelty |
|---|---|---|
| Lemma 1 (spreading), Lemma 2 (Remez on arcs) | VALID | variants of known tools |
| Theorem 1, bound (1.1) | VALID | NEW AS FAR AS WE CAN TELL |
| Theorem 1, bound (1.2) | VALID | KNOWN in substance (Remez applied to the best approximation) |
| Theorem 2(a) | VALID | construction standard; the uniform statement NEW AS FAR AS WE CAN TELL |
| Theorem 2(b), (c) | VALID | (b) elementary, new as a statement on (1.1); (c) KNOWN (standard example for Remez's inequality) |
| Corollary 3 (Beurling's theorem, both directions) | VALID | theorem KNOWN (Beurling); "if" part for regular sequences KNOWN also by constructive methods (Bernstein 1924, see 6.2); constructive proof for arbitrary sequences NEW AS FAR AS WE CAN TELL |
| Corollary 4 (interval), Corollary 5 (Bernstein classes) | VALID | consequences of Theorem 1 |
| "This answers the request of the source: ... (b) ...", "Both requests ... are answered" | OVERCLAIM, fix F1 | |
| Statements on sharpness (box "In which sense it is sharp") | VALID WITH FIXES of wording, F2, F3 | |
| Proposed sheet text | VALID WITH FIXES, F4-F8 | corrected text: `code_audit_A/n148_text.tex` |

No mathematical error was found. All fixes concern the claims made about the theorems, credits, and the sheet text.

**N148 should be recorded as PARTLY SOLVED** (Section 3): the first request of the source is solved, the second only in part.

---

## 2. Fixes (all minor, fully specified)

**F1 (status).** Replace in the report "This answers the request of the source: (a) of the sheet completely; (b) in the form (1.1)-(1.2) with Theorem 2." by
> The first request of the source (a proof of Beurling's theorem by constructive methods) is answered. The second request (a quantitative version in a sharp form) is answered in part: (1.1), (1.2) hold for every nondecreasing lambda, are sharp for level sets of measure pi for every lambda, and their dependence on |E| is best possible among bounds that hold for all lambda; but for a given sequence and |E| -> 0 they are weaker than Theorem A of the source (very lacunary sequences) and than Theorem B of part I (regular sequences).

In the sheet text "Both requests of [BNS, 6.1] are answered" becomes the first paragraph of `n148_text.tex`.

**F2 (large level sets).** Replace "For sets of measure >= pi (or bounded below) the result is sharp for *every* lambda: the largest possible Lambda is given, up to the value of an absolute constant, by S(Lambda) = const" by
> For level sets of measure pi the result is sharp for every lambda: if S(Lambda) <= 1/10, then |f| <= e^{-Lambda} is possible on a set of measure pi, and if S(Lambda) > C'' it is impossible.

Reason: Theorem 2(a) gives measure pi, not every measure < 2pi; and "S(Lambda) = const" need not have a solution (S(infinity) may be small; for n_0 < 50 already S(5) > 1/10 and 2(a) is void). The two-sided statement is exactly what is proved.

**F3 (small level sets).** Replace "For |E| -> 0, (1.1) and (1.2) are the best bounds that hold *uniformly in lambda*" by
> As functions of |E| the right-hand sides of (1.1) and (1.2) are best possible, up to the value of C, among bounds for S(Lambda), respectively min(lambda_n, Lambda)/n, that depend on |E| only (Theorem 2(b),(c)). In Theorem 2(b) the sequence lambda depends on delta.

Reason: "the best bounds that hold uniformly in lambda" would exclude better bounds in terms of other functionals of lambda. Such bounds exist, see Section 7: with beta = sup min(lambda_n, Lambda, n)/n the same proof gives S <= C + C beta loglog(C/|E|). In the example 2(b) all of S(infinity) that is used comes from indices with lambda_n >= n, where (1.2) with n = j alone gives the bound.

**F4 (Theorem 2 on the interval).** The proposed sheet theorem states (2), (3) also for [-1,1]; the report proves this only for (a) inside Corollary 3. Add at the end of "Transfer" in Section 5:
> The functions of Theorem 2 are even. So F(t) = f(arccos t) has the same approximation errors; |F| <= e^{-Lambda} on [-1,0] in (a), F = 0 in (b) and |F| <= (delta/2)^{2n} in (c) on [-1, -cos delta], a set of measure d = 1 - cos delta in [delta^2/3, delta^2/2]; and loglog(1/delta) >= loglog(1/d) - log 3.

(Check: log(1/d) <= 2 log(1/delta) + log 3 <= 3 log(1/delta).)

**F5 (quantifiers in the sheet theorem).** In the proposed text f is fixed before the theorem and then "there is an f as above". Replaced by the notion "admissible" and explicit quantifiers.

**F6 (macros).** `theorem*` is not defined in the sheet. The corrected text uses no new macro.

**F7 (credits).** Add: Bernstein 1924 and Mandelbrojt 1935 (regular sequences, 6.2); Bang's proof of the Denjoy-Carleman theorem, reproduced in part I, Section 2, as the model for "the lengths of the steps add up"; Koosis' book for Beurling's proof and for the truncation min(r, M(r)). The data of the Jaye-Mitkovski paper are IMRN 2022, no. 16, 12148-12179.

**F8 (novelty sentence).** Replace "Constructive proof of Beurling's theorem (special case of the source) without regularity assumptions; ... NEW AS FAR AS WE CAN TELL" by
> The constructive proof of the "if" part for arbitrary sequences, (1.1) and Theorem 2(a),(b): new as far as we can tell. For sequences with a regularity condition the "if" part had constructive or real-variable proofs before (Bernstein 1924; Bang's method after passing to a Denjoy-Carleman class).

**F9 (description of the target).** `AUDIT.md` of this target describes the report as "A constructive and quantitative form of the theorem of Beurling on completeness of exponentials, with the sharp order of the error; an answer to both requests of the source." This is not what the report proves. Replace by
> A proof by constructive methods of Beurling's quasianalyticity theorem (a function whose best polynomial approximations decrease so fast that sum n^{-2} log(1/E_n) diverges cannot vanish on a set of positive measure), for arbitrary sequences, and a quantitative form that is sharp for level sets of measure pi and, for small level sets, sharp uniformly in the sequence. Partial answer: first request of the source solved, second request in part.

---

## 3. Does it answer the question?

**The source** (Borichev, Nazarov, Sodin, "Lower bounds for quasianalytic functions, II", arXiv:math/0301217, opened, TeX of v2, Section 6.1; the quotation on the sheet is correct):
> "Beurling's proof uses the Laplace transform combined with the harmonic estimation in the 'if part' and the Paley-Wiener theorem in the 'only if part'. One can extract a quantitative estimate from his proof which however is essentially weaker than Theorem A above and Theorem B from the part I [NSV] of this work. It seems to be interesting to obtain another proof of Beurling's theorem by means of the constructive function theory and to get its quantitative version in a sharp form."

The class is {f in C[-1,1], E_n(f) <= e_n} \ {0}, 1 >= e_n decreasing to 0. Corollary 3 has exactly these hypotheses (it even allows a positive limit), and "E_n(f) <= e_n for n >= 1" is what is used.

**Request 1: another proof by constructive function theory.** Answered. The proof uses best approximations, Bernstein's inequality, Taylor's formula and Remez's inequality, and no complex analysis. It covers all sequences. The "only if" part is also constructive (convolution of boxes).

**Request 2: its quantitative version in a sharp form.** Answered in part.
- *For*: (1.1) is a quantitative form of the whole theorem, for all sequences; with Theorem 2(a) it locates, for every lambda, the level e^{-Lambda} that can be reached on half of the circle, up to the value of a constant in S(Lambda) = const. It is much better than what one reads off from Beurling's proof as presented by Koosis (VII.B.2-3, pp. 265-280): there the harmonic measure theta of E in a strip enters linearly in the exponent (|F(X+i)| <= 3 exp(-theta M*(X/2))), and theta <= C|E|, so S(Lambda) is bounded by a multiple of 1/|E| (our reading), instead of loglog(1/|E|).
- *Against*: the source names its own yardstick, Theorem A and Theorem B of part I, and dismisses the estimate from Beurling's proof because it is essentially weaker than these. (1.1) is also weaker than both, as the constructor says. Example: lambda_n = beta n, 0 < beta <= 1. Then S(Lambda) = beta log(Lambda/(beta n_0)) + O(beta), so (1.1) gives log(1/|E|) >= c Lambda^{beta/C}; the true order is Lambda (Theorem B of part I, or the two-constants theorem). For lambda_n = n/log n, (1.1) gives a power of log Lambda, Theorem B of part I again c Lambda.

A result that is weaker than the two named theorems in their own ranges cannot be called *the* sharp form in the sense of the source. Hence PARTLY SOLVED. (Alternative reading: if one asks only how small f can be on a set of a *fixed* measure, which is the most literal quantitative form of "f does not vanish on a set of positive measure", then (1.1) with Theorem 2(a) is a two-sided answer for every sequence, up to the value of the constant in S(Lambda) = const. The corrected text says this explicitly. We do not recommend the label SOLVED on this basis, because both theorems that the source uses for comparison concern small level sets.) The sheet's own restatement (b) ("a Remez-type inequality whose exponent is governed by the partial sums") is met; "sharp" is met only in the sense of F2, F3.

---

## 4. Line-by-line check

All steps were re-derived by hand. All 39 numerical inequalities were checked in interval arithmetic (`check_constants_iv.py`, no failure).

**Lemma 1.** Remainder for complex P: integral form, |P-Q| <= ||P^{(m+1)}|| (R|I|/2)^{m+1}/(m+1)!; (m+1)! >= ((m+1)/e)^{m+1}; with m+1 > mu/(2A) the bracket is < e n R|I|A/mu <= kappa^2/(16R^2) = e^{-2A}, so r <= 2e^{-2A(m+1)} <= 2e^{-mu}. Remez on RI (|RI|/|E| <= R/kappa, factor (4R/kappa)^m = e^{Am} <= e^{mu/2}). The case m = 0 (mu < 2A) is correct: Q is constant, r <= 2e^{-2A} <= 2e^{-mu}. RI may wrap around the circle; P is periodic on the line, nothing changes. Correct.

**Remez for complex polynomials.** The reduction to Re(e^{-ia}Q) is correct. The constant (4|J|/|E|)^m is (1.1) of part I (opened) and follows from T_m(2|J|/|E|-1) <= (4|J|/|E|-2)^m.

**Lemma 2.** e^{ix} = (1+is)^2/(1+s^2), degree <= 2n: correct. |J'| = 2tan(b/2) <= 4b/pi for b <= pi/2; ds/dx >= 1/2; 1+s^2 <= 2 on J'. Factor 16 sqrt2/pi = 7.21 < 8. Averaging over arcs of length pi and the covering J_1 with |J_1 cap J| >= pi/2: correct.

**(1.2).** Correct, including lambda_n = Lambda = infinity (then 0.99 <= 0, a contradiction). So m_n < infinity, which 3.1 needs.

**3.1-3.2 (named weak point: the loop k+1 -> k).** Only ||f - P_k|| <= e^{-lambda_{N_k}} <= e^{-mu_k} is used; several k may have the same N_k. (ii): 9e^{-mu_{k+1}/2} = 9e^{-2mu_k} <= e^{-mu_k} because mu_k >= 5; so |P_k| <= 2e^{-mu_k} = e^{-nu_k}. (iii): 5e^{-nu_k/2} + e^{-mu_k} <= (5 sqrt2 + e^{-5/2}) e^{-mu_k/2} <= 9e^{-mu_k/2}. The loop closes: the factor 2 lost in Lemma 1 is regained by mu_{k+1} = 4mu_k with a factor 2 to spare, which pays for the approximation error. G_k < 2pi by continuity of f and compactness. Correct.

**3.3.** (G1): 3l = kappa^2 qb_k/(144 e log(12/kappa)), 144e = 391.4 < 400. (G2): R >= 3 iff G_{k+1} <= qb_k/5346; 16e*0.83 R^4 G_{k+1} <= (37/66) qb_k; R G_{k+1} < 2pi automatically, since otherwise the whole circle would be k-good. (G3): the arcs 3I, I in S, |I| = c_1 qb_k, cover the c_1 qb_k-neighbourhood of S. For all three Lemma 1 needs |I| <= (nu_k/N_k)(...), and nu_k/N_k >= qb_k also when qb_k = 1 < 0.86 q_k. Correct.

**3.4 (named weak point: short-arc levels inside one dyadic class).** Let k^(1) > ... > k^(s) be the type (a) levels of A_i below k_1 = max A_i. From (G1) and monotonicity G_{k^(1)+1} >= G_{k_1} > c_2 2^{-i-1}, so D(G_{k^(1)+1}) < log(1/(66c_2)). At a type (a) level qb_k > 2^{-i-1}, so D(G_k) < (3/4)D(G_{k+1}). Levels of other classes in between can only increase G, that is, decrease D. So D(G_{k^(s)+1}) <= (3/4)^{s-1} log(1/(66c_2)), and D(G_{k^(s)+1}) >= log(5400/132) > 3.7 by the definition of type (a) and qb_k <= 2^{-i}. The bound for s follows. The bound is uniform in K' < infinity, so K = infinity is allowed. Correct. (The classes are infinitely many, but their contributions carry the factor 2^{-i}.)

**3.5 (named weak point: q_k > 1/4).** For 5 <= n < 4mu_{k(n)} the index j is defined by mu_j <= n < mu_{j+1}; j <= k(n), hence N_j <= N_{k(n)} <= n < 4mu_j and q_j > 1/4. The contributions of the n with the same j sum to at most log 4 + 1/5 <= 7.5*0.215. For n >= 4mu_k: 8mu_k/max(N_k,4mu_k) = min(8q_k,2) <= 10 qb_k. No n is lost and none is charged to a level > K. Correct.

**From (1.1) to "|{|f| <= e^{-Lambda}}| <= C exp(-exp(cS))".** From S <= a + b loglog(76/|E|): for S >= 2a take c = 1/(2b); for S < 2a enlarge C to 2pi exp(exp(a/b)). Correct, with an absolute (huge) C.

**Theorem 2(a) (named weak point: counting the boxes, (4.1) at n = N-1).** n_0 >= 50 and m_n < n: correct. a_j k >= e iff xi_j <= k iff M(k) >= j, because M is nondecreasing; so exactly M(k) boxes. sum a_j = e sum (M(n)-M(n-1))/n with M(n_0-1) = 0; partial summation is justified since sum M(n)/n^2 < infinity and monotonicity give M(n)/n -> 0. Total length <= e(0.2 + (3log49+4)/49) = 1.4133 < pi/2. (4.1) needs only that all |k| > n satisfy |k| >= n_0, so it holds for n >= n_0 - 1 >= 49; for n = N-1 it gives eta = e^{-2m_N}/(2pi(N-1)^2) with m_N = Lambda. In the first case one gets e^{-2lambda_{n+1}} <= e^{-2lambda_n}. For n >= N, E_n(f) = 0, also when lambda_n = infinity. Checked numerically for five sequences, including N = n_0 and lambda_n = infinity from some n on (`check_theorem2.py`).

**Theorem 2(b), (c).** Correct; |cos(x/2)| <= |x-pi|/2, and sum_{j<=n<=2jY} 1/n >= log(2Y).

**Corollaries.** 3: l_n -> infinity is needed for lambda_n >= l_n/2 and is proved; h < 0 is harmless; both alternatives (lambda_n <= n eventually, or lambda_n > n infinitely often) are treated; in the converse e_n <= 1 is used in e_{n_0}e^{-lambda_n} <= e_n. 4: the preimage under cos has measure >= 2|E|, and the bounds decrease in |E|. 5: S(Lambda) >= beta(j-1)/2 + beta. Correct.

---

## 5. What the sharpness statements prove

- (1.1) + 2(a): for every lambda, {Lambda : S(Lambda) <= 1/10} is contained in {Lambda : level e^{-Lambda} possible on measure pi}, which is contained in {Lambda : S(Lambda) <= C''}. This is a statement for each sequence.
- 2(b): if S(Lambda) <= Phi(|E|) for all lambda, Lambda, f, then Phi(2delta) >= loglog(1/delta). This is uniform in lambda only; for no fixed lambda is (1.1) shown to be sharp as |E| -> 0, and for regular sequences it is not.
- 2(c): the same for (1.2), and here it is sharp for the fixed sequence lambda_m = infinity, m >= n.

The corrected text says exactly this.

---

## 6. Novelty and credits

**6.1 Opened and read.**
- Source, part II (all sections) and part I (statements, Sections 1-3).
- P. Koosis, *The logarithmic integral I*, VII.B.2-3 (text of pp. 265-280): Beurling's theorem in the form "approximation index M(A) by functions analytic on one side of the arc, integral of M(A)/A^2 = infinity"; the proof (Laplace transform, two constants, truncation M*(r) = min(r, M(r))) is qualitative.
- S. Bernstein, Bull. SMF 52 (1924), 399-410 (scan); S. Mandelbrojt, Ann. SNS Pisa 4 (1935), 225-229 (scan, statements).
- Jaye-Mitkovski, arXiv:1808.02149 (Sections 1-3): the report describes it correctly; log W(e^s) convex, L^2, proof by Theorem B of part I, explicit constants.
- Plesniak 2013; A. Brudnyi, "On Bernstein classes of well approximable maps", J. Approx. Theory 200 (2015) (quotes Beurling's theorem for the class sum n^{-2} log E_n = -infinity, no new proof, no estimate); Debnath-Sen, arXiv:2007.09458 (several variables, uses Beurling's theorem); Mergelyan's dissertation of 1949, section "Some quasi-analytic classes of functions", in the English translation in Complex Var. Elliptic Equ. 71 (2026), 393-437 (approximation faster than geometric along a subsequence, zeros of prescribed flatness at a point or on an infinite set; no overlap); B. Ya. Levin 1993 (completeness and majorants, qualitative).

**6.2 A credit that must be added.** Bernstein (1924), Section 7: if E_n(f) < 1/phi(n) on a segment for all n, phi(x) = prod(1 + x^2/beta_j^2) of genus one (sum 1/beta_j = infinity, equivalently divergence of the integral of x^{-2} log phi), then f is determined by its value and derivatives at one point. The proof is by weighted polynomial approximation on the axis, that is, by constructive function theory. On p. 410 he calls it probable that the divergence of the integral of x^{-2} log phi is the only condition needed, and names the series sum n^{-2} log E_n: this is the condition of Beurling's theorem. Such f are smooth, and a smooth function that vanishes on a set of positive measure has a zero of infinite order; so the "if" part was known by constructive means for these sequences. The same follows, when the log-convex minorant of lambda satisfies the divergence condition, from Bernstein's inequality and Bang's real-variable proof (part I, Section 2), and from Mandelbrojt's theorem of 1935. New is the case of sequences without regularity, where f need not be smooth.

**6.3 Method.** Spreading by Taylor + Remez: source, Section 2, after Nadirashvili (there |P| <= e^{-delta n} with delta >= delta_0, and only the comparison of two levels). Multi-scale summation of step lengths: Bang (part I, Lemma 2.1 and Corollary 2.3: the steps M_{j-1}/M_j add up to less than e times the length of the interval). The combination "levels mu_k = 4^k, step mu_k/N_k" is the natural analogue for best approximations. An expert may consider the proof as folklore, but we found no trace of it in print; the source itself (by experts) asks for it.

**6.4 Searches (own).** Eighteen web searches (constructive, quantitative, elementary, new proofs of Beurling's theorem; Koosis; Borichev-Volberg; Kiselman; Mergelyan; Brennan; Bernstein and Denjoy-Carleman by best approximation; Beurling's lectures; pluripolarity; sublevel sets without convexity; recent quantitative unique continuation). Citing works in OpenAlex, all titles: part I (37), part II (4), Jaye-Mitkovski (14). arXiv 2026: Rainer 2606.08183, Bhowmik-Pradhan 2606.04524 and 2606.04530, lecture notes 2604.24900 (all in Denjoy-Carleman or elliptic settings, or with the classical proof). Kiselman: we found only lecture notes on polynomial approximation (first part seen), nothing on quasianalyticity. Borichev-Volberg (1989) and related work on almost analytic functions: one-sided decay, regular majorants, qualitative or log-integrability of |f|; no overlap with (1.1). Nothing found that contains (1.1), or a constructive proof for arbitrary sequences.

**6.5 Not checked; somebody with a library should look at these before a paper is written.**
- Beurling's lectures (Collected Works I, Chapter III, pp. 396-431; table of contents seen). Relevant sections: "3. Two remarks on the Denjoy-Carleman class" (p. 404) and "7. Two remarks on the Bernstein class" (p. 416). Also his Stanford notes of 1961, lectures 1-5.
- Mergelyan's monograph of 1951 (Trudy MIAN 37), Chapter VII, which the source cites. A summary found on the web attributes to it a criterion with sum n^{-2} log E_n; the pages quoted there do not contain it, and the dissertation does not either.
- Bernstein's book of 1926. Its appendix introduces his quasianalytic classes and gives a new proof of the Denjoy-Carleman theorem (according to S. E. Crick, J. Approx. Theory 34 (1982), 375-378); Mandelbrojt 1935 quotes from it the theorem described in 6.2 for Fourier coefficients.

The authors of the source cite all three works, and ask for a constructive proof and a sharp form all the same. So it is unlikely that one of them contains (1.1) or a constructive proof for arbitrary sequences; but we have not seen them.

---

## 7. Optional strengthening (not needed for the verdicts; proved here, not covered by the blind reconstruction)

**S1.** For n_1 >= n_0 put S_{n_1}(Lambda) = sum_{n>=n_1} min(lambda_n,Lambda,n)/n^2 and beta = sup_{n>=n_1} min(lambda_n,Lambda,n)/n <= 1. Under the hypotheses of Theorem 1, S_{n_1}(Lambda) <= C + C beta loglog(C/|E|).

*Proof.* Theorem 1 applies with n_1 in place of n_0. In 3.1, min(m_{N_k}, N_k)/N_k >= min(q_k, 1) >= qb_k, so qb_k <= beta for all k. In 3.4 a class A_i is nonempty only if 2^{-i} < 2 beta; so the type (a) levels contribute at most sum_{2^{-i}<2beta} 2^{-i}(1+s) <= 4 beta (2 + 3.48 loglog(12/kappa)). The rest is unchanged: sum qb_k <= 17000 + 14 beta loglog(12/kappa), and 3.5 gives the claim. []

*Sharpness for every beta.* lambda_n = beta n, n_0 >= 5/beta, f = cos^{2n_0}(x/2): E_n(f) = 0 for n >= n_0, |f| <= e^{-Lambda} for |x-pi| <= delta with Lambda = 2n_0 log(2/delta), and S(Lambda) >= beta log(Lambda/(beta n_0)) >= beta loglog(1/delta).

*Effect.* For lambda_n = beta n one gets log(C/|E|) >= c_{beta,n_0} Lambda^{1/C} instead of Lambda^{beta/C}. Corollary 5 becomes |{|f| <= e^{-beta n_j}}| <= C exp(-exp(cj - C/beta)). For lambda_n = n/log n and n_1 = Lambda^epsilon with a small absolute epsilon: log(1/|E|) >= Lambda^{c}, c absolute, instead of a power of log Lambda. It still does not contain Theorem A of the source or Theorem B of part I (which gives the order Lambda), so the label of N148 does not change. In `n148_text.tex` it is included as a comment marked OPTIONAL. Numerical check of the counting: `check_refinement.py`.

**A route to a stronger form (suggestion, NOT PROVED).** Let Lambda_1 < Lambda_2 <= lambda_N - log 4 and let P_N be the best approximation. The two-constants theorem in a strip of width h = epsilon Lambda_1/N, applied to an arc of length L << h on which |P_N| <= e^{-Lambda_2}, suggests log(h/L_1) <= (1+epsilon)(Lambda_1/Lambda_2) log(h/L) for the length L_1 of the arc on which |P_N| <= e^{-Lambda_1}. The proof of (1.1) uses this type of estimate only with Lambda_2/Lambda_1 = 4, and at each level it loses a fixed factor in the exponent 1/4 (it gets 3/4). Used with large or slowly varying ratios, it should give a bound that contains Theorem A of the source and, for regular sequences, comes close to the order Lambda of Theorem B of part I. For measurable sets instead of arcs one needs the comparison lemma of the source (Section 3) with an explicit smallness condition. This would be the natural next step if the label SOLVED is wanted.

---

## 8. Numerics (evidence only)

`code_audit_A/check_constants_iv.py`: 39 inequalities in interval arithmetic, 0 failures. `check_lemmas.py`: 4000 extremal-type examples for each of Lemma 1 and Lemma 2 (largest log-ratio -4.6 and -2.3, must be <= 0); the counting 3.4 for adversarial sequences qb_k (largest quotient 0.998 <= 1, attained for qb_k = 1, where the additive growth c_1 is the bottleneck); Theorem 1 for f = cos^{2j}(x/2), j = 10,...,10^4, Lambda up to 5*10^6 (largest S/loglog = 2.2). `check_theorem2.py`: the functions of Theorem 2(a) built from their boxes for five sequences: count, (4.1), E_n, support. `check_refinement.py`: Section 7. All outputs: `output.txt`. The constructor's scripts were read; their output is consistent with ours.

---

## 9. Sheet text

`code_audit_A/n148_text.tex`: header line, a new item "Regular sequences" for "Previous results", the section "Our progress", four bibliography entries. Compiled in a copy of the sheet under /tmp: no error, no warning, 5 pages. LABEL, the disclosure sentence and the audit record are left to the coordinator. If the item is used, the last sentence of "Why the status is UNCLEAR" should read "No constructive proof of Beurling's theorem for arbitrary sequences was found (openness check of 6 December 2026)."
