# AUDIT — target skeleton-topology (P037-Q6 = N068; twin P067-Q12)

Claims (constructor_A.md, unaudited; Question 12.5 itself is not settled): C1 (a.s. K locally finite and connected, faces = basins); C1′ (loop
saddle ⇔ isthmus; degree-1 vertex ⇔ loop saddle with zero-free bulb); C1″ (bridge vertices have degree ≥ 4 or carry an isthmus); C2 (patches
satisfy (T1), (T2)); C3 (soft realisation principle, 'modulo routine continuous dependence'); C4a (zero-free loops ⇔ interior critical point of a
Neumann potential, modulo routine points, a Melnikov sign and a corner gap); C4b (no zero-free loop with radially monotone bulb); C4d (max–saddle
births at generic folds); C5a (every finite patch of the square, honeycomb and triangular tilings occurs with positive probability;
computer-assisted certificates); C5b (vertices of degree ≥ N and monogon faces occur with positive probability); C6 ((R2) ⇒ no degree-3 maximum
with two bigon faces). Conjecture A (every admissible isthmus-free configuration occurs) and C4c (no loop saddles a.s.) are conjectures.
Numerics: no isthmus ever observed; 0 'theta' blobs among 3018 degree-3 maxima where independence predicts 4.7.

## Hostile audit (+ literature)
- Launched 2026-12-06 18:45 PT (bc-e36dfd41…, `audit_hostile.md`).
- Finished 19:53 PT (`audit_hostile.md`): **no fatal error.** VALID: C2, C5a (certificates rerun and independently re-certified,
  `code_audit/indep_weierstrass_cert.py`; cosmetic outward rounding F12), C5b, C6. VALID WITH FIXES: C1 (F1: connectivity argument via W₁ open and
  closed), C1′ (F2: proof that a cut edge has the same basin on both sides, using finiteness of ∂B(a₁) and Diestel Lemma 4.2.2(iii)), C1″ (F3: correct
  outer-block argument), C3 (F5: the routine continuity points R1–R10 written out in audit §2.5), C4b (F11: q ≢ 0, strictness of Π_q > 0, closed-sector
  condition in the Corollary). C4a: (A) ⇔ (B) ⇒ (C_wide) VALID WITH FIXES (F6: b′ ≠ 0 and the two routine paragraphs; F7; F8: (B) at a simple zero,
  Poincaré linearisation); (C_smooth) ⇒ (B) INCOMPLETE as written (F9(a): VALID under a genericity hypothesis (C_smooth,gen); F9(b) would need a
  transversality lemma); the corner gap stays open. C4d: local analysis VALID WITH FIXES (F13); the claimed '⟺' INCOMPLETE (only one direction).
  Ledger fixes F10, F14 applied to `NOTE.md` 19:54 PT.
- Auditor addition: Proposition H (convex — more generally Neumann-convex — bulbs are impossible) [proved by the auditor; NOT audited/blind-checked].
- Novelty: C1 basin partition KNOWN (NSV07 Thm 1.2), the proofs of local finiteness/connectivity NEW AFAWCT; C1′, C1″ NEW (planar duality known);
  C3 method known, patch version NEW; C4a, C4b, C4d, C5a, C5b, C6 NEW AFAWCT (vertices of degree ≥ N were suggested in NSV07 §12.3).
  **Question 12.5 still open as far as we can tell.**

## Blind reconstruction (level 1)
- Launched 2026-12-06 18:45 PT (bc-57057ec8…, `blind_reconstruction.md`): S1 = C1, S2 = C1′ + C1″, S3 = C3, S4 = C5b + C5a (square tiling; hexagonal
  and triangular optional). Pending.
