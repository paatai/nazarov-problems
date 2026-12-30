Curated by Paata Ivanisvili

# Paper audit 1: paper/zygmund-union-lambda-q (N132)

**Verdict: ACCEPT WITH FIXES.** No fatal and no major issue; all theorems, propositions, lemmas and corollaries are true as printed, and their proofs are complete. The fixes concern five sentences outside the proofs and five cosmetic points.
main.tex read: md5 32913abdc4b984f9ae57b7ac7c8b85f4 (version 1.0, commit a5a157df3). Started 30 December 2026, 06:36 PST, finished 06:47 PST. The report of the other auditor was not opened.

## Working log (own derivations)

**Sections 1–2, first reading.** Checked by own derivation: B_2 = 𝒵_1; B_3 = B_2 with H = 0; B_h ⊂ B_4 for h ≥ 4 gives (i) with q = 8 (constant 24^{1/8}); proof of Corollary 1.5 (K = 2R+2T); formulas (2.1), (2.2); Lemma 2.3(a) (inclusion–exclusion: 1 ≥ Mτ − ½M²R/N ≥ 3/2, contradiction); Proposition 2.4 (formula for \hatϱ(r), #S ≤ L, (JR/N)^{1/2} ≤ η_0/4, J²η^{1/2} = η_0/4, order of the constants J, m → η_0 → η → τ, N_1 → L → N; η_0 is chosen before R enters: correct).

**Section 3, first reading.** Proposition 3.1: (F1)–(F3), XX* = N(D+W), (X*v)_k = N·conj w(k), κ ≥ 0 because tr W = 0, (3.2), κ³ ≤ tr W³ + R²/N, trace formula with v_q*v_p = Nρ(p,q), (3.4), Step 3 (both terms ½R²τ, three cyclic cases), Step 4 (x_i − y_i = k_{i+1} − k_i, multiplicity ≤ R, Cauchy–Schwarz gives R²Θ^{1/2}): all correct with the printed constants.
Lemma 3.2(a): Fourier coefficients of Φ, ∫Φ = Σρ_a, Θ = ∫G³, ‖G‖² ≤ R/N, ‖G‖_{q/2} ≤ C²+1 ≤ 2C², θ = q/(3(q−4)), 1−θ = 2(q−6)/(3(q−4)), final exponent (q−6)/(q−4): correct. Lemma 3.2(b): π without fixed points also when some x_i coincide; 4H ordered completions; correct.

**Quoted results, compared with the final texts in the repository.**
* [Iv4, Lemma 2.2, Lemma 2.1(b)] = our Lemma 2.1: hypotheses agree with m_0 = 0; [Iv4] gives the conclusion for m in (0,1), and m = 1 is trivial. Correct. (The proof in [Iv4] is by compactness; the explicit version is in [Iv2, Sections 2.2, 2.3]; this matters for the word "effective" in Remark 4.1, see the issues.)
* [Iv6, Proposition 5.1] = our Proposition 2.2: agrees; there η_0 = cm/128 with c depending on J, m only. Correct.
* [Iv7, Proposition 3.1, first statement]: the proof uses only that a difference has at most R representations in B. Correct. [Iv7, Lemma 4.1] and (4.1): agree, valid for all A, B in 𝒵_R. [Iv7, Theorem 1.1] is the case H = 0; [Iv7, Corollary 4.3] (Sidon sets): correct.
* [Iv6, Theorem 1.7] is Theorem 1.4 with D = 0 (there even without the condition Λ_j ∈ 𝒵_R); [Iv6, Corollary 1.3(a)] is the case of one-point sets C_α. Correct.
* [Iv2, Theorem 1] with J = 2: μ(E) > 1/2. Correct. [IvR, Theorem 1.1]: random sets, all exponents < 1. Correct. [IvR, Section 9.1]: the form of Bourgain's theorem (2 < q < 2/β, probability 1−η, n ≥ n_0, uniformly distributed sets with ⌊n^β⌋ elements) is exactly what Corollary 1.2 uses.

**Sections 4–7, first reading, own derivations.**
* Theorem 1.1: hereditary, disjoint after passing to subsets, A = Λ^{(i)}, i < j ≤ J, always has (i) or (ii); order η → τ → N_1 correct. F(m) := sup over μ(E) ≥ m is finite.
* Remark 4.1: from (4.1) one needs ‖g‖² ≤ m²/64, i.e. τ ≲ m⁶R^{−2}, i.e. ε ≲ m^{16}R^{−4}; N polynomial in C, R, H', 1/m with exponents depending on q. Correct as a statement on the hypothesis of Lemma 2.1.
* Remark 4.2: one term per block (A is a B_2-set), xyz ≤ (x²+y²+z²)/(3N) summed over ordered triples gives (H/N) tr W²; the notion "proper triangle" does not depend on the orientation (p and q are exchanged); 4H is correct.
* Corollary 1.2: a union of paths with 5 edges has a matching of 3 edges; P(6 given points) ≤ (k/n)⁶; union bound n^{6β−2} → 0. Correct.
* Section 5: all identities recomputed: v−u = (x, y, xy+x³); discriminant 4(c²−6y−9x²); Σ_{c in 𝒞} χ(c²−δ) = −(1+χ(−δ))/2 or N; Step 2 (z/x + x²/2 = (c²−(y/x)²)/6 and z = x(c+c')s − c'x² − 2x³ if c−c' = 6x); Step 3 (shift by c/6, constants 1/12, 1/6, 1/54, equation of degree 6, at most 3+3 solutions if θ = 0); Step 4 (0 ≤ ψ < 73p³ < 2⁷p³, 3·2⁷p³ < T); Step 5 (‖g‖² ≥ (1−1/N)²/32 ≥ 1/64 for N ≥ 5). Remark after the proof: multiplicities 2, 2, 1, 1, so K = 6 and 𝒵_6 are correct (not optimal).
* Section 6: density splitting, Hall's condition, |ĥ(k)|² ≤ o(k)·2τ, Σo(k) ≤ D, choice of ε_1 and N: correct. For D = 0 condition (a) forces 𝒫 = ∅.
* Corollaries 6.1, 6.2, iteration: correct. (Uniformity of 𝓜_{s+1}: C(E,Λ) decreases when E grows, so F(m) bounds all E with μ(E) ≥ m.)
* Section 7: Λ(4)-constant (1+R)^{1/4} correct; the three properties follow from Theorem 1.1 with J+1 sets, from Corollary 1.5, and from Lemma 2.1 + Remark 4.1 + Lemma 3.2(b).

**Own computer tests (programs in `n132_AUDIT_paper_lq_1_code/`).**
* `test_few.py`: 600 random pairs A, B in 𝒵_R (R ≤ 3, up to 8 elements each) with random orthonormal families (also with very uneven masses), τ = 0.02, 0.1, 0.3, 0.7: the inequality of Proposition 3.1, tr W³ ≤ 3R²τ + R²Θ^{1/2}, (3.4), (3.5), the multiplicity ≤ R in Step 4 (the value R occurs), and Lemma 3.2(b) with the exact H: no violation.
* `test_six.py`: Section 5 in exact integer arithmetic for p = 11, 13, 17, 19 and for two other choices of 𝒞: numbers of representations between N−1 and 2N, B_2-property of A and B, at most 30 ≤ 36 ordered representations as sums of three elements (p = 11, 13), max|ĝ| = 1/p, ‖g‖² between 0.099 and 0.121 (≥ 1/64), multiplicities in the remark after the proof ≤ 2.

## Table of statements

| Statement | Verdict | Remark |
|---|---|---|
| Theorem 1.1, (i) and (ii), all J | VALID | own derivation of every step |
| Corollary 1.2 | VALID | the sentence before it is inexact for small β (issue 2) |
| Proposition 1.3 | VALID | proof recomputed; exact test for p = 11, 13, 17, 19 |
| Theorem 1.4 | VALID | constants recomputed |
| Corollary 1.5 | VALID | |
| (2.1), (2.2), Lemma 2.1, Proposition 2.2, Lemma 2.3 | VALID | quotations compared with the sources; m = 1 in Lemma 2.1: issue 3 |
| Proposition 2.4 | VALID | order of the constants correct |
| Proposition 3.1 | VALID | |
| Lemma 3.2(a), (b) | VALID | |
| Remark 4.1 | VALID WITH FIX | "effective": issue 4 |
| Remark 4.2 | VALID | |
| Text after the proof of Proposition 1.3 | VALID WITH FIX | last sentence: issue 6 |
| Iteration in Section 6, Corollaries 6.1, 6.2 | VALID | |
| Section 7, three properties | VALID | third one: issue 8 (wording) |
| Sheet: Theorems D, E, item (xxviii), "What remains open", "What a counterexample must look like" (6), (8), (9), end of (xix) | VALID | agree with the paper; only the state of the audits has to be updated |
| Abstract, introduction | VALID WITH FIX | issues 1, 2, 5, 7 |

Formal points: author line and pdfauthor correct; the sentence in the acknowledgments is correct; no company names, no e-mail addresses; three runs of pdflatex give 9 pages without warnings, without undefined references and without overfull boxes. Quotations opened: [Iv2], [Iv4], [Iv5], [Iv6], [Iv7], [IvR] (final texts in the repository). Not opened: [Bo] (the form that is used is stated in [IvR, Section 9.1]), [Ha], [Mi], [Na], [Ru], [Zy].

## Issues (no fatal, no major; 5 minor, 5 cosmetic)

**1 (minor; Section 1.1, line 54).** The question of the source is only paraphrased, although the older papers quote it, and the original paper of Zygmund (cited in the final versions of [Iv6], [Iv7]) is missing. Replace "Zygmund \cite{Z} proved" by `Zygmund \cite{Z1,Z} proved`, and "he writes that it remains unclear whether there is such a bound if $\Lambda=\Lambda_1\cup\Lambda_2$ is a union of two sets of this kind." by
```latex
he writes that it remains unclear ``whether the estimate of the constant $C(E,\Lambda)$ depending only on the measure of $E$ is possible if $\Lambda$ is a union of two spectra, each of them satisfying (3.1)'', that is, if $\Lambda=\Lambda_1\cup\Lambda_2$ with $\Lambda_1,\Lambda_2\in\cZ_R$ for some $R$.
```
Bibliography: `\bibitem[Zy1]{Z1} A.~Zygmund, \emph{On a theorem of Hadamard}, Ann. Soc. Polon. Math. \textbf{21} (1948), 52--69.`, and the label of the book becomes `[Zy2]`.

**2 (minor; Section 1.2, line 75).** "The next example is not covered by the earlier results" is not correct for small β. For β < 1/5 the random set is, with probability tending to 1, a union of a bounded number of B_3-sets, so [Iv7, Theorem 1.1] applies. (Take the hypergraph on A_n whose edges are the supports of the equations between two sums of two or of three elements without common terms. A chain of t edges, each of which meets the union of the earlier ones and contains a new point, has the expected number O(n^{6β−1+(t−1)(5β−1)}) → 0 for large t. So the components have bounded size, and one colours the points of each component differently.) Replace the two sentences "The next example … \cite{Bo}." by
```latex
The next example uses Bourgain's theorem on random $\Lambda(q)$-sets \cite{Bo}. For $\beta$ close to $\frac13$ it is not covered by the earlier results.
```

**3 (cosmetic; proof of Lemma 2.1, line 139).** [Iv4, Lemma 2.2] gives the conclusion for m < 1 only. Add at the end of the proof:
```latex
For $m=1$ the claim is trivial, because $C(E,\Lambda)=1$ if $\mu(E)=1$.
```

**4 (minor; Remark 4.1, line 261).** "The proof is effective": the quoted proof of Lemma 2.1 in [Iv4] is by compactness, so explicit numbers in its hypothesis do not yet give an explicit F. Add at the end of the remark:
```latex
With the explicit form of Nazarov's reduction in \cite[Section~2.3]{L2}, in place of the compactness argument in \cite{L4}, one can then compute a function $F$; we do not do this.
```

**5 (cosmetic; Section 1.4, line 115).** For A in 𝒵_R the Fourier coefficients of Φ are sums of several of the weighted numbers r(a,a')². Replace "are the Fourier coefficients of a sum $\Phi$ of squares $|U_j|^2$ with $U_j\in L^2_A$" by
```latex
are the coefficients of the exponentials $e_{a-a'}$ in a sum $\Phi$ of squares $|U_j|^2$ with $U_j\in L^2_A$
```

**6 (minor; Section 5, line 318, last sentence).** "The proposition only shows that for q = 6 one has to use more than the arithmetic of the pair" contradicts the sentences before it: Theorem 1.4 does settle these pairs, by arithmetic properties of the pair. What is shown is that the main step fails if one uses only the listed properties of A and B and the orthonormality. Replace the sentence by
```latex
So the proposition is no evidence for a negative answer. It only shows that for $q=6$ the main step does not follow from the properties of the single sets $A$ and $B$ and the orthonormality of the $\gamma_l$; one has to use in addition that the $\gamma_l$ are small on $E$, or a property of the pair as in Theorem~\ref{thm:clusters}.
```

**7 (cosmetic; abstract, line 44).** The bound depends also on q. Replace "the bound depends on its $\Lambda(q)$-constant" by `the bound depends also on $q$ and on its $\Lambda(q)$-constant`.

**8 (cosmetic; Section 7, line 362).** Say to which family Lemma 2.1 is applied, and that m' is fixed. Replace "By Lemma~\ref{lem:red} there are families of $N\to\infty$ orthonormal functions $\gamma_l$ with spectrum in $\Lambda_1^{(n)}\cup\Lambda_2^{(n)}$, $n=n(N)$, and sets $E$ with $\mu(E)\ge m'>0$ and $\int_E\br\,d\mu\to0$." by
```latex
By Lemma~\ref{lem:red}, applied to the family of all subsets of the sets $\Lambda_1^{(n)}\cup\Lambda_2^{(n)}$, there are a number $m'>0$, families of $N\to\infty$ orthonormal functions $\gamma_l$ with spectrum in $\Lambda_1^{(n)}\cup\Lambda_2^{(n)}$, $n=n(N)$, and sets $E$ with $\mu(E)\ge m'$ and $\int_E\br\,d\mu\to0$.
```

**9 (cosmetic; Section 1.2, line 91).** After "the family of all sets $\Lambda$ in Theorem~\ref{thm:main}" add `, with fixed $J,R,H,q$ and $C$`.

**10 (minor, sheet, only the state of the checks).** When the paper is final: "This paper is a draft; its two audits are pending." (after Theorem D), "it has been checked by the writer of the eighth paper only, and the two audits of this paper are pending" (after Theorem E) and "draft, two paper audits pending" (list of papers) have to be updated. No mathematical change of the sheet is necessary.

## Optional improvements

**O1. A weaker condition than (i), with proof.** It is enough that Λ^{(j)} ∈ 𝒵_R and that |f|⁶, f ∈ L²_{Λ^{(j)}}, ‖f‖ ≤ 1, is uniformly integrable with a given modulus: (i') ‖f 1_S‖_{L⁶} ≤ ω(μ(S))‖f‖ for all f with spectrum in the set and all measurable S, where ω is bounded and ω(t) → 0 as t → 0. By Hölder's inequality (i) implies (i') with ω(t) = C t^{1/6−1/q}. *Proof that Θ → 0:* as in Lemma 3.2(a), ‖Φ1_S‖_{L³} ≤ Σ_j‖U_j1_S‖²_{L⁶} ≤ ω(μ(S))². Let δ > 0 and S = {|G| > δ}; then μ(S) ≤ R/(Nδ²) and ‖G‖_{L³} ≤ δ + ω(μ(S))² + μ(S)^{1/3}. Let first N → ∞ and then δ → 0. So Θ ≤ ‖G‖³_{L³} → 0 at a rate that depends only on R and ω. In the example of Section 5 exactly the uniform integrability fails.

**O2.** Proposition 3.1 and Proposition 2.4 give the bound for every hereditary subfamily of 𝒵_R for which sup Θ → 0 as N → ∞; (i) and (ii) are two cases. One sentence after Lemma 3.2 would say this.


*Note added 06:56 PST, after the report was finished and report 2 was read:* issue 2 of report 2 is right and was overlooked above. Remark 4.1 as printed does not say that A has the property (i) or (ii); without this hypothesis the smallness of Θ, and so the contradiction, is not justified. The merged text states the hypothesis. The other parts of this report are unchanged.
