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

## Hostile audit A (bc-0a988a7c…, `audit_hostile_A.md`), finished 2026-12-10 04:24 PT — recorded by the coordinator
**VALID WITH FIXES; one serious finding, in the literature statements only (no proof affected).** VALID: Lemma 2.1 (model soundness and completeness), Prop. 4.1
(side 7: F_unit(7,7) = ∅, F_bary(7,n) = ∅ for n = 7, 14, 21, 42), F_unit(11,11) = ∅, the calibrations, Lemmas 8.1, 9.1. VALID WITH FIXES: the exact checker does not
check that there are n isometries (the audit made it accept an invalid record); the mirror-symmetric `m_1` results cover only dissections with exactly one
mirror-invariant piece; Lemma 8.2 / Cor. 8.3 need 'grid-aligned'; solver-only results must not be labelled 'proved'. **INVALID as written: the statement that
Reid's heptiamond claim is unverified and unpublished** — public, unrefereed straight-heptiamond tilings exist (T. Sirgedas, Math.SE 2215781, 2021; C. Cain, Nov.
2026, every side 7j ≥ 252, reported on G. Sicherman's page), so 7j² ∈ S for all j ≥ 36; 7j² with j ≤ 35 (e.g. 7, 28, 63) remain open. Re-certified: all six DRAT
certificates (CNFs regenerated, md5 match; CaDiCaL proofs; drat-trim backward mode VERIFIED); an independent encoding gives UNSAT on all six; brute force agrees on
28 small cases; polyiamond corner tests reproduce. Novelty: side-7 and side-11 grid, symmetric, tilted and 11-iamond results NEW AS FAR AS WE CAN TELL; Lemmas 8.1,
8.2, 9.1 and the side ≤ 42 heptiamond bound KNOWN IN SUBSTANCE (side ≤ 49 by Sirgedas's solver run; ≤ 35 in MO 267095 comments); calibrations KNOWN.
Coordinator's actions: NOTE.md §3 (heptiamond tilings), status line, item (B) and P1 corrected (hostile fixes 1–4; constructor_A.md left as the historical record);
problem sheet 'Best known results' now includes 7j² for j ≥ 36 (public, unrefereed). Awaiting blind A before the verdict.

## Blind reconstruction A (bc-55d838c8…, `blind_reconstruction_A.md`), finished 2026-12-10 04:26 PT — recorded by the coordinator
**R1, R3, R4, R5, R6 PROVED; R2 proved for n = 7, 42, 14; R2 for n = 21 not reconstructed (14 of 15 cases verified, one case timed out at 600 s); no
discrepancy.** Own encodings from the definitions. R1: UNSAT in two encodings, DRAT proofs verified by drat-trim. R2: each instance split by the number of units of
the first piece in up-cells (43, 8, 22 cases for n = 7, 42, 14); every case UNSAT with an LRAT proof verified by lrat-check (drat-trim too slow on multi-GB
proofs). R3: 12 cases, all LRAT-verified. R4: dissections for n = 5, 10, 15, 30 pass an exact checker over Q(√3); F_unit(5,5) = ∅ DRAT-verified. R5 (no colouring
obstruction for straight (2m+1)-iamonds) proved by hand, computer cross-check. R6: 22 heptiamonds fail an exhaustive corner search (no solver); the straight and
zigzag heptiamonds tile no Δ_L for L = 7..42 (12 UNSAT answers, LRAT-verified). Proofs deleted after checking; CNF md5 sums and run times recorded.

## Coordinator's verdict (2026-12-10 04:30 PT)
**VERIFIED (hostile audit A + blind reconstruction A).** Verified by both passes: F_unit(7,7) = ∅; F_bary(7,n) = ∅ for n = 7, 14, 42; F_unit(11,11) = ∅; the
calibrations (n = 5, 10, 15, 30 on side 5; F_unit(5,5) = ∅); Lemma 8.1; no grid-aligned heptiamond tiles a triangle of side ≤ 42, and 22 of the 24 heptiamonds tile
no equilateral triangle (with Lemma 8.2 and F_unit(7,7) = ∅). One pass (hostile DRAT re-certification; blind 14 of 15 cases): F_bary(7,21) = ∅ (†). Not claimed
as proved (solver only): the symmetric sub-families of §6 (which in any case cover only dissections with exactly one invariant piece), the tilted families of §5, the
11-iamond results. Fixes: the exact checker must also check that there are n isometries; Lemma 8.2 / Cor. 8.3 'grid-aligned'; solver-only results not labelled
proved. Literature corrected (public unrefereed straight-heptiamond tilings: 7j² ∈ S for j ≥ 36). Novelty: side-7 and side-11 results NEW AS FAR AS WE CAN TELL;
Lemmas 8.1, 8.2, 9.1 and the heptiamond side ≤ 42 bound KNOWN IN SUBSTANCE. **N230 → PARTIAL (modest)**: no new admissible n; certified impossibility for the
natural grid-aligned families at side 7 and side 11. Paper writer launched.
