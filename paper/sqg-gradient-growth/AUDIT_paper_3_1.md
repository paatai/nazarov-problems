Curated by Paata Ivanisvili

# Paper audit 3_1 (hostile), version 3 of `paper/sqg-gradient-growth` (problem N165)

22 December 2026, 09:26–09:47 PT. Audited: `main.tex`, md5 9fbc012852d9a26f7630fbd94134977d (draft 2 of version 3, 22 pages, exponents below 2/3). The md5 was the same at the end. This report replaces the notes of 09:16 PT about draft 1. The reports and files of the other auditor, of the hostile audit and of the blind reconstruction of the target were not opened.

## Verdict: ACCEPT WITH FIXES

**FATAL 0, MAJOR 0, MINOR 9.** All statements are correct as printed, and all proofs are complete. The nine points concern credit, wording, references and notation; no statement, estimate or number changes. They are in `code_audit_v3_1/fixes.diff` (md5 715e0f6245ef9c6dc3476fbfafb1a305; 15 replacements; `patch -p1` in the paper folder). Test build of the patched file: 23 pages, no warnings, no overfull line, no undefined reference.

## 1. Statements that were not checked before

I read every line and derived every step again. "Complete" means: hypotheses, constants and quantifiers are in order and no step is missing.

| statement | correct | proof complete | remarks |
|---|---|---|---|
| **Theorem 1**, lower bounds, every α < 2/3, 𝕋² and ℝ² | yes | yes | from Theorems 2, 3 with κ = C₀/M, ε = (2/3−α)/10 ≤ 1/500; the data have mean zero |
| **Theorem 1**, upper bounds | yes | yes | Miao–Xue, Theorem 1.1, on ℝ²; then Theorem 3 |
| **Theorem 2** (viscosity κ, gradient ≥ cκ^{−2/3+10ε} before log(1/κ)) | yes | yes | proved on the torus with the periods 8π/3, 4π; (z,t) ↦ (4z,4t) gives 𝕋², the time becomes shorter, the norms change by a factor ≤ 4 |
| **Proposition 3.1** (functional p with a set D) | yes | yes | see 1.1 |
| Lemmas 3.2, 3.3 | yes | yes | with λ ∈ [7/10, 1] the bounds κ/2 ≤ κ̃ ≤ 2κ hold |
| **Lemma 4.1**, (4.6)–(4.12) (steady state with a plateau) | yes | yes | see 1.2 |
| **Lemma 5.1** (functional) | yes | yes | see 1.3 |
| **Lemma 5.2** (two bad modes) | yes | yes | see 1.3 |
| **Lemma 5.3** (large values stay away) | yes | yes | see 1.3 |
| **Proposition 5.4** (stability up to T₁) | yes | yes | see 1.3 |
| Lemma 6.1, (6.1) | yes | yes | with \|∇χ\| ≤ κ^{−1/2} the error is ≤ κ; every cut-off used satisfies this |
| **Lemma 6.2** (plateau, first bound) | yes | yes | see 1.4 |
| **Lemma 6.3** (velocity in the box) | yes | yes | B drops out by parity in x′; largest terms ρ², b³ρ^{−3}, all ≪ ω |
| **Lemma 6.4** (plateau, sharp bound) | yes | yes | see 1.4 |
| Lemma 7.1, Propositions 7.2, 7.3, Section 7.3 | yes | yes | see 1.5 |

**1.1. Proposition 3.1.** Transport: ∂p/∂Θ = Z−y, ∂p/∂y = −w, ∂p/∂t = −λ(p+yw)+κ∫_y^ZΛB. Dissipation: after inserting p = (Z−y)Θ−𝔅(Z)+𝔅(y) at both points, only 𝔅(Z+σ)−𝔅(Z♭)−B(Z♭)(Z+σ−Z♭) ≥ 0 is left. Only smoothness near z and boundedness elsewhere are used; so the jump of p at ∂D does no harm, and the term with ℝ²∖D has the right sign.

**1.2. Section 4.** Below the frequency 5/4 the class 𝒦 has only sin(y/2) and cos(3x/4)sin(y/2); 5/4 belongs only to e; then comes 3/2. Existence: the distance of the other frequencies to 5/4 is ≥ 1/4, σ ⊥ e, Schauder. (b): g(ψ)^e lives on {|e| ≤ Cs}, so it is absorbed, and ψ^e = O(b). (c): the multiplier m ∈ {0,½,1}, |m′| ≤ 1, the strips d₁ ≤ Cs^{1/2}, d ≤ Cs^{1/2} were recomputed. Own computation of the steady state (six pairs (s,b), residual 10^{−13}): ‖ψ^e‖_∞ ≈ 3.4b, and (a−λ₀)/s^{1/2} → 1.33, so λ₀ → a, as (c) says.

**1.3. Section 5.**
- *Lemma 5.1.* (i): Θ_b−bσ has the sign of −g(ψ) where it is not 0. (ii): transport does not change ∫Φ(Θ−bσ), because u₂ = 0 on y ∈ 2πℤ; pairs across the jump cost Cκ log(1/κ).
- *Lemma 5.2.* (5.6), (5.7) and the equations for α₁′, β₁′ were derived by hand, by quadrature, and from an own Galerkin matrix of the linearized equation; the coefficients agree to all digits. The terms α₁β₁ cancel. The sharp rate under D₊ ≤ νP is about 0.1785; the text has 0.17892 < 0.179. (The truncated linearizations have growth rates ≤ 0.054a, and 0 for the two finest truncations.) The case P = 0 is covered.
- *Lemma 5.3.* The four fields, the choice p = log(1/κ), the threshold i−1 in the viscous term: right. 40 steps with the factor κ^{1/5} give more than κ⁵; b³κ² ≥ κ^{7/2}.
- *Proposition 5.4.* 𝒢(Θ₀) = ℓ(0) holds because Θ₀ = b(q−σ)+bσ where q ≠ σ, and there j₁(ψ) = 1. First round: gains κ^{0.055}, κ^{0.111}, κ^{0.158}, κ^{0.166}. Second round: W ≤ κ^{0.361}, b ≥ κ^{0.3534}. The constants in front of √P, √ℰ₊, sW, s^{1/2}W are absolute, so s can be chosen before κ. No circle: Lemma 5.3 is used only on [0,t₂].

**1.4. Section 6.**
- *Lemma 6.2.* I checked the sign of every term of D_tχ together with its factors (1−χ_j). The two dangerous terms are multiplied by 0: the first factor of χ₃ for t ≤ t₁ (there χ₂ = 1), and the upper cut-off of χ₄ (there χ₃ = 1). x₁(t) ≤ κ^{27ε}: the exponent is 28.67ε+O(ε²). Numerical test at 1.6·10⁷ points on all scales, with the most harmful perturbation of the flow: no violation; a control with a slightly too slow cut-off fails at once.
- *Lemma 6.4.* (6.12): the exponent is 1/3−18.17ε−…, so 1/3−18ε is allowed. The replacement of I in (i), the discs, the far points (L¹ bound κ^{3/5} on 𝒩_{s/5}, oddness of −ΛΘ_c^o), the moving lower cut-off y_b in (ii), and (iii): right. The critical term is b log³(1/κ) ≪ ω.

**1.5. Section 7.** The folding in I₃ gives exactly −∬_{y,y′>0}ww′𝐊(Φ−Φ′) (also checked numerically to 14 digits); Schur's constant does not depend on δ. The four identities in "Sizes" are right. The feedback factor is κ^{8/15−16ε} ≤ κ^{1/5}. The hypothesis (7.5) is made on the whole interval [0, log(1/κ)], so its negation is Theorem 2.

**Order of the constants:** ε → s → b₀(s), r₁(s), C₂ → N(ε) → κ₀. Right.

**Comparisons of exponents:** 46 comparisons and all printed exponents of Sections 5–7 in exact arithmetic, written down from the text: no error (`exponents.py`).

## 2. Parts taken over

- Section 8 (Theorem 3) is word for word Theorem 2 of version 2 (final); new is only the proof of Theorem 1, see above. Sections 1.1 and 1.3 (upper bounds, lower bounds, inviscid equation) are those of version 2, except the entry [Sil], see M4.
- Remark 1.1 quotes version 2 correctly (Proposition 3.1 and Theorem 3 there).
- The paper claims no more than `targets/sqg-gradient-growth-4` (constructor_A.md, md5 ec5f9fdb…). The exponent 2/3 itself, a new upper bound and the true order are not claimed. The slip of draft 1 (b ≥ κ^{1/3}) is gone; the two reasons for b³ ≪ κ in Section 1.5 are right.

## 3. Issues (all MINOR), with the exact replacement texts in `fixes.diff`

- **M1 (credit; the one that matters most).** S. A. Denisov is not cited. In *Infinite superlinear growth of the gradient for the two-dimensional Euler equation* (Discrete Contin. Dyn. Syst. 23 (2009), 755–764; arXiv:0908.3466, opened) he used the same configuration: a steady state that is stable in L² by conserved quadratic functionals (an argument that he takes from Kiselev and Nazarov), hyperbolic points fixed by symmetry, and a perturbation near them that the flow stretches. Kiselev–Nazarov (Remark 3 after their Theorem 1.1) say that his arguments can also be used for the SQG equation; He–Kiselev (Introduction) explain why the extension is not clear. Both are cited here. New: three sentences in "Credit", and the reference [De].
- **M2 (accuracy).** Section 1.4: "Proposition 3.1 says that pointwise ∂_tp+… ≤ …" holds only if Θ takes its values between inf B and sup B everywhere, which is false in the application. New: the condition is named, and it is said that the exterior of the box gives additional small terms.
- **M3 (accuracy).** Section 4.3: "So O is a hyperbolic point of u_b." In 𝒦 no symmetry fixes O, u_{c,1}(O) is O(b) and not 0, and u_{b,1} = u_{c,1}−bς′(y) is not bounded near y = 0. The proof uses only (4.9) and (4.10), so nothing else changes. Same point in Section 1.4 ("O is a hyperbolic point of its velocity").
- **M4 (house rule).** The entry [Sil] says "unrefereed preprint". Version 2 had, after paper audit 3, "not refereed; automated assistance disclosed by the author". This is right (first page and Section 1.3 of the manuscript) and must come back.
- **M5 (notation).** α is the exponent of M in Theorem 1 and the order of the dissipation in Section 1.3; in the proof of Theorem 1 both meanings occur in one paragraph ("2/3−1/50 ≤ α < 2/3" and "(1.4) with α = ν = 1"). New: δ for the order of the dissipation.
- **M6 (references).** Remark 1.1 cites version 2 without numbers. New: [v2, Proposition 3.1] and [v2, Theorem 3].
- **M7 (unsupported sentence).** Section 1.5: "A larger power probably needs a repeated compression." There is no argument for this, and the target (constructor_A.md, Section 5) says something else: beyond 2/3 one would have to follow the change of the plateau and the returning fluid. New: a neutral sentence.
- **M8 (status).** The date line must become "Version 3, 22 December 2026" at the merge. It is the only place that says that something is being checked.
- **M9 (notation).** C₂ is a constant in Lemma 6.2 and another one in Section 7.3. New: C₄ in Section 7.3.

*Optional, not in the diff (context for Lemma 5.2):* that finitely many negative directions of the conserved quadratic form allow only finitely many growing modes is a general principle for linear Hamiltonian equations (Z. Lin, C. Zeng, Mem. Amer. Math. Soc. 275 (2022), no. 1347); for the Euler equation near the cellular flow see G. Cao-Labora, M. Colombo, M. Dolce, P. Ventura, arXiv:2601.23040 (preprint, January 2026). I found no source for the SQG equation or for the bound 0.179.

## 4. Citations

- **Quoted theorems used in proofs:** Kiselev–Nazarov–Volberg 2007 (well-posedness on 𝕋²; quotation and (1) exact, page 2 of arXiv v1); Miao–Xue, Theorem 1.1 (as quoted); L^p bounds of singular integrals with the constant Cp (Stein, Chapter II); maximum principle of Córdoba–Córdoba. Constantin–Vicol, Kiselev–Nazarov 2012 and Drivas–Elgindi–Jeong are quoted as history only, correctly.
- **McIntyre–Shepherd, (7.11), opened (journal text, open access):** J(Q,q) = −∫₀^q{y₀(Q+q̃)−y₀(Q)}dq̃, the density of the wave activity of Killworth and McIntyre up to the sign. With Q = B(y), q = Θ−B this is −p.
- **New references against version 2**, compared with Crossref: Constantin–Majda–Tabak, Dritschel, Holm–Marsden–Ratiu–Weinstein, Killworth–McIntyre, McIntyre–Shepherd, Wang–Zuo (Calc. Var. 62 (2023), no. 7, 207): all right. Of Dritschel and Killworth–McIntyre I saw only the abstract and the description by McIntyre–Shepherd.
- Every entry of the bibliography is cited, no reference is missing. A new search (22 December 2026) found no earlier lower bound for G.

## 5. Form

Author line and pdfauthor exactly "Curated by Paata Ivanisvili"; the disclosure sentence exactly once, in an unnumbered Acknowledgments subsection; no names of products or companies elsewhere, no e-mail address. All 22 pages were looked at.

## 6. Files in `code_audit_v3_1/` (evidence only, except `exponents.py`, which is exact)

`fixes.diff`; `exponents.py`; `modes.py` (Sections 4.1, 5.3); `spectrum.py` (linearized operator); `steady_state.py` (Lemma 4.1); `cutoff_lemma_6_2.py` (with a control that must fail); `sections_3_and_7.py` (Lemmas 3.2, 3.3, kernels, folding); each with its output. The scripts for draft 1 were removed or renamed.

**Not checked:** the author's simulation; the books and papers beyond the parts named here.
