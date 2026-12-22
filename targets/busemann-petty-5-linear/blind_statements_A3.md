Curated by Paata Ivanisvili

# Statements only: Problem 5 of Busemann and Petty in dimensions 5, 7 and 8 (problem N112, part A3)

Level 1: definitions, hypotheses, conclusions. (Level 2: `blind_hints_A3.md`; if you open it, say so in the report.)
**To be read after the blind reconstruction of part A2 is finished: everything in `constructor_A2.md` may then be used.**

## 1. Definitions

K ⊂ ℝⁿ is an origin-symmetric convex body (compact, convex, K = −K, with interior points), h(u) = max_{x∈K}⟨x,u⟩, ρ(u) = max{t > 0: tu ∈ K} for u ∈ S = S^{n−1}. |K∩u^⊥| is the (n−1)-dimensional volume. An ellipsoid is a linear image of the unit ball. E is the mean over S with the normalized measure, ∇ the gradient on S, x₊ = max(x,0). Rf(u) is the mean of f over S∩u^⊥; on the harmonics of even degree l it is the multiplication by ν_l = (−1)^{l/2}∏_{j=1}^{l/2}(2j−1)/(n−3+2j). λ_l = l(l+n−2).
 φ = log ρ, ψ = log h, y = |∇φ|², z = |∇ψ|², s = ⟨∇φ,∇ψ⟩, D = 1−ρ/h ∈ [0,1).
K is a *solution* if h(u)·|K∩u^⊥| does not depend on u. A *normalized solution* is a solution for which ∫_K x⊗x dx is a multiple of the identity and Eρ^{n−1} = 1. For it p = ρ^{n−1}, b = Rp, and there is a constant c with h = c/b.

## 2. Statements

**Lemma 1.** Let n ≥ 2 and let K ⊂ ℝⁿ be a convex body with 0 in its interior (symmetry is not needed). For all integers a and k ≥ 1
 E[(n−1)ρ^{a−1}D^k + ρ^{a−1}(aD^k−kD^{k−1}(1−D))·y + kρ^{a−1}D^{k−1}(1−D)·s] ≥ 0.

**Proposition 2.** Let n ≥ 3. *Data:* numbers c₁ ≤ c₂ and 0 < r < R; integers a₀ = n−1, a₁ = n+2, a₂, a₃; real symmetric 4×4 matrices T⁰, T¹; σ, τ ∈ ℝ⁴; η ∈ ℝ; Z > 0; affine functions μ₁, μ₂ of c; finitely many triples (α_j,κ_j,ω_j) with ω_j ≥ 0, pairs (t_j,k_j) with k_j ≥ 0, and triples (a_j′,k_j′,w_j) with a_j′ ∈ ℤ, k_j′ ∈ {1,2,…}, w_j ≥ 0. For ρ ∈ [r,R], h ∈ [ρ,H(ρ)], c ∈ [c₁,c₂], where H(ρ) = r²/ρ+((1−r²/ρ²)(R²−r²))^{1/2}, let b = c/h, D = 1−ρ/h, A² = ρ²/r²−1, B² = R²/h²−1, g_i = ρ^{a_i}−1, ġ_i = a_iρ^{a_i} (i = 0,…,3), and
 Φ = gᵀT⁰g+2(b−1)σᵀg+η(b−1)²+Σ_jω_j(g₀−α_jg₁+κ_j)²−μ₁(c)g₀−μ₂(c)(b−1)+((n−1)/ρ)Σ_jk_j(t_j−ρ)₊+(n−1)Σ_jw_jρ^{a_j′−1}D^{k_j′},
 K_y = ġᵀT¹ġ−Σ_{t_j>ρ}k_j+Σ_jw_jρ^{a_j′−1}(a_j′D^{k_j′}−k_j′D^{k_j′−1}(1−D)),
 K_s = −2bτᵀġ+Σ_jw_jk_j′ρ^{a_j′−1}D^{k_j′−1}(1−D).
With e = (1,0,0,0)ᵀ let M_l = T⁰+λ_lT¹+ν_l(eσᵀ+σeᵀ)+λ_lν_l(eτᵀ+τeᵀ)+(ην_l²−Zλ_lν_l²)eeᵀ. *Assume:*
 (S) M_l is positive definite for l = 4, 6, 8, …; M₂+(Σ_jω_j)eeᵀ is positive definite after removal of row and column 1; T⁰ is positive definite after removal of row and column 0 (numbering 0,…,3).
 (P) For all ρ, h, c as above (for ρ = t_j with both one-sided values of K_y) there are θ, θ₂ ≥ 0 with
  Φ−θD+θ₂B² < 0 and Φ−θD+θ₂B²+A²·(K_y+(K_s+θ)²/(4(Zb²+θ₂))) < 0.
*Conclusion:* there is no normalized solution K ⊂ ℝⁿ with c ∈ [c₁,c₂] and r ≤ h ≤ R on S.

**Theorem 1′ (computer-assisted proof).** Let n ∈ {5, 7, 8}, and let K ⊂ ℝⁿ be an origin-symmetric convex body such that h(u)·|K∩u^⊥| does not depend on u ∈ S^{n−1}. Then K is an ellipsoid. (No smoothness, no further symmetry, no closeness to a ball is assumed.)

## 3. What may be used

All of part A2 (after its reconstruction is finished); the classical inequalities for convex bodies; spherical harmonics. Computations are allowed if they are rigorous (exact or interval arithmetic). The numbers in `code_A3/certs_nN.txt` may be used as given numbers; their format is described at the head of `code_A3/verify3.cpp` (only the head should be read).

**Not claimed:** n = 3, n = 4; dimensions n ≥ 9; Problem 8; bodies that are not symmetric. (n = 6 is part A2.)
