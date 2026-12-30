Curated by Paata Ivanisvili

# Statements for a blind reconstruction (setting and claims only)

**Setting.** n, r ≥ 1. σ, w are r×r matrix measures on ℝⁿ: countably additive maps from the bounded Borel sets to the positive semidefinite complex r×r matrices; ‖f‖_σ² = ∫⟨dσ f,f⟩. (r = 1: locally finite positive measures.) Cubes have sides parallel to the axes, side length ℓ(Q), centre c_Q. k: {x ≠ y} → ℂ has continuous derivatives in x and in y up to order n+1 with
  |D_x^jk(x,y)|+|D_y^jk(x,y)| ≤ C₀|x−y|^{−n−j}, 0 ≤ j ≤ n+1 (no assumption on mixed derivatives),
k(x,x) := 0, k is bounded, and k(x,y) = 0 for |x−y| ≥ b with some b < ∞. Tf(x) = ∫k(x,y)dσ(y)f(y), T*g(y) = ∫k̄(x,y)dw(x)g(x). 𝒫: ℂʳ-valued polynomials on ℝⁿ of degree ≤ n. Let
  𝒜² = sup_Q tr(w(Q)∫_{ℝⁿ}dσ(y)/(ℓ(Q)+|y−c_Q|)^{2n})+sup_Q tr(σ(Q)∫_{ℝⁿ}dw(x)/(ℓ(Q)+|x−c_Q|)^{2n}),
  𝓑 = sup_{Q,p∈𝒫}‖T(1_Qp)‖_w/‖1_Qp‖_σ, 𝓑* = sup_{Q,p∈𝒫}‖T*(1_Qp)‖_σ/‖1_Qp‖_w (nonzero denominators).

**Claim 1.** ‖T‖_{L²(σ)→L²(w)} ≤ C(𝒜+𝓑+𝓑*), where C depends only on n, r, C₀ (not on b, sup|k|, σ, w).

**Claim 2.** Let r = 1, σ({t})w({t}) = 0 for all t ∈ ℝⁿ, and let 𝒜_h be defined like 𝒜 with ∫_{ℝⁿ∖Q} in place of ∫_{ℝⁿ}. Then 𝒜 ≤ C(n)𝒜_h.

**Rules.** Only textbook facts may be used. NOT allowed: any two-weight T1 theorem for singular integrals, in particular arXiv:2612.32079, and the files of the targets almost-intertwiners-testing and two-weight-general-kernels other than this one.
