Curated by Paata Ivanisvili

# Paper audit 1: "Large spaces and the coefficient problem for uniformly convergent Fourier series"

Audited: `main.tex` md5 de680d32e9b07348304bdd64c14ab4c6 (draft 1, 17 pages), read completely. 22 December 2026, 03:22–03:42 PT.

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 4. All statements are correct as printed, and all proofs are complete.
Theorem 1 answers Nazarov's question on U(𝕋) as printed (Section 3 below). `code_audit1/fixes.diff` contains the four fixes; the patched file compiles without warnings (17 pages).

## 2. The proofs

I derived every line again. The column "checks before" repeats `STATUS.md`; the places with the fewest checks are in bold.

| Statement | Checks before | Proof complete and correct? | Remarks |
|---|---|---|---|
| Lemmas 2.1, 2.2 | – | yes | in 2.2 the vector (a_j) has norm at most 1, largeness is used after division by this norm |
| Lemma 2.3 | – | yes | Theorem 4 of [15] with parameter δ²/4 gives ‖f−G‖ ≤ δ/2; the norm there is the supremum over all S_(k,l), as in (1.3); Fejér means and real parts do not increase it |
| Theorem 1, Section 3 | twice | yes | the four comparisons that carry the proof are admissible: H_(k−1) ∈ 𝓗_k, H_k ∈ 𝓗_(k−1), H_k ± P ∈ 𝓗_k, tH₀ ∈ 𝓗₀. In (3.5) all terms with q cancel. All constants recomputed in exact arithmetic |
| Corollary 2 | twice | yes | |
| **Remark 3.1** | auditor only | **yes** | (a) both normalisations agree: μ(E)^(1/2)ψ_j restricted to E satisfies (1.2) in L²(μ_E), and its L¹(μ_E) norm is at least μ(E)^(−1/2)β ≥ β; F has to be multiplied by μ(E)^(−1/2) at the end. (b) Corollary 1 and Theorem 1 of [15] give exactly what is used |
| Remark 3.2 | one | yes | ‖F‖₂ ≥ 0.729 β⁻² for this family |
| **Lemma 4.1** | one | **yes** | the largest quotient in 4·10⁵ random triples is 1.92, the bound is 8 |
| **Theorem 3, every θ and exp(bδ^(−α))** | one | **yes** | order of the induction: (a) for k needs (c) for k−1; (b) for k needs (a) for l ≤ k; (c) for k needs (b) for one index i−1 < k or for k, and (a) for l ≤ k. No circle. x_j^(k−1) ≠ 0 by (c), so Lemma 4.1 applies. δ_k = c₁c₂β³(k+1)^(−3/2−2τ)/51200 is right |
| Corollary 4 | short | yes | exponent t = 2/p |
| **Proposition 4.2** | one | **yes** | (i)⇒(ii): support functions of convex sets. "One block": the first inequality of (3.5) uses only the two maximum properties, not that L is a seminorm; 8·40β⁻²+2 ≤ 400β⁻²; μ(T∖D) ≤ 16n/Λ² = β²/4; 3/(32√n) < 1/160 for n ≥ 400; in (c) with i = 0 the assumption on G gives \|(G,ψ_j)\| ≥ b_j because b_j > η. Iteration: N = ν/q = 5n2ⁿ, ν = N^(−ς); since b_j ≤ 1, always m ≥ 1 |
| Proposition 5.1 | several | yes | |
| Proposition 5.2 | text read by its writer only | **yes** | the subgradients exist on all of Z and have norm at most Λ, because W has the Lipschitz constant Λ near every point of Σ′; the errors add up to δ/2+4Λρ = δ; δ_m is subject to finitely many conditions because m_j → ∞ |
| **Theorem 5 (condensed), (5.4)** | text read by its writer only | **yes** | first case: Λ = 2C₀²(M+1), κ = kβ²/C₀². Second case: u is the adjoint of the map ℓ² → L¹(ν); [19, Theorem 5.2] for real scalars has the constant (π/2)^(1/2), as printed; the singular part is removed correctly with [21]; Cauchy–Schwarz and Taylor give κ = β²/(2C₀²(1+K²)) |
| Corollary 6, Section 5.4 | one | yes | the short proof for L¹ (constant ½) is right |
| **Proposition 5.3** | its author only | **yes** | ‖F_w‖_U ≤ 1+2\|w\| ≤ 3; f′(w)(F_w) = F_w′(w). The step with ρ → 0 is correct: 4ρ⁻²(M_ρχ−χ) is the convolution of Δχ with a positive kernel of integral 1, where M_ρ is the circular mean; so it converges to Δχ in L¹(ℂ), because χ ∈ C¹(ℂ) and Δχ ∈ L¹. ∫\|Δχ\| ≤ 4π(2+τ) ≤ 12π |
| Lemmas 6.1, 6.2, Theorem 7, Remark 6.3 | two or more | yes | (6.2) for k = 0 uses N_(−1) = −1 and ε₀ = 0; (6.4) also holds for n ∈ Σ_(k+1); Λ_k ≥ (1−δ)^k because k_i ≥ i |
| **Theorem 8(a), other constants** | several, other constants | **yes** | s/2+s/6+s/3 = s; q = c′²s/24; the interval for θ_i has length at most 2ρ_j/\|α\|; 12·2·24 = 576 |
| Theorem 8(b), Remark 7.1 | several | yes | 1−(1−x)^(1/2) ≥ x/2 with x = c²/8 |
| Section 8 | short | yes, with fix 1 | (4) follows also directly from Theorem 7(b), with V the closure of the set of coefficient vectors |

*Numerics (evidence only).* `checks.py`: 41 tests of constants and inequalities, all positive. `simulate.py`: the constructions of Sections 3 and 4 on 500 random finite probability spaces (8 functions, exact maximisation over all signs, adversarial errors E_k of the largest allowed norm): no violation of (a), (b), (c) or of Steps 1–3; in 47 of them a constraint is active.

## 3. Does Theorem 1 answer the question?

Yes. I read the author's English text and the Russian original (full text at Math-Net.Ru). The question (Part 5; p. 286 of the original) is whether U(𝕋) is large with respect to every system with ‖Σa_jψ_j‖₂ ≤ (Σa_j²)^(1/2) and ∫|ψ_j|dμ ≥ β > 0.
"Large" is defined on p. 272 for real functions ψ_j, by |(F,ψ_j)| ≥ a_j for all positive a_j with Σa_j² = 1; the norm of U(𝕋) on p. 273 is the supremum over all S_(n,m). Theorem 1 has the same definitions, for real and for complex scalars, and gives one constant for all (a_j) and all families. The quotation in the paper is verbatim. All page numbers are right (272, 273, 282, 283, 284, 286).

## 4. Citations

| Reference | Checked against | Result |
|---|---|---|
| Nazarov | original and author's text | right |
| Kislyakov 1995, Theorem 4 (p. 183), Theorem 1 with A1, A2 (p. 179), Corollary 1 (p. 181) | pages of the paper | right; the paper says that A2 for U rests on Carleson's theorem |
| Kislyakov 1981; 1988, Part II, Theorem 4 | text of both papers | right; the role of Sidon (1932) is described in the introduction of the 1988 paper |
| Lust-Piquard, Theorem 5 and Theorem 3(d) | text of the paper | right: Bessel inequality in L²(M,τ), τ(\|A_j\|) ≥ β |
| Ball, Handbook, Theorem 12 and Section 3.4; Ball 1991, 2001 | author's versions | right, also "spaces of cotype 2" |
| Bourgain–Davis, Theorem 3.2 | text of the paper | right (complex scalars) |
| Pisier, Theorem 5.2 | arXiv:1101.4195 | right |
| Davis–Garling–Tomczak-Jaegermann, Corollary 4.2, Theorem 4.3; Lee, Corollary 4.2 | the papers were not accessible; numbers as quoted in arXiv:1701.03823, content also in the zbMATH review | consistent |
| Verreault, Section 5.3 | arXiv:2203.05540v2 | the section exists, but it does not mention U(𝕋): fix 2 |
| [8], Proposition 3.5 and the equivalence; [9] | the two companion papers | right |
| Bibliographic data | Crossref; for the papers in Algebra i Analiz and Trudy Mat. Inst. Steklov. Math-Net.Ru, for the C. R. note the list in Nazarov's paper | right |

*Novelty.* Five web searches and six arXiv queries for later work on the question for U(𝕋), on Bessel systems and on Ball's question: nothing that contains Theorems 1, 3, 5, 7 or 8. Recent work on the theorem of de Leeuw, Katznelson and Kahane concerns characters only (Kislyakov 2024; Saucedo–Tikhonov, arXiv:2503.14133). The sentence "As far as we know, the theorems stated above are new, except for the special cases that we have mentioned" is justified.

## 5. Fixes (all MINOR; exact texts in `code_audit1/fixes.diff`)

1. **Section 8, (2).** "So a negative answer would disprove Nazarov's conjecture on the dual condition." The conjecture is about one space and one family. A negative answer to (2) could also mean that every such space is large, but not with a constant that depends only on β and A(·). The sentence remains true, by an ℓ²-sum: let T′ be the union of T_m with the masses 2^(−m), let X′ consist of the f with f = 2^(m/2)g_m on T_m, ‖f‖² = Σ‖g_m‖²_(X_m) < ∞, and take the functions 2^(m/2)ψ_j^(m) on T_m. Then (1.1), (1.2) and the dual condition hold for X′ with the same constant, and a C-large X′ would make every X_m C-large. *Fix:* a parenthesis that says this.
2. **Section 1.5, last sentence.** "the survey [20, §5.3] reports no progress on the question on U(𝕋)": the survey does not mention the question. *Fix:* "discusses Nazarov's theorem, but it mentions neither the question on U(𝕋) nor later work on it".
3. **Section 1.4, before Theorem 7.** "Theorem 5 does not contain Theorem 1: the functionals f ↦ f̂(n) …" refers to Proposition 5.3, which is for complex scalars. *Fix:* add "for 𝕂 = ℂ".
4. **Preamble.** The macro `\N` is not used. *Fix:* delete it.

## 6. Optional additions (`code_audit1/optional.diff`, to be applied after `fixes.diff`; not needed; they need a second reader)

- S1. Section 8, (3): for H^∞ and the disc algebra both questions have positive answers for all families in L²(𝕋) with (1.2), by [9]. (Each of the two conditions gives inf‖ψ_j‖_(X*) > 0, and this is the condition of [9] for the projections of the functions ψ̄_j to H².)
- S2. After Proposition 5.3: the case 𝕂 = ℝ. If the real span Z_ℝ of the functionals ∫F cos nθ, ∫F sin nθ were isomorphic to a subspace of L¹(ν), or to a space with (1.7) for 𝕂 = ℝ, then its complexification, which contains Z, would be isomorphic to a space with (1.7) for 𝕂 = ℂ: in the second case take the norm (mean over t of |||Re(e^(it)z)|||²)^(1/2) and pair ζ with −ζ. So Theorem 5 does not contain Theorem 1 for real scalars either. With S2 the paper has 18 pages.

## 7. House style

Author line and `pdfauthor` "Curated by Paata Ivanisvili": yes. The disclosure sentence occurs exactly once, in the unnumbered Acknowledgments. No other names of products, companies, models or assistants; no e-mail address; no internal words. Three pdflatex runs: no errors, warnings, overfull or underfull boxes, no undefined references; every reference is cited. The abstract and the introduction claim nothing beyond the theorems, and they say that the two general questions remain open. The text is neutral and clear.
