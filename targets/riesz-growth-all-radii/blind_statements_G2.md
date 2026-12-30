Curated by Paata Ivanisvili

# N055, s = 2, all large radii: statements for a blind reconstruction (no proofs)

Setting: ℝ^d, d ≥ 4, s = 2, K(x) = x|x|^{-3}, μ ≠ 0 nice (μ(B(x,r)) ≤ Λr² for all x, r) and reflectionless for the 2-Riesz transform (definition of Jaye–Nazarov), 0 ∈ supp μ.

**Theorem G2.** There is ε = ε(d) > 0 such that R^{-1-ε}μ(B(0,R)) → ∞ as R → ∞ for all such μ.

Main steps (each can be tried separately). Notation: T a large radius, M = μ(B(0,T)), a = ∫_{|y|≥T/8}|y|^{-3}dμ, 𝐀 = ∫_{|y|≥T/8}|y|^{-3}(I-3ŷŷᵀ)dμ, θ(x,r) = μ(B(x,r))r^{-2}, Φ ∈ C_c^∞((½,4)) a bump with Φ = 1 on [1,2], F_r[ν](x) = r^{-2}∫Φ(|y-x|/r)dν, U_r = -r∂_rF_r, 𝔽(R) = ∬|U_r[χ_Rμ]|²(dr/r)d(χ_Rμ).

1. (Cubic estimate, effective field.) If the field of the charges in {|y| ≥ T/8} on supp μ∩B(0,2R), R ≤ T/32, differs from a fixed constant vector by at most 𝔣(R), 𝔣 non-decreasing, 𝔣(λr) ≤ Cλ²𝔣(r), and 𝔇^e(r) = Σ_{2^jr≤T/4}2^{-j}θ(0,2^jr)+(r/T)θ(0,T/2)+𝔣(r), then 𝔽(R) ≤ C(ε')𝔇^e(R)³R² for R ≤ T^{1-ε'}. (Input: 𝔽-type square functions are bounded by ∫|V|²dν, where V is the weak limit of K_δ∗ν; see `riesz-s2-sequence`.)
2. (Small gain.) There is β = β(d) > 0 with θ(0,r) ≤ C𝔇^e(ρ)(ρ/r)^{2/3-β} for 0 < r ≤ ρ ≤ T^{9/10}.
3. (Two levels.) Let t = (M/a)^{1/3} < T^{5/6}, let α_3 = λa be the third eigenvalue of 𝐀, and t_2 = (M/(λa))^{1/3} (if α_3 is not small, put λ = 1). If λT ≥ T^{ε_*}t_2, then supp μ∩B(0,T^{ε_1}t_2) lies in the T^{6ε_1}t_2²/(λT)-neighbourhood of a plane of dimension ≤ 2. If λT < T^{ε_*}t_2, then M ≥ cT^{1+9β/8-2ε_*}.
4. (Liouville theorem, any integer k ≥ 2.) Let ν ≥ 0 on ℝ^k satisfy, with 0 < A_1 < 1, a' > 0: ν(B(p,r)) ≤ Cρ^{-a'}(ρ/r)^{A_1}r^k for |p| ≤ ρ, r ≤ ρ, ρ ≥ 1; ∬|U_r[χ_ρν]|²(dr/r)d(χ_ρν) ≤ Cρ^{k-3a'}; ½∬(x-y)|x-y|^{-k-1}·(X(x)-X(y))dνdν = 0 for all Lipschitz fields X with compact support. Then ν = 0.
5. (End.) Compactness between the scales t_2²/(λT) and t_2 gives M ≥ T^{1+ε_*/2-small} in the first case of 3.
