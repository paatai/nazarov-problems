# AUDIT — target disc-capacity (P026-Q2, problem N147)

## Claims under audit (constructor A, finished 2026-12-07 13:14 PT; `constructor_A.md`)
- Precise formulation fixed in `NOTE.md` §2: Q-δ₀ (main, open) and Q-log (open); variants V-G (Green capacity), V-int, V-atomic.
- Theorem A (Green capacity): for every subharmonic u ≤ 0 on 𝔻, cap_𝔻(A_{cδ}) ≥ (cap_𝔻 E)^c, sharp (equality for m log|φ_a|).
- Theorem B, Corollary B1 (logarithmic capacity): E ⊂ D̄(0, r) ⇒ cap A_{cδ} ≥ (1 − r^{2c})σ_E^{−c}(cap E)^c; near the circle the loss η^{1−c} (sharp).
- Lemma C0, Proposition C (Möbius family): Q-unif false for every γ < 1; Q-κ false for every fixed δ; loss (δ/log(1/cap E))^{1−c}.
- Lemma S (one atom of mass m: local background bound ≤ min{m log(1/(1−|a|²)), m log(e/m)}).
- Open: Q-δ₀, Q-log; missing lemma (§8) and a stopping-time step.

## Launched (2026-12-07 13:14 PT)
- Hostile audit (all claims, faithfulness of the formulation, literature): bc-741af934… → `audit_hostile.md`.
- Blind reconstruction, level 1 (`blind_statements.md`: P1 = Thm A, P2 = Thm B + Cor. B1, P3 = Lemma C0 + Prop. C, P4 = Lemma S): bc-9891a955… →
  `blind_reconstruction.md`.

## Blind reconstruction, level 1 (bc-9891a955…, `blind_reconstruction.md`), finished 2026-12-07 14:01 PT — recorded by the coordinator
From `blind_statements.md`, `NOTE.md` §§1–3 and the source only, own proofs. **P2, P4 VALID; P1, P3 VALID WITH FIXES**:
- P1 (Theorem A): via the Green equilibrium potential p of a compact K ⊂ E and its truncation min(p, cV); fix: the equality case for u = m log|φ_a|
  requires E = A_δ.
- P2 (Theorem B, Corollary B1): VALID with no mass bound (kernel comparison plus {p ≥ cV} ⊂ D̄(0, r^c)); the factor η^{1−c} is sharp within 𝒜
  (the mq = 1 family).
- P3 (Lemma C0, Proposition C): the formula, both inequalities and the two "no bound" consequences hold; fix: "loss of order
  (δ/log(1/cap E))^{1−c}" is two-sided only when δ/m ≳ log(1/m) (e.g. fixed δ).
- P4 (Lemma S): VALID even as literally written (μ′(ℂ) ≤ 1); the first bound needs no mass condition; the second by integrating the circle
  constraint against harmonic measures.
- Formulation: Q-δ₀ is a faithful reading of the source; a constant harmonic part and the dependence on δ₀ are forced; P1–P4 do not settle it; the open
  case is E near 𝕋.
Status: P1–P4 blind-verified (P1, P3 with fixes); hostile audit (bc-741af934…) running.

