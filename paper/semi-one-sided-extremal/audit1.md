Curated by Paata Ivanisvili

# Paper audit 1 — paper/semi-one-sided-extremal

Tuesday 22 December 2026, Pacific time. First version 13:50 PT, final version 14:05 PT.
Object: `main.tex` of 13:05 PT, md5 e5b3421d9b5d2718e24f0cbd5873a8e8 at the start (13:20 PT) and at the end (14:05 PT); 630 lines, 14 pages. All lines were read, including the bibliography.

**Verdict: ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 10.** All numbered statements are correct, and all proofs in the paper are complete. The ten points concern wording, one outdated lower bound, the description of one example, and a known
special case of inequality (1.3) that has to be credited (issue 10, the most important one). `code_audit1/fixes.diff` (md5 8b92536d992d49e68d43061f17335a14) contains all replacements: `patch -p1` inside the paper folder; tested on a copy, 14 pages, three runs, no
warnings, no over- or underfull boxes.

Two **optional additions** are prepared as separate diffs, with complete proofs. Neither may be used before its second check:
1. *Conjecture 1 for K = {k}, k ≤ 7, and all measures* (Section 5; the paper has k ≤ 2). Half a page; the second auditor can check it in the merge.
2. *The place for the theorem on Laguerre polynomials with gaps* (Section 4): the conjecture for all K and all point masses. Only if `targets/laguerre-gaps`, part A, passes both checks.

## 1. Statements and proofs, line by line

| Item | Verdict | What was checked in particular |
|---|---|---|
| Theorem A (quoted) | correct quotation | agrees with Proposition 8.1(c) of `paper/semi-one-sided`, version 4: range of ν, n ≥ 1, the constant 4 log C₁/((1−ν)ϑ) |
| Lemma 2.1 | proof complete and correct | sign conventions, Herglotz, the bound e^{2M} at \|z\| = ½ (P_z ≤ 3) |
| Lemma 2.2 (a)–(d) | proof complete and correct | D(K∪{0}) = D(K−1); telescoping sum in (d) |
| Lemma 2.3 (a)–(d) | proof complete and correct | both signs of ε in (b); (c) with \hatν(−q) = conj \hatν(q); (2.1) |
| Lemma 2.4 | proof complete and correct | (2.2), r = ¼ |
| Lemma 3.1, Theorem 1 | proof complete and correct | exponent 1−β−Aβ, the constant 4 log(√2c₀e^B)/(β(1−β−Aβ)), and 48 log(4√2) = 83.18 for the conjecture |
| (1.3) and its cases of equality | correct | \|a₀\| = 1 is treated separately |
| Theorem 2 (a), (b), (c) | proof complete and correct | in (b) the cross term 4Re(d₁∫ζdμ) = −2\|d₁\|²; in (c) the averaging over the d-th roots of unity |
| Theorem 3(a) | proof complete and correct | see 2.1 |
| Theorem 3(b) | proof complete and correct | degree and multiplicities of the zeros of V²−\|v\|²; v ≠ 1 |
| Theorem 3(c) | proof complete and correct | see 2.2 |
| Corollary 1.1 (a), (b) | proof complete and correct | the elementary fact; θ∘c with a possibly negative difference; β = 1/(4C) |
| (G1)–(G3), Lemmas 6.1, 6.2 | proof complete and correct | Q annihilates C_{a−1}; κ = 2^{s−1}e^{3M} |
| Theorem 4, Corollary 1.2 | proof complete and correct | see 2.4 |
| Theorem 5 | proof complete and correct | see 2.3 |
| Proposition 1.3, the example with 6 ± √2 | proof complete and correct | (8.1), Ψ₁(s) = (1+√(s−1))² |
| Proposition 1.4 (a)–(d) | correct | (a), (d) by hand and exactly; (b), (c) recomputed with own code from the text alone (`examples_check.py`) |

## 2. The points that STATUS.md asks to check first
1. *Theorem 3(a).* The compactness argument for the upper limit is right: λ_* ∈ 𝒫(M) because g is continuous, and the mean value theorem is applied for fixed λ′. For M = 0 all λ belong to 𝒫(0) and ∂_M g = 2. log g_K is
   locally Lipschitz, so the right derivative gives the integral. The maximum U_K(M) exists; this is part of (5.3).
2. *Theorem 3(c).* Φ_K(c(r)) ≤ Σr^{2q}|\hat v(q)|² holds in a full neighbourhood of r = 1 (for r > 1 the c(r) need not be moments of a measure, but Φ_K is defined and analytic there), with equality at r = 1. So the difference of
   two differentiable functions has a minimum there, and the derivatives agree. The comparison with J₀: ω is not integrable at 0, but (J_j−J₀)(ω−ω(κ)) ≥ 0 pointwise, J_jω is integrable and J₀ = 0 near 0; so the conclusion is right. The mean of J₀ is
   U(1−κ/π) = U−1.
3. *Theorem 5.* (7.3) includes the term from the derivative of the inner product; s_il = q_i(a)q_l(a) for l < i and s_ii = ½(q_i(a)²−1). The last zero argument is right (between the last zero and a′ the function |α_i| is differentiable). For
   {1,…,n−1,k}: (e^{−a}Q)′ = (1−a)L′²e^{−a}, and e^{−a}Q vanishes at 0 and at ∞.
4. *Theorem 4.* The factors: for i > R, j_{i−R} ≤ j_i − R, so x_{j_{i−R}} ≤ g_{j_i}, also if long clusters (indices in J) lie between; at most R factors E(x) ≤ e^{2M#W} remain, and the square root gives e^{RM#W}.
5. *Proposition 1.4(b), (c).* The text and the program agree. In (b) the text does not determine the points: see issue 9.
6. *Theorem A.* See the table.
7. *Credits.* The bibliographic data of the journal papers with a DOI agree with the Crossref records, and those of the preprints with arXiv (checked today). Two small points: Crossref dates [Ro] 1945 (volume 48 appeared in parts, 1943–45; 1943 is the usual citation), and its record of [MS] has no page numbers (259–275 is confirmed by the table of contents of the journal). The theorem of Rogosinski that is used is the classical inequality Σ_{i≤n}|a_i|² ≤ Σ_{i≤n}|A_i|² for f ≺ F; it applies because
   1/δ_μ = exp(H_μ−M) is subordinate to exp(2Mz/(1−z)). So this credit is right. A known special case of (1.3) is missing: issue 10.

## 3. Issues (all MINOR); exact old text and new text

1. **Abstract, "positive".** The functions cδ_μ with c > 0 have a positive value at 0; for all functions without zeros one needs complex constants.
   Old: `up to positive constant factors these are the analytic functions without zeros that are bounded by $1$ in the disc`
   New: `up to constant factors these are the analytic functions without zeros that are bounded by $1$ in the disc`
2. **Abstract, the exact formula.** The integral is over the masses t ≤ M, not over extremal measures.
   Old: `We express the largest cost among all measures of given mass exactly as an integral over extremal measures, which are sums of at most $\max K$ point masses.`
   New: `We express the largest cost among all measures of mass $M$ exactly by an integral over the masses $t\le M$, whose integrand depends only on the extremal measures of mass $t$, and we show that extremal measures are sums of at most $\max K$ point masses.`
3. **Section 1.1, lower bound for the constants.** "Larger than π" is true but outdated: `paper/distributional-uncertainty-tail` (final) proves C ≥ π² for exactly this question (its Corollary 4(iv), the sum A_f(a)+β_f(b); with the best Φ and Ψ this is
   the sum of the two integrals in Theorem 2.4).
   Old: `It is open; every such constant is larger than $\pi$ \cite[Proposition~1.1]{P}.`
   New: `It is open; every such constant is at least $\pi^2$ \cite[Corollary~4(iv)]{S}.` and a new item [S] in the bibliography.
4. **After Corollary 1.1.** Proposition 1.4 shows that the inequalities in part (a) fail for some measures; it says nothing on the inequality in (b).
   Old: `The corresponding inequalities for all measures are false; see Proposition~\ref{prop:fail}.`
   New: `For measures that are not extremal the inequalities in (a) can fail; see Proposition~\ref{prop:fail}.`
5. **Section 1.6, example (d).** The analogue of the first part of Proposition 1.3 (an implication) does not fail; it is Corollary 1.1(a). What fails is the analogue of its last sentence.
   Old: `Example (d) shows that the analogue of Proposition~\ref{prop:one} for sets with two elements fails.`
   New: `By the proof of Proposition~\ref{prop:one} the inequality in (d) holds for all $\mu\ne0$ if $K=\{1\}$ or $K=\{2\}$; the example shows that this is not so for all sets $K$ with two elements.`
6. **After Proposition 1.4.** The measure in (c) is not extremal either: its cost is 13.29, while three equal masses at the cube roots of 1 have the cost D(1.0275,4) = 16.24 for the same K (Theorem 2(c), d = 3). This makes the conclusion of the paragraph complete.
   Old: `In (a), (b) and (d) the measures are not extremal: in (a) and (b), …` New: `In all four examples the measures are not extremal: …; in (c), $\cost_\mu(K)<D(\mu(\T),4)$, and this value is attained by Theorem~\ref{thm:cases}(c) with $d=3$; …` (full text in `fixes.diff`)
7. **Section 1.7.** 2(∫|v|²dλ−‖v‖²) is the derivative of the square of the cost, not of the cost.
   Old: `For Theorem~\ref{thm:max} the cost is differentiated with respect to the measure; along a ray $M\lambda$ the derivative in $M$ is`
   New: `For Theorem~\ref{thm:max} the square of the cost is differentiated with respect to the measure; along a ray $M\lambda$ its derivative in $M$ is`
8. **Section 1.8, the Krzyż conjecture.** The paper says "was proved" of the entropy inequality, but the source is also an unrefereed preprint (as the bibliography says) that was not checked. Both preprints are now treated in the same way.
   Old: `Agler and McCarthy \cite{AM} reduced it to an entropy inequality, which was proved by Lei and Zhang \cite{LZ}, and to a statement on the number of atoms of extremal functions; a proof of this statement, and so of the conjecture, is contained in the unrefereed preprint \cite{Zh}, which we have not checked.`
   New: `Agler and McCarthy \cite{AM} reduced it to an entropy inequality and to a statement on the number of atoms of extremal functions. Proofs of the first and of the second statement, and so of the conjecture, are contained in the unrefereed preprints of Lei and Zhang \cite{LZ} and of Zhang \cite{Zh}, which we have not checked.`
9. **Section 8, data of example (b).** The equation 600t+0.35cot(t/2) = 2πj has more than one solution (for j = 7: t = 0.02336 and t = 0.04995), so the points are not determined by the text. The program takes 7 ≤ j ≤ 593 and the solution in the interval where the left side increases.
   Old: `these points are $e^{it_j}$ with $600t_j+0.35\cot\frac{t_j}2=2\pi j$, with $t_j/2\pi$ rounded to seven decimals.`
   New: `these points are $e^{it_j}$, $7\le j\le593$, where $t_j$ is the solution of $600t+0.35\cot\frac t2=2\pi j$ in the interval on which the left side increases, with $t_j/2\pi$ rounded to seven decimals.`
10. **A known special case of (1.3) (credit).** The paper calls (1.3) new and open for k ≥ 3. For log(1/|a₀|) ≤ 2/(k−1) the stronger inequality |a_k| ≤ 2|a₀|log(1/|a₀|) is Theorem 2 of D. L. Stupin (Tver 2010, arXiv:1104.3984); a version with a condition on |a₀| that is not explicit is due to
    R. Peretz (Complex Variables 17 (1992), 213–222; I know it only from the account in a later paper of Stupin). So Conjecture 1 is known for K = {k} and μ(𝕋) ≤ 2/(k−1). I opened Stupin's paper and checked the proof: the function F = exp(−t(1+z)/(1−z)) has 1+zF″/F′ = 1+2Σ_{j≥1}(1−jt)z^j; the k×k Toeplitz matrix
    with the entries 1−t|i−j| is positive semidefinite for (k−1)t ≤ 2, so the first k coefficients of F/F′(0) after the constant one are those of a convex univalent function, and Rogosinski's bound for functions subordinate to a convex one gives the claim. He also conjectures the inequality for all k if |a₀| ≥ e^{−2}.
    Old (Section 1.2): `We know of no implication between \eqref{eq:star} and the Krzy\.z conjecture.`
    New: the same sentence, followed by `For $k\ge2$ and $\log\frac1{|a_0|}\le\frac2{k-1}$ the stronger inequality $|a_k|\le2|a_0|\log\frac1{|a_0|}$ was proved by Stupin \cite{St}, and earlier by Peretz \cite{Pe} with a condition on $|a_0|$ that is not explicit. So Conjecture~\ref{conj} is known for $K=\{k\}$ if $\mu(\T)\le\frac2{k-1}$. In \cite{St} the stronger inequality is conjectured for all $k$ if $|a_0|\ge e^{-2}$.`
    Old (Section 9): `that is, for inequality \eqref{eq:star} with $k\ge3$, and for point masses and general sets $K$.`
    New: `that is, for inequality \eqref{eq:star}, where it is known for $k\le2$ and for $\log\frac1{|a_0|}\le\frac2{k-1}$, and for point masses and general sets $K$.` New items [Pe], [St] in the bibliography.

## 4. The place for the theorem on Laguerre polynomials with gaps (only if `targets/laguerre-gaps`, part A, passes both checks)

`code_audit1/optional_2_laguerre.diff` (md5 d718be5e0483e9299e2d6eea94f58838) contains everything; apply it after `fixes.diff` (tested, 19 pages, no warnings). The changes:

| Place | Change |
|---|---|
| Abstract | "for point masses if K = {1,…,n−1,k}" becomes "for all K if μ is a point mass; the last result follows from a sharp inequality for Laguerre polynomials with gaps" |
| Section 1.5, after Theorem 5 | new **Theorem 6**: (a) for a ≥ 0 and J ⊂ {0,…,k−1} the component r of L_k orthogonal to span{L_j : j ∈ J} satisfies r(a)² ≤ ⟨r,r⟩_a, strictly if a > 0 and J ≠ {0,…,k−1}; (b) Conjecture 1 for all K and all measures with equal masses at the solutions of ζ^d = w (d = 1: point masses, with the case of equality). Theorem 5 stays as it is; its case {1,…,n−1,k} has a short elementary proof |
| Section 1.7 | three sentences on the proof (duality, the index shift is a contraction, a function with nonnegative imaginary part) |
| Section 1.8 | credit: Nicholson and Watson §§13.73, 13.74 for the integral formula and its use, Gradshteyn–Ryzhik 6.669 for the product formula; Theorem 6 and Proposition 8.1 in the list of new results |
| New **Section 8** (3.6 pages) between "Point masses" and "One-element sets …" | complete proof: 8.1 reduction to the index shift (duality, Gram matrices), 8.2 two solutions of Laguerre's equation, 8.3 the function N and the modulus, 8.4 the imaginary part of N and the end |
| Section 9 (then 10) | "and for point masses and general sets K" becomes "and for sums of two point masses" |
| Bibliography | [GR], [Wa] |

I wrote the section from `constructor_A.md` of that folder (md5 b117950ad11ea557760e5fde55499992) and checked every step of the proof by hand while writing; I found no gap. The formulas as printed were tested with own code (`optional_check.py`, `.txt`). This does not replace the two checks of the target. Changes against the report: the asymptotic formula for
the integral 𝓘(s) at s = 0 is proved and not quoted; the letters are adapted to the paper; (b) for d > 1 is derived from d = 1 as in the proof of Theorem 2(c) (it is also Corollary 5 of `constructor_A2.md` there, for |w| = 1). The other results of `constructor_A2.md` are not used.

## 5. Optional addition 1: Conjecture 1 for K = {k}, k ≤ 7

This is Proposition A of my audit of `targets/semi-one-sided-5`, so far with one reader; STATUS.md lists it as left out for this reason. I found a shorter form of the proof that can be checked by hand: the positivity of the quadratic form now follows from one vector, y = (42, 33, 20, 10, 4, 1), and not from a matrix factorization.
`code_audit1/optional_1_small_k.diff` (md5 66b563e886098a313cce49533edb2618; after `fixes.diff`; 15 pages, no warnings) replaces the statement and the proof of Theorem 2(b) and adapts the abstract, Section 1.8, the remark at the end of Section 4 and Section 9.
*To check:* (i) m d_m = −2∫ζ̄^m W_m dμ, W_m = Σ_{i<m}(m−i)d_iζ^i, so ∫W_m conj(d_mζ^m)dμ = −(m/2)|d_m|²; (ii) the identity for k²Σ‖u_i‖²−‖W_k‖², coefficient by coefficient; (iii) the off-diagonal entries of Q are negative and Qy > 0 for the first k−1 entries of y, 2 ≤ k ≤ 7; (iv) Cauchy–Schwarz. `optional_small_k_check.py` checks (ii) and (iii)
in rational arithmetic and the inequalities for 4000 random measures. For k = 8 the form is not positive, and the proof ends there.
If both additions are used, take `optional_12_both.diff` (md5 6a7f1d47df1728a9e236721ab3552d49; after `fixes.diff`; 19 pages, no warnings) instead of the two single files; they change the same lines of the abstract and of the introduction.

## 6. Remarks without a change
- Section 1.6: "We do not know whether the hypothesis is satisfied for k ≥ 3" stays right with addition 1; the proof there does not use the points of the support.
- A proof of the Krzyż conjecture was also announced by S. Krushkal (arXiv:2003.14214, 2020). I do not think that the paper has to cite it, because nothing depends on the conjecture.
- `STATUS.md` has to be updated after the merge (numbers of statements do not change with `fixes.diff` and with addition 1; with addition 2, Sections 8 and 9 become 9 and 10).

## 7. Own checks (`code_audit1/`, one process)
- `checks.py`, `.txt`: random tests of the printed statements, with the minimizer computed from the constraints in (1.1): Lemma 2.2(b)–(d), Lemma 2.3(c), (1.4), (8.1), Theorem 2(a), (b), Theorem 4 with W and J, Lemmas 6.1, 6.2, (G3), Lemma 3.1, (7.2), (7.3). No violation; identities to 29 digits or more.
- `examples_check.py`, `.txt`: Proposition 1.4(b), (c) from the text alone, and the cost in issue 6.
- `optional_check.py`, `.txt` and `optional_small_k_check.py`, `.txt`: see Sections 4 and 5.
- `code/verify_examples.py` was run again: the output is the one in the folder. The estimate of issue 10 was tested for 1500 random measures.
- Literature search today (web, arXiv): one-element inequality, prediction with missing values, Laguerre sums with gaps. Only issue 10 was found.
- House style: author line, pdfauthor, the sentence in the Acknowledgments (once), no internal words, no names of project members. Correct.
