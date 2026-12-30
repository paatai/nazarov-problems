Curated by Paata Ivanisvili

# N213, Line V: statements for a blind reconstruction (no proofs)

X = {-1,1}^n with the uniform probability measure μ, E mean, w_S Walsh functions, Nw_S = |S|w_S, P_t = e^{-tN}. For B ⊂ {1,…,n} let s_Bu(x) = u(x with the coordinates in B flipped). A flip generator is 𝒩 = Σ_Bc_B(1-s_B)/2, c_B >= 0; R_t = e^{-t𝒩}. M_w = multiplication by w. For a positive semidefinite operator S ≠ 0 on L²(X) and r > 1 let Θ_r(S) = min{‖w‖_r : w >= 0, S <= M_w}.

**S1 (four-point inequality).** Let m > 1 and let g > 0 be a function on a set with four elements on which two commuting involutions i, j act freely with ij ≠ 1. Put G = g^m, D_iu = (u-u∘i)/2. Then
 Σ_x [ D_iG·D_jG/g^{m-1} + ((m-1)/2)(D_ig·D_jG+D_jg·D_iG) - m g^{m-1}D_ig·D_jg ] >= 0. When is there equality?

**S2.** Let q > 2, g > 0 on X, G = g^{q-1}, w = g^{q-2}, 𝒩 a flip generator. Then E[(𝒩G)²/w+(q-2)𝒩g·𝒩G-(q-1)w(𝒩g)²] >= 0.

**S3.** Let F >= 0, F ≠ 0, on X and q > 2. Then t ↦ log‖R_t : L^q(μ) → L²(F dμ)‖ is convex on [0,∞). More generally t ↦ log Θ_r(R_t𝖡R_t) is convex for every r > 1 and every positive semidefinite operator 𝖡 ≠ 0 with a non-negative kernel.

**S4.** Let p > 2, q = 2p/(p-2), λ >= 1, f ≠ 0 real with f̂(S) = 0 for |S| < d. Suppose that for every σ > 0 the supremum of E⟨Sg,g⟩/‖|g|‖_q² over all vector valued g on X, S = P_{λσ}M_fP_{2σ}M_fP_{λσ}, is attained by a scalar g > 0. Then
 E R NR + λE|f|^{(p+2)/2}N|f|^{(p-2)/2} >= d E|f|^p, R = |f|^{p/2}sgn f, and E|f|^{p-2}fNf >= (4(p-1)/(p²(1+λ))) d E|f|^p.

**S5.** For every q > 2 there are n and φ : X → ℝ such that σ ↦ log Θ_{q/(q-2)}(|P_σφ⟩⟨P_σφ|) is not convex. (The theorem of Heilman and Ivanisvili may be used: for every exponent s in (1,2) and δ > 0 there are D and φ ≠ 0 with φ̂(S) = 0 for |S| < D and ‖Nφ‖_s <= δD‖φ‖_s.)
