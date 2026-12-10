# Blind statements F — uncentered-maximal-dimension (N029), sixth pass

Level 1: hypotheses and conclusions only. Work only from the isolated packet: `AUDIT_upto_pass5.md`, `NOTE.md`, `constructor_D_verified.md`
(the verified fourth-pass write-up), `paper_v4_main.tex` (the final paper, version 4: its verified results may be used as black boxes within their
exact hypotheses), `IJN_source.tex` (the source), `N029_problem_sheet.tex`, `ROLES.md`, and the published literature (in particular Bourgain's
dimension-free L² bound for the centred maximal operator of symmetric convex bodies, Amer. J. Math. 108 (1986)). Owner directive: absolute constants
suffice; do not optimize constants.

**Setting (as in the paper).** K ⊂ ℝⁿ is a centrally symmetric convex body, ‖·‖ = ‖·‖_K; 𝒦 = {c + rK}; for S = c + rK and λ ∈ [0,1],
λS = c + λrK; M_λ f(x) = sup{⟨f⟩_S : S ∈ 𝒦, x ∈ λS}; c_K(n,p,λ) = inf_{f≥0, f≠0} ‖M_λ f‖_p^p/‖f‖_p^p = (1 + ε*_K(n,p,λ))^p. For an open U ⊊ ℝⁿ
with |U| < ∞: Z = ℝⁿ∖U, δ(c) = min_{z∈Z}‖c − z‖, S_λ(c) = c + λ^{−1}δ(c)K (c ∈ U), ρ_{U,K,λ}(y) = ∫_U 1_{S_λ(c)}(y)|S_λ(c)|^{−1}dc (the λ-transport
of the paper), and the outside mass Out_λ(U) := ∫_Z ρ_{U,K,λ} = ∫_U |S_λ(c)∖U|/|S_λ(c)| dc. γ_n(λ) is the coverage constant of the paper
(ρ_{U,K,λ} ≥ γ_n(λ) on U; λ/(1+λ) < γ_n(λ) < 1), and A_K = ‖M_0^K‖_{L²→L²}.

**R1 (outside mass, every body).** There is an absolute C such that Out_λ(U) ≤ C(1−λ)|U| for all n, all K, all λ ∈ [½,1) and all open U ⊊ ℝⁿ
with |U| < ∞.

**R2 (outside mass, balls and cross-polytopes).** For K the Euclidean unit ball of ℝⁿ, and for K = B₁ⁿ = {‖x‖₁ ≤ 1}, there are ω_n(λ) with
ω_n(λ) → 0 as n → ∞ for each fixed λ ∈ (0,1), such that Out_λ(U) ≤ ω_n(λ)|U| for all open U ⊊ ℝⁿ with |U| < ∞.

**R3 (gain from an outside-mass bound).** Let λ ∈ (0,1], 1 < p < ∞, and suppose Out_λ(U) ≤ ω|U| for all open U ⊊ ℝⁿ with |U| < ∞, with
ε := γ_n(λ)/(p−1) − ω > 0. Then c_K(n,p,λ) ≥ 1 + η for some η > 0 depending only on ε, ω and A_K (increasing in ε, decreasing in ω and A_K).

**R4 (question (a) for balls and cross-polytopes).** Let K_n be the Euclidean unit ball of ℝⁿ, or K_n = B₁ⁿ. For every λ ∈ (0,1] and every
p ∈ (1,∞): inf_{n≥1} ε*_{K_n}(n,p,λ) > 0.

**R5 (every body, λ close to 1).** For every p > 1 there is λ_p < 1 such that inf_{n,K} ε*_K(n,p,λ) > 0 for all λ ∈ [λ_p, 1], the infimum over
all dimensions n and all centrally symmetric convex bodies K ⊂ ℝⁿ.

For each Ri report: proved (with your proof), false (with a counterexample), or not reconstructed; state any extra hypothesis you need.
Priority: R4, R1, R2, R3, R5. Numerics allowed as evidence only (one thread, each run under 10 minutes).
