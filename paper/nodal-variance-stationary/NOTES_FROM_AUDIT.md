Curated by Paata Ivanisvili

# Notes from the audit for the paper (working file, not part of the paper)

22 December 2026. From the hostile auditor and recorder of Theorems C, D, E of the sheet N225. Sources in `targets/nodal-variance-general/`: `constructor_A3.md`, `constructor_A4.md` (= [A3], [A4], both with errata at the end), `audit_hostile_A3.md`, `audit_hostile_A4.md`, `blind_reconstruction_A3.md`, `blind_reconstruction_A4.md` (= [B4]). The final wording of the statements is on the sheet N225, Theorems C, D, E. Where the sheet and the files differ, follow the sheet.

## 1. What may be claimed about Question 2 (Sodin's lecture notes, Section 1.5)
- *May be said:* the volume order that the question expects is true for all fields with C³ paths and Σ_{z∈ℤ^d} sup_{z+[0,1]^d} ρ < ∞, with an asymptotic formula and a central limit theorem; it is false under the assumptions of Theorem 1 of the notes, (ρ1)–(ρ4), even for isotropic fields, and even for isotropic fields with a spectral density that is smooth and positive off 0.
- *Must be said:* the asymptotics are open where the leading terms vanish. This contains the isotropic monochromatic wave at the nodal level (in the plane between cR and CR^{5/2}), to which Section 4 of the notes is devoted.
- *Must not be said:* "Question 2 is solved"; "the variance is determined for every spectral measure"; "a bounded density is necessary for the volume order"; that ν″(0) ≠ 0 or ν′(s) ≠ 0 for a named field.

## 2. Corrections that must be respected
1. **Two waves (A4, Theorem 20(c)).** The constant is explicit only in terms of ν′(s). Say that ν′(s) is not computed, and that the proof gives a set of positive measure of s but no particular s. Define K_1 and K_λ. The formula holds for almost every s.
2. **Absolutely continuous μ (audit A4, R1).** If μ is absolutely continuous and B(R) → ∞, then Q_R = o(B(R)R^m). Proof: ψ_R(ξ) = R^{−m}∫κ_R(ξ−η)²ρ(η)dη has the integral (2π)^m|W|μ(ℝ^m) (Plancherel), so ψ_R/B(R) → 0 in L¹(dξ), hence in measure for the finite measure φ²ρdξ; it is bounded by a constant; dominated convergence. So for nodal sets and such μ the general theorem gives only o(B(R)R^m), and the exact orders come from the theorem on strongly correlated fields. State this next to the general theorem.
3. **"A condition of this kind is necessary"** (A3 and older versions of the sheet) is too strong: "some condition on the spectral measure is necessary". For 1 ≤ α < 2 in the plane the density is unbounded at 0 and the nodal variance is still between cR² and C_εR^{2+ε}.
4. **Theorem C (A3).** Hypothesis (O) is not needed, and no statement on unbounded components is needed (errata S1, S2 of A3). Balls: use A4, Section 1 with Corollary 17, or [B4], Section 11. In Lemma 2(b) of A3 assume A ≠ ℓ at the vertices. c = −ν′(ℓ) holds for almost every ℓ; for every ℓ if ρ is bounded below on an open set.
5. **Error term for α < 1:** O(R^{2m−3α+ε} + R^{2m−2+ε}) for every ε > 0.
6. **Number of saddles with two long arms:** it is the *second* moment, C r^{2m−2}, that is used later. The statement needs no decay of K.
7. **Cubes and balls.** φ, c, ν do not depend on the window. So the limit constant in the theorem on surfaces is positive for cubes if and only if it is positive for balls; no separate argument for squares is needed for the waves F_a.
8. **Hypotheses.** C³ paths; ∂^γK → 0 for |γ| ≤ 2; non-degenerate jets. The lecture notes assume less (p > 4, no atoms). Say that fields with C² paths only, or with K not tending to 0, are not covered.

## 3. Facts with a short proof (no need to cite)
- *Second moment of the number of critical points in a unit cube* (also for restrictions to affine subspaces): audit A4, R5. I could not open the paper of Estrade and Fournier (Statist. Probab. Lett. 118 (2016), 94–99); if it is cited, check its hypotheses.
- *Limit law for α < 1, cubes and balls:* L² convergence of the kernels, audit A4, R6. Dobrushin–Major and Taqqu (Z. Wahrsch. Verw. Gebiete 50 (1979), 27–52, 53–83) for credit.
- *Meaning of B(R).* For μ with compact support B(R) has the order of R^m sup_θ μ(B(θ, 1/R)): upper bound [B4], (7.1); lower bound from W_R ≤ CB(R), [B4], Section 11.

## 4. Which proof is shorter
- Chaoses of order ≥ 3 in the general theorem: [B4], Lemma 1 (items 3, 4) and Section 5(b) (∬K(x−y)^q); no approximation by functions of finitely many values.
- Two-point bound: [B4], Lemma 2 (one compactness argument, pairs in the same piece are enough), or A4, Lemma 1.4.
- Central limit theorem: [B4], Section 5(c) (diagonalisation), or A4, Section 3(c) (Stein).
- Theorem C: [B4], Section 11, treats cubes and balls at once and does not use (O); the lower bound of the variance is Theorem B of the sheet (paper `nodal-count-variance-lower`).
- Two arms at a fixed level: [B4], Lemma 6(b), shifts the level near two distant points at the same time. It holds for all t ∈ [0,1] and avoids the factor (1−t)^{−1} and the cut-off 1−R^{−4} of A4, Lemma 9.1.
- Existence of examples with ν″(0) ≠ 0: [B4], Section 10.7 (heat equation), about ten lines; take both densities radial to get isotropic examples.

## 5. Credit
- Beliaev–McAuley–Muirhead, Ann. Inst. H. Poincaré Probab. Stat. 61 (2025): jump at a critical point (Lemmas 1–3), bounds for pairs of critical points, covariance formula; Section 1.2.1: the orders R^{2d−α}L(R) and R^{d+1} are *expected* at most levels, and it is called unclear whether a central limit theorem holds.
- McAuley–Muirhead, arXiv:2501.14707 (version 2, 2026): chaos expansion of a non-local count, and the dichotomy (order R^{2d−α} if the first derivative is not 0, order R^{2d−2α} and a Hermite limit if it is 0 and the second one is not) for the lattice Gaussian free field at non-critical levels. There it is open whether the second derivative at 0 is non-zero.
- McAuley, arXiv:2601.04002v2: Theorem 2.3 assumes C⁴ paths and an integrable supremum of |K|; quotation: "precise asymptotics have not been established" (slower decay).
- Kurlberg–Wigman, Adv. Math. 330 (2018): the mean density as a function of the spectral measure, its continuity (plane).
- The isotropic plane wave at levels ℓ ≠ 0 is Theorem A of the sheet, in print form in `paper/nodal-count-variance-upper`. The lower bound R³ for non-isotropic waves is in `paper/nodal-count-variance-lower`; the open questions (3) and (4) there are now partly answered.
- Not the same object: K. Smutek, arXiv:2402.18219 (common zeros of two independent waves).

## 6. Numerics, if used at all (evidence only)
- Two waves: `code_audit_A4/two_waves_check.out` (ratio 2.5) and `code_A4/two_waves_regression.out` (ratio 4).
- Strongly correlated fields: do not reproduce the first test in Section 10 of A4 or its explanation. Use `audit_hostile_A4.md`, T4 and T5: the coefficient of the low frequencies tends to ½ν″(0), slowly.
