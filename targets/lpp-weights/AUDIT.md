# AUDIT — target lpp-weights (P121-Q2)

Claims (constructor_A.md; NOTE.md Statement A): Theorem A — for d ≥ 2 and i.i.d. purely atomic, non-degenerate weights with E e^{t|ω_0|} < ∞
for some t > 0, DKNPS Theorems 1 and 2 hold (exponentially many maximal paths with probability ≥ 1 − e^{−δn}, point-to-anywhere and
point-to-point in cones); Prop B — if E e^{tω^+} = ∞ for all t, both theorems fail.

## Hostile audit (+ literature)
- Agent: fresh subagent; file `audit_hostile.md`.
- Theorem A **VALID WITH FIXES** (cosmetic, no change of statement, constant or rate): an understated count in Prop 3′; a wrong one-line
  justification in L4 (the claim itself true); an equation reference; a missing parameter choice in Lemmas 9′–10′. The surgery, the chain bound
  replacing the uniform gap, the slab argument, uniformity in n and the cones all hold.
- Prop B **VALID** (one huge corner weight forces a unique maximal path with probability e^{−o(n)} along a subsequence, beating e^{−δn} for every δ).
- Numerics (d = 2, evidence): no surgery violations in ~40,000 instances; deliberately broken variants caught; path counts consistent with A.
- Novelty: both NEW AS FAR AS WE CAN TELL (nine citing works of DKNPS, arXiv, web).

## Blind reconstruction (level 1)
- Launched 2026-12-06 06:34 PT (`blind_reconstruction.md`). Pending.
