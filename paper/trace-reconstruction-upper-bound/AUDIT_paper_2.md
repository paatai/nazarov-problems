Curated by Paata Ivanisvili

# N203 — paper audit no. 2: `paper/trace-reconstruction-upper-bound/main.tex` and the changed parts of the sheet

**VERDICT: ACCEPT WITH FIXES.** 0 fatal, 0 major, 2 minor (one omission in the credits, in the paper and on the sheet), 5 cosmetic. No statement and no proof step changes.
md5 of the `main.tex` that was read: `9885b4ad03e8681da67aff95acf13dc2` (version 0.1, 643 lines, commit 9569ac5eb); sheet `problem.tex`: `49f5dd59f254edd80e621e4a51ce2b2e`.
29 December 2026, started 20:21 PT, finished 20:46 PT. All proofs were derived again before any other report on this target was opened; afterwards I read `AUDIT.md` of the target. For the literature I read the project's earlier checks of [UB1] and [UB2] (`catalog/recheck/deep_check_N203_B.md`, `deep_check_N203_C.md`) and then the sources themselves. Not opened: `n203_AUDIT_paper_1.md`, the hostile audit, the blind reconstruction, the constructor's text.

## 1. Table of all statements

| Statement | Verdict | Remark |
|---|---|---|
| **Theorem 1.1**, **Theorem 1.2** | VALID | derived again completely; exponents 1.55 and 2.55 recomputed |
| Lemma 2.1, (2.2)–(2.5) (transfer) | VALID | uniform in q ∈ (0,1); tested with exact means |
| Lemma 3.1 (matching) | VALID | |
| Lemma 3.2 (pairs, witness), new constants 0.71, 250, 0.46 | VALID | recomputed with 50 digits; minimum 1.006293 > 1.002 |
| Lemma 4.1 (phase test) | VALID | b ≤ 1 is not needed (optional 1) |
| Remark 4.2 | VALID | compared with the source of [UB2] |
| Proposition 5.1, Lemmas 5.2–5.5, (5.10), (5.11) | VALID | issue 2 (notation); (5.10), (5.11) tested with quadrature |
| Lemmas 6.1, 6.2, 6.3, Section 6.4 | VALID | recursion followed for 90 pairs (n, q) |
| Section 7 (estimator) | VALID | |
| Sections 1.1, 1.2, 1.4, abstract | VALID WITH FIX | issues 3, 7 |
| Section 1.3 (sources, what is new) | VALID WITH FIX | issue 1 |
| Section 8 (remarks, questions) | VALID | marked as remarks; the claim on R(|λ|) checked |
| Sheet, new and changed parts | VALID WITH FIX | issues 4–6 |

## 2. Issues, with old and new text

No fatal and no major issue. Lines are lines of `main.tex` (md5 above).

**Issue 1 (minor; credit).** Section 1.3, lines 88–90. "The proof combines two manuscripts …" and "From [UB2] we take … the scheme of the induction". Both manuscripts say that their strategy comes from Burudgunte, Valiant and Wang: [UB2] "builds on this strategy" (its section on earlier work) and "Enlarging spatial scales while increasing statistic order follows the strategy of Burudgunte, Valiant, and Wang" (its Section 3); [UB1] "is inspired by BVW's idea of testing phase relations via Fourier products". The introduction of [BVW] describes the same scheme: the window is about squared in each step, k grows by a constant factor, about log log n steps. The paper credits [BVW] only with the first quasipolynomial bound.

Old (end of the first paragraph of Section 1.3):
```latex
The present paper can be read without them.
```
New:
```latex
The present paper can be read without them. Both manuscripts build on the strategy of Burudgunte, Valiant and Wang \cite{BVW}: one starts with a single letter near the first difference of $x$ and $y$ and passes to statistics of more and more letters on larger and larger scales; one step about squares the scale and multiplies the number of letters by a bounded factor; and differences of phases are detected by products of a few Fourier sums.
```

**Issue 2 (cosmetic; notation).** Proof of Lemma 5.4(a), line 420: |u| is used for the Euclidean norm of u ∈ ℝ^m without saying so (|Ω| ≤ 2|u|+b needs m ≤ 4 and this norm).

Old:
```latex
(a) We have $|\sum_rt_r|\le b$ and $m\le4$, so $|\Omega|\le2|u|+b$ and
```
New:
```latex
(a) Let $|u|$ be the Euclidean norm of $u$. We have $|\sum_rt_r|\le b$ and $m\le4$, so $|\Omega|\le2|u|+b$ and
```

**Issue 3 (cosmetic; range of n).** Abstract, line 42. For n = 1 the right side is 0, but T(1) > 1 if q > 2/3 (one trace gives the letter with probability 1−q/2). 

Old:
```latex
We prove that $\log T(n)\le C(\log n)^{2.55}$ for every fixed $q\in(0,1)$, with a constant $C=C(q)$.
```
New:
```latex
We prove that $\log T(n)\le C(\log n)^{2.55}$ for every fixed $q\in(0,1)$ and all $n\ge2$, with a constant $C=C(q)$.
```

**Issue 4 (minor; credit, sheet).** `problem.tex`, "Credits" of the new subsection, line 188: the same omission as in issue 1.

Old:
```latex
The induction, the contour integral and the transfer to traces are from \cite{UB2}.
```
New:
```latex
The strategy is due to \cite{BVW}: statistics of more and more letters on larger and larger scales, and products of a few Fourier sums that detect differences of phases. The form of the induction used here, the contour integral and the transfer to traces are from \cite{UB2}.
```

**Issue 5 (cosmetic; sheet).** `problem.tex`, idea of the proof, lines 164–166. The Fourier sums F and G are not taken in a window of length 1/S. In the proof the Gaussian window has the length K√E/S′ with the next scale S′; a window of length 1/S would not contain the information that is needed at the scale S′. Only the signal at the scale S sees about 1/S letters.

Old:
```latex
One looks at such a
statistic through a window of length about $1/S$ behind the place $d$. Let $F(t)$ and $G(t)$ be its Fourier sums for $x$ and for $y$. The \emph{signal} is the
size of the generating function of the difference at a point close to $1$.
```
New:
```latex
The \emph{signal} of such a statistic at the scale $S$ is the size of the generating function of the difference at a point whose distance from $1$ is of the
order $S$; it sees about $1/S$ letters behind the place $d$. Let $F(t)$ and $G(t)$ be the Fourier sums of the statistic for $x$ and for $y$ in a much longer
Gaussian window, which is adapted to the next scale.
```

**Issue 6 (cosmetic; sheet).** (a) `problem.tex`, "The end", lines 176–177. On the right side of the strip [UB2] also has points inside the disc; the difference is that only the bound |u| ≤ 1 is used there.

Old:
```latex
In \cite{UB2} one goes to the boundary of the
disc $|u|\le1$ and counts the places of the letters. We stop strictly inside this disc.
```
New:
```latex
In \cite{UB2} only the bound $|u|\le1$ is used
at this point, and the places of the letters are counted. We move a little further into this disc, so that $1-|u|$ is bounded from below.
```
(b) `problem.tex`, line 316; the phase test is from [UB1] and is proved in the paper, too.

Old:
```latex
with proofs of all parts of \cite{UB2} that are used, so it does not depend on an unrefereed manuscript.
```
New:
```latex
with proofs of all parts of \cite{UB1} and \cite{UB2} that are used, so it does not depend on these unrefereed manuscripts.
```

**Issue 7 (cosmetic; wording).** Section 1.4, line 101. The product is not a sum with at most 4k terms; it is a weighted sum over families of at most 4k places.

Old:
```latex
It is a sum over at most $4k$ places.
```
New:
```latex
It is a weighted sum over families of at most $4k$ places.
```


## 3. Section 2 (Lemma 2.1, transfer), derived again: VALID

- (2.2): the mean over the traces gives p^k ∏(q+pu_r)^{gap−1}; the formula is a polynomial identity in u ∈ ℂ^k. Right.
- (2.3), (2.4): p²|w+1|²−|pw−(1+q)|² = 4p Re w − 4q (recomputed). For Re w ≥ 2q/p the bracket is at least 2p Re w, so 1−|u|² ≥ (1−|Z|²)/(2p). Right for every p ∈ (0,1); this is the place where p^{−k} is cancelled.
- (2.5): |w_r(v)+1| = |w_r+1+vξ_r| ≤ (1+|v|)|w_r+1|. Right.
- Step 4: left side with 1+Re v = ½: 4^k(1+|v|)^{2k}e^{W′}; right side Re w_r(R) ≥ Rκ = 2q/p for all r at the same time, since ξ_r ≥ κ. Right.
- Step 5: |2+v|² ≥ |v|²+2 needs Re v ≥ −½ only. Weights 2R/(2R+1) and 1/(2R+1). 4^{−k}e^{−a} ≤ 8^k e^{W′}ε^{1/(2R+1)}, 4·8 = 32, log 32 = 3.466. 3.5·4 = 14. a+W ≥ 0 is needed and proved. Right.
- Extreme q: q → 0 gives R → 0 (all weight on the trace side); q → 1 gives R of order 1/(pκ). Nothing degenerates; k ≤ n is assumed and is verified in 6.3.
- Test (`a_transfer.py`): 1031 random cases, n ≤ 7, k ≤ 4, q from 1e-9 to 0.9999, points Z* close to 1, close to the circle and inside; all means computed by enumeration. (2.2) holds up to rounding; both bounds of Step 4 and the inequality before the last one hold (largest quotient left/right 0.52).

## 4. Sections 3 and 4 (Lemmas 3.1, 3.2, 4.1), derived again: VALID

**Lemma 3.1.** The three ranges v < −r/2, |v| ≤ r/2, v ≥ r/2, the Poisson formula with period 2r and the integral (4/π)arctan τ recomputed. Right.

**Lemma 3.2** (constants checked by the integrator only until now): 2∫m_r = 0.715537 at r = 2.12 and larger for smaller r; tail 0.0025466; 0.7155−0.0052 = 0.7103; R ≤ 2.82254; M ≥ 0.461540 (M is even and decreasing in |θ|). (3.2): the difference is R(1−g/c)+g(1−R/c), right; the case g > c needs c > R. The quadratic polynomial is right, its minimum is 1.006293 at R = 2.5994. λ < 0: the pair is reversed. (i) and (ii) hold at points, not only almost everywhere, because the pair and λ are found by a mean value argument and by contradiction. The value ∞ of g is excluded at all points that are used.

**Lemma 4.1.** Every product that is used is balanced: i = 1 < L (2 factors), 1 < i < L (4), i = L > 1 (3), i = L = 1 (1 factor, |λ| ≤ b), |P_{j,i}|² (4), |F_j(t)|² (2). (4.5) in the four cases: 4εe^{RE}, 16εe^{2RE}, 8εe^{(R+g(λ))E}, 2εe^{g(λ)E}, all at most ξ. |z_{i−1}|² ≥ 1−ξ > ¾. Step 4: 2e^{0.01E} ≤ 64L ≤ 64e^{0.001E} is false, since 90 > log 32. The case λ = 0 (L = 1) is included. b ≤ 1 is not used.

**Best number of the method.** With one R for all λ, θ = 2 and without the small losses, the number 5.79 could be lowered to 5.714 (at |λ| ≤ 2.12, the choice of the paper), exponent log_2 = 2.5145. So 5.79 is close to what Lemma 3.2 can give; this agrees with Section 8.1.

## 5. Section 5 (one step), derived again: VALID

- Constants: δ_0 = 0.001997, C_4 = 20258.6, K ≥ 5547, β ≤ 5.7e-8, η_0 ≤ 6.3e-9, then C_0. No circle: β depends on K, η_0 on β and K, C_0 on all of them. (5.6): log(1+σ) ≤ C+½log E+log(1/S′), and (4k)^{4k} costs at most 8k log(2k).
- Lemma 5.2: W(l)·E e^{Vl} = 1; tilting gives the normal law with mean l/σ²; both exponents are at least 3.125E (since sσ ≥ 50000√E). Jensen: the Cauchy density wrapped with period 2π is the Poisson kernel of e^{−s_1+iω}. Right.
- Lemma 5.3: 2.002/0.9999 = 2.00221 < 2.0023; s_1 ≤ 4.0004; 2.2·4.001 = 8.81 < 9. Conjugation changes t to −t and the parameters to their conjugates, for real letters. The evaluation at a word is multiplicative, so (4.2) is Δ[Π]. Right.
- **Lemma 5.4.** (a) |Ω| ≤ 2|u|+b with the Euclidean norm; (1+e)4ρ² = 1−δ_0/2; ½C_4σ²b² ≤ 0.001E; Gaussian integral c_1^{−m/2} ≤ (2/c_1)²; outside 𝓑: c_1K²/1024 ≥ 30. (b) For fixed u_1,…,u_{m−1} only the last line is bent; dv_m = i(1+iρ sgn Ω)du_m; the integrand is entire, and since ρ < 1 the horizontal segments vanish; Abel summation gives −s′+iΩ and ζ_r. (c) |Ω| = (s′−b)/ρ ≤ 2.002s′; 3·251+3/16 < 754. Right, also for another order of the t_r.
- **5.5 and (5.11).** Coincidences are part of the type; X_i² = X_i; (weight)^{length} is distributed to the crossed gaps; every gap is crossed, since the graph is connected. If j_r = j_{r+1}, the factor ζ_r^0 = 1 and there is no link. Terms with i_v < d vanish after Δ. Right.
- Lemma 5.5: det B ≠ 0, so there is a system of different edges; links: a(ζ_r) = rb ≥ b. Right.
- 5.6: e^{(0.003−5.84)E}+e^{−28.998E} < e^{−5.8E}. The loss 0.04E is a convenient choice; 0.004E would be enough.
- Test (`b_contour_merge.py`): (5.10) and (5.11) for random words, random parameters and frequencies, n ≤ 6, k ≤ 3, m ≤ 3, with all coincidences (up to 139 types) and quadrature in u: both sides agree up to 1e-10 or better in all 21 cases; Lemma 5.5 holds, with equality for m = 1 and for (k, m) = (1, 2).

## 6. Section 6 (induction) and Section 7, derived again: VALID

- Lemma 6.1: τ_{3000} ≤ η^{3000}4^{3005}𝒴^{2−3} ≤ 1; then exponents 2^i−1; 2^{N−3000} ≥ 8𝒴; ℓ(𝒴−1) = log n. Right. Checked in logarithms for 90 pairs (n, q), log n from log 2 to 1e40, q from e^{−1e9} to e^{−1e-12}.
- Lemma 6.2: the heights do not see the signals, so C_5 is chosen last; j(4/5.84)^{j−1} and (2/5.84)^{j−1} are bounded. The first signal is at least 1−1/(e⁴−1) = 0.981. Right.
- Lemma 6.3: C_1²S_{j−1}min{1, DS_{j−1}} = C_1²S_j/ϑ ≤ a/(3γ); N_j ≤ (4^j−1)/3; Cauchy–Schwarz with D′ ≤ D; 0.8647/9 = 0.0961 > 0.09. Right.
- 6.4: F(Z*) = z_0^d 𝒮_f(s,ω) with sd ≤ 1; W ≤ C4^N A_0; q/κ ≤ C𝒴^α also for q < 1/n. Right.
- **The exponent.** 2·2.895 = 5.79 (Lemma 3.2), +0.01 (Lemma 4.1), +0.04 (contour) = 5.84 per step. N = log_2 𝒴+O(1) steps: E_N ≤ C A_0𝒴^{2.545969}. The strip costs 𝒴^{0.001}/p. A_0 ≤ ℓ(1+log 𝒴) and ℓ𝒴 ≤ 4 log n give (C/p)(log n)𝒴^{1.546969}(1+log 𝒴) ≤ (C/p)(log n)𝒴^{1.55}. So 1.55 and 2.55 are confirmed.
- Section 7: Hoeffding with ε/2, fewer than 2^n sets, strict inequality in Theorem 1.2: right. Last term ≤ C log n ≤ CΓ.

## 7. Literature (Section 1.3 and the sentences "what is new"), compared with the sources

- **[UB2]**: TeX sources from the public repository of the manuscript; md5 of `multiscale.tex`, `contour.tex`, `separation.tex` as in STATUS.md. I compiled them for the numbers. All references are right: Section 2.3, Proposition 3.1 (7.98; 4k ≤ D), (3.5)–(3.10), Lemma 3.2, Lemmas 3.3–3.5 (7.94 = 5.50+2.44; only positivity is used), (3.19)–(3.27), Lemma 3.6 with (3.28), Sections 4.1–4.4, (4.9), Lemma 4.1, (4.14). The bound there contains (n/p)^k, i.e. the term k log(n/p). Theorem 1.1 there has the factor (1+log 𝒳)^6 and rational p.
- **[UB1]**: read in the public PDF. "Weighted phase step": witness, pairs, normalization by max(|F|,|G|), quadratic minimization, products of 2, 3 or 4 factors, e^{−6B}; next step 8B. End of the proof: geometric sums only for the gaps that are fixed to be 1, at most n choices for each other gap (factor n^A). So both sentences "new as far as we know" are right and fair to [UB1], [UB2]. What is missing is [BVW] (issue 1).
- **[BVW]** (arXiv v1, still the only version there): Theorem 43 and the outline of the induction read. **[QLB]**, Theorem 1.1, read in the source: every fixed q and every fixed success probability. **[NP17]**: the quotation is exact. **[CDLSS]**, Theorem 6, and **[CDLS]**, Fact 20: this is (2.2) in another normalization. **[FL]**: Theorem 1, Corollary 4, Section 1.4 say what is quoted. **[N203]**, Section 3, part (3) of the theorem on small p: the remark in question (3) follows, κ(n) ≤ C′n^{α/(1+α)}(log 2n)^{…}.
- Not opened: both papers of Chase, [DOS19] (abstract only), [Hoe63].
- Search on 29 December 2026 (arXiv listing on trace reconstruction, four web searches, list of the 795 texts in the repository of [UB1], [UB2]): no better upper bound than (log n)³ and no paper that contains the combination. A later manuscript of [BVW], dated 2 November 2026, is cited on a public formalization page (its main theorem has the number 44 and the same form); I could not open it.

## 8. Sheet and form

Sheet: the theorem, the head lines, the display in "What remains open" and the sentence in (c) agree with the paper. "Before, this was known with 𝒳²" is right. The limits and the remark on the decoder are right. The remarks on the deck problem do not contradict the new bound (it gives κ(n) ≤ C√n (log n)^{1.275} only). Issues 4–6. The line "draft, paper audit pending" has to be updated by the merger.

Form: 14 pages, no warnings, the text of `main.pdf` is that of `main.tex`; first page, pdfauthor and acknowledgments as prescribed; no company or product name elsewhere, no e-mail address; 13 references, all cited. With all fixes the paper has 14 pages and the sheet 12, without undefined references or overfull boxes (local copies). `code/constants.py` and `code/phase_test_on_words.py` give the stored outputs.

## 9. Own programs (`EX/n203_paper_audit2_code/`; evidence only)

| File | Content | Result |
|---|---|---|
| `a_transfer.py` | Lemma 2.1 with exact means, 1031 cases | no violation; quotient left/right ≤ 0.52 before the last step |
| `b_contour_merge.py` | (5.10), (5.11), Lemma 5.5, m ≤ 3, all coincidences | 21 cases, agreement up to 1e-10 or better |
| `c_numbers.py` | all constants with 50 digits; recursion of Section 6 | all inequalities hold; sup 𝒴^{−0.003}(1+log 𝒴) = 123 |
| `d_witness.py` | cheapest pair (g,h) without a witness | 1.0072 > 1.002 at θ = 2.0023; with R(|λ|): 5.48 in place of 5.71 |
| `e_pairs.py` | Theorem 1.2 for all pairs, n ≤ 10, six values of q | log(1/gap) ≤ 0.59·p^{−1}(log n)𝒳^{1.55}; largest quotient at n = 2, q = 0.5; at most 0.40 for n ≥ 4 |

## 10. Optional improvements (not conditions)

1. Lemma 4.1: the hypothesis b ≤ 1 is not used. One can write "$b>0$" there, and in the proof of Lemma 5.3 "with $b/s_1$ in place of $b$. This is allowed, since $s_1\le4.001$ and $\log(1+2.2\frac{s_1}b)\le\log(3.2+\frac9b)\le0.001E$".
2. Section 8.1: numerically, a number R that depends on |λ| gives about 5.48 in place of 5.71 (limit of the present choice), hence the exponent log_2 5.48 = 2.454 (own program, not a proof). The sentence could say "about $2.46$ (numerically)".
3. (1.1): [QLB] has the lower bound for every fixed δ ∈ (0,1), so "δ < ½" is not needed; the sheet already says so.
4. Section 5.5: after "with $j_r<j_{r+1}$" add "(if $j_r=j_{r+1}$, then the factor in \eqref{eq:gauss} is $\zeta_r^0=1$)".
5. Entries [QLB], [UB1], [UB2]: "without named human authors" is true; the title pages name an organization as author. If the rules of the project permit it: "the author line names an organization and no person".
