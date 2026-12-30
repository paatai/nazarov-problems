Curated by Paata Ivanisvili

# N132, blind statements for constructor_B2.md (level 1: statements only)
𝕋=ℝ/ℤ with normalised measure μ; spec f = support of the Fourier coefficients. C(E,Λ) = best constant in ‖f‖_2² ≤ C∫_E|f|²dμ for all f∈L²(𝕋) with spec f⊂Λ. 𝒵_R = all Λ⊂ℤ such that every nonzero integer has at most R representations λ−λ', λ,λ'∈Λ. A set Λ⊂ℤ is a B_3-set if every integer has at most one representation as a sum of three (not necessarily different) elements of Λ, up to order.
**Allowed tools** (paper/zygmund-union-transfer in the repository): the reduction lemma (Section "From many functions to one function"), and the proposition "The density is not close to a polynomial with few frequencies".

**Theorem 5.** For all J,R∈ℕ there is a function F_{J,R}:(0,1]→[1,∞) such that C(E,Λ)≤F_{J,R}(μ(E)) for every measurable E⊂𝕋 with μ(E)>0 and every Λ=Λ^{(1)}∪…∪Λ^{(J)}, where Λ^{(1)},…,Λ^{(J−1)} are B_3-sets and Λ^{(J)}∈𝒵_R. (Main case J=2: one B_3-set and one arbitrary set from 𝒵_R.)

**Proposition 6.** Let Λ⊂ℤ be finite, γ_1,…,γ_N∈L²(𝕋) orthonormal with spectra in Λ, ρ(λ,λ')=(1/N)Σ_lγ̂_l(λ)·conj γ̂_l(λ'), ρ_λ=ρ(λ,λ). Let A,B⊂Λ be disjoint, A a B_3-set, B∈𝒵_R, w(k)=Σ_{a∈A,b∈B,a−b=k}ρ(a,b), and for 0<τ≤1 let S_τ be the set of all k∈ℤ with Σ{ρ_a: a∈A, a−k∈B}≥τ. Then #S_τ<⌈2/τ⌉ if N≥R⌈2/τ⌉², and
 Σ_{k∉S_τ}|w(k)|² ≤ (R(τ+2N^{−1/2}))^{1/3}+1/N.
