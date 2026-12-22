Curated by Paata Ivanisvili

# N010 — statements for a blind reconstruction (level 1: statements only)

Task: prove or refute each statement with an own proof, without reading any other file of this folder.

## Definitions

𝔻 is the unit disc, 𝕋 the unit circle, m the normalized arc length, |I| = m(I). For an arc I ⊂ 𝕋, Q_I = {z ∈ 𝔻 : z/|z| ∈ I, |z| ≥ 1−|I|}, and Q_𝕋 = 𝔻. H is a separable Hilbert space, d = dim H ≤ ∞. An *operator measure* on 𝔻 is a countably additive function μ of the Borel sets of 𝔻 with values in the positive bounded operators on H; for d < ∞ it is a finite measure with values in the positive d×d matrices ("M_d-valued"). H²(H) is the space of analytic f : 𝔻 → H with ‖f‖² = sup_{r<1} ∫_𝕋 ‖f(rζ)‖² dm(ζ) < ∞. For analytic f : 𝔻 → H the positive measure (dμ f,f) is defined by bilinearity for polynomials and by locally uniform approximation in general. Functions in L²(𝕋;ℂ^d) are extended to 𝔻 by the Poisson integral, functions in L²(𝕋²) to 𝔻² by the product Poisson integral.

- C(μ) = sup {∫_𝔻 (dμ f,f) : f ∈ H²(H), ‖f‖ ≤ 1} ∈ [0,∞].
- Int(μ) = sup_I ‖μ(Q_I)‖/|I|.
- μ̄(E) is the operator whose matrix in a fixed orthonormal basis is the complex conjugate of the matrix of μ(E); μ^∨(E) = μ({z : z̄ ∈ E}).
- For d < ∞ let J_μ : H²(ℂ^d) → L²(μ) be the embedding and (J_μ^*g)(ζ) = ∫(1−z̄ζ)^{-1} dμ(z)g(z). A(μ) is the least constant A such that ‖J_μ^*(1_{Q_I}x)‖²_{H²(ℂ^d)} ≤ A·(μ(Q_I)x,x) for all arcs I and all x ∈ ℂ^d.
- For a finite positive measure ν on 𝔻², C₂(ν) = sup {∫|f|²dν : f ∈ H²(𝔻²), ‖f‖ ≤ 1}; J_ν : H²(𝔻²) → L²(ν) is the embedding and (J_ν^*g)(ζ,ω) = ∫(1−z̄ζ)^{-1}(1−w̄ω)^{-1}g(z,w)dν(z,w). For an open set U ⊂ 𝕋², S(U) is the union of the sets Q_I×Q_J over all I×J ⊂ U.

A set T in a metric space is *covered by M balls of radius r* if it is contained in the union of M balls of radius r.

c, C denote absolute positive constants; c_ε > 0 depends only on ε.

**May be used without proof:** c·Int(μ) ≤ C(μ) ≤ C log²(d+1)·Int(μ) for M_d-valued μ, and the power of the logarithm is sharp (Nazarov–Treil–Volberg, Katz, Goldberg, Nazarov–Pisier–Treil–Volberg); the scalar Carleson embedding theorem on 𝔻; standard facts on H^p spaces and standard concentration inequalities.

## Statements

**S1.** For every H and every operator measure μ,

c·C(μ) ≤ sup_F sup_I |I|^{-1} ∫_{Q_I} (dμ F,F) ≤ C·C(μ),

F over all analytic F : 𝔻 → H with ‖F(z)‖ ≤ 1 for all z. The same with F restricted to those with ‖F‖ = 1 a.e. on 𝕋. Equivalently, C(μ) is comparable to sup_Φ Int(Φ*μΦ), Φ over all analytic functions with values in the contractions of H.

**S2.** For every ε ∈ (0,1) there is c_ε > 0 such that for every d ≥ 2: let T be a subset of the unit ball of L²(𝕋;ℂ^d) that is covered by exp(exp(d^{1−ε})) balls of radius 1/d in the metric sup{|f(z)−g(z)| : |z| ≤ 1−e^{−d}}. Then there is an M_d-valued measure μ, a finite sum of point masses of rank one in {|z| ≤ 1−e^{−d}}, with ∫(dμ f,f) ≤ 1 for all f ∈ T and C(μ) ≥ c_ε log² d.

**S3.** For every ε ∈ (0,1) there is c_ε > 0 such that for all 1 ≤ N ≤ d, d ≥ 2: let 𝒯 be a set of analytic functions Θ on 𝔻 with values in the contractions ℂ^N → ℂ^d that is covered by exp(exp(d^{1−ε})) balls of radius 1/d in the metric sup{‖Θ(z)−Θ'(z)‖ : |z| ≤ 1−e^{−d}}. Then there is an M_d-valued μ with ∫(dμ Θg,Θg) ≤ ‖g‖² for all Θ ∈ 𝒯, g ∈ H²(ℂ^N), and C(μ) ≥ c_ε(log d/log(N+1))².

**S4.** (a) The unit ball of H²(ℂ^d), d ≥ 2, is covered by exp(exp(Cd)) balls of radius 1/d in the metric of S2. (b) Let k ≤ exp(d^{1−ε}) and let 𝓕 be the set of all functions Θx, |x| = 1, Θ a rational inner d×d matrix function of McMillan degree at most k; or the set of all functions z^{N_1}z^{N_2}⋯z^{N_k}x, |x| = 1, N_i self-adjoint d×d matrices with spectrum in {0,1,2,…}. Then for d ≥ d₀(ε) there is an M_d-valued μ with ∫|h|²(dμ F,F) ≤ ‖h‖² for all F ∈ 𝓕 and h ∈ H², and C(μ) ≥ c_ε log² d.

**S5.** Let dim H = ∞ and let T be a subset of the unit ball of H²(H). Suppose that for some ε > 0 there are pairwise orthogonal subspaces H_i of finite dimension d_i → ∞ such that for each i the set of the projected functions P_{H_i}f, f ∈ T, satisfies the hypothesis of S2 with d = d_i. Then there is an operator measure μ with sup_{f∈T} ∫(dμ f,f) < ∞ and C(μ) = ∞.

**S6.** (a) C(μ^∨) = C(μ̄) for every μ. (b) For every d ≥ 2 there is an M_d-valued μ with C(μ̄) ≤ C and C(μ) ≥ c log² d. (c) Let S be a function on the set of M_d-valued measures with S(μ̄) = S(μ) for all μ, or with S(μ^∨) = S(μ) for all μ, and suppose S(μ) ≤ C(μ) ≤ L·S(μ) for all μ. Then L ≥ c log² d. (d) If dim H = ∞, there is an operator measure μ with C(μ̄) = C(μ^∨) < ∞ and C(μ) = ∞.

**S7.** For every finite M_d-valued measure μ, c·Int(μ) ≤ A(μ) ≤ C(μ) ≤ C log(d+1)·A(μ).

**S8.** For every ε ∈ (0,1) there is c_ε > 0, and for every d ≥ 2 a finite set Z = Z(d,ε) ⊂ {|z| ≤ 1−e^{−d}}, such that: let T be as in S2, and let 𝒢 be a set of functions g : Z → ℂ^d for which there are s ≤ exp(exp(d^{1−ε})) functions g_1,…,g_s such that for every g ∈ 𝒢 there are i and c ∈ ℂ with |g(z)−cg_i(z)| ≤ d^{−1}|cg_i(z)| on Z. Then there is an M_d-valued measure μ on Z with ∫(dμ f,f) ≤ 1 for all f ∈ T, ‖J_μ^*g‖² ≤ ∫(dμ g,g) for all g ∈ 𝒢, and C(μ) ≥ c_ε log d. In particular the factor log(d+1) in S7 is sharp.

**S9.** For every ε ∈ (0,1) there is c_ε > 0 such that for every D ≥ 2: (a) let T be a subset of the unit ball of L²(𝕋²) that is covered by exp(exp(D^{1−ε})) balls of radius 1 in the metric sup{|f(z,w)−g(z,w)| : |z|,|w| ≤ 1−e^{−D}}. Then there is a finite positive measure ν on {|z|,|w| ≤ 1−e^{−D}} with ∫|f|²dν ≤ 1 for all f ∈ T and C₂(ν) ≥ c_ε log D. (b) For every family 𝒰 of at most exp(exp(D^{1−ε})) open subsets of 𝕋² there is such a ν with ν(S(U)) ≤ |U| for all U ∈ 𝒰 and C₂(ν) ≥ c_ε log D.

**S10.** For every D ≥ 2 there is a finite positive measure ν on {|z|,|w| ≤ 1−e^{−D}} with ‖J_ν^*1_{Q_I×Q_J}‖²_{H²(𝔻²)} ≤ C·ν(Q_I×Q_J) for all arcs I, J, and C₂(ν) ≥ c(log D)^{1/2}.
