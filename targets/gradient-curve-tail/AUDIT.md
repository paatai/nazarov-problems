# AUDIT — target gradient-curve-tail (P037-Q2)

Claims (constructor_A.md): [proved] P(τ_z > t) = e^{−2t}; Palm formula and sink-depth tail ≤ 14620 e^{−2K}; Theorem 1 P(ℓ_z > R) ≤ C R e^{−2R}
(window 2R − log R − C ≤ Λ(R) ≤ C R^{8/5}); reduction and tentacle lemma. [conditional on Lemma RS] Λ(R) ≤ C R^{3/2}(log R)^{1/4}.
Conjecture Λ(R) = R^{3/2+o(1)}. Exact order open.

## Hostile audit (+ literature)
- Launched 2026-12-06 10:00 PT (`audit_hostile.md`). Pending.

## Blind reconstruction (level 1)
- Agent: fresh subagent; file `blind_reconstruction.md` (Phase 1 before reading constructor_A.md).
- (T) **VALID**: P(τ_z > t) = e^{−2t} exactly for the flow Ż = −∇U (NSV's and our paper's convention; e^{−2κt} for Ż = −κ∇U), via Liouville
  (backward-flow Jacobian e^{−2t}) and the Z[i] mass-transport lemma of our gef-basins paper; the constructor's proof (different transport,
  uses area π) also correct.
- (L) **VALID**: own proof with C = 1 + e + 4e² < 34 (different route); the constructor's C ≤ 1.1·10⁵ checks step by step; far from sharp.
- Numerics (2·10⁶ samples): τ ~ Exp(2), E ℓ = π/4, P(ℓ > 3) ≈ 6·10⁻⁶ (vs the bound 3e^{−6} ≈ 7·10⁻³).
