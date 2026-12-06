# AUDIT — target five-conditions (P011-Q2)

Claims (constructor_A.md): N1 — {1.2, 1.3, T0-1, T0-2} ⇏ 1.1 (explicit level weights v = w = k+1 on [2^{−k−1}, 2^{−k})); partial table
({1.1, 1.3, T0-2} ⇏ 1.2, ⇏ T0-1; 8 of 32 fail-patterns, gluing lemma); necessary features (1.1 + K < ∞ ⇒ 1.2; ⇒ T0-1 conditional on NTV
Lemma 3.3; spine weights). N2, N3 open (constructor B launched).

## Hostile audit (+ literature)
- Agent: fresh subagent; file `audit_hostile.md`.
- N1 (Thm 2.1) **VALID** (constant 12 sharp; best testing constant 96 ln 2 − 48 ≈ 18.54, so 104 is loose; also holds for the journal version's
  stronger testing forms). Gluing lemma and the 8 of 32 fail-sets **VALID**. Prop 4.1 **VALID WITH FIXES** (the (T0-1) lower bound is half the
  true value; harmless). Lemmas 1.1, 1.2, 5.1, Cor 1.3/1.4, Remark 1.5 **VALID** (Remark 1.5's conditional tag can be dropped). Lemma 5.2,
  Cor 5.3 **VALID**: the cited NTV Lemma 3.3 is true but its published proof has a gap, repaired by the auditor (C(1) ≤ 12√2), so both become
  unconditional (the repair itself is the auditor's; not blind-checked). §5.5(a) **VALID WITH FIXES** (state it at finite depth).
- Novelty: N1 and the partial table NEW AS FAR AS WE CAN TELL. Side finding: the journal version's remark that one A_∞ weight suffices is false.
- N2, N3 open (constructor B running).

## Blind reconstruction (level 1)
- Agent: fresh subagent; file `blind_reconstruction.md` (Phase 1 before opening constructor_A.md; exact rational arithmetic over all dyadic
  intervals, both readings of I ⊆ J).
- (N1) **VALID**: own witness v = w = 1 + ⌊log₂(1/x)⌋ on (0,1), 1 elsewhere; (1.2), (1.3) with sharp constant 12, (T0-1), (T0-2) with sharp
  constant ≈ 18.542; ⟨v⟩⟨w⟩ = (k+2)² unbounded. Constructor A's constant 104 valid but not sharp.
- (P) **VALID**: own glued blocks; (1.1), (1.3), (T0-2) hold while (1.2) and (T0-1) fail together (linear growth). Constructor A's Prop 4.1
  correct up to two harmless slips (a factor 2 in one lower bound; a rounding) and an omitted check of the strict reading for the failing
  conditions (easily fixed).

## Conclusion (so far), 2026-12-06 10:32 PT
N1 ({1.2, 1.3, T0-1, T0-2} ⇏ 1.1) and the partial table ({1.1, 1.3, T0-2} ⇏ 1.2 and ⇏ T0-1; 8 of 32 fail-patterns): hostile + blind VALID ⇒
**verified (passed hostile audit and blind reconstruction)**. Lemma 5.2 / Cor 5.3 (necessary features) and the repair of NTV Lemma 3.3: hostile
only. N2, N3 open; constructor B running.
