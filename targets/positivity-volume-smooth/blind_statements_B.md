Curated by Paata Ivanisvili

# N084(b), smooth metrics, Part II: Setting and Claims (for a blind reconstruction)

## Setting

**Sphere.** n ≥ 3. S^n ⊂ ℝ^{n+1} is the unit sphere, g_* the round metric. For a smooth Riemannian metric g on S^n, Δ_g is the Laplace–Beltrami operator (Δ = Σ∂_i² for the flat metric), an eigenfunction is a real function f ≢ 0 with −Δ_gf = λf, B_g(x,r) is the metric ball, Vol_g the Riemannian volume. "Every C^∞ neighbourhood of g_*" refers to the C^∞ topology on smooth metrics.

**Notation in ℝⁿ.** y = (y′,y″) ∈ ℝ²×ℝ^{n−2}; B(y,r) is the open Euclidean ball; |E| is the Lebesgue measure; D^jφ is the tensor of the derivatives of order j; D²φ(u,v) the Hessian as a bilinear form. Fix ε₁ ∈ (0,1), r₀ ∈ (0,1/8] and put Q₀ = {y: r₀ < |y′| < 1, |y″| < 1}.

**Definition (stratified profile).** Let τ ∈ (0,1], c₀ ∈ (0,1] and C_j ≥ 1 (j = 1,2,…). A *stratified profile of fineness τ with constants c₀, C_j* consists of the following objects with the following properties.

- **(S1)** Finitely many pairwise disjoint compact sets I_1,…,I_m ⊂ Q₀, each with smooth boundary and each the closure of its interior; real numbers ℓ_1,…,ℓ_m; finitely many points p_k and radii ρ_k ∈ [τ,1] such that the balls B_k = B(p_k,ρ_k) are pairwise disjoint and contained in Ω := Q₀ ∖ (I_1 ∪ … ∪ I_m).
- **(S2)** An open set G ⊃ closure(Ω) and a real function φ ∈ C^∞(G) with φ(y) = |y′|^{ε₁} in a neighbourhood of ∂Q₀ and on G ∖ Q₀; φ = ℓ_i on ∂I_i, and φ > ℓ_i at the points of Ω near ∂I_i.
- **(S3)** For every y ∈ closure(Ω) ∖ ⋃_kB_k there is a number ρ(y) ∈ [τ,1] with B(y,ρ(y)) ⊂ G such that, with A = |∇φ(y)|:
  τ² ≤ A ≤ τ^{−2}; |D^jφ| ≤ C_jAρ(y)^{1−j} on B(y,ρ(y)) for all j ≥ 1; and D²φ(y)(ν,ν) + D²φ(y)(v,v) ≥ τA/ρ(y) for some unit vector v orthogonal to ν = ∇φ(y)/A.
- **(S4)** For every k: ∇φ(p_k) = 0; D²φ(p_k) has exactly one negative eigenvalue −a₂ and n−1 positive eigenvalues, the largest of which is called A_k; all eigenvalues have absolute value ≥ c₀A_k, A_k − a₂ ≥ c₀A_k, and τ² ≤ A_k ≤ τ^{−4}. On B_k: |D^jφ| ≤ C_jA_kρ_k^{2−j} for all j ≥ 2; |∇φ(y)| ≥ c₀A_k|y−p_k|; and for y ≠ p_k D²φ(y)(ν,ν) + D²φ(y)(v,v) ≥ c₀A_k for some unit vector v orthogonal to ν = ∇φ(y)/|∇φ(y)|.

The *volume* of the profile is V = |{y ∈ Ω: |y′| < 1/2, |y″| < 1/2}|.

The existence of stratified profiles is **not** claimed here; it is a hypothesis of the claims below.

## Claims

**Theorem R.** Let n ≥ 3, ε₁ ∈ (0,1), r₀ ∈ (0,1/8].

1. *(Finite version.)* Suppose that for every ε > 0 there is a stratified profile with V ≤ ε; its fineness and its constants may depend on ε in any way. Then every C^∞ neighbourhood of g_* on S^n contains a smooth metric g with the following property: there are eigenfunctions f_j of −Δ_g with eigenvalues λ_j → ∞, points x_j with f_j(x_j) = 0, and radii r_j with cλ_j^{−1/2} ≤ r_j ≤ λ_j^{−1/2}, where c > 0 is an absolute constant, such that for D_j = B_g(x_j,r_j)
   Vol_g({f_j > 0} ∩ D_j) / Vol_g(D_j) → 0 as j → ∞.

2. *(Power version.)* Suppose that there are constants c₀, C_j (j ≥ 1), C_V, c_V > 0 and a sequence τ_i → 0 such that for every i there is a stratified profile of fineness τ_i with the constants c₀, C_j and with V ≤ C_V τ_i^{c_V}. Then every C^∞ neighbourhood of g_* on S^n contains a smooth metric g with f_j, λ_j → ∞, x_j, r_j, D_j as in 1 such that
   Vol_g({f_j > 0} ∩ D_j) ≤ λ_j^{−c} Vol_g(D_j) for all j, with c = (1−ε₁)·min(1,c_V)/50.

3. *(One profile.)* If there is one stratified profile, with volume V, then every C^∞ neighbourhood of g_* on S^n contains a smooth metric g with f_j, λ_j → ∞, x_j, r_j, D_j as in 1 such that Vol_g({f_j > 0} ∩ D_j) ≤ C_nV·Vol_g(D_j) for all j, where C_n depends only on n.
