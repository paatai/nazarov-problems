# AUDIT — target mini-observations (O1, O2, O4, O5)

## Blind reconstruction (level 1)
- Agent: fresh subagent, 2026-12-06 01:55 PT. File: `blind_reconstruction.md`.
- O1 (P077-Q2, one-sided bump insufficient): **VALID** — independently found the same tail example (w = 1_[0,1], v = max{1, x, 1−x} ~ 1+|x|);
  normalized bilinear form grows like √(log N). Minor fixes: the "normalized Φ" remark needs a constant for general Φ; the "localized"
  version is the same tail example rescaled/truncated (does not rule out tails).
- O2 (P026-Q1): **VALID for the literal claim** (½log(4x(1−x)) violates |E|^c for every δ > 0; ratio → 2^{c−1}). BUT the note's
  "constants only" framing and the claimed openness of the corrected form κ(c)|E|^c are **INVALID**: the family α log|z| + (1−α) log|z−2|
  + const gives ratio ≤ 4^c (2α)^{1−c} → 0 (numerically 0.027 at c = 1/2, α = 1e-3). New claim O2′: no bound of the form κ(c)|E|^c holds.
- O4 (P089-Q1 endpoint p = n/(n−2) for balls): **VALID** (inequality (1) of the source, ||M_0 f||_p ≥ A||f||_p with A > 1; a truncated
  Newtonian potential gives ratio 1 + O(1/log R)).
- O5 (W001-Q3 literal question false): **VALID** (same 2-adic construction with outer functions).

## Hostile audit
- Agent: fresh subagent, 2026-12-06 01:55 PT. File: `audit_hostile.md`.
- O1: **VALID WITH FIXES** — genuine counterexample to the question as literally posed (also a stronger single pair supported in [0,1]
  with v ≤ 1); folklore-level; the intended question (P087's two-condition separated bump conjecture) untouched. Fixes: explicit constant,
  explicit gluing condition, qualified weak-type remark.
- O2: **VALID WITH FIXES** — |E|^c fails, numbers check; and the corrected form κ(c)|E|^c is FALSE: κ(c) = 0 for every c ∈ (0,1), proved
  with masses m at 0 and 1−m at 2 — the same construction found independently (blind Phase 1) by the blind reconstructor (O2′).
- O4: **VALID**, apparently new; the endpoint lies outside the range the source asks about (complements the question).
- O5: **VALID** for Bohr almost periodicity; a variant also works for Besicovitch/Weyl almost periodicity.

## Conclusion
Hostile + blind both VALID ⇒ **verified (passed hostile audit and blind reconstruction)**, 2026-12-06 02:50 PT, for O1 (literal
question of P077-Q2: one-sided bump insufficient; folklore-level), O2′ (P026-Q1: no bound κ(c)|E|^c with κ(c) > 0 — the "ideal" bound fails
even up to constants; the question with exponent c+ε remains open), O4 (P089-Q1 endpoint p = n/(n−2) fails for balls; outside the
asked range), O5 (W001-Q3 literal question false; natural bounded version open).
