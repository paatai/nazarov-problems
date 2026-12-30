Curated by Paata Ivanisvili

# Blind statements (target two-weight-all-exponents). Statements only.

**Setting.** σ, w: locally finite positive Borel measures on ℝⁿ, n ≥ 1, common point masses allowed. 1 < p < ∞, 1/p+1/p′ = 1. Cubes R have sides parallel to the axes, side ℓ(R), centre c_R. Kernels: k: {x ≠ y} → ℂ, |D_x^jk(x,y)|+|D_y^jk(x,y)| ≤ C_j|x−y|^{−n−j} for all j ≥ 0 (derivatives in x and in y separately), k(x,x) := 0; no cancellation is assumed. χ ∈ C^∞ nondecreasing, χ = 0 on [0,1], χ = 1 on [2,∞), k_{a,b} = χ(|x−y|/a)χ(b/|x−y|)k(x,y), T_{a,b}f(x) = ∫k_{a,b}(x,y)f(y)dσ(y), T*_{a,b}g(y) = ∫\overline{k_{a,b}(x,y)}g(x)dw(x).
Tests: 𝒯_p(T) is the least constant with ‖(Σ_i|a_i|²|T1_{R_i}|²)^{1/2}‖_{L^p(w)} ≤ 𝒯_p‖(Σ_i|a_i|²1_{R_i})^{1/2}‖_{L^p(σ)} for all finite families of cubes and numbers; 𝒯*_{p′}(T) the same for (T*,w,σ,p′).

**S1.** Let |k(x,y)| ≥ c₀|x−y|^{−n} for all x ≠ y. Then sup_{a,b}‖T_{a,b}‖_{L^p(σ)→L^p(w)} ≈ sup_{a,b}(𝒯_p(T_{a,b})+𝒯*_{p′}(T_{a,b})), with constants that depend only on n, p, c₀ and the C_j.

**S2.** For every kernel of the class (no lower bound), bounded and with bounded range: ‖T‖_{L^p(σ)→L^p(w)} ≤ C(𝒜+𝒯_p(T)+𝒯*_{p′}(T)), C = C(n,p,C_j), where 𝒜 is the least constant with
‖(Σ_i|a_i|²(σ(R_i∖{x})/(ℓ(R_i)+|x−c_{R_i}|)ⁿ)²)^{1/2}‖_{L^p(w)} ≤ 𝒜‖(Σ_i|a_i|²1_{R_i})^{1/2}‖_{L^p(σ)} and the dual inequality.

**S3 (the case p = 2 of S2).** One-tailed A₂ conditions with holes and the tests ‖T1_R‖_{L²(w)}² ≤ 𝒯²σ(R), ‖T*1_R‖²_{L²(σ)} ≤ 𝒯²w(R) for all cubes imply ‖T‖_{L²(σ)→L²(w)} ≤ C(A₂^{1/2}+𝒯) for every smooth kernel, all n and all pairs σ, w.

**S4 (dyadic model of the core).** Let 𝒮 be a finite dyadic tree of cubes, σ a measure, f_P averages. For each Q ∈ 𝒮 let ℓ run through finitely many leaves at Q, with numbers κ_ℓ and vectors v_ℓ ∈ ℝ^D; for P ∈ 𝒮 and i ≤ D let μ_P^i be numbers. Suppose, with d(ℓ,P) the number of generations between Q(ℓ) and P,
(a) (μ_P^i)²Σ_{ℓ⊂P}2^{d(ℓ,P)}|v_ℓ^i|² ≤ σ(P) for all P and i; (b) Σ_{ℓ⊂S}|κ_ℓ+Σ_{S⊇P⊋Q(ℓ)}Σ_iμ_P^iv_ℓ^i|² ≤ σ(S) for all S.
Then Σ_ℓ|κ_ℓf_{Q(ℓ)}+Σ_{P⊋Q(ℓ)}f_PΣ_iμ_P^iv_ℓ^i|² ≤ C(D)∫|f|²dσ.
