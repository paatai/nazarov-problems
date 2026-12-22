Curated by Paata Ivanisvili

# STATUS: paper/congruent-convex-pieces

Status: draft 1, before the paper audits

**Not everything in this draft has passed both checks of the target.** The hostile audits of both parts are positive (VALID). The blind reconstruction of part 1 is positive too, but it leaves three families of pentagons to part 2. The blind reconstruction of part 2 is not finished. In its version of 10:35 PT it confirms Statement 6, but it says NOT RECONSTRUCTED for Statement 4 (no pentagons; partial results) and Statement 5 (2p pieces). Until this changes, Theorem 1(a) and the case n = 2p of Theorem 2 rest on one check only and do not count as verified. Details in the table below.

- **Title:** Dividing an equilateral triangle into congruent convex pieces
- **Pages:** 26 (`amsart`), 23 references. This is longer than usual, because the paper merges the two reports of the target.
- **Date:** 22 December 2026, 10:36 PT
- **Problem and target:** N230 (Nazarov's Problem 2), which stays partial, because the source allows pieces that are not convex or not connected. Target: `targets/congruent-pieces-small-n/`.
- **Compilation:** `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull boxes. Auxiliary files removed.

## Results

- **Theorem 1.** Congruent convex pieces of an equilateral triangle (n ≥ 2) are triangles or quadrilaterals. Quadrilaterals have the angles (60, θ, 120, 180−θ), (60, 90, 90, 120), (60, 30, 150, 120), or one of the sets {30, 90, 120, 120}, {20, 80, 120, 140}, {15, 90, 120, 135}, {30, 45, 120, 165}.
- **Theorem 2.** There is no dissection into p or 2p congruent convex pieces, p ≥ 5 prime.
- **Corollary 3.** For n ≤ 20: possible for 1, 2, 3, 4, 6, 8, 9, 12, 16, 18; impossible for 5, 7, 10, 11, 13, 14, 17, 19. The numbers 15 and 20 are undecided.

## What the checks cover (as of 10:36 PT)

| Part of the paper | Hostile audit | Blind reconstruction |
|---|---|---|
| Sets of angles, Propositions 4.1 and 4.2 | VALID | VALID (Statement 2, own enumeration) |
| Order in Theorem 1(b): 60 and 120 are opposite unless θ is 30, 60 or 90, Lemma 6.1(b), every n | VALID | only partly: proved for n = p, and for every n if θ is a rational number different from 80 (orders were not part of the statements) |
| Possible orders for the four sets, Remark 6.3, every n | not stated there | the same orders are excluded in Section 6.2 of the report on part 1 (by program) |
| Theorem 2, n = p, triangles and quadrilaterals | VALID | VALID (Statement 1; triangles by quotation of Beeson) |
| Second proof for n = 7, Section 11 | VALID (own program, same counts) | VALID (Statement 3, other method) |
| Orders that never occur, Lemma 6.2 | VALID | VALID (Statement 6(a), other proofs; report not finished) |
| Theorem 2, n = 2p: (60, θ, 120, 180−θ) with θ not in {30, 60, 80, 90, 100, 120, 150}, and triangles with irrational angles | VALID | VALID (Statement 6(b); report not finished) |
| **Theorem 1(a): no pentagons, Proposition 5.2** | VALID | **NOT RECONSTRUCTED so far** (Statement 4); what is missing seems to be only case (P4), see below |
| **Theorem 2, n = 2p: all other angles (Sections 7, 8.3–8.5, 9, 10)** | VALID | **NOT RECONSTRUCTED so far** (Statement 5) |

*Pentagons.* This paragraph is the writer's reading of the two blind reports together, not a verdict in either of them. For the angles 60, 120, x, y, z the report on part 1 excludes a smallest angle below 60 (Section 6.5) and the report on part 2 excludes a smallest angle above 30 (Proposition 4), both for every n. Both reports exclude {60, 90, 105, 135, 150}. So only the angles {30, 90, 120, 135, 165} are left, with 30 and 90 as neighbours. This is case (P4) of Proposition 5.2, and by Section 11 of the report on part 1 it needs n ≥ 12.

*Corollary 3.* With this reading, 5, 7 and 11 are confirmed by both checks. The numbers 13, 17 and 19 still depend on case (P4), and 10 and 14 depend on Statement 5.

## md5

| File | md5 |
|---|---|
| `main.tex` | 3594244884de32b9406f15f6fdda5c44 |
| `main.pdf` | 559de7ae6ece66d4a462f7a4e65704f7 (changes with every build) |
| `code/pentagon_angles.py` | 9114e49cd89ff05cfa9c185adb90a809 |
| `code/tables.py` | b391a5635e68d911e575feb88db186c3 |
| `code/types.cpp` | 6348be6a68f0a482a1ce418b18dbc17e |
| `code/search.cpp` | f71d676adfd57490be5271c49556f2fc |
| `code/check_formulas.py` | 86392386290f597f3934dbaada91ce37 |

Reruns from this folder on 22 December 2026: `pentagon_angles.py` (10:35 PT), `tables.py` and `check_formulas.py` (10:22 PT), same outputs as in `code/`. The enumeration of Section 11 was also run again before this draft, with the same counts.

Sources in the target folder:

| File | md5 |
|---|---|
| `constructor_A.md` (part 1, frozen) | c4c5ce80d097a78f03227f585fcfa7e2 |
| `constructor_A2.md` (part 2, frozen) | 41e6600818e8206ccfb0e282da92a7ce |
| `audit_hostile_A.md` | 05b1ca0e1f4edac51a56513d5d4e1f46 |
| `audit_hostile_A2.md` | 8d48365af9a3755f054f6f7ab3995d42 |
| `blind_reconstruction_A.md` | dbe63465424cb4e41799e8093ca94178 |
| `blind_reconstruction_A2.md` (not finished; version of 10:35 PT) | f1e5789e4031f70d3cd2081c2ea6c4ce |

## Corrections demanded by the checks, all included

- Audit 1: R1 and R2 (credits for question 3922559 and for He's manuscript, Section 1.3), R4 (Beeson's coloring equation, Section 1.3). R3 concerns the text of the sheet; the case of exactly n terms for θ = 30 is treated separately in Section 8.4.
- Audit 2: R1 (triangles with n = 2p follow from Beeson's Corollary 1, Section 1.3), R2 (question of P. Majer, nine pentagons, Bernheim–Motzkin and Mahlo, Section 1.3). R3 concerns the text of the sheet.
- The blind reports demand no corrections (part 2: as of 10:35 PT).

## Deviations from the reports

1. Proposition 4.1 has a new arrangement of the cases (Case 1: 120 is an angle; Case 2: φ, 360−2φ, a, b with a+b = φ).
2. The cases n = p and n = 2p are treated together. Triangles are treated with Laczkovich's Theorem 3.3 in both cases.
3. Pentagons are excluded only by the argument at a corner of the triangle, for all n. The separate argument of part 1 for n = p is left out.
4. Section 8.5 uses the numbers M = (g+εh)/2 and M′ = (g−εh)/2.
5. Section 10 uses explicit vectors and quadratic forms in two small tables instead of norms and resultants.

## New proofs in this text, not read by any check of the target

All of these are complete in the paper.

- Lemma 2.2 (some acute angle has a neighbour of at most 90 degrees) is a new statement. It gives Remark 6.3 and replaces the earlier proofs for (60, 120, 60, 120) and (60, 150, 30, 120) in Lemma 6.2. These consequences agree with the reports.
- Lemma 2.3: the proof of the area identity.
- The arrangement of the proof of Proposition 4.1.
- The two tables of Section 10. They were computed only with `code/tables.py`.

## Points that a referee should check first

1. Proposition 5.2, case (P4) with its six orders (one check so far).
2. n = 2p: Sections 8.5, 9.2–9.4 and 10.3 (one check so far).
3. The case analysis in the proof of Proposition 4.1.
4. Lemma 2.3 and Lemma 2.4 (area identity and rigidity).
5. The tables in Sections 10.2 and 10.3; Lemma 10.2.
6. The computation for Proposition 4.2 (`pentagon_angles.py`, about 2.5 minutes). Theorem 1 depends on it.

## Citations that need a look at the original

- Bernheim–Motzkin, Theorem 5, and its credit to Mahlo are quoted from `audit_hostile_A2.md` (R2), whose author read the original. The writer of this draft did not have the full text.
- The theorem of T. Chow (2026) is known only from Sicherman's web page. No manuscript was found.
