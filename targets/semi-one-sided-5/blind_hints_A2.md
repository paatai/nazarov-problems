Curated by Paata Ivanisvili

# Hints for the second set (statements: blind_statements_A2.md); no proofs

1. Generating functions Σ_qL_q^{(α)}(x)z^q = (1−z)^{−α−1}exp(−xz/(1−z)) and Σ_{q≤n}L_q^{(α)} = L_n^{(α+1)}.
2. ⟨φ,C_k⟩ is the coefficient of δφ = 1 at k. Project φ (truncated) onto span{C_0, C_{k_1}, …, C_{k_j}} and compare with the conditions defining the
   minimizer.
3. C_k(M) = exp(−MA)z^k with A f = P_+(conj(g)f), g = 2Σμ̄̂(q)z^q (Toeplitz operators with antianalytic symbols multiply). Write the matrix of the C's as QR
   and differentiate R*α = (1,0,…,0)^T. Identify ⟨Ae_i,e_m⟩ + conj(⟨Ae_m,e_i⟩) with an integral against Re g = dμ̄/dm − 1 for smooth densities first.
4. Positive semidefiniteness of G, then induction on i with E_i′ = 2Σ_{m<i}E_m.
5. The map z^m ↦ L_m(u)e^{−u/2} is unitary onto L²(0,∞); the addition formula L_k(a+u) = Σ_mL_{k−m}^{(−1)}(a)L_m(u); evaluation at z = 1 becomes evaluation at u = 0.
6. Derivatives in M of cost² (first variation, as in Proposition 3(c) of the first set) and of D(M,n)²; Gronwall for the difference times e^{2M}.
7. Exact or high-precision linear algebra on the Gram matrix of the C_k.
