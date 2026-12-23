Curated by Paata Ivanisvili

# Hints for `blind_statements_A.md` (read only if stuck)

1. *Folding.* Show Φ_{A_m} = Φ∘T_m+const and a_0(A_m) = 4m for A_m = mT_m⁴U_m², by the substitution z = w+1/w, W = w^m, t = T_m(z) in A_m(z)√(z²−4)dz. So H_{A_m}(J) = F(T_m(J)), and Theorem B is Theorem A for the blocks of T_m(J) after truncation.
2. *Gauge.* A_i = L_iV_i (polar decomposition), O_{i+1} = V_i^TO_i makes all A_i symmetric. The rotation changes no trace and no norm of the X, Y, Z, S. Two gauges with the same A_i differ by a constant rotation.
3. *Trace formula.* K = −E(G²−2)E with signs +,+,−,− has the blocks k_i, μ_i, A_iA_{i+1}. In y = x²−2 the polynomial Φ is cubic. Count closed paths of length ≤ 3: 2F(G) = M(G)+(cubic terms)+(quartic remainder of the logarithm).
4. *Sign.* k_i = −S_i−2h_{i−1}, so ½(h_i+h_{i+1}) = −¼S_{i+1}+(terms with X, Y). Average the cubic terms over two neighbouring sites; the leading term is ⅛Σtr S_i³.
5. *Interpolation.* If μ_n = π_n(y_{n+1}−y_n), then Σ|μ_n|³ ≤ CΣ(|y_n|⁶+‖π_{n+1}−π_n‖⁶+|μ_{n+1}−μ_n|²). Use it for the symmetric part of μ_i (y = ±B) and for h_i−h_{i+1} (y = ±(A_{i−1}−A_i)).
6. *The term without a sign.* For m ≥ 2 a cubic term tr b[w,s] remains (b = ½(h_i−h_{i+1}), s, w = symmetric and antisymmetric part of μ_i); w is ±½[D,B] up to smaller terms, D = A_{i}−A_{i+1}, B = B_{i+1}. Expand |(B+√−1D)(v+√−1u)|² with u = 2b, v = ±s.
