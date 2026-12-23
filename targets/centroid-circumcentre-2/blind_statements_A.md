Curated by Paata Ivanisvili

# N121, second target: statements for a blind reconstruction

Definitions, hypotheses and conclusions only.

## Notation

d ≥ 2 is the dimension. A *convex body* K ⊂ R^d is a compact convex set with interior points. For a unit vector u:
* h_K(u) = max{⟨x,u⟩: x ∈ K}, and w_K(u) = h_K(u)+h_K(−u) is the width of K in the direction u;
* c(K) = |K|^{-1}∫_K x dx is the centroid; c(∂K) is the centroid of ∂K with respect to the (d−1)-dimensional surface measure;
* s(K) = d∫_{S^{d−1}} h_K(θ)θ dσ(θ) is the Steiner point; σ is the rotation invariant probability measure on the unit sphere S^{d−1};
* w̄(K) = ∫_{S^{d−1}}w_K dσ is the mean width; γ_d is the mean width of a segment of length 1; diam K is the diameter.

*The constant D_d.* For an affine function ℓ on [0,1] with ℓ ≥ 0 and ℓ ≢ 0 let I_j(ℓ) = ∫_0^1 t^jℓ(t)^{d−2}dt, j = 0, 1, 2 (ℓ^0 = 1). Then D_d is the maximum of I_2(ℓ)/I_1(ℓ)−I_1(ℓ)/I_0(ℓ) over all such ℓ. (D_2 = 1/6, D_3 = 1−√(2/3).)

"The constant C in an inequality is optimal" means: for this d the inequality becomes false for some K (and u) if C is replaced by a smaller number.

## Statements

**Theorem 1.** Let d ≥ 3. For every convex body K ⊂ R^d and every unit vector u
  |⟨s(K)−c(∂K),u⟩| < ((2d−3)/(2d−2))·w_K(u).
The constant (2d−3)/(2d−2) is optimal for every d ≥ 3.

**Theorem 1'.** Let d ≥ 2. Let K ⊂ R^d be a convex body whose orthogonal projection to the first coordinate axis is [0,1]. For t ∈ [0,1] let K_t = {y ∈ R^{d−1}: (t,y) ∈ K}. Let T be the smallest number in [0,1] with the following property: for every unit vector ω ∈ R^{d−1} the function t ↦ w_{K_t}(ω) is nonincreasing on [T,1]. Then
  ⟨s(K),e_1⟩ ≤ (1+T)/2 and ⟨c(∂K),e_1⟩ ≥ T/(2(d−1)).
Moreover: if for some unit vector ω ∈ R^{d−1} the function t ↦ w_{K_t}(ω) is nondecreasing on [0,1], then ⟨c(∂K),e_1⟩ ≥ 1/(2(d−1)).

**Theorem 2.** Let d ≥ 2. For every convex body K ⊂ R^d and every unit vector u
  |⟨c(∂K)−c(K),u⟩| ≤ D_d·w_K(u).

**Theorem 3.** Let d ≥ 2. For every convex body K ⊂ R^d
  |c(∂K)−c(K)| ≤ D_d·diam K and |c(∂K)−c(K)| < (D_d/γ_d)·w̄(K).
Both constants are optimal for every d ≥ 2.

## Remarks for the reader

* The last sentence of Theorem 1' does not follow at once from T = 1, because a nondecreasing width may be constant near t = 1; it is part of the claim.
* Theorem 2 and the first half of Theorem 3 are stated in the literature (for d = 2: F. Nazarov, D. Ryabogin, V. Yaskin, Discrete Comput. Geom. 73 (2025), 1016–1036; for d ≥ 3 an unrefereed preprint of 2026). The task is a proof that does not quote them.
