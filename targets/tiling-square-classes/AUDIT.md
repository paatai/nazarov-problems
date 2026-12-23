Curated by Paata Ivanisvili

# AUDIT — target `tiling-square-classes` (N230: dividing an equilateral triangle into n congruent polygons)

**Problem.** N230 (catalog id W001-Q2): for which n can an equilateral triangle be divided into n congruent polygons (not necessarily connected)? S is the set of these n.

**Files** (md5 at the time of the record, 22 December 2026, 00:36 PT)
- `constructor_A.md` bd9abde47414b35834c4d1a530cf9967 (with the section "Errata after the audit"; the checked version was ae279d3082fc686225246da86132f565, 21 December 2026, 23:01 PT), code in `code_A/`
- `audit_hostile_A.md` b9395b93343ed30cbe9fdaebb15a0438, code in `code_audit_A/`
- `blind_statements_A.md` e857b0723a9675798bcd3a311814eb25
- `blind_reconstruction_A.md` 2be4d6501d6dd3163425dc5a68a1201b (final version of 00:34 PT, program in its appendix)

## Claims
P_m is the straight polyiamond with m = 2k+1 ≥ 3 cells (trapezoid with legs 1, parallel sides k, k+1, angles 60°, 120°); D(R,L) is the trapezoid with legs R, parallel sides L, L+R and the same angles; T_N is the equilateral triangle with side N.
Theorem 1: for R ≥ R_0(m), L ≥ L_0(m), D(R,L) is tiled by copies of P_m if and only if m | R(R+2L). Theorem 2: for N ≥ N_0(m), T_N is tiled by copies of P_m if and only if m | N². Theorem 3: λP_m is tiled by λ² copies of P_m for all integers λ ≥ λ_0(m). Corollary 4: for every n ≥ 1 all but finitely many of the numbers n·j² are in S, with convex pieces with at most four sides.

## Verdict (22 December 2026, 00:36 PT): VERIFIED, N230 stays PARTIAL
- **Hostile audit A** (21 December 23:40 – 22 December 00:15 PT): all claims VALID; every line recomputed; no error. The construction was carried out by an independent program with explicit tiles for m = 3, 5, 7, 9 (43 trapezoids, all residues of R modulo m, all admissible classes of L or, for m = 9, R ≡ 0, four of them; 16 of them checked cell by cell, the largest with 169,014,373 tiles). Fixes F1–F4 (literature and wording): applied in the errata and on the sheet.
- **Blind reconstruction A** (level 1, statements only; finished 22 December 2026, 00:34 PT): Theorems 1–3 and Corollary 4 VALID with own complete proofs. Same model (differences of row lengths modulo m, an abelian group), but other proofs of the main steps: commutativity by a semidirect product with a cyclic group, a mirror rule that exchanges the backgrounds 0 and 2, a movable interface between them instead of a long run of zeros, another division of the triangle. No correction of a statement was needed.
- **Third reading** by the recorder: both proofs read in full; no error found.

## Known and new
- Known: the statements of Theorems 2 and 3 are a conjecture of M. Reid (talk of July 2007, reported by T. Chow on MathOverflow 267095). Reid had m = 5 (sides ≥ 30, scale factors ≥ 11) and one tiling for m = 7, unpublished. T. Sirgedas (2021) and C. Cain (2026): explicit tilings for m = 7; Sirgedas used the row lengths modulo 7 as states of a search. G. Sicherman's page (17 December 2026) reports that T. Chow proved in 2026, with automated assistance, that every P_m, m odd, tiles some equilateral triangle; no manuscript was found.
- New as far as we can tell: the proofs of Theorems 1–3 and Corollary 4. Theorem 3 answers the question of Heo and Laczkovich (2025) whether there are infinitely many nonsimilar reptile trapezoids other than parallelograms.
- Black boxes: none.

## What stays open
The set S itself, in particular whether 7 ∈ S (undecided for n ≤ 20: 7, 11, 13, 14, 17, 19); explicit bounds. Not recorded, because it has passed only one reading: Proposition R of the hostile audit (trapezoids with base/leg rational with odd denominator are reptiles).

Recorded on the sheet N230 (partial). The earlier finite impossibility results stay on the sheet in shortened form (`targets/triangle-dissection`).
