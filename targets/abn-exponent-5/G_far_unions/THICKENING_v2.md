Curated by Paata Ivanisvili

**Version 2 (integrator, 30 December 2026).** Version 1, the text that was audited, is `audited/THICKENING_FINAL_A.md` (md5 dd94552d74e0f97276622b2f6b487d86). Valid as it stands (hostile audit D3); nothing is changed. [Integrator: the blind reconstruction D3 proves the lemma by another argument with the better constant 2 in the place of K_0.] "BOUND_FINAL_D.md" is in `../../abn-exponent-4/D_bound/`, "FAR_CONTENTS_FINAL_D.md" in `../../abn-exponent-4/F_far_contents/`, "POINT_REFLECTION_FINAL_A.md" in `../../abn-exponent-4/P_point_reflection/`, "weighted_reflection.md" in `../../abn-exponent-4/R_reflection/`; the other texts of this line are in this folder. The programs named code/... and code_D/... are not in this folder. See `../AUDIT.md`.

# N131: the thickening lemma with a small constant (constructor A)

**Status.** 30 December 2026. Complete proof, half a page, no computer. It replaces Lemma 1 of `../one_set_D/ANY_PARTNER_FINAL_D.md` (constant 2934 in the explicit version) by a statement with the constant K_0 = 2(1+√2)²/π = 3.711.

*Meaning.* If the part {u_T < v} of T is removed, then the rest can be enlarged by δ on both sides at every component, and the measure grows by at most ≈ 3.71 δ|T|/v, whatever the number of components of T is.

## Setting
T is a finite union of bounded closed intervals, u = u_T its Martin function: continuous and subharmonic in ℂ, u ≥ 0, u = 0 on ℝ∖int T, harmonic off ℝ∖int T, u(z) = |Im z|+P[u](z). For x ∈ ℝ∖T let X(x) = ∂_yu(x+i0) = 1+(1/π)∫_T u(s)(x−s)^{−2}ds ≥ 1. Then
 (1) ∫_{ℝ∖T}(X−1)dx = |T|,
because ∂_yP[u](x+i0) has the integral 0 over ℝ, is −1 on int T (there ∂_yu = 0 by symmetry) and X−1 off T. The Riesz measure (1/2π)Δu is π^{−1}X dx on ℝ∖T.
    10|
**Lemma.** *Let v > 0, P = {ξ ∈ T : u(ξ) ≥ v}, 0 < δ < v/K_0, K_0 = 2(1+√2)²/π < 3.711, and 𝒩 = (P+[−δ,δ])∖T. Then*
 **|𝒩| ≤ K_0δ|T|/(v−K_0δ), and |P+[−δ,δ]| ≤ |T|·v/(v−K_0δ).**
*Proof.* Let r = ϱδ, ϱ > 1. For z ∈ ℝ∖T u(z) = 0, so by the Riesz–Jensen formula the mean of u over the circle |w−z| = r is
 (2) M_z(r) = (1/π)∫_{ℝ∖T}X(x)log⁺(r/|x−z|)dx.
Let z ∈ 𝒩. There is ξ ∈ P with |ξ−z| ≤ δ. As u is subharmonic and ≥ 0, the Poisson integral on the disc of radius r around z gives v ≤ u(ξ) ≤ ((r+δ)/(r−δ))M_z(r) = ((ϱ+1)/(ϱ−1))M_z(r). We integrate this over z ∈ 𝒩 (|𝒩| ≤ 2δ·#T < ∞), use (2) and X = 1+(X−1):
  v|𝒩| ≤ ((ϱ+1)/(π(ϱ−1)))[∫_{𝒩}∫_ℝ log⁺(r/|x−z|)dx dz+∫_{ℝ∖T}(X(x)−1)∫_ℝ log⁺(r/|x−z|)dz dx].
As ∫_ℝ log⁺(r/|s|)ds = 2r and because of (1), the bracket is ≤ 2r(|𝒩|+|T|). So v|𝒩| ≤ Kδ(|𝒩|+|T|), K = 2ϱ(ϱ+1)/(π(ϱ−1)). For ϱ = 1+√2 this is K = K_0. The first claim follows; P+[−δ,δ] ⊂ T∪𝒩 gives the second one. ∎

*Remarks.* (1) On T∖P u < v, so the part T∖P can be removed at the price H·v, H = |hull S| (bound for one frequency interval). Thickening by γ/2 on both sides (δ = γ/2) costs the factor 1+1.856γ/(v−1.856γ). (2) [numerical, code/thick.py] The largest value of |𝒩|(v−K_0δ)/(δ|T|) found in an adversarial search (up to 8 components) is .16, against 3.71 in the lemma; so the constant can still be improved. (3) In Theorem 2 of ANY_PARTNER_FINAL_D.md one may take T′ = P and v = (1.856a_0γ/H)^{1/2}(1+o(1)); the price of the light part and of the thickening is then ≈ 2(1.856a_0Hγ)^{1/2}.
