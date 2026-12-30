Curated by Paata Ivanisvili

# N213, line Q: statements for a blind reconstruction (no hints on the proofs)

Setting. γ: standard Gaussian measure on ℝⁿ; N = −Δ+x·∇; P_t = e^{−tN}. T_d (d ≥ 1): finite linear combinations of Hermite polynomials of degrees ≥ d, real-valued or with values in a Hilbert space. Norms in L^p(γ).

**Statement Q1.** For every p ≥ 2 there is c_p > 0, independent of n, d, f, such that for all f ∈ T_d
(a) ‖P_tf‖_p ≤ exp(−c_pdt/log(e/t))‖f‖_p for 0 < t ≤ 1, and ‖P_tf‖_p ≤ exp(−c_pdt)‖f‖_p for t ≥ 1;
(b) ‖Nf‖_p ≥ c_p(d/log(ed))‖f‖_p;
(c) for p > 2: Re∫|f|^{p−2}<f,Nf>dγ ≥ c_p(d/log(ed))∫|f|^pdγ.

**Statement Q2.** Let 1 < r < 2 and m ≥ 0. There is λ_0 = λ_0(r,m) such that for all λ ≥ λ_0, ρ_0 > 0, ρ_j = λ^jρ_0, all n, and every smooth g_0: ℝⁿ → [c,∞), c > 0, whose derivatives have at most polynomial growth, the function
 s ↦ log∫K_m^r dγ,  K_0 = P_{ρ_0s}g_0,  K_j = P_{ρ_js}(K_{j−1}^r) for j = 1,…,m,  is convex on (0,∞).

**Statement Q3.** Let (P_t) be a symmetric Markov semigroup on a finite probability space, 𝖫 its generator, E the mean; h_s > 0 a smooth family of functions, c, ρ, κ real numbers, R = R_0+ρs, K = P_Rh_s, F(s) = E K^{1+c}, Π = K^{1+c}/F (a probability density).
With A = 𝖫K/K, A_c = 𝖫(K^c)/K^c, M = A−A_c, Y = cA+A_c, ζ = (1+c)P_R(∂_sh_s)/K+ρY, and D_κ = ∂_s−κ∂_R acting on (s,R) ↦ (P_Rh_s)(x) for fixed x:
 (log F)'' = Var_Π(ζ−κM)+(ρ+κ)²E[Π M Y]+(1+c)E[Π D_κ²log K].
