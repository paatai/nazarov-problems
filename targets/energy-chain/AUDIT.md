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
- Agent: fresh subagent, 2026-12-06 03:08 PT. File: `blind_reconstruction.md`.
- A0 VALID (same local theory; wording fix: the uniqueness step must use the larger of the two solutions' bounds as Lipschitz constant).
  B1 VALID (the invariant √(1+𝒮) ≤ 1+t found independently). B2 VALID (c* = 1.1218706 ≤ 1.122 re-checked to 30 digits; an alternative end
  correction −½u_j gives 1.0918; neither functional can go below growth rate 1).

## Conclusion
A0 (existence and uniqueness; wording fixes), B1, B2: hostile + blind VALID ⇒ **verified (passed hostile audit and blind
reconstruction)**, 2026-12-06 03:50 PT. Partial results only: sup_j u_j(t) ≤ min{1 + t, 3/4 + √(9/16 + 1.122 t)}; the uniform bound asked by
Nazarov remains open (missing lemma ML-Ψ; round-3 constructor running).

---

# Claims C1–C4 (constructor_C.md)
## Blind reconstruction (level 1)
- Agent: fresh subagent, 2026-12-06 04:43 PT. File: `blind_reconstruction_C.md`.
- C2 VALID — independent proof (weighted energy anchored at 1/√2 with geometric weights), even slightly sharper:
  u_k ≤ 1/√2 + √((e/2)(k + 5/3)) (so u_k ≤ 100 for k ≤ 7252); constructor's proof checks line by line.
- C3 VALID — the rate e^{−ct} holds exactly; the pointwise convergence needs the margin j ≤ (1−δ)ct/ln 2 (stated correctly by the
  constructor).
- C4 VALID — the weighted distance is non-increasing for any common forcing (not only constant).
- No fixes needed.

## Hostile audit
- Pending (`audit_hostile_C.md`).
