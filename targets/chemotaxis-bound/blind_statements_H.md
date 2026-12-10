# Blind statements H — chemotaxis-bound (N178), eighth pass

Level 1: hypotheses and conclusions only. Work only from the isolated packet: `AUDIT_upto_pass7.md` (the audit record through the seventh
pass), `NOTE.md`, `paper_v7_main.tex` (the final paper, version 7; its verified results may be used as black boxes within their exact
hypotheses; results marked (†) may not be used), `KNRY_source.tex` (the source, arXiv:2004.06441), `N178_problem_sheet.tex`, `ROLES.md`, and the
published literature. Owner directive: absolute constants suffice (thresholds may be huge); do not optimize constants.

**Setting (S)** (as in the paper, §1.4/§1.8): system (1.4) of the source in ℝ², radial data, ρ₂(·,0) = θη, η ∈ C_c^∞ radial, χ_{B₁} ≤ η ≤ 1,
supp η ⊂ B₂; ρ₁(·,0) ≥ 0 radial in L¹ ∩ H² of mass M₀, ρ₁(·,0) = 0 on B_{L/2}, L ≥ 8; γ = θχ; D(t) = ‖ρ₂(·,0)‖₁ − ‖ρ₂(·,t)‖₁ (consumed mass);
τ_C = inf{t : D(t) ≥ πθ/2}; M(r,t) = ∫_{B_r}ρ₁(x,t)dx.

**R1 (trapped reaction, long windows).** There are absolute γ₁ and c > 0 such that, for γ ≥ γ₁, t ≥ 0, w ≥ γ/4 and t + w ≤ τ_C:
D(t+w) − D(t) ≥ (c/γ)(1 − e^{−εθw}) M(½,t).

**R2 (trapped reaction, unit windows; Lemma T of the paper's open problem).** There are absolute γ₁, c > 0 and C such that, for γ ≥ γ₁, t ≥ 0
and t + 1 ≤ τ_C: D(t+1) − D(t) ≥ c γ^{−C}(1 − e^{−εθ}) M(½,t).

**R3 (upper bound in the gap regime).** Assume (S), supp ρ₁(·,0) ⊂ {L/2 ≤ |x| ≤ L}. There are absolute γ₀ and C such that, for γ ≥ γ₀, with
m := log min{εM₀L², M₀/θ} and Λ := m − log(Cγ): if Λ ≥ 1, then τ_C ≤ L²/Λ + γ/4 + C.

**R4 (two-sided formula).** Let c > 0. Assume (S), supp ρ₁(·,0) ⊂ {L/2 ≤ |x| ≤ L}, χγ/ε ≥ c and (1.6) of the source with B ≥ B₂(c). Put
Q* := max{γ, log min{εM₀L², M₀/θ}}. Then c₀L²/Q* ≤ τ_C ≤ C(L²/Q* + 1) with absolute c₀, C.

**R5 (static bound).** For γ ≥ 100 and every radial 0 ≤ ρ₂ ≤ θη with ∫(θη − ρ₂) ≤ πθ/2, the probability measure π_Φ ∝ e^Φ, Φ = χ(−Δ)^{−1}ρ₂,
satisfies ∫ρ₂ dπ_Φ ≥ cθ/γ with an absolute c > 0.

**R6 (failure of the source's formula).** There are parameter families satisfying (S), supp ρ₁(·,0) ⊂ {L/2 ≤ |x| ≤ L}, χγ/ε ≥ c and (1.6) with
B ≥ B₂(c), for which τ_C·max{γ, log(εM₀)}/L² → 0.

For each Ri report: proved (with your proof), false (with a counterexample), or not reconstructed; state any extra hypothesis you need.
Priority: R4, R3, R1, R6, R2, R5. Numerics allowed as evidence only (one thread, each run under 10 minutes).
