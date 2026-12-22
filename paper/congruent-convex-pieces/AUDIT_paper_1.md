Curated by Paata Ivanisvili

# Paper audit 1 of `paper/congruent-convex-pieces/main.tex`

**Object:** `main.tex` md5 3594244884de32b9406f15f6fdda5c44 (26 pages), 22 December 2026, PT: start 10:40, final 11:10. The file did not change during the audit. I took no part in the earlier work on this target. The files of the other auditor were not opened.

**Verdict: ACCEPT WITH FIXES. FATAL 0, MAJOR 1 (a missing credit), MINOR 6.** All statements are correct as printed, and all proofs are complete. The seven fixes are texts; no statement and no proof changes. `code_audit1/fixes.diff` (md5 cd514823256976bd19eaea16ed182570) is tested: three runs, no warnings, 27 pages.

## 1. The parts with only one check so far

I read these parts completely, line by line, as a second reader, and derived every formula again.

| Part | Result |
|---|---|
| Proposition 5.2, case (P4), all six orders | **complete reading, no gap** |
| Section 7, triangles, n = 2p | **complete reading, no gap** |
| Section 8, angles (60, θ, 120, 180−θ), n = 2p: 8.2 (general θ), 8.3 (θ = 60), 8.4 (θ = 80, and θ = 30, 90 in the dependent case), 8.5 (independent case) | **complete reading, no gap** |
| Section 9, n = 2p: (60,90,90,120), (60,30,150,120), (30,90,120,120) | **complete reading, no gap** |
| Section 10, n = 2p: Lemmas 10.1 and 10.2, both tables, the classes at a corner of Δ | **complete reading, no gap** |

This is a second reading of the written proof. It does not replace the blind reconstruction of part 2, which is still open according to STATUS.md.

## 2. The new proofs in the text

| Part | Result |
|---|---|
| Lemma 2.2 (an acute angle with a neighbour of at most 90 degrees) | **complete reading, no gap** |
| Lemma 2.3 (area identity nA(v) = L(v)²) | **complete reading, no gap**; the function X exists because Δ is a disc, and the signs for reflected pieces are right |
| Proposition 4.1 (all cases, new arrangement) | **complete reading, no gap** |
| Tables in Sections 10.2 and 10.3 | **correct**; computed again with my own program |

The rest was also read line by line and is correct: Sections 2 and 3, the proof of Proposition 4.2, Lemma 5.1, cases (P1)–(P3), Section 6, the proofs for n = p, and the reduction in Section 11 (the programs there were run again, not rewritten).

## 3. Independent computations (`code_audit1/`)

- `my_pentagon_angles.py` (Proposition 4.2; written before I read the program of the paper). It looks at all sets of at most four independent types, not only at minimal ones. Same nine families, the claims of Step 2, the same 365 angle sets, and the same six sets without a vector. All vectors are verified exactly.
- `my_quad_angles.py` (Proposition 4.1): seven grids of angles, linear programs over all vertex types and rule (2.5). No angle set outside the proposition. Evidence only.
- `my_lemma51.py` (Lemma 5.1): four grids, with smallest angles from 6 to 12 degrees upwards. Exactly (P1), (P2), (P3) and the six orders of (P4) are left. Evidence only.
- `my_P4.py`: all vertex types, and every comparison of lengths used in (P4), as linear programs over all pentagons with the given order of angles.
- `my_tables.py`: both tables in exact arithmetic.
- `my_formulas.py`: the closed formulas for sides, areas and η in Sections 5, 6, 8 and 9; the integer equations of Sections 7–9 by brute force for primes up to 43 (number of bases: up to 19).
- `my_identities.py`: the identities (3.5), nA(s) = L², N₁N₋₁ = 3n and the formulas of Section 9.2 on explicit dissections with 3 to 48 pieces.
- All programs of the paper were run again: the outputs are identical, including the counts for n = 7 (1893 and 286748 graphs; 1 and 206 numberings).

## 4. Credit and literature

- **He.** Compared with the full text of his manuscript. He excludes five congruent quadrilaterals by enumeration, takes triangles from Beeson–Roşu, Theorem 3, and pieces with five or more sides from the answer of 2020, and states the complete result (his Theorem 1) for five convex pieces. The data in the bibliography are right. The paper mentions only the quadrilaterals in Section 1.3; fix 1 gives him the complete case n = 5. This agrees with `sweep3_G_he.md`, 1.4.
- **Beeson.** arXiv:1811.09723 (7 and 11), arXiv:1812.07014v4 (primes; coloring equation; Corollary 1, n = m²ab with a, b ≥ 2) and arXiv:2607.23453, Theorem 3, say what the paper says. The deduction for n = 2p is right: p² ∓ 2p + 4 = (p ∓ 1)² + 3 is not a square for p ≥ 5.
- **Laczkovich.** Theorem 3.3 of the paper of 2012 is quoted exactly. **But the main tool is his as well, and this is not said (issue M1).**
- **Majer.** The question (comment of 3 May 2025) and the reply are quoted correctly.
- *Also compared with the sources:* questions 3922559, 5083351, 2215781 and 267095 (Reid's result for j ≥ 6), Sicherman's page (side at least 252, hence j ≥ 36; Chow), Rao–Ren–Wang. The bibliographic data of the journal papers agree with Crossref.
- *Undecided numbers.* The known dissections into 15 and 30 pieces (Guzenko 2020) have disconnected pieces, so "15 is undecided" is right for convex pieces. I found no earlier result on p or 2p convex pieces or on congruent pentagons in a triangle.
- *Not opened:* Bernheim–Motzkin (the site refused access; nothing depends on it, because Lemma 2.1 proves k ≤ 5), Mahlo's dissertation (only its review), the books of Schneider, Niven and Soifer, and Wagner 1936.

## 5. Issues

| No. | Class | Place | Issue and fix (exact texts in `fixes.diff`) |
|---|---|---|---|
| M1 | **MAJOR** (credit) | abstract, 1.3, 1.4, 3.2 | The sum of χ(direction)·length over the boundaries, with a multiplicative χ and χ(−1) = −1, is the function Φ of Laczkovich 2012, Section 4, formula (14); he also notes that it is additive for dissections. Harries' proof in arXiv:1812.07014v4, Theorem 7, uses it, too. The paper names only the coloring equation. New paragraph in 1.3 and short references in the other places |
| 1 | MINOR | abstract, 1.3 | He settled the complete case n = 5, not only quadrilaterals |
| 2 | MINOR | 1.3 | Known dissections: Reid's conjecture, proved on the sheet N230, gives nj² convex pieces for every n and all large j, so also pj² and 2pj². Add this, Laczkovich 2020 (elliptic curves), and "with automated assistance" for Chow's result |
| 3 | MINOR | 1.3 | The smallest number of convex pentagons is, according to a review, already studied in Mahlo's dissertation (1908) |
| 4 | MINOR | 1.3 | Rao–Ren–Wang: no congruent convex k-gons, k ≥ 6, in a rectangle (Theorem 1.1), and k = 5 announced; the closest result to Theorem 1(a) |
| 5 | MINOR | 1.3 | "As far as we know, the following is new" → "The following is new as far as we can tell" (house style) |
| 6 | MINOR | (5.1) | The remark stands in a proof for k = 5, but is used for k = 4 in Sections 6 and 9.2. Add that it holds for every k |

**Optional** (`code_audit1/optional.diff`, md5 2f57a2184725c8712d4adcd154563717, after `fixes.diff`): a remark in Section 8.2. For n = 2p the general case uses only n ≡ 2 (mod 4); so for every such n the angles (60, θ, 120, 180−θ) with θ outside the seven exceptional values, and triangles with irrational angles, are impossible. This is Claim 6(b) of the target (hostile audit: VALID; the blind report confirms it, but is not finished).

## 6. House style

Author line, pdfauthor and the acknowledgment sentence are as required. No other names of project members, companies or addresses. No claim goes beyond the theorems. The computer-assisted step (Proposition 4.2) is named in the abstract and in Section 1.5.
