Curated by Paata Ivanisvili

# Paper audit 2: `paper/zygmund-dust-sets` (problem N133)

*Audited file:* `main.tex`, md5 94af66c5b6d07a62de2f2150691ac8c2 (535 lines, 11 pages, 5 references), the same at the start and at the end of the audit. 22 December 2026, 13:37–13:59 PT.
*Independence:* I read `STATUS.md` (written before the audits), the sources named below and nothing of audit 1. I did not take part in the work on the target.

## Verdict: ACCEPT WITH FIXES

0 FATAL, 0 MAJOR, 8 MINOR. All statements are true as stated, and all proofs are complete and correct. The fixes are in `code_audit2/fixes.diff` (`patch -p1` in the folder of the paper; tested: 11 pages, no warning, no overfull or underfull box). No fix changes a statement or a step of a proof.

## The statements that only the writer had checked

| Statement | Result of the line-by-line check |
|---|---|
| Lemma 2.3, new short proof | **proof complete and correct** |
| Theorem 1 (a) without the factor \|I\|/\|E\|, also for ratios 2 to 7 | **proof complete and correct** |
| Theorem 1 (b) without the term Σ1/Q_j | **proof complete and correct** |
| Theorem 1 (c) | **proof complete and correct** |
| The form (1.6) with 1/\|I\| and Σρ_j/μ_j | **proof complete and correct** |
| Corollary 2 for every placement, without \|I\|/\|E\| | **proof complete and correct** |
| Corollary 3 and the example after it | **proof complete and correct** |
| Section 1.4 (dyadic sets, mean hole size, approximation) | **complete and correct** |

## What I checked, in the order of the paper

**Lemma 2.1.** The number of eigenvalues below −|F′|/2 is smaller than 4R/|F′| < n+1, so dim V ≤ n. Correct, also if L²_Λ has dimension at most n.

**Lemma 2.3 (new).**
- |F′| ≥ ¾ℓ > ½ℓ > 4R/(n+1), so Lemma 2.1 applies, and 2(n+1)/|F′| ≤ 4(n+1)/ℓ.
- 1 − z̄_i z has the modulus |z − z_i| on |z| = 1 and the leading coefficient −z̄_i. So |γ̃| = |γ|∏max(1,|z_i|), and 1 ≤ max|p| ≤ 2^m|γ̃| because the mean of |p|² is 1. The norm of g is kept, since the multiplier on the frequency λ only changes its phase.
- The zeros of q are z_i or 1/z̄_i, all in the closed disc. With T the shift, q(T) = T^m∏(1 − w_iT^{−1}); this is the reason for u_l = Σb_s v_{l−m−s}. Fix 5 adds it to the text. |b_s| ≤ C(s+m−1, s) ≤ 2^{s+m}.
- For l = 2n the indices of v run from 2n−m down to −m. Those from −m to −1 involve only u_0, …, u_{m−1}, and m ≤ n. The case m = 0 is included.
- x + kt ∈ [ℓ/2, ℓ] for 0 ≤ k ≤ n, because 2nt = ℓ/2 and nt = ℓ/4. 1/ℓ ≤ n because n > 8/ℓ − 1. The costs of the steps are geometric. Correct.

**Lemma 2.4.** Fubini gives the sum of 1/l over s/τ ≤ l ≤ 2s/τ, which is at most 1 + log 2. Correct.

**Lemma 3.1.** Σ|h_l|² ≤ 2S; |U| ≥ 1/(2n+1); the exponent 2N−1 and C₀ = 64e/π are right. **Lemma 3.2.** Points of ∂G lie in F; the bound does not depend on t (nor on the choice of the vector a, so no measurability of a is needed); the set {(x,t): x ∈ A_t} is measurable; N and w are used as real numbers (fix 6).

**Section 4.1 and 4.2.** (4.2), α = 26/(3Q) and (P1)–(P4) are correct. The proof never uses that the cells of level j+1 are contained in cells of level j. So for I = 𝕋 the divisions may start at different points (fix 2).

**Lemma 4.1.** The induction runs from the last block to the first one, and (i) for the block b uses only (ii) for the block b+1. A cell that meets a coarser hole and is not contained in it contains an end point of it. Factors: 1 + 2γ/Q = 7/2, 13/8, 33/32; N(i)e_b/μ_h ≤ 2.052, 1.9375, 1.047 (heavy) and ≤ 2.1 (light); 2.1·25/24 = 2.1875 ≤ 5/2 and 1.05·2.1 = 2.205 ≤ 4; 64/31 ≤ 2.1. Correct.

**Section 4.4, Lemma 4.2.** No hole is joined with two others (½e_b + ⅓e_b < e_b). On a path the block numbers increase strictly; so T_{b+1}(Y) is T_b(Y) together with the T_b(H), H in the block b with parent Y. A hole within distance r_b of Y that is not contained in Y meets one of at most four adjacent intervals of length r_b. Contraction: 82.4 ≤ 640 (heavy, case (a)); 1/12 + 1/2 ≤ 5/8 (light); 5/8 and 8/Q ≤ α (heavy, (b) and (c)). In (iii): δ_{B+1}/d₁ ≤ 0.168, 5/12, 1.339 ≤ 27/20; for |I| = d₁ or 2d₁ in case (c) the free interval ¼d₁ − d₁/90 ≥ d₁/5. Correct.

**Lemma 5.1.** (i) There are at most N(i) sets Y, and γ/20 ≤ 1/5. (ii) 3/5 + 5/16 < 1; the constant depends only on M. (iii) The exceptional set has measure at most (0.109 + 0.261)μ_i = 0.370μ_i in case (b), 0.068μ_i in case (c) and 0.0014μ_i in case (a); allowed are 0.4μ_i. For light blocks the count by n_b|T_b(Y)| is correct. **(5.1)** is correct.

**Lemma 5.2.** W lies in an arc of length less than 1, so it can be lifted to the line together with the progression; x + lt ∈ W is meant on the line, and the induction along the chain is correct there. C₁ depends on M and Q only, so the choice θ₀ < 1/C₁ is not circular (c₀ = 10⁻⁷ does not depend on θ₀). In case (a) at most 21 intervals of length at most 0.003r_b with gaps of at most 10⁻⁴r_b are met. n_b ≤ ν_b ≤ 5X. Correct.

**Section 5.2.** (5.5) with the factor α·8/3 for the finer blocks; the levels g_b, …, i_b lie in the blocks b, b+1, b+2; every level is counted at most three times; at most two blocks have g_b = 0. Correct. **Section 5.3.** μ_{j−1} − μ_j ≤ 7.35ρ_jμ_{j−1}; both cases for the single log X are correct.

**Corollary 2.** Correct for real K ≥ 1. For n + 1 < 1/c₀ the bound (1.3) is used. The published bound of [Ko, Lemma 1] with its logarithm is sufficient as well, because log(2Kn) is on the right-hand side; then the corollary does not depend on the unpublished source [N133] (fix 8).

**Corollary 3.** (6.1): 1 − ρ(1+2γ/Q) ≥ 0.9746 and 31/64; the quotients are 2.09 ≤ 5/2 and 2.17 ≤ 4. A cell that does not meet the remaining coarser holes does not meet the deleted ones either, so its hole is not deleted. An arc of length q contains at least q/d_j − 2 cells, and 1 − 2γ/Q ≥ 3/8. Correct. The example and the remark in brackets after it are correct.

**Section 1.4.** A union E ≠ ∅ of dyadic intervals is dust with ratios 2 and ρ_j = ½ (at most one half of a cell that meets E does not meet E). The sum telescopes. The approximation of a measurable set works because C(E_k,Λ) is used with a bound that depends only on |E_k| and R. Correct.

## Sources

- *[Na]*, compared with the text: normalised measure; Theorem 1.4 with 16e/π and the exponent n−1; Theorem 3.6; the remark on arcs after it; the theorem of Zygmund in §3.4 under the condition R(Λ) < ∞; §4.3 on Mandelbrojt's theorem. All as quoted.
- *[Ko, Lemma 1]*, compared with the journal version: the constant is (CN/|E|)^{−(CN/|E|)²}, for real frequencies, with a sketch of the proof; N ≤ CR for integers. The sentence in Section 1.1 is right.
- *[Iv]*, version 1.4: Corollaries 4.3 and 5.9, Remarks 4.4 and 5.10 (3), Proposition 6.2 and Problem 8.4 have these numbers and say what is quoted.
- *[N133]*: (1.3), (1.4), the weaker theorem on dust and the small periodic holes are on the sheet, with proofs or with references to them. The description "additional factors |I|/|E| in the hypotheses and in the bound" is right.
- *[Zy]*: Ann. Soc. Polon. Math. 21 (1948), 52–69 (MR0026685); volume and pages checked. *[Ko]*: data as in Crossref.

*Novelty.* 15 arXiv queries (among them control queries with known papers) and two web searches on 22 December 2026: nothing on sets with holes at many scales for Zygmund spectra. The nearest recent paper is arXiv:2603.21950 (thick sets on the line, spectra near a lacunary sequence; no dependence on the measure). An automatic summary of one search says that Nazarov used "a Cantor-type construction using many scales"; there is no such construction in his paper.

## Programs (`code_audit2/`, written for this audit)

- `constants.py`: all numerical inequalities of Sections 4 to 6 from the table (4.1) in exact fractions: 1885 checks, no failure.
- `dust_sets.py`: random and adversarial dust sets, built from the definitions in exact arithmetic (blocks, clusters, trees, sets E_b, chains along progressions). Tested: (P1)–(P4), Lemmas 4.1, 4.2, 5.1, (5.1), (5.6), (5.7), the chain argument of Lemma 5.2 and the factor 8 of Section 5.3. 1200 sets (213, 511 and 476 in the cases (a), (b), (c); 280 with light blocks; up to 7 blocks), about 1.1 million single checks, no failure. Attained or nearly attained: the numbers of holes in Lemma 4.1, δ_b = ηr_b, the bound for |𝒟_b ∩ W|.
- `covering.py`: the coverings of the optional remark, exact.
- `lemmas_numeric.py`: every step of the new proof of Lemma 2.3 for 400 polynomials (also with all zeros on the circle, with small or large coefficients, and of degree 0); Lemma 2.4; Lemma 3.1 for the worst sequence u (largest quotient 0.011); log C(E,S_p) for B₂ sets on dust sets with up to 35148 arcs. No failure.

## Optional remark on Section 1.4 (`code_audit2/optional.diff`, to be applied after `fixes.diff`; needs a second reader)

The last sentence of Section 1.4 says that (1.5) is not known for all dust with ρ_j ≤ ½ and arbitrary ratios. This is right, but the question is as hard as the main one, already for two scales with ratio 2:

*Every nonempty union E of cells [k/N,(k+1)/N) is dust in 𝕋 with d₁ = 1/N, d₂ = 1/(2N), ρ₁ = ρ₂ = ½. So (1.5) for all dust with ρ_j ≤ ½ would give log C(E,Λ) ≤ C(R/|E|)log(2R/|E|) for all measurable sets.*

*Proof.* In a cell [a,a+d₁) that does not belong to E take the hole [a+¼d₁, a+¾d₁) of level 1 (length ρ₁d₁). The two cells of level 2 in it are [a,a+½d₁) and [a+½d₁,a+d₁); take in them the holes [a,a+¼d₁) and [a+¾d₁,a+d₁) (length ¼d₁ = ρ₂d₂). These three holes cover the cell. In the cells of E take no hole. Here Σρ_j = 1, so (1.5) is the stated bound, since log(2R/|E|) ≥ log 2. The approximation is the one in Section 1.4. ∎

So some separation of the scales, or a smaller bound for the holes, cannot be avoided without progress on the main question. The same happens with three scales for the ratio 2 and ρ_j = ⅓, and for the ratio 3 and ρ_j = ½ (`covering.py` contains the holes and checks them exactly); so in case (c) a ratio of at least 4 is necessary in this sense. The remark changes no theorem. It is not among the fixes.

## Fixes (all MINOR)

1. Abstract, last lines: "does not depend on …, on … **or** on the density" (after a negation).
2. Section 1.2: for I = 𝕋 the division into cells is not unique; one sentence says that any division can be taken for every j.
3. Section 1.2: "The results are new as far as we can tell." (house style)
4. Section 1.4: "differences **from** Theorem 1".
5. Lemma 2.3: the reason for the inversion formula, q(z) = z^m∏(1 − w_i/z).
6. Lemma 3.2: N and w are real numbers (in Section 5 they are not integers).
7. Lemma 4.2 (iii): "There remains case (c) with B heavy and |I| ≤ 2d₁." instead of "It remains the case that …".
8. Corollary 2, small n: one sentence that [Ko, Lemma 1] is sufficient.

*House style:* author line, pdfauthor, the Acknowledgments sentence and the title data are as required; no claim beyond the theorems; the abstract and Section 1.4 say that the bound for general sets is not improved; no internal jargon.

*`STATUS.md`:* the list of outdated sentences in `paper/zygmund-exponent` is correct; I did not change that folder.
