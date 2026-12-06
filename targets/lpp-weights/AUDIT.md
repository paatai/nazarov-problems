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
- Agent: fresh subagent; file `blind_reconstruction.md` (Phase 1 before opening the target files).
- (A) **VALID**: the five places where DKNPS use finiteness of Θ identified and replaced; case split on whether the top of the support is an
  atom (not an atom: union bounds replace DKNPS Lemmas 9–12; an atom: those lemmas adapted without the gap assumption); matches constructor A's
  case split and surgery, no gap.
- (B) **VALID**: the defeating event is one weight of order n at the end of a straight path (or d−1 weights at the corners of a staircase),
  giving a unique maximal path with probability > e^{−εn} infinitely often, for every ε > 0. Note: NOTE's Statement B and constructor A's proof
  assume E|ω_0| < ∞; the blind's Lemma B.1 removes that assumption, but this extension has NOT been hostile-audited (not claimed).

## Conclusion, 2026-12-06 08:39 PT
Theorem A (with the cosmetic fixes) and Prop B (as stated, with E|ω_0| < ∞): hostile + blind VALID ⇒ **verified (passed hostile audit and blind
reconstruction)**: the DKNPS theorems extend to countable atomic weights with exponential moments, and an exponential upper tail is necessary for
the rate e^{−δn}. The integrability-free form of B is not verified. Open: whether the lower exponential moment is needed (missing lemma: many
turns under an exponential upper tail and E ω^− < ∞).
