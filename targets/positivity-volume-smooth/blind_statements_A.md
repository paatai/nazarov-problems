Curated by Paata Ivanisvili

# Statements only: stratified profiles (target `positivity-volume-smooth`, problem N084(b), Part I)

## Setting
n ≥ 3. Points of ℝ^n are written y = (y′,y″) ∈ ℝ²×ℝ^{n−2}. |·| is the Euclidean norm, |E| the volume of a set E, B(y,r) the open ball. Fix 0 < ε₁ < 1 and 0 < r₀ ≤ 1/8 and put
 Q₀ = {r₀ < |y′| < 1, |y″| < 1}, G₀ = {r₀/2 < |y′| < 2, |y″| < 2}.
For a real function φ of class C² near y with ∇φ(y) ≠ 0 let ν = ∇φ(y)/|∇φ(y)| and
 J_φ(y) = max{ D²φ(y)(ν,ν) + D²φ(y)(v,v) : |v| = 1, v ⊥ ν }.
|D^jφ| is any fixed norm of the j-th derivative.

## Claims
**P1 (profiles of every fineness, power version).** There are constants τ_*, c₀, c_V ∈ (0,1), C_V ≥ 1 and C_j ≥ 1 (j = 1,2,…), depending only on n, ε₁, r₀ (C_j also on j; c_V only on n), such that for every τ ∈ (0,τ_*] there are: a real function φ ∈ C^∞(G₀); finitely many pairwise disjoint compact sets I_i ⊂ Q₀ and numbers ℓ_i; finitely many points p_k ∈ Q₀ and a radius ρ_* ∈ [τ,1]; with the following properties. Put Ω = Q₀∖⋃I_i and B_k = B(p_k,ρ_*).
1. φ = |y′|^{ε₁} on G₀∖Q₀ and in a neighbourhood of ∂Q₀.
2. Each I_i has diameter ≤ r₀ and smooth boundary and is the closure of its interior; φ = ℓ_i and ∇φ ≠ 0 on ∂I_i, φ < ℓ_i in the interior of I_i, φ > ℓ_i at the points of Ω near ∂I_i. The balls B_k are pairwise disjoint and contained in Ω.
3. The points p_k are the only critical points of φ in the closure of Ω. The eigenvalues of D²φ(p_k) are one negative number −a₂ and n−1 positive numbers; if A_k denotes the largest one, all of them have absolute value ≥ c₀A_k, A_k−a₂ ≥ c₀A_k, and τ ≤ A_k ≤ 1/τ. On B_k: |D^jφ| ≤ C_jA_kρ_*^{2−j} for j ≥ 2, c₀A_k|y−p_k| ≤ |∇φ(y)| ≤ C₁A_k|y−p_k|, and J_φ(y) ≥ c₀A_k for y ≠ p_k.
4. There is a function ρ with values in [τ,1] and Lipschitz constant ≤ 1/10 on the closure of Ω minus ⋃B_k such that for every y in this set, with A = |∇φ(y)|: τ ≤ A ≤ 1/τ; B(y,ρ(y)) ⊂ G₀; |D^jφ| ≤ C_jAρ(y)^{1−j} on B(y,ρ(y)) for all j ≥ 1; J_φ(y) ≥ τA/ρ(y).
5. |Ω| ≤ C_Vτ^{c_V}.

**P2 (finite version).** For every ε > 0 there is a function φ with the properties 1–4 of P1 for some τ = τ(ε) > 0 and with |Ω| < ε.

**P3 (literature).** P1 and P2 are not in print. The method (functions that satisfy such an inequality for the sum of two second derivatives, and local changes that preserve it) comes from two unrefereed manuscripts of 23 September 2026, DOI 10.83295/duty-da3s and DOI 10.83295/pfjx-26d3; sets I_i as in P1 do not occur there.
