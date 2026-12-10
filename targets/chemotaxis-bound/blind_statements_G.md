# Blind statements G — chemotaxis-bound (N178), seventh pass

Level 1: hypotheses and conclusions only. Reconstruct proofs independently. Work only from the isolated packet: `AUDIT_upto_pass6.md`
(the audit record through the sixth pass), `NOTE.md`, `paper_v5_main.tex` (the final paper, version 5), `constructor_A_first_pass.md`,
`KNRY_source.tex` (the source, arXiv:2004.06441), `N178_problem_sheet.tex`, `ROLES.md`, and the published literature. Owner directive:
any absolute constants suffice (thresholds such as γ₀ may be huge); do not optimize constants.

**Setting (S).** System (1.4) of the source in ℝ²: ∂_tρ₁ − Δρ₁ + χ∇·(ρ₁∇(−Δ)^{-1}ρ₂) = −ερ₁ρ₂, ∂_tρ₂ = −ερ₁ρ₂, with radial data:
ρ₂(·,0) = θη, η ∈ C_c^∞ radial, χ_{B₁} ≤ η ≤ 1, supp η ⊂ B₂, ω := ‖η‖₁/π ∈ [1,4]; ρ₁(·,0) ≥ 0 radial in L¹ ∩ H², of mass M₀, with
ρ₁(·,0) = 0 on B_{L/2}, L ≥ 8; γ := θχ; D(t) := ‖ρ₂(·,0)‖₁ − ‖ρ₂(·,t)‖₁; τ_C := inf{t ≥ 0 : D(t) ≥ πθ/2}.
You may use: the global well-posedness, positivity and regularity facts of the source (§3), its radial mass comparison (Prop. 4.2–4.3) within
its exact hypotheses (check them for a general η with χ_{B₁} ≤ η ≤ 1), its radial mass equation, standard parabolic Harnack inequalities
(Krylov–Safonov), the Göing-Jaeschke–Yor law of hitting times of squared Bessel processes, and the verified lemmas of the paper (e.g. the
representation lemma lem:rep and the Lyapunov lemma lem:lyap); the paper's one-pass (†) results may not be used.

**R1 (general lower bound).** There is an absolute c > 0 such that for all γ > 0, ε > 0:
τ_C ≥ c L²/Λ_A, where Λ_A := max{1, γ, min{log⁺(εM₀L²), log⁺(M₀/θ)}}.
In particular τ_C ≥ c L²/γ (for γ ≥ 1) whenever εM₀L² ≤ e^{γ/8} or M₀/θ ≤ e^{γ/8}.

**R2 (trapping).** Let H be the flat-top potential (4.11) of the source with parameter γ, and X the diffusion dX = ∇H(X)dt + √2 dW. There are
absolute γ₁ and c₃ > 0 such that for γ ≥ γ₁, |z| = 1 and every u ≥ 1/2: P(|X^z_u| < 1/2) ≥ c₃.

**R3 (upper bound).** Assume (S), supp ρ₁(·,0) ⊂ {L/2 ≤ |x| ≤ L} and χγ/ε ≥ c > 0. There are an absolute γ₀ and constants C₀ = C₀(c), C₁
such that, if γ ≥ γ₀ and a := log(M₀/(C₀(γ/ε + θ))) ≥ 0, then τ_C ≤ C₁·min{L²/γ, L²/a} + C₁ (with L²/a := ∞ if a = 0).

**R4 (consequences).** Assume in addition the hypotheses of Theorem 1.1 of the source ((1.6) with B ≥ B₁(c)). Let Q := max{γ, log(εM₀)}.
(a) τ_C ≤ C(L²/Q + 1); in particular the additive log γ in (1.7) is not needed for such data.
(b) τ_C ≥ c L²/max{γ, log(εM₀) + min{2 log L, log⁺(1/(εθ))}}.
(c) If K ≥ 0 and min{L², 1/(εθ)} ≤ (εM₀)^K, then c_K L²/Q ≤ τ_C ≤ C(L²/Q + 1).

For each Ri report: proved (with your proof), false (with a counterexample), or not reconstructed; state any extra hypothesis you need.
Priority: R3, R2, R1, R4. Numerics allowed as evidence only (one thread, each run under 10 minutes).
