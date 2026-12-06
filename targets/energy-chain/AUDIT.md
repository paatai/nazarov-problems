# AUDIT — target energy-chain (W001-Q7) — partial results

Claims: (A0, constructor_A.md) global existence and uniqueness in ℓ^∞, positivity; (B1, constructor_B.md) sup_j u_j(t) ≤ 1 + t (from
√(1+𝒮(t)) ≤ √(1+𝒮(0)) + t for the windowed excess 𝒮); (B2) sup_j u_j(t) ≤ 3/4 + √(9/16 + 1.122 t) (growth rate of Ψ at maximal windows
≤ c* = 1.1219). The uniform bound asked by Nazarov remains open (missing lemma ML-Ψ).

## Hostile audit
- Agent: fresh subagent, 2026-12-06 03:08 PT. File: `audit_hostile.md`.
- A0: **VALID WITH FIXES** — replace "well-posedness" by "existence and uniqueness" (or add the one-line Lipschitz-dependence estimate).
- B1: **VALID**. B2: **VALID** — both identities re-derive exactly; the supremum over windows is handled correctly (at the later time);
  the j = 0 window and infinite windows cause no problem; c* = 1.1218706108… certified by exact root isolation + interval arithmetic
  (not attained: true supremum ≈ 1.106, verified ≥ 1.0986 — constructor B's "1.0526 lower bound" statement is wrong, irrelevant to B2);
  truncated-chain simulations show no violation.

## Blind reconstruction (level 1)
- Pending (`blind_reconstruction.md`).
