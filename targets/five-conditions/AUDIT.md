# AUDIT — target five-conditions (P011-Q2)

Claims (constructor_A.md): N1 — {1.2, 1.3, T0-1, T0-2} ⇏ 1.1 (explicit level weights v = w = k+1 on [2^{−k−1}, 2^{−k})); partial table
({1.1, 1.3, T0-2} ⇏ 1.2, ⇏ T0-1; 8 of 32 fail-patterns, gluing lemma); necessary features (1.1 + K < ∞ ⇒ 1.2; ⇒ T0-1 conditional on NTV
Lemma 3.3; spine weights). N2, N3 open (constructor B launched).

## Hostile audit (+ literature)
- Launched 2026-12-06 09:52 PT (`audit_hostile.md`). Pending.

## Blind reconstruction (level 1)
- Agent: fresh subagent; file `blind_reconstruction.md` (Phase 1 before opening constructor_A.md; exact rational arithmetic over all dyadic
  intervals, both readings of I ⊆ J).
- (N1) **VALID**: own witness v = w = 1 + ⌊log₂(1/x)⌋ on (0,1), 1 elsewhere; (1.2), (1.3) with sharp constant 12, (T0-1), (T0-2) with sharp
  constant ≈ 18.542; ⟨v⟩⟨w⟩ = (k+2)² unbounded. Constructor A's constant 104 valid but not sharp.
- (P) **VALID**: own glued blocks; (1.1), (1.3), (T0-2) hold while (1.2) and (T0-1) fail together (linear growth). Constructor A's Prop 4.1
  correct up to two harmless slips (a factor 2 in one lower bound; a rounding) and an omitted check of the strict reading for the failing
  conditions (easily fixed).
