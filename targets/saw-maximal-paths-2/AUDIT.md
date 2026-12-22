Curated by Paata Ivanisvili

# AUDIT — target `saw-maximal-paths-2` (N210, catalogue P121-Q1; 22 December 2026, PT)

The number of maximal self-avoiding paths with n sites from 0 in an i.i.d. environment with finitely many values (the non-directed version of the theorem of Duminil-Copin, Kesten, Nazarov, Peres and Sidoravicius). Two parts: laws whose largest value does not percolate (part 1), and planar laws whose largest value has probability close to 1 (part 2). Earlier results on the same problem: `targets/saw-maximal-paths/AUDIT.md`.

## Files

| File | md5 |
|---|---|
| `constructor_A.md` (part 1) as audited | 5247ef067cedffb23f909ff2fe669e4f |
| `constructor_A.md` with the section "Errata after the checks" (10:14 PT) | 23117eeb163342526e9b9cf999e11177 |
| `constructor_A_part2.md` (part 2) as audited | acb0c711bc9ad7e0b564f587431ebb17 |
| `constructor_A_part2.md` with the section "Errata after the checks" (10:14 PT) | d7c3b3f6ac1643983d33738e8b870584 |
| `blind_statements_A.md` | 2d7d8932a17bb1f3e8f50828bbddcb7d |
| `blind_statements_A2.md` | 7a2a582c98b2f9684c2d0a87ad13cd36 |
| `audit_hostile_A.md` (08:26 PT) | beee4d6286b9ba47366a0792bd461611 |
| `audit_hostile_A2.md` (08:55 PT) | c6c9cde3dbbd74bcdf71337a22083906 |
| `blind_reconstruction_A.md` (09:43 PT) | adb9921e114d860b1183afe66c554535 |
| `blind_reconstruction_A2.md` (10:04 PT) | 8bc4233afb2e856a6291a73ca28b00a1 |

Programs: `code_A/` (constructor), `code_audit_A/`, `code_audit_A2/` (hostile audits), `code_blind_A/`, `code_blind_A2/` (blind reader). Finite checks that belong to proofs: the corner blocks of Lemma 5.5 of part 1 (282 800 cases; `code_A/corner_routing.py` and, independently, `code_audit_A/corner_check.cpp`), and in the second proofs `code_blind_A/corner.cpp` (54 162 cases) and `code_blind_A2/pattern.py`.

## Verdict (22 December 2026, 10:15 PT): VERIFIED

| Statement | Hostile audit | Blind reconstruction (level 1) |
|---|---|---|
| A: d = 2, P(max) < p_c^site(Z^2): P(N_n <= 2^{delta n}) <= e^{-delta n} | VALID | VALID, own complete proof |
| A': for the same laws every maximal path can be changed in delta n disjoint squares | VALID | VALID, own complete proof |
| B: re-linking of a path in a square (Lemma 5.1) | VALID | VALID, own proof; alternative (a) always holds |
| C: every d >= 2, if the re-linking property (R_d) holds | VALID WITH FIXES (F1, F2) | VALID, if (R_d) contains the last sentence of B (R1) |
| D: d = 2, site percolation with p >= 1-q_0: P(1 <= N_n <= 2^{delta n}) <= e^{-delta n} | VALID | VALID, own complete proof |
| D': d = 2, every finite law with P(max) >= 1-q_0 | VALID | VALID, proved directly, without the reduction to (Sat) |
| F: vacancies of paths without bumps and free turns (Lemma 3.1 of part 2) | VALID | VALID |
| G: strict inequality for longest traces (Lemma 6.1 of part 2) | VALID | VALID, with K_0 = 500 and h = 1 for all q <= q_0 |

- **Level of the blind reconstructions:** level 1 for all statements. Only the statements files, the rules, the source paper and, for part 2, the reader's own part 1 were used; the hints file for part 2 was not opened, the one for part 1 did not exist.
- **The second proofs are different.** C: k cubes are changed at the same time and the pairs (old environment, cubes) are counted, instead of a comparison of means; the pattern is a long path with many corners that can be flipped, instead of full 5 x 5 blocks. D: the path is re-routed along a longer open path and cut at the end, instead of a re-routing of the same length.
- **Fixes.** F1-F5, R1, R2 (part 1) and G1-G3 (part 2) are in the errata of the two constructor files and in the text of the sheet. The remark of the blind reader on the wording of Statements B and C is taken over (R1): the statement that all steps of the path between two sites outside the cube are kept is a part of the hypothesis (R_d) in Theorem 3 of the sheet.

## What is proved

1. Plane, P(max) < p_c^site(Z^2) (for example the fair coin, since 0.556 < p_c^site(Z^2)): the conjecture, with the exponential count and the exponential probability; moreover every maximal path can be changed in linearly many disjoint squares.
2. Plane, P(max) >= 1-q_0, q_0 > 0 absolute, very small and not computed: the conjecture; for site percolation with p >= 1-q_0 the statement (Sat), finite open clusters included.
3. Every dimension d >= 2, P(max) < p_c^site(Z^d): the conjecture follows from the deterministic statement (R_d). (R_2) is true.

## Known and new

New as far as we can tell (searches of 22 December 2026 by the constructor, the auditor and the blind reader; none of the works citing the source treats self-avoiding paths). Known: the directed case (the source); many optimal paths and patterns in first-passage percolation (Nakajima; Jacquet; Andjel and Vares); resampling of one box (van den Berg and Kesten 1993); concentration (Talagrand); linear growth (Gandolfi and Kesten).

## Open

- Plane: p_c^site(Z^2) <= P(max) < 1-q_0. For P(max) > p_c^site it is equivalent to (Sat).
- d >= 3: every law that is not constant. Below p_c^site(Z^d) only (R_d) is missing; if the largest value percolates, the conjecture is equivalent to (Sat), which is open.
- The point-to-point version; explicit constants.

## Not recorded on the sheet

Section 8 of `audit_hostile_A.md` (S1: the same for all paths with weight at least M_n - cn; S2: an idea for (R_d)) and `notes_dge3.md`, `SKETCH.md` (notes on d >= 3): not checked by a second reader.

Recorded on the sheet N210 (Theorems 1-3; status there: partial, as before) at 10:15 PT.
