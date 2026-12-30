Curated by Paata Ivanisvili

# REVISIONS: "Polynomials with random sparse spectrum on sets of positive measure"

| Version | Remark |
|---|---|
| draft 0.1 (29 December 2026, 17:57 PT) | text after route B (compactness in place of the finite argument), Section on route A |
| version 1.0 (29 December 2026, 18:16 PT; main.tex md5 cbae5834fa631a7a4cb47055e1501083) | both hostile audits built in: finite argument (Lemma F of audit B) in place of the compactness proof, explicit F for all measures at once, failure probability n^{−α}, credits |
| **version 2.0** (29 December 2026, 18:50 PT) | shorter and stronger proofs from the blind reconstruction B (level 2) built in. New Section 3; new proofs in Sections 4, 6.3, 7, 9; Sections 1, 2.2, 5.3, 6, 8, 10.1, 10.2 adapted |
| **version 2.1** (29 December 2026, 20:07 PT; main.tex md5 ca07d532a111801abbeafe128cce5f8c) | fixes of the two paper audits (both ACCEPT WITH FIXES); no theorem, lemma, constant or number changed; FINAL |

## Version 2.1 against version 2.0

Exact old and new text: `code_audit2/merged_fixes.diff`. The items of the two reports are assigned to the places in `STATUS.md`.

| Place | Change |
|---|---|
| Abstract | F is "explicit up to the value of one constant" (was "given explicitly") |
| Section 1.2 | R(A_n) ≥ cn^{2p−1} for all large n; Hare's and Fournier's theorems are described exactly; what the number c in the quotation of [RS] depends on |
| After Theorem 1.7 | the compression is the sum of an operator of rank less than 2M and an operator of norm less than δ, where ε and M depend on δ (was "compact, uniformly in n and φ") |
| Section 1.5 | ½ < p < 1 in the quotation of [RS, Theorem 1.8] |
| Section 1.6 | the method: Zygmund and, in its quantitative form, Nazarov; pointer to Section 1.2 for Fournier and Hare; "in finite abelian groups" |
| Section 1.7 | which sections Section 10 uses |
| Section 8 | second source for Theorem 8.1; new reference [NNS] |
| Section 9 | title without warnings; Section 9.1: range of p in [RS, Lemma 7.3] |
| Section 10.7 | the proof of Lemma 10.6(a) does not use the condition ‖h‖_q ≤ B‖h‖_2 |
| Section 11.1 | last paragraph: ℓβ ≥ 2 (was ℓβ > 2) |
| References | [RS]: version 2.2 |

## Version 2.0 against version 1.0

| Place (numbers of version 2.0) | Change |
|---|---|
| Lemma 2.1 | only the counting statement, for real k; the exponential moment bound is dropped |
| Section 3 (new) | flat polynomials: Lemma 3.1 (decomposition), Lemma 3.2 (fixed functions), Lemma 3.3 (separated scales) |
| Lemma 4.2 (was 3.1) | new proof (greedy choice of disjoint sets), ε_0² = βρ/144, exponent βρK/8, all a ∈ {1,…,n} |
| Section 4 | Lemma 4.3 (comparable scales) and Section 4.3 replace Lemma 4.2 and Section 4.3 of version 1.0. Proposition 4.1 is unchanged; now ε(δ) does not depend on α |
| Section 5.3 | the functions of 𝒰_s are normalized (u/\|u\|); Corollary 5.2(i) without truncation |
| Lemma 6.1 | new proof, without the Λ(q) hypothesis; the parameter T is dropped, δ = ε_2 = η_1/64 |
| Lemmas 6.2, 6.4 (new numbers) | the two cases "many scales" and "one scale" are now lemmas with precise statements; proofs unchanged. The sampling lemma is Lemma 6.3 (was 6.2), the averaged form is Remark 6.5 (was 6.3) |
| Proposition 7.1 | stronger: no Λ(q) hypothesis, log(1/c) ≤ (10M/m)^{M+1}(1+log(1/ε)+log(1/t)); new proof |
| Section 8 | the Λ(q) condition is now a separate hypothesis of Proposition 8.2 |
| Theorem 1.5, Section 9 | q = 2+2(1−p)/(31−p) (was 2+(1−p)/156); Lemma 9.1 with the exponent 1/5 (was 1/13); new proofs |
| Lemma 10.1 | proof adapted to the new Lemma 2.1 |
| Theorems 1.1–1.4, 1.6–1.8 | statements unchanged |

## Deviations from the reconstruction B

| Place | Change |
|---|---|
| Lemma 3.3 | one lemma for Lemmas 2.2 and 8.3 of the report; families of n^{K(j+1)σ} functions |
| Lemma 4.3 | the coefficients of u are rounded before the sampling, not after it; other constants |
| Proposition 4.1 | failure probability n^{−(α+6)s}; C = (α+8)/c_1 |
| Lemma 6.1 | constants of route B |
| Lemmas 6.2, 6.4 | proofs of route B (cumulative functions u_l; energies ≥ 1/(2L), measures ≥ c′; no Λ(q) hypothesis for one scale) |
| Proposition 7.1 | the average of the shifted projections is the diagonal part of the projection; explicit bound for c |
| Lemma 9.1 | rounding before the sampling; C_6 = 640α/β |
| Section 9.3 | rounding of f at the beginning; neighbouring scales by the Cauchy–Schwarz inequality instead of residue classes |

## Deviations from the audited text of route B

| Place in the paper | Change |
|---|---|
| Section 2.3, Lemma 2.2 | short proof of Turán's lemma with an explicit function t_v; in the source the lemma was quoted |
| Section 2.3, Lemma 2.3 | new: inequality for all polynomials with spectrum in {1,…,n} (Lagrange interpolation); used in Section 7.1 for small n in place of Turán's lemma |
| Lemma 2.4 | k_0 contains α; D(N) = CN² |
| Lemma 2.5 | explicit number of frequencies (3N/κ)^{4N} |
| Corollary 5.2, Theorem 1.4 | failure probabilities; constants depend on α |
| Section 6.7 | new: size of the constants |
| Section 7.1 | proof of Theorem 1.1 with explicit F for all measures at once |
| Section 8 | new: Nazarov's method |
| Section 11 | from the sheet and from `paper/random-sparse-zygmund`; other ground sets from route B, Section I |

## Deviations from the audited text of route A (Section 10)

| Place | Change |
|---|---|
| Section 10.1 | splitting of route B (Section 5.1); weights φ in place of sets Z |
| Lemma 10.1 | constant C_9 = 2(α+6)/β in place of 10/β; the proof uses only the elements outside of S |
| Lemma 10.2 | L = m_0+⌈α⌉+2 disjoint sets in place of m_0+2 |
| Lemmas 10.8–10.11 | generic constants C; the order of the parameters is unchanged |
| exponent q | any 2 < q ≤ 3 in place of q = min{3, 1+1/p}; the proof uses only q ≤ 3 |
