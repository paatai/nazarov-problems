Curated by Paata Ivanisvili

# Blind statements for constructor_CS.md (N017, Cotlar–Sadosky). Prove or refute. Do not open constructor_CS.md.

**Definitions.** T₁, …, T_M are Fourier multiplier operators on ℝⁿ, (T_jf)^ = m_j f̂, m_j ∈ C^∞(ℝⁿ∖{0}) homogeneous of degree 0, m_j(−ξ) = conj m_j(ξ). 𝒮₀ = the real Schwartz functions f with f̂ ∈ C_c^∞(ℝⁿ∖{0}). F = (f,T₁f,…,T_Mf). A *local annihilator* is a measurable function N on ℝⁿ with values in the real symmetric (M+1)×(M+1) matrices, ∫|N(x)|(1+|x|)^{−L}dx < ∞ for some L, such that ∫⟨N(x)F(x),F(x)⟩dx = 0 for all f ∈ 𝒮₀. A *certificate* for weights u, v ≥ 0 and C > 0 is a local annihilator with diag(Cu,−v,…,−v)+N ≥ 0 almost everywhere. (For n = 1 and the Hilbert transform the theorem of Cotlar and Sadosky says: ∫|Hf|²v ≤ C∫|f|²u for all f if and only if there is a certificate.)

**S1.** Let n ≥ 2, M = 1, T one single Riesz transform R_j. Then the local annihilators are exactly the constant matrices b(0,1;1,0), b ∈ ℝ. In particular a certificate exists only if v = 0 a.e.

**S2.** Let n ≥ 2, M = 1, m = m₁ not constant. Then every local annihilator is constant. If a certificate exists, then v ≤ b ≤ C′u a.e. for some constants b ≥ 0, C′.

**S3.** Let n ≥ 2, T = (R₁,…,R_n) the vector of Riesz transforms (m_j = −iξ_j/|ξ|). Every local annihilator is a polynomial, and a certificate for u, v, C exists if and only if there is a constant b with v ≤ b ≤ Cu a.e.

**S4.** Let ε_I ∈ {−1,1} for the dyadic I ⊆ [0,1), h_I the Haar functions, T_εh_I = ε_Ih_I, and suppose that for a.e. x the signs ε_I, I ∋ x, change infinitely often. Let N ∈ L¹([0,1)) have values in the real symmetric 2×2 matrices and ∫⟨N(f,T_εf),(f,T_εf)⟩dx = 0 for all finite linear combinations f of Haar functions. Then N = A(x)diag(1,−1), and A is constant on each maximal dyadic interval K with ε_K ≠ ε_{[0,1)}; conversely all these N have the property.

**S5.** Consequence: for R_j, for (R₁,…,R_n) (n ≥ 2) and for the T_ε of S4 there are weights u = v with T bounded on L²(u) for which no certificate exists.
