# Blind reconstruction — statements only (target hinf-large, problem N140)

Allowed reading: `NOTE.md` §§1–5 (source quotes, precise statement, ambiguities fixed, known results, case split, false routes — NOT §6, the claim ledger),
the final paper `paper/large-spaces/main.tex` (our verified paper on the related problems N141/N142 from the same source; its lemmas may be cited), the
published literature (download to /tmp only). Forbidden: `constructor_A.md`, `code_A/`, NOTE §6, every audit file, `AUDIT.md`.

Notation (NOTE §2). 𝕋 unit circle, m normalized arc length; H² ⊂ L²(𝕋) (boundary values), P_+ the Riesz projection, ⟨u, v⟩ = ∫ u v̄ dm; H^∞ = H² ∩ L^∞;
A = disc algebra. For ψ ∈ L²: ‖ψ‖_* := sup{|⟨f, ψ⟩| : f ∈ H^∞, ‖f‖_∞ ≤ 1} (= dist_{L¹}(ψ̄, H¹_0)). Hypotheses on ψ_j ∈ H² (j ∈ J):
(B_ℝ) ‖Σ c_j ψ_j‖_2 ≤ (Σ c_j²)^{1/2} for all finitely supported REAL (c_j); (N_β) ‖ψ_j‖_* ≥ β > 0 for all j.
Constants: c_1 = π/4 − ½ log 2, c_2 = 1/(2c_1), K_0 = 4(1 + 32√2 c_2²/e) ≈ 90.456, (π/2)K_0 ≈ 142.09.

## Claims to reconstruct (prove or refute each, with your own proof)

**H1 (H^∞ is large in H², uniformly).** Under (B_ℝ) and (N_β), for every (a_j) with a_j > 0 and Σ a_j² = 1 there is F ∈ H^∞ with ‖F‖_∞ ≤ (π/2)K_0 β^{−4}
(< 143 β^{−4}) and |⟨F, ψ_j⟩| ≥ a_j for all j. (Any proof with some constant C(β) depending only on β also settles the question; record the constant you get.)

**H2 (the disc algebra is large).** The same with F ∈ A, for any constant C > (π/2)K_0 β^{−4}.

**H3 (non-uniform version).** Under (B_ℝ) alone, for a_j ≥ 0 with Σ a_j² ≤ 1 there is F* ∈ H^∞ with ‖F*‖_∞ ≤ π/2 and |⟨F*, ψ_j⟩| ≥ a_j ‖ψ_j‖_*⁴ / K_0 for every j.

**H4 (weaker conclusions).** Under (B_ℝ) and (N_β) there are solutions F ∈ BMOA, and F ∈ H^p for every p < ∞, with norms bounded by 3π β^{−2} (state the
precise norms you obtain).

**H5 (lower bound).** Any uniform constant satisfies C(β) ≥ 1/β; and Nazarov's real-variable example forcing C ≥ c β^{−2} for L^∞ does not transfer
(e.g. F = 1 + iz handles it) — say whether a lower bound better than 1/β holds for H^∞.

Hint for orientation only (you are free to use any method): Nazarov's argument for L^∞ minimizes a smooth convex functional and uses its gradient; the
difficulty for H^∞ is that there is no explicit nonlinear projection onto the ball of H^∞.

## Output
Write `targets/hinf-large/blind_reconstruction.md`: a status line, a verdict table (VALID / VALID WITH FIXES / INVALID / INCONCLUSIVE per claim, with the
key idea), then complete proofs or counterexamples. Code (if any) in `code_blind/` (single-threaded, < 1 MB). Numerics are evidence only.
