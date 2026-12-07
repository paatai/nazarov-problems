# AUDIT — dirichlet-convex (N137 / P006-Q3)

## Blind reconstruction, level 1 (bc-814fb154…, `blind_reconstruction.md`), finished 2026-12-07 00:07 PT
Given only Claim C (axis-parallel ellipses E_{a,b}: the limit ρ(a,b) = lim L_λ/L̃_λ exists and max{1, 0.0864 log(a/2b)} ≤ ρ ≤ 3.12 + 0.434 log⁺(a/2b);
hence no absolute C for convex W). Verdicts: (1) decisive lower bound **VALID**, ρ ≥ κ log(a/(2b)) with κ = π/(4√3 B(½,¼)) = 0.08647, also
ρ ≥ 0.12228 log(a/b) − 0.11767; (2) existence of the limit **VALID** (ρ depends only on a/b); (3a) ρ ≥ 1 **VALID**; (3b) upper bound **VALID**, in the
stronger form ρ ≤ 2.893 (a/b ≤ 2), ρ ≤ 2.989 + 0.2901 log(a/(2b)) (a/b ≥ 2); consequence (no absolute C) **VALID**. Supplement, not part of the
claim: ρ/log(a/b) → Γ(¾)/(2Γ(¼)) = 0.16899 (via a standard Lindeberg bound), consistent with constructor A's numerical slope ≈ 0.169.
Numerics (evidence): direct ratios agree with the limit formula within 0.05–0.7% for a/b ≤ 512.
Coordinator's comparison with `constructor_A.md` (§3–§4): the same route — Poisson summation of a smoothed indicator, joint equidistribution of the
phases λh(ξ+m) (non-degeneracy because h(·+m) is singular at −m; constructor's Lemma B3), the random-phase limit (Theorem B), and the column m₁ = 0
aliases for the log(a/b) growth (Corollary C); the constant 0.0864 is the same expression π/(4√3 B(½,¼)) in both. Hostile audit pending.

