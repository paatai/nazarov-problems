# AUDIT — triangle-dissection (W001-Q2 / N230: dividing an equilateral triangle into n congruent, possibly disconnected, polygons)

## Claims under audit (constructor A, 2026-12-06/07; `constructor_A.md`, 298 lines; code in `code_A/`)
No new admissible n was found. Finite impossibility results for grid-aligned pieces (none settles 7 ∈ S or any other open n):
- Lemma 2.1 (soundness and completeness of the SAT model for F_unit(s,n), F_bary(s,n)); exact checker (§3).
- Side 7: F_unit(7,7) = ∅ and F_bary(7,n) = ∅ for n = 7, 14, 21, 42 (DRAT-certified with CaDiCaL + drat-trim; n = 7 also by an
  independent encoding with Glucose) (Prop. 4.1, §7).
- Side 11: F_unit(11,11) = ∅ (DRAT-certified); no mirror-symmetric dissection in F_bary(11,11) (solver only).
- Side 14, n = 7 and side 13, n = 13: symmetric sub-families empty (solver only, §6); tilted lattice triangles of area 7, 13, 19, 21:
  the G-invariant arrangement families are empty (solver only, §5).
- Polyiamonds (§8): Lemma 8.1 (no colouring obstruction for straight (2m+1)-iamonds), Lemma 8.2 (corner test), Cor. 8.3 (no
  heptiamond tiles a triangle of side ≤ 42; 22 of the 24 tile none at all); 11-iamonds: 1184 of 1186 tile none, none tiles side ≤ 33.
- Lemma 9.1 (character identities for dissections in F_bary(s,n)).
Status before this audit: recorded in problems.yaml as 'claimed, audit pending'; target paused.

## Launched (2026-12-10 03:10 PT)
- Hostile audit A → `audit_hostile_A.md` (code in `code_hostile_A/`).
- Blind reconstruction A, level 1 (`blind_statements_A.md`: R1 F_unit(7,7) = ∅; R2 F_bary(7,n) = ∅, n = 7, 14, 21, 42; R3 F_unit(11,11) = ∅;
  R4 calibration; R5 Lemma 8.1; R6 heptiamonds) → `blind_reconstruction_A.md` (code in `code_blind_A/`).
