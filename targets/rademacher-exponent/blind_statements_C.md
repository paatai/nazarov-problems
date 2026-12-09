# Blind reconstruction C — statements only (target rademacher-exponent, problem N080, third pass)

Allowed reading: the final paper `paper/rademacher-exponent/main.tex` (version 2; you may cite any of its results within their exact
hypotheses — in particular Lemma `lem:basic`, Theorem `thm:dim` (dimension lemma) and its proof, Theorem `thm:turan` and Theorem `thm:turanL2`
(Nazarov's Turán lemmas), Remark `rem:atom`), `NOTE.md` §§1–3, the source `data/src/P090/` (Nazarov–Nishry–Sodin, "NNS"), and published
literature with precise references. Forbidden: `constructor_C.md`, `code_C/`, `audit_hostile_C.md`, `code_hostile_C/`, and git history of those.

Notation as in the paper: Q = Ω × 𝕋, μ = P ⊗ dm, φ_k = ξ_k e(kθ), L²_RF, random constants b ∈ L^∞(Ω); "admissible (E, f, b)" means E ⊂ Q
measurable with μ(E) > 0, f ∈ L²_RF, f ≠ 0, and ‖b‖_∞ ≤ ‖f‖/20. A ≥ 2 is the constant of the paper's L² Turán lemma for exponential polynomials
with real frequencies (exponent 2n − 1 for order n).

## Claims to reconstruct (prove or refute each, with your own proof)

**R1 (Turán lemma for the distance to a subspace).** Let α ∈ ℓ²(I) (I countable), λ: I → ℝ, x(θ) = (α_i e(λ_i θ))_{i∈I} ∈ ℓ²(I), let V ⊂ ℓ²(I)
be a subspace of dimension d ≥ 0 and F(θ) = dist(x(θ), V)². Then for every measurable G ⊂ [0, 1) with m(G) > 0,
∫_G F dm ≥ (m(G)/A)^{2d+1} ∫_0^1 F dm. (The exponent depends on d only, not on the number of frequencies.)

**R2 (dimension lemma for events).** For an event Ω₁ with p = P(Ω₁) > 0 let S be the operator on ℓ²(ℤ) with ⟨Sc, c⟩ = ∫_{Ω₁}|Σ c_k ξ_k|² dP.
Then the spectral subspace 1_{[0, p/2)}(S) ℓ² has dimension < c₀⁻¹ log(6/p), with c₀ as in the paper's dimension lemma.

**R3 (product sets: power 2).** Let E = Ω₁ × G with p = P(Ω₁) > 0, g = m(G) > 0, and let (E, f, b) be admissible. Then, with d the dimension in R2,
∫_E |f − b|² dμ ≥ (p²/10)(g/A)^{2d+3} ‖f‖². Hence ‖f‖² ≤ exp(C log(6/p) log(2A/g)) ∫_E |f − b|² dμ ≤ exp(C′ log²(2/μ(E))) ∫_E |f − b|² dμ with
absolute C, C′ (any event Ω₁, any measurable G, any random constant b). The constant 1/10 and the exponent 2d + 3 are the constructor's; a
different explicit form with the same consequence is acceptable.

**R4 (consequences).** (a) Unions of K product sets: ‖f‖² ≤ exp(C log²(2K/μ(E))) ∫_E |f − b|². (b) If every section E_ω depends only on
(ξ_j(ω))_{j∈J} with |J| = s, then ‖f‖² ≤ exp(C(s + 1) log(2/μ(E))) ∫_E |f − b|². (c) Stability: if R = Ω₁ × G and δ = μ(R ∖ E) is at most
exp(−C_{A′} log²(2/μ(E))) where μ(R) ≥ μ(E)^{A′}, then E satisfies the inequality with power 2.

**R5 (sharpness within product sets).** Up to the constant, the power 2 in R3 cannot be improved within product sets (the NNS extremal family
consists of product sets). Check this against NNS §4 and the paper.
