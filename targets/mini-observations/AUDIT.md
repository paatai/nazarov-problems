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
- Pending (`audit_hostile.md`); O2′ to be checked separately.
