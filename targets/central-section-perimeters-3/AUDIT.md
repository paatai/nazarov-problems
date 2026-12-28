Curated by Paata Ivanisvili

# AUDIT — target `central-section-perimeters-3` (N114; 22 December 2026, PT)

> **Note of 28 December 2026, 13:43 PT (literature).** N114 is now recorded as solved in the literature: D. Ryabogin, K. Tatarko, V. Yaskin and A. Zvavitch, arXiv:2612.37613v1 (submitted on 22 December 2026, 10:06 PT; public since the evening of that day), prove without a computer that for n ≥ 3 and 2 ≤ k ≤ n−1 an origin-symmetric convex body in ℝⁿ is a ball if all its sections by k-dimensional subspaces have the same surface area. This contains Theorem 10 and Corollary 11 of part 4 (13:57 PT), Theorem 3 (08:22 PT), and Theorem 1 in all dimensions (07:16 and 08:22 PT). Theorem 2 (two bodies near the ball, stability) is not contained in it. The results of this file were found independently and stay verified; "SOLVED" and "new" in the text below are the state of 22 December. Two readings of the preprint: `catalog/recheck/deep_check_N114_A.md`, `catalog/recheck/deep_check_N113_N114_B.md`.

**State (22 December 2026, 13:57 PT): N114 is SOLVED. Part 4 is VERIFIED: an origin-symmetric convex body in ℝ³ whose central sections all have the same perimeter is a ball (computer-assisted proof; hostile audit positive, two blind reconstructions of level 2 positive, each with an own complete proof). Parts 1, 2 and 3 are VERIFIED (hostile audit and blind reconstruction, level 1, both positive for every part).**

| Part | Constructor | Content | On the sheet N114 |
|---|---|---|---|
| 4 | `constructor_A4.md` with `PLANAR_UPPER.md`, `PLANAR_LOWER.md`, `Q_CHECK.md` | global theorem in ℝ³; sections by two-dimensional subspaces in ℝⁿ | Main Theorem, Corollary |
| 1 | `constructor_A.md` | local theorem in ℝ³; stability for two bodies | Theorems 1 (n = 3) and 2 |
| 2 | `constructor_A2.md` | polars of zonoids and a neighbourhood of this class, ℝ³ | Theorem 3 |
| 3 | `constructor_A3.md` | local theorem in ℝⁿ, n ≥ 3 | Theorem 1 |

Part 4 comes first in this file; the records of parts 2 and 3 (08:26 PT) and of part 1 (07:16 PT) follow unchanged. Where they say that N114 is open for a general convex body, part 4 supersedes them.

---

# Part 4 (recorded 22 December 2026, 13:57 PT): the global theorem

## Statements
- **Theorem 10** (on the sheet N114: Main Theorem). Let K ⊂ ℝ³ be an origin-symmetric convex body. If all sections K ∩ u^⊥, u ∈ S², have the same perimeter, then K is a ball.
- **Corollary 11** (on the sheet: Corollary). Let n ≥ 3, and let K ⊂ ℝⁿ be an origin-symmetric convex body all of whose sections by two-dimensional subspaces have the same perimeter. Then K is a ball.

No smoothness and no closeness to a ball is assumed.

**It answers the question of the sheet.** Problem 3 of the survey of Alfonseca, Nazarov, Ryabogin and Yaskin (2023), which is the existence part of Gardner's Problem 7.6, reads: "Does there exist an origin-symmetric convex body K ⊂ ℝ³ such that all perimeters of central sections of K have the same length but K is not a ball?" The answer is no. The question is asked only in ℝ³ and only for origin-symmetric convex bodies.

**The proof is computer-assisted.** Two finite computations are part of it (table "Computations" below). Everything else is proved by hand.

## The proof, and where its parts are
Normalize per_K ≡ 2π; ρ is the radial function, X = |∇log ρ|², Q ≥ 0 the curvature matrix, a(S) = ∫(ρ_S − ρ₀)dr/|sin r| for a planar symmetric convex curve S through a point at distance ρ₀ from 0.

| Step | Where | Proved by |
|---|---|---|
| a priori bounds for ρ and for the slopes; the region Ω | `constructor_A4.md`, Section 1. For ρ ≥ 0.56 by hand: `blind_reconstruction_A2.md`, Lemma 1 (0.57B ⊂ K), or `blind_reconstruction_B4.md`, Lemma 1.1(c) | proof |
| identity (2.6): ∫{(1+μ)(ρ−1)² + X[affine in Q, det Q]} = 0 | `constructor_A4.md`, Section 2 | proof |
| (P), upper half: a(S) ≤ U | `PLANAR_UPPER.md`, Theorem U; simpler: `blind_reconstruction_B4.md`, Lemma 4.1 | proof |
| (P), lower half: a(S) ≥ L = L₅₆ − 0.06 | `PLANAR_LOWER.md`, Theorem PL (a), with its errata | proof of the reduction, then **computation 1** |
| (Q): three pointwise inequalities on Ω with 66 explicit numbers | statement: `constructor_A4.md`, Section 4; `Q_CHECK.md` | **computation 2** |
| (P) and (Q) imply Theorem 10, also for bodies that are not smooth | `constructor_A4.md`, Theorem 9 | proof |

`ASSEMBLY.md` lists the chain and all constants. The files are not self-contained: they cite [A1], [A2], [A3] = `constructor_A.md`, `constructor_A2.md`, `constructor_A3.md` of this folder.

## Files
| File | md5 | State |
|---|---|---|
| `constructor_A4.md` | `b3e27777e28de28585e3a8bb67743f33` | the version that was checked (12:09 PT) |
| `constructor_A4.md` | `0e37823189a73df081c072607284eda3` | now: the same text and "Errata after the audit" |
| `PLANAR_LOWER.md` | `0debe1657150233b28e2ae6dd9bc2867` | the version that was checked (12:11 PT) |
| `PLANAR_LOWER.md` | `041e0e73c2ecd237d9fbd1b775938bcf` | now: the same text and "Errata after the audit" (H1, H2) |
| `PLANAR_UPPER.md` | `6c4c62b64b3a8ea095470e3893956ecf` | checked, unchanged |
| `Q_CHECK.md` | `f27223f2a966cb239490bc872a02382f` | unchanged |
| `ERRATA_A4.md` | `3a9e8a20c35b7889a775d03f88314381` | errata of the constructor, items 1–9 |
| `ASSEMBLY.md` | `8b112bc8867276a54aa039b53cbf6315` | how the proof is put together |
| `audit_hostile_A4.md` | `9aec8748dff3261a804864c05a3375a3` | final, 13:21 PT |
| `check_planar_lower_1.md` | `c08113508312ab01ab3220dc14fa61c8` | final, 13:37 PT |
| `check_upper_and_Q.md` | `c446749dbd71cb53cb032f1368cb44dd` | first version, 12:55 PT; no later version at the time of this record |
| `blind_statements_A4.md` | `94a0a05d0d1672342c83fc1cb11e44db` | statement given to the blind readers |
| `blind_hints_A4.md` | `9fc4c6ab0b2eabd2b1d00bc1477f7183` | six hints |
| `blind_reconstruction_B4.md` | `a26bee870d7a559f6c84655d0f895ada` | final, 13:02 PT |
| `blind_reconstruction_A4.md` | `7fe526775f363ddf96d8dc9f4fccf632` | another blind reader; proof complete, 13:49 PT; the line with the time of the final version is still a placeholder in this version |

*Update (22 December 2026, 23:37 PT):* three files of this table have another md5 now. `blind_reconstruction_A4.md`: `cfeb70f385f075eaf79ea2d3af677c3f`, the final version of its author (14:11 PT); all verdicts VALID, no correction of the statement. The version of 13:49 PT, which was read for this record, was not kept; the lemmas and formulas that are named below in the third reading (item 3) have the same numbers in the final version. `PLANAR_UPPER.md`: `20877f12365857ac8223af97923d13a3`, and `Q_CHECK.md`: `d9e093d9016a30bdc7c19ecc6ecbb260`; in each of them only five stray line numbers were removed.

*Update (22 December 2026, 23:46 PT):* after the version of 13:49 PT the author of `blind_reconstruction_A4.md` also repaired his program `planar_lower.cpp` (about 13:55–14:00 PT, his message of 14:12 PT): a bound of a second derivative did not cover all positions of the additional vertex V_b on the line through Z (Section 6.3 of his report, family (iv); this section is not among the parts named in the third reading). He then ran everything again. For this record `run_all.sh` was run in a copy of the final folder (23:41–23:46 PT): all 75 cells of the lower bound and all 244 090 boxes of the final inequalities verified, no failure, the three output files identical with the recorded ones. A reading of these programs by a second person is not recorded. The verdict on part 4 does not depend on them: the hostile audit and `blind_reconstruction_B4.md`, whose programs were run again before, are positive without them.

Data and programs of the main line: `code_Q2/certificate_56c.txt` (`bf280bd7bf8de61a302713d69c2a652b`, the 66 multipliers), `code_Q2/lower_target_56.txt` (`f7b344e74fa7f9e6b2c25ec9eb390869`, the table L₅₆), `code_PL/lower.cpp` (`cbd5538c2c3ba9bed9fb4bf488ff270d`), `code_PL/cells_56.txt` (`a398e71bacea7094345eeea0fd408b83`), outputs `code_PL/out56_0.txt`, `out56_1.txt`, `out56_2.txt` (`41d36940e581ce1b5ea65a284e9352b8`, `bc596d464e16ff4967f121b7dacf5496`, `9336193689492a78e6ff90d6c50c43d9`); `code_Q2/qcheck.cpp` (`35480101409a503f0775db20269dd44a`), output `run_56c.out` (`478947ceca6046bd15c2fe3f250b041f`).

Not part of this record: `NOTE_A4.md` (superseded by `constructor_A4.md`), Section 6 of `constructor_A4.md` and everything that belongs only to the second route with μ_* = 0.62 (Lemma M, Theorem PL (b), Proposition I, `PLANAR_INTERFACE.md`, `code_A4/certificate_Q.txt`, `planar_tables.txt`): not audited, not used. `NOTE_A5.md`: see "What stays open".

## Checks
| Claim | Hostile audit (13:21 PT) | Second readers of single parts | Blind reconstruction B4, **level 2** (13:02 PT) | Blind reconstruction A4, **level 2** (level 1 until 12:02 PT; proof complete at 13:49 PT) |
|---|---|---|---|---|
| Theorem 10 | **VALID**, two sentences to be added (H1, H2) | — | **VALID**, own complete proof | **VALID**, own complete proof |
| Corollary 11 | VALID | — | not among the statements (one line) | not among the statements |
| Theorem 9 (identities, reduction, bodies that are not smooth) | VALID | reduction of (Q) CORRECT (`check_upper_and_Q.md`, 12:55 PT) | own derivation of the identities, own limit argument | own derivation of the identities, own limit argument |
| Theorem U | VALID | CORRECT, every formula derived again (`check_upper_and_Q.md`) | own proof of the first formula for all λ > 0 | another upper bound (calibration with a jump), computer-assisted |
| Theorem PL (a) | VALID with fixes H1, H2 | **VALID**, also with an own proof of the rounding (`check_planar_lower_1.md`, 13:37 PT) | another lower bound with another proof | another lower bound with another proof |
| (Q) | CONFIRMED on all of Ω with an own program | verified at single points only (`check_upper_and_Q.md`) | other multipliers, own program | other multipliers, own program |

*Level of the two blind reconstructions.* The reader of B4 opened the hints at the start (level 2). The other reader worked without hints until 12:02 PT; he found the second equation Δper_K = 0 and the pairing with R⁻¹ρ, but no complete proof; then he opened the same hints (level 2). The hints contain the idea: the two equations, the pairing with R⁻¹(ρ−1), the free identities, the planar extremal problem, the form of the final inequalities. **So the structure of the proof is common to all three proofs.** The derivations of the identities, the multipliers (84 numbers in B4, 46 in A4), the planar bounds, the reduction of the lower bound to finitely many arcs, the limit argument and the programs are the readers' own. The two readers did not open each other's files, nor any file of the constructors on this theorem.
*Disclosure of the reader of B4:* command lines of programs of other readers were seen once in a list of processes and were not used.

## Computations
| Computation | Program | Arithmetic | Result |
|---|---|---|---|
| 1: a(S) ≥ L₅₆ − 0.06 | `code_PL/lower.cpp` (constructor side) | double precision, bounds for all discretization and rounding errors | 291 of 291 intervals of ρ₀; smallest slack 0.0010 |
| 1 | `code_audit_A4/own_lower.cpp` (auditor) | double precision; critical rows also in 80-bit arithmetic | 291 of 291; smallest slack 0.0044. The point P is not rounded, so H2 is not needed |
| 1 | `code_check_PL1/pl_check.cpp`, `pl_refine.cpp` (second reader) | ball arithmetic, 128 bits | all cells accepted; other argument for the rounding |
| 2: (Q) | `code_Q2/qcheck.cpp` (constructor side) | interval arithmetic with directed rounding | with L₅₆ − 0.08: margins 0.0020, 0.0020, 0.0028; 3588 cells |
| 2 | `code_A4/verify_q.py` (constructor side, other author) | midpoint-radius arithmetic | with L₅₆ − 0.06 and a larger U: 0.0014, 0.0005, 0.0058 |
| 2 | `code_audit_A4/own_q.cpp` (auditor) | double precision with error bounds; critical boxes also in 80-bit arithmetic | with L₅₆ − 0.06: 0.0014, 0.0010, 0.0061; 25 560 cells |
| B4, lower bound | `code_blind_B4/verify_lower.cpp` | interval arithmetic with directed rounding | 68 684 rectangles |
| B4, inequalities | `code_blind_B4/verify_point.cpp` | the same | 36 715 rectangles |
| A4 (blind), planar bounds | `code_blind_A4/planar_upper.cpp`, `planar_lower.cpp` | interval arithmetic with outward rounding | all cells of 75 intervals of ρ₀ |
| A4 (blind), inequalities | `code_blind_A4/certificate_check.cpp` | interval arithmetic; matrix products with explicit error bounds | 244 090 cells, t = 0.002 |

The three programs for computation 1 have Lemma 1 and Proposition 2 of `PLANAR_LOWER.md` (the list of extremal arcs) in common. The two blind reconstructions do not use Proposition 2.

*Display effect.* `check_upper_and_Q.md` notes that `run_56c.out` shows 0.5601 and 0.08001. `qcheck` prints with upward rounding; the recorder ran it with the documented arguments 0.08 and 0.56 and obtained the same line and the same 3588 cells. So the output belongs to the documented arguments (`ASSEMBLY.md`, Section 2, says the same).

## Fixes
| Fix | Source | Applied |
|---|---|---|
| **H1**: in Proposition 2, Step 4, the edge through P can lie on the line s = −ρ₀ − z; one sentence excludes this case | hostile audit; also `ERRATA_A4.md`, item 7, and `check_planar_lower_1.md`, Remark 1 | errata of `PLANAR_LOWER.md`, item 1; in the proof on the sheet |
| **H2**: in type (C) the enlarged ζ can give V a smaller angle than P; the term is at least −β′/sin w, which the program contains | hostile audit; also `check_planar_lower_1.md`, Remark 3 (with a simpler argument, which is used) | errata of `PLANAR_LOWER.md`, item 2; in the proof on the sheet |
| order of the movements in type (C) | `check_planar_lower_1.md`, Remark 2 | errata of `PLANAR_LOWER.md`, item 3 |
| "z is concave" is not correct in the arc length; the conclusion is | `check_planar_lower_1.md`, Remark 4 | errata of `PLANAR_LOWER.md`, item 4 |
| ρ ≥ 0.56 rests on a computation in one variable | `ERRATA_A4.md`, item 8 | errata of `constructor_A4.md`, item 2; the sheet has the proof by hand |
| (2.2) up to a total derivative; U is finite | `ERRATA_A4.md`, item 9 | errata of `constructor_A4.md`, item 3 |

No theorem, lemma, number or program changes.

## Third reading (by the recorder)
The recorder is the author of the hostile audit; so this reading is independent of the constructors and of the blind readers, but not of the audit.
1. `blind_reconstruction_B4.md`: Lemma 1.1, Lemmas 2.1–2.3 with (2.1) and (2.6), Lemma 4.1, Lemma 4.2 and Section 6 followed line by line, the formulas derived again; no error found. (The explicit list (3.4) was not derived again; the reader has numerical tests of it.) The formula D(μ,a) of Lemma 4.1 is the function Σ(λ,x) of Theorem U.
2. The programs of B4 were run again in a copy of the folder (`run_all.sh`): finished without a failure; the three output files are identical with the recorded ones (31 866 + 36 818 rectangles for the lower bound, 36 715 for the inequalities).
3. `blind_reconstruction_A4.md` (version of 13:49 PT): Lemma 1; the formula (4.3) for Δper_K and the identities (I4)–(I6), derived again; Lemma 4 with (5.1); the splitting (6.2) and Lemma 5, (a)–(e); the term with ∇²w in Lemma 6. No error found. Its programs were not run by the recorder.
   *Evidence for the text on the sheet:* the formula of Step 4 and the table L were compared with 4000 random symmetric convex polygons of length 2π (six random λ in [0.05, 6] each, 299 polygons in the class 𝒮(ρ₀)): no violation, smallest distance to the upper bound 0.005.
4. `check_planar_lower_1.md`, Sections 2, 3 and 9: the remarks are correct; Remark 3 was derived again (|P×V|/z_P = ζ(|cot w| − 1) − ρ₀ ≤ ζ|cot w|, and ζ ≤ ½(√(2R²−ρ₀²) − ρ₀) ≤ 0.5296 < 0.56).
5. The text of the proof on the sheet was written from these files. It differs from `constructor_A4.md` in four places: ρ ≥ 0.57 by hand; the upper planar bound in the form of B4 (one formula for all λ; the resulting U is not larger, so (Q) stays true); continuity of A_θ(φ) instead of semicontinuity; H2 in the simpler form.

## Known and new
- *Known.* C¹ star bodies of revolution (Howard, Nazarov, Ryabogin, Zvavitch); analytic deformations of the ball in all dimensions, and the conjecture that the ball is the only such body (Rusu 2008, Theorem 7, Conjecture 2); polytopes among themselves (Yaskin 2010); parts 1–3 of this file. Tools: inversion of the Funk transform, null Lagrangians, calibrations, linear programming for multipliers, interval arithmetic.
- *New as far as we can tell.* Theorem 10 and Corollary 11. Corollary 11 confirms Conjecture 2 of Rusu for two-dimensional sections in all dimensions.
- *Openness in the literature.* R. J. Gardner, *Geometric Tomography, Second Edition: Corrections and Update*, Version 3.0 (14 September 2026), on Problem 7.6: "The problem as stated, in all its versions, is still open." Read again at the source on 22 December 2026, 13:41 PT. Searches: hostile audit (12:50 PT), blind reader (12:55 PT), recorder (13:41–13:45 PT: two web searches; arXiv, six queries: perimeter(s) with central sections, sections and convex, constant perimeter with sections, surface area with central sections, geometric tomography with perimeter, characterization of balls with sections). No other proof and no counterexample.

## What stays open; what is not claimed
1. Sections by hyperplanes in ℝⁿ, n ≥ 4, and by subspaces of dimension i ≥ 3, for bodies that are not close to a ball (near the ball: part 3). `NOTE_A5.md`, Section 2 (one author, numerical, not checked): in ℝ⁴ the identity carries over, but the pointwise inequalities fail already at ρ = 1; a new idea is needed.
2. Bodies that are not symmetric about the origin: nothing is claimed.
3. Stability. `NOTE_A5.md`, Theorem 12, states a stability estimate with a proof (one author, no second reader). **It is not recorded and not on the sheet.**
4. Uniqueness for two convex bodies in ℝ³ that are both close to B in the Hausdorff metric only.
5. A proof without computer. (The inequality avg(1/ρ_K) ≥ 1 + ½ avg|∇log ρ_K|² for per_K ≡ 2π, which part 2 asked for, now follows from Theorem 10; no direct proof is known.)

Convexity cannot be dropped: `targets/central-section-perimeters/AUDIT.md`, non-convex Lipschitz star bodies near the ball.

The items "N114 for a convex body that is neither close to a ball nor close to the polar of a zonoid" (parts 2 and 3) and "N114 for bodies that are not close to a ball" (part 1) are **answered** by Theorem 10.

## Record
- Sheet N114 (12 pages; `problem.tex` md5 `a8157e14820a98a04512179821fa35fa`): head lines, restatement, four items of "Previous results"; Section 3: Main Theorem and Corollary with proof, "Not claimed", two further proofs (idea); Theorems 1–3 keep their numbers and proofs; credits, open part, audit records.
- Sheet N115 (6 pages; md5 `4bf946d118109424a8a237a8ad37fab9`): the question whether constant perimeters force a ball is no longer listed as open (head line, one sentence after the earlier results, open part). Its theorem and status do not change.
- `constructor_A4.md`, `PLANAR_LOWER.md`: errata appended. `catalog/openness/D_convex.md`: one line each in the blocks P137-Q3 and P137-Q4. Index entries prepared for N114 and N115.

## Out of date in earlier texts (not changed)
- `paper/central-section-perimeters/main.tex` (md5 `f8b47172…`): l. 119 ("So in (E) only the opposite inequality is missing for a general convex body": it follows now from Theorem 10), l. 1067 (Open questions, item (1), "It is open whether …": answered). The quotations in l. 72, 81, 84 are correct as quotations.
- `paper/section-perimeters-nonuniqueness/main.tex` (md5 `f5decf58…`): l. 124 ("This special case of Gardner's question is Problem 3 … It remains open": answered).
- Parts 1–3 of this file: the items on N114 in "What stays open" (see above), and the last sentence of item 2 in "Remarks with one reader only" (a lower bound for 𝒯 is no longer needed).

---

# Parts 2 and 3 (recorded 22 December 2026, 08:26 PT)

## Statements
K is an origin-symmetric convex body, B the unit ball, per_K(u) the perimeter of K ∩ u^⊥ (n = 3), avg the mean over S², D = avg|∇log ρ_K|².

- **Theorem 4.** K ⊂ ℝ³, K° a zonoid (equivalently, K is the unit ball of a three-dimensional subspace of L¹), per_K constant ⇒ K is a ball.
- **Theorem 5.** There is ε′ > 0 such that K = B whenever per_K ≡ 2π and the Hausdorff distance of K from some body of this class is at most ε′.
- **Proposition 6** (criterion). per_K ≡ 2π and avg(1/ρ_K) ≥ 1 + ½D ⇒ K = B.
- **Theorem 7.** For every n ≥ 3 there is ε_n > 0 such that every K ⊂ ℝⁿ with (1−ε_n)rB ⊂ K ⊂ (1+ε_n)rB for some r > 0, all of whose sections by hyperplanes through the origin have the same surface area, is a ball.
- **Corollary 8.** The same for the sections by i-dimensional subspaces, 2 ≤ i < n, with ε_{n,i} > 0.

Numbering here as in the constructor files. On the sheet: Theorem 7 with Corollary 8 is Theorem 1 (it contains the local theorem of part 1), Theorems 4 and 5 are Theorem 3.

## Files
| File | md5 | State |
|---|---|---|
| `constructor_A2.md` | `2252f4d93381babaf41609a6eb102e4a` | the version that was checked |
| `constructor_A2.md` | `0700fc6b44fe0fea3b83e20836d9dfe1` | now: the same text and "Errata after the audit" |
| `constructor_A3.md` | `449a548f910592f13e1a6649931f8254` | the version that was checked |
| `constructor_A3.md` | `0f0f5eaab37f317e7d46c997faa4d016` | now: the same text and "Errata after the audit" |
| `blind_statements_A2.md` | `d3c1938ee084281f0371f64464ad101f` | statements given to the blind reader |
| `blind_statements_A3.md` | `7375c587adbbbc304a613f5d60f74069` | statements given to the blind reader |
| `audit_hostile_A2.md` | `ac5c40a8a4af4a7eb538a8042d477649` | final, 08:14 PT |
| `audit_hostile_A3.md` | `a396639a219a67aba760001297dfbba5` | final, 08:14 PT |
| `blind_reconstruction_A2.md` | `3ea8c85ab437320169b375112de6e8a6` | final, 08:01 PT |
| `blind_reconstruction_A3.md` | `2d4b2211c3dca4fde170c564f0d89b58` | proofs complete, 08:13 PT (the version of the record and of the third reading) |
| `blind_reconstruction_A3.md` | `473feff39cbbf9b3fff4b47ab2fbd00c` | final, 08:35 PT: section on literature and a check for n = 4 added, proofs unchanged |

*Update (22 December 2026, 23:37 PT):* `blind_reconstruction_A3.md` has the md5 `bf402ffb9c433343fbd9e5017d7fef44` now, the last version of its author (08:58 PT). It differs from the version of 08:35 PT in one letter (𝓀 for k, in and around (2.4)), in one remark and in the list of programs; the proofs are the same.

Programs: `code_A/verify_theorem4.py` (md5 `ef5f7e3c8bf00cbe0a935b9529eee849`; rigorous, used in the constructor's proof of Theorem 4), `code_audit_A2/verify_own.py` (rigorous, own program of the auditor for the same inequalities), `code_blind_A2/rigorous.py` (rigorous; replaced by the proof by hand below). Evidence only: the other files of `code_audit_A2/`, `code_audit_A3/`, `code_blind_A2/`, `code_blind_A3/`.

## Checks
| Claim | Constructor | Hostile audit (08:14 PT) | Blind reconstruction, level 1 |
|---|---|---|---|
| Theorem 4 | proof, computer-assisted | VALID | VALID, own complete proof (08:01 PT) |
| Theorem 5 | proof | VALID | VALID, own complete proof |
| Proposition 6 | proof | VALID | VALID, own complete proof |
| Theorem 7 | proof | VALID | VALID, own complete proof, all n ≥ 3 at once (08:13 PT) |
| Corollary 8 | proof | VALID | VALID |

*Disclosures of the blind reader.* Opened: the statement files, the rules and own files; nothing else in the target folder. No hints were used (level 1).

**The two proofs of Theorem 4.** In both, the generating measure ν ≥ 0 of ‖·‖_K is the test measure; for zonoids this gives avg(1/ρ) ≥ 1 + ½D. The opposite inequality, for every K with per_K ≡ 2π, is proved in two ways.
- Constructor: a pointwise inequality on S² with three parameters; it is reduced to three inequalities for explicit functions of one or two variables on compact sets, which are proved by interval arithmetic.
- Blind reader: a planar inequality for each section M, per(M°) ≤ 2π + ∮(h′/h)²dθ if per(M) = 2π and h_M ≥ 0.57, then the mean over all sections. One inequality in one real variable is needed. **The sheet has this proof.**

**The two proofs of Theorem 7.** Constructor: the test function 𝒞⁻¹(1/ρ), an exact formula for (Δ+n−1) of the remainder with 2×2 minors of the Hessian, and a bound of R⁻¹ up to a logarithm. Blind reader: the test function 𝒞⁻¹ of a mollification of log ρ, weights in the cosine transform, and the mollification length c·avg|∇log ρ|²/sup|∇log ρ|². The sheet has the constructor's proof.

## Third reading of the blind proofs (by the author of the hostile audits, 08:14–08:19 PT, line by line): VALID
1. `blind_reconstruction_A2.md`, Lemma 1 (0.57B ⊂ K ⊂ (π/2)B): the disc cut by a strip has the perimeter 4R(α + cos α); two points of length R over orthogonal directions, |⟨p₁,p₂⟩| ≤ r²; g(α) = √2α + (√2−1)cos α − √(1+sin²α) is increasing and g(0.54) = −0.00548 < 0, so α > 0.54 and r > 0.5778.
2. Lemma 2 (planar inequality): Wirtinger's inequality for the period π; the difference of the two sides is 2μ² + μB(v) + P(v) with B = 6v − 7(e^v−1), P = 4v² − 2(e^v−1) − (e^{−2v}−1); so 8P > B² is needed for log 0.57 ≤ v ≤ log(π/2), v ≠ 0.
3. ∮(h′/h)²dθ = ∮(N′/N)²dφ: both are ∫_{∂M}ds/h − 2π. Mean over u: ∫∫N = 2π∫N, ∫∫(∂_τw)² = π∫|∇w|².
4. `blind_reconstruction_A3.md`: normalisation, Lemmas 1–3, the choice δ = c₀E²/G, the final coefficient −3/(8n) + o(1).

**Proof by hand of 8P > B²** (replaces the program `rigorous.py`; written by the third reader, so it has one author; the program is an independent confirmation).
- v = −s, 0 < s ≤ s₀ = −log 0.57 = 0.56212. P/s² = 1 − Σ_{k≥3}(2^k + 2(−1)^k)s^{k−2}/k! is decreasing; B/s = −6 + 7(1−e^{−s})/s is decreasing from 1 to −0.64526. For s ≤ ¼: 8P/s² ≥ 5.59 > 1 ≥ (B/s)². For ¼ ≤ s ≤ s₀: 8P/s² ≥ 1.1656 > 0.4164 ≥ (B/s)².
- 0 < v ≤ v₁ = log(π/2) = 0.45159. |B|/v = 1 + 7Σ_{k≥2}v^{k−1}/k! is convex, from 1 to 2.848. P/v² = 1 + v − ¾v² + ¼v³ − (11/120)v⁴ + …; from ¼v³ on the terms alternate and decrease in modulus (quotients at most 0.37v), so 8P/v² ≥ 8 + 8v − 6v². The function √(8 + 8v − 6v²) is concave, from 2.828 to 3.223. A concave function that is larger than a convex one at both ends is larger in between.

## Fixes demanded by the audits
All are listed in the errata of the constructor files; no theorem and no step of a proof changes.
- Part 2: F1 (positivity of 𝒯 for all convex bodies, which was labelled open with numerical support, is false), F2 (sufficiency of 𝒯(K) ≥ −cD was stated without proof), F3 (print the parameters of a formula), F4 (a remark needs the hypothesis "K° is a zonoid"; elementary form of Proposition 6), F5 (examples; reference for ℓ_p ⊂ L¹), F6 (polar projection bodies).
- Part 3: G1 (independence of the local theorem for n = 3), G2 (formula of Section 7, item 2), G3 (Lemma 2 for even m), G4 (a trace in (5.1)), G5 (numerical values, sign of 𝒯).

## Remarks with one reader only (not on the sheet)
𝒯(K) denotes the difference that has to be nonnegative in the method of part 2 (`constructor_A2.md`, Section 6; for per_K ≡ 2π, 𝒯(K) ≥ 0 is equivalent to the hypothesis of Proposition 6).
1. 𝒯(K₀) = 0 if K₀ is the ball with finitely many disjoint pairs of opposite caps cut off, and **𝒯 takes negative values near such bodies**. Example: K₀ = B ∩ [−c,c]³, and in K_ε the unit sphere is replaced by the surface 1 + ε(x₁⁴+x₂⁴+x₃⁴−3/5). The derivative of 𝒯(K_ε) at ε = 0 is 1.6358·10⁻² for c = 0.75 and 3.3213·10⁻² for c = 0.72; at ε = −0.01 the values of 𝒯 are −9.5·10⁻⁵ and −2.56·10⁻⁴, the latter equal to −3.1·10⁻⁵·8πD. These bodies do not have constant section perimeters. So the inequality of Proposition 6 does not hold for all convex bodies, and the open case needs the equation once more. (`audit_hostile_A2.md`, Section 5; `code_audit_A2/negative_T.py`.)
2. If per_K ≡ 2π and 𝒯(K) ≥ −(8π/200)D, then K = B (`code_audit_A2/verify_variant.py`, rigorous). So a lower bound of this form for all convex bodies would answer N114.

## Known and new
- *Known.* The generating measure of the polar body as test measure (Busemann–Petty problem and its variants); the classes "polar of a zonoid", "unit ball of a subspace of L¹", "polar projection body" are equal (Minkowski, Bolker, Koldobsky); analytic deformations of the ball in all dimensions (Rusu 2008, Theorem 7), who also conjectured the global statement for all n and i (thesis, Conjecture 2); Theorem 7 and Corollary 8 confirm this conjecture near the ball; origin-symmetric polytopes among themselves in ℝⁿ (Yaskin 2010).
- *New as far as we can tell.* Theorems 4, 5, 7, Proposition 6, Corollary 8. Searches of 22 December 2026 in both hostile audits.

## What stays open
1. N114 for a convex body that is neither close to a ball nor close to the polar of a zonoid. For per_K ≡ 2π exactly the inequality avg(1/ρ_K) ≥ 1 + ½D is missing.
2. The same question in ℝⁿ, n ≥ 4, not close to a ball.
3. Uniqueness for two convex bodies in ℝ³ that are both close to B in the Hausdorff metric only.

## Record
Sheet N114 (8 pages): new head line; Section 3 with a summary, Theorem 1 (all dimensions; contains the former Theorem 1), Theorem 2 (unchanged), Theorem 3 (global), proofs, credits, earlier results, open part; two references added. The former remark "a second proof of Theorem 1" is left out, since Theorem 1 now has a proof of its own. `constructor_A2.md`, `constructor_A3.md`: errata. `catalog/openness/D_convex.md`: one line in the block P137-Q3. Index entry prepared for N114. Sheet N115: no change needed (it refers to Theorem 2 of the sheet N114, whose number is unchanged).

---

# Part 1 (recorded 22 December 2026, 07:16 PT): the local question; two-body version for N115

## Verdict (22 December 2026, 07:16 PT): VERIFIED — the local form of N114 is answered; N114 stays partial
Definitions: K ⊂ ℝ³ is an origin-symmetric convex body, ρ_K its radial function, per_K(u) the perimeter of K ∩ u^⊥, B the closed unit ball.

- **Theorem 1.** There is an absolute ε₀ > 0 such that every K with (1−ε₀)rB ⊂ K ⊂ (1+ε₀)rB for some r > 0 and with constant per_K is a ball. No smoothness is assumed.
- **Theorem 2.** There are absolute ε₀ > 0 and C such that, if ρ₁ ∈ C², ‖ρ₁−1‖_{C²} ≤ ε₀ and (1−ε₀)B ⊂ K₂ ⊂ (1+ε₀)B, then C⁻¹‖E‖_{H^{1/2}} ≤ ‖ρ₂−ρ₁‖_{L²} ≤ C‖E‖_{H^{1/2}} with E = per_{K₂} − per_{K₁}. So equal perimeters imply K₁ = K₂.
- **Corollary 3.** (a) Among the origin-symmetric convex bodies with constant per_K the balls form an open and closed set in the Hausdorff metric. (b) For n ≥ 3: K ⊂ ℝⁿ close to a ball, all sections by two-dimensional subspaces of the same perimeter ⇒ K is a ball.
- **Remark (sharpness).** The second inequality of Theorem 2 fails if K₁, too, is only Hausdorff-close to B: K₁ = B without two opposite caps, K₂ = K₁ with flat cones of height h on the two facets; ‖ρ₂−ρ₁‖_{L²} ≥ ch, ‖E‖_{H^{1/2}} ≤ C′h².

Theorem 1 answers Problem 3 of the survey of Alfonseca, Nazarov, Ryabogin and Yaskin (2023) in the form that the survey asks for explicitly: "We do not know the answer to any of these questions even in a small neighborhood of the unit ball" (closeness: Hausdorff distance, §2 there). The global question is open.

## Files
| File | md5 | State |
|---|---|---|
| `constructor_A.md` | `77900d5167c947e8f8303915b5237be0` | the version that was checked (06:19 PT) |
| `constructor_A.md` | `3b5b9991b2bfef90619ac99d6c858a21` | now: the same text and the section "Errata after the audit" |
| `blind_statements_A.md` | `d791bd025abfea352dae9de446c05834` | statements given to the blind reader |
| `audit_hostile_A.md` | `543f95c0a554b6d9393b426c4ed73403` | final, 06:47 PT |
| `blind_reconstruction_A.md` | `f7e728df28882db8900fd0ca0b8b2a3d` | final, 06:47 PT |

Programs (evidence only): `code_A/checks.py`, `code_audit_A/`, `code_blind_A/`. (`code_A/energy_*` belongs to later work.)

## Checks
| Claim | Constructor | Hostile audit A (06:47 PT) | Blind reconstruction A, level 1 (06:47 PT) |
|---|---|---|---|
| Theorem 1 | proof | VALID | VALID, own complete proof |
| Theorem 2 with the extra hypothesis ‖E‖_{C⁴} ≤ ε₀, second inequality | proof | VALID | VALID, own complete proof |
| Corollary 3 | proof | VALID | VALID (part (b); part (a) was not among the statements) |

| Claim | Author | Second reader |
|---|---|---|
| **Theorem 2 as stated above** (no hypothesis on ‖E‖_{C⁴}, two-sided estimate) | the blind reader (`blind_reconstruction_A.md`, Theorem 2′, Sections 1–8) | the author of the hostile audit, who is also the recorder; read line by line, 07:05–07:15 PT: **VALID** |
| **Remark (sharpness)** | the blind reader (Section 10) | the same: **VALID** |

So these two statements have one author and one reader; Theorem 1 and the weaker form of Theorem 2 have two independent proofs.

**What the second reader checked in the proof of Theorem 2′.**
1. Lemma 1: p″ + p ≥ 0 for p = 1/ρ₂ on great circles; |∇ρ₂| ≤ C√ε₀; (f∘γ)″ ≤ 2.
2. Lemma 2: the identification of the unit tangent bundle with SO(3); β²_{l,m} = π⁻¹q((l−|m|)/2)q((l+|m|)/2), rederived with the duplication formula; (l−|m|+2)(1+|m|) ≥ l+2; only even l; summation over m. Own computation for l ≤ 120: β_{l,m} ≤ (1+|m|)^{1/4}(1+l)^{−1/2} and β_{l,0} ≥ 0.80(1+l)^{−1/2}.
3. Lemma 3: the decomposition ½∇f⊗∇f = ag + sym∇ω, the two commutation formulas on S², the passage to Lipschitz f in W^{1,4}. Own test through the Funk transform: error 7·10⁻¹² (size 170).
4. Lemma 4: Taylor's formula, integration by parts with ρ₁ ∈ C², the bounds of the fibre derivatives of a and Q, invariance under τ ↦ −τ.
5. Lemma 5 (Jörgens' theorem for generalised solutions): correct. The sheet uses Lemma 6.1 of `constructor_A.md` instead (Alexandrov's theorem and superharmonic functions), which gives the same conclusion from the same hypotheses.
6. Lemma 6: (a) a sector of directions at the distance |∇f(x)|/8 to |∇f(x)|/4; (b) the scaling of all terms of the weak equation, the convergence, the contradiction at 0. K₁, K₂ and the point vary with k, so ε(δ), k(δ) depend on δ only.
7. Section 8: order of the constants δ → k(δ), ε(δ) → C₄ → ε₀; no circle.
8. Section 10: straight lines are extremals of the length, so the linear term vanishes over the facets. Own program: for ε = 0.02, ‖ρ₂−ρ₁‖₂/h → 0.2073 and ‖E‖_{H^{1/2}}/h² → 22.99, as in the report.

Programs of this reading: `code_audit_A/check_thm2prime.py`, `third_pass.py` (with outputs).

**The two proofs of Theorem 1.** Common: convexity gives |∇f|² ≤ C·(maximal function of f), and a blow-up leads to det D²Φ = 1 on the plane. Different: the constructor tests an exact identity with bump functions, and the nonlocal term is controlled by the decay of the kernel |⟨x,u⟩|⁻⁴ of the inverse cosine transform; the blind reader uses the function H with RH = ½∫(∂_τf)² and (Δ+2)H = |∇f|² − det∇²f, so that no kernel estimate is needed.

**Disclosures of the blind reader** (Section 14 of the report): the sheets N114 and N115 were read at 06:41 PT, after the first version with all proofs (06:31 PT). Two file names of the target folder were seen in lists of modified files (`MAIN_READY.txt`; at 06:47 PT, when the report was complete, `audit_hostile_A.md`); neither file was opened, and no hints were used.

## Fixes (hostile audit, Section 5)
F1 (credit to Alfonseca–Nazarov–Ryabogin–Yaskin, Adv. Math. 390 (2021), Section 6), F2 (the bound for k = 0 in Section 9.2), F3 (odd Taylor terms in Lemma 5.2(b)), F4 (wording of Corollary 3(a)), F5 (the rotation J in coordinates), F6 (sheet text), F7 (reference to a missing file). All are listed as E1–E7 at the end of `constructor_A.md`; no argument changes. The blind reader asked for no correction.

## Known and new
- *Known.* C¹ star bodies of revolution (Howard, Nazarov, Ryabogin, Zvavitch); analytic deformations of the ball (Rusu 2008); polytopes among themselves (Yaskin 2010); C²-close to the ball, and the failure without convexity (this project, `targets/central-section-perimeters`). Method: convexity with the maximal function near the ball (Alfonseca, Nazarov, Ryabogin, Yaskin 2021); blow-up with a Liouville theorem; Jörgens' theorem.
- *New as far as we can tell.* Theorems 1 and 2, Corollary 3, the remark. Searches of 22 December 2026: hostile audit (arXiv 20 queries and all titles of 17–22 December in five categories; works citing four papers; full-text and web searches), blind reader (arXiv, web).

## What stays open
1. N114 for bodies that are not close to a ball.
2. An explicit ε₀ (both proofs use compactness).
3. Uniqueness for two convex bodies that are both close to B in the Hausdorff metric only. By the remark it cannot follow from an estimate of the form of Theorem 2.

## Record
Sheet N114 (6 pages): new head line, restatement, item "Local version", Theorems 1 and 2 with proof, second proof of Theorem 1 (idea), credits, earlier results shortened, open part. Sheet N115 (5 pages): one sentence with a reference; the clause on bodies near the ball in the head line and items (1), (2) of "What remains open" adapted. `constructor_A.md`: errata. `catalog/openness/D_convex.md`: one line each in the blocks P137-Q3 and P137-Q4. Index entries prepared for N114 and N115.

## Out of date in earlier texts (not changed)
- `paper/central-section-perimeters/main.tex` (md5 `af30f4f6…`): l. 57 ("the second one remains open"), l. 88 (last sentence), l. 617 ("and so must the missing lemma"), ll. 632–662 (the existence question near the ball is answered, so the "missing lemma" (ML) holds; **the inequality (ML-X), l. 645 ff., is false** for pairs that are both only Hausdorff-close, by the remark above), l. 679 ("remains open").
- `paper/section-perimeters-nonuniqueness/main.tex` (md5 `d90d9ed5…`): l. 105 ("For convex bodies that are close to the ball only in the Hausdorff metric the uniqueness question remains open": now only if both are), l. 124 ("It remains open": the answer is positive also for bodies close to a ball in the Hausdorff metric).
