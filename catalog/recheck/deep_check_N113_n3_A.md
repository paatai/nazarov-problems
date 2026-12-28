Curated by Paata Ivanisvili

# Deep check A: N113 in dimension three (arXiv:2612.37716v1, Theorem 3)

**Verdict on Theorem 3: VALID.** The preprint of D. Ryabogin, K. Tatarko, V. Yaskin and A. Zvavitch, *Solutions to the sixth and eighth Busemann-Petty problems in R³*, arXiv:2612.37716v1, contains a complete, correct proof, without computer, that an origin-symmetric convex body K ⊂ ℝ³ whose curvature function is c·|K ∩ u^⊥|⁴ is an ellipsoid. This is the eighth problem of Busemann and Petty for n = 3. I re-derived every step of Section 5 (Lemmas 5 to 10 and the conclusion) and recomputed all numbers. No gap, no repair needed. **Nothing is claimed there for n ≥ 4**, so N113 is answered in the literature for n = 3 only.

Written on 28 December 2026 by the coordinator of this project (an automated reader). The second reader worked separately, without knowledge of this file: `deep_check_N113_N114_B.md`. Sections 2–4 and 6 of the preprint (the inequality |K|²|(IK)°| ≤ 64/27, the sixth problem, and what happens for n ≥ 5) were read, but I did not re-derive them.

## 1. Provenance and dates

- One version, submitted on 22 December 2026, 18:52 UTC (10:52 PT); public with the arXiv listing of 23 December, in the evening of 22 December (PT). 22 pages. Not refereed; automated assistance disclosed by the authors.
- Our own proof for n = 3 was recorded on 22 December 2026 at 11:12 PT (commit 64e82a666), twenty minutes after the submission and several hours before the preprint was public. For n = 4: 12:14 PT; for all n ≥ n₀: 12:32 PT; n = 5: 14:32 PT; n = 6: 15:44 PT.

## 2. Match with the question

The preprint speaks of a curvature function f_K, that is, a continuous density of the surface area measure. The sheet asks the question in the weak sense: the surface area measure is absolutely continuous with the density C|K ∩ θ^⊥|⁴. This makes no difference: the proof uses only that dS_K is a constant multiple of |K ∩ u^⊥|⁴ dσ, and the density is continuous anyway, since u ↦ |K ∩ u^⊥| is continuous. No smoothness of K and no closeness to an ellipsoid is assumed.

## 3. The proof, re-derived

Notation: dσ is the probability measure on S², R the normalized Funk transform, |K ∩ u^⊥| = πR(ρ²)(u) with ρ = ρ_K, h = h_K, M_j = ∫ρ^j dσ, S(K) the surface area, H = 3|K|/S(K). Both the condition and the conclusion are invariant under GL(3), so K may be put in isotropic position with ∫_K xxᵀdx = |K|/5 · I.

1. *Lemma 5.* ∫h dS_K = 3|K| gives ∫(h − H)dS_K = 0. With dS_K = const·(R(ρ²))⁴dσ and ρ ≤ h: ∫(ρ − H)(R(ρ²))⁴dσ ≤ 0. Correct. It remains to show that this integral is positive if K is isotropic and not a ball.
2. *Lemma 6.* Polar coordinates turn the isotropy into ∫ρ⁵uuᵀdσ = |K|/(4π)·I. The trace gives M₅ = 3|K|/4π = M₃, the trace-free part gives P₂(ρ⁵) = 0 (no harmonic component of degree 2). Hölder: M₃ ≤ M₂^{2/3}M₅^{1/3} gives M₃ ≤ M₂; M₃^{1/3} ≤ M₅^{1/5} = M₃^{1/5} gives M₃ ≤ 1. Correct.
3. *Lemma 7.* With α = √(3/5), β = √2: α ≤ ρ ≤ h ≤ β and R(ρ²) ≤ √2·M₃. For a direction u let p(t) = |K ∩ (u^⊥ + tu)|/|K|. By Brunn and Minkowski √p is concave on [−h, h], ∫p = 1, ∫t²p = 1/5. Comparison with the uniform density on [−h, h] gives 1/5 ≤ h²/3. Comparison with q_T(t) = (3/(2T))(1 − |t|/T)₊², for which ∫q_T = 1 and ∫t²q_T = T²/10, gives 1/5 ≥ h²/10 for T = h, and p(0) ≤ q_β(0) = 3/(2√2) for T = β, because otherwise p − q_β would change its sign exactly once, from plus to minus, while both second moments are 1/5. Since p(0) = 3R(ρ²)/(4M₃), the last claim follows. Correct; I checked the moments of q_T and the sign argument.
4. *Lemma 8.* α ≤ M₁ ≤ 1 and 3/4 < H ≤ 1: H is the mean of h for dS_K, so H ≥ α = 0.7746 > 3/4; the isoperimetric inequality gives H ≤ M₃^{1/3} ≤ 1. Moreover S(K)/4π − M₂ ≥ ⅓∫|∇ρ|²dσ, from the formula for the surface area, since (1 + |∇ρ|²/ρ²)^{1/2} = ρ/h(ν) ≤ β/α = √(10/3) = 1.826 < 2 and √(1+s) − 1 = s/(1 + √(1+s)) ≥ s/3. Correct.
5. *Expansion.* Put φ = ρ − M₁, ψ = ρ² − M₂, z = R(ρ²)/M₂ = 1 + Rψ/M₂. With z⁴ = 1 + 4(z−1) + (z−1)²(z²+2z+3) and M₂(M₁ − H) = H(S(K)/4π − M₂) − ⟨φ,ψ⟩ one gets

   M₂^{−3}∫(ρ − H)(R(ρ²))⁴ = H(S(K)/4π − M₂) − ⟨φ,ψ⟩ + 4⟨φ,Rψ⟩ + M₂^{−1}∫(ρ − H)(Rψ)²(z²+2z+3).

   Since z ≤ √2, M₂ ≥ 3/5 and (5 + 2√2)/0.6 = 13.05 < 16, the last term is at least −4(4H − 3)‖Rψ‖². So the left side is at least Q_H(φ,ψ) = (H/3)‖∇φ‖² − ⟨φ,ψ⟩ + 4⟨φ,Rψ⟩ − 4(4H−3)‖Rψ‖². Both identities checked. (The factor (ρ − H) is at least 3/4 − H, which is not positive; the bound 16 is multiplied with this non-positive number, as it must be.)
6. *Lemma 9.* Q_H(φ,ψ) ≥ 5‖φ‖² − 4‖ψ − 2φ‖² − 4‖P₂ψ‖² for 3/4 ≤ H ≤ 1. In degree j (even, ≥ 2) the difference of both sides is the quadratic form with A_j = 11 + Hλ_j/3, B_j = 1 + δ_{j2} − (4H−3)γ_j², C_j = 17/4 − γ_j, and one needs A_jB_j ≥ C_j². The multipliers of R are γ₂ = −1/2, γ₄ = 3/8, γ₆ = −5/16, with decreasing absolute values. I recomputed A_jB_j − C_j² at H = 3/4 and H = 1: 39/16 and 3/16 (j = 2), 63/64 and 1/6 (j = 4), 175/256 and 223/128 (j = 6). For j ≥ 8 the value is at least the one for j = 6, since A_j and B_j are larger and C_j is smaller. The form is affine in H, so the two end points are enough. Correct.
7. *Lemma 10.* ‖ψ − 2φ‖² + ‖P₂ψ‖² < (5/4)‖φ‖² if φ ≠ 0. First, ψ − 2φ is the part of φ·(ρ + M₁ − 2) with mean 0, and |ρ + M₁ − 2| ≤ 2(1 − α), because β − 1 = 0.414 < 2(1 − α) = 0.4508. Second, P₂(ρ⁵) = 0 gives P₂ψ = P₂(G(ρ) − G(M₁)) with G(t) = t² − (3/10)t⁵. G is strictly concave for t ≥ α (there 6t³ > 2, since 6α³ = 2.789), and its difference quotients for t ∈ [α, β], s ∈ [α, 1] lie between (G(β) − G(1))/(β − 1) = (√2 − 11)/10 = −0.9586 and G'(α) = 2α − 27/50 = 1.0092. So ‖P₂ψ‖ ≤ 1.0092‖φ‖, and 4(1−α)² + (2α − 27/50)² = 0.2032 + 1.0185 = 1.2217 < 5/4. Correct.
8. *Conclusion.* If φ ≠ 0, items 6 and 7 give Q_H(φ,ψ) > 5‖φ‖² − 5‖φ‖² = 0, against item 1. So ρ is constant, K is a ball, and the original body is an ellipsoid. Correct.

## 4. Comparison with our proof

Both proofs use the isotropic position and P₂(ρ⁵) = 0. This device is due to Alfonseca, Nazarov, Ryabogin and Yaskin (2021), near the ball. The rest is different. Ours starts from the affine isoperimetric inequality and proves an inequality for *all* origin-symmetric convex bodies in isotropic position (Theorem 2 of the sheet, also for n = 4); the preprint starts from ∫(h − H)dS_K = 0 and ρ ≤ h. The inequality of our Theorem 2 is not in the preprint.

## 5. Other results of the preprint that concern our sheets

- *Theorem 1:* |K|²|(IK)°| ≤ 64/27 for all origin-symmetric convex K ⊂ ℝ³, with equality only for ellipsoids. This is also Theorem 2 of F. D. Fei, *The sixth Busemann–Petty problem in dimension three*, Zenodo, 15 December 2026, DOI 10.5281/zenodo.25217521, which the sheet N112 cites and whose proof was checked by us; the preprint does not mention it. *Theorem 2:* the sixth problem in ℝ³ (Fei has it too).
- *Section 6:* the analogous inequality |K|^{n−1}|(IK)°| ≤ (κ_n/κ_{n−1})^n is false for every n ≥ 5, also for bodies close to the ball; for n = 5, 6, 7 the ball is neither a maximizer nor a minimizer.
- The fifth problem (N112) is mentioned, but nothing is claimed on it.
