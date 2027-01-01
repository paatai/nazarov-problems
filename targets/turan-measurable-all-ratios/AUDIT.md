Curated by Paata Ivanisvili

# AUDIT: targets/turan-measurable-all-ratios (N129, results of constructor C)

Written by the integrator, 30 December 2026, 00:11 PT. He took part in none of the checks and read all proofs as a third reader.

| file | md5 |
|---|---|
| constructor_C.md (audited text) | cde07cbbd718a64d9069a11e55d4a11f |
| audit_hostile_C.md (29 December 2026, 22:55 to 23:49 PT) | 215f40f4c29378d16cdd5c0a6a8b9520 |
| blind_reconstruction_C.md (29 December 2026, 22:55 to 23:33 PT, level 1, no hints) | e6e801dd27035ba2f774e5deb6889712 |

## Verdicts

| claim | hostile audit | blind reconstruction | paper `turan-measurable-gaps` |
|---|---|---|---|
| Theorem G: gaps ≤ 2.19/\|I\|, constant 4, factor n | VALID | PROVED | Theorem 1.1 |
| Theorem S: symmetric lists, gaps ≤ π/\|I\|, constant 4, no factor | VALID | PROVED | Theorem 1.2 |
| Theorem F: all lists, K additional frequencies | VALID | PROVED | Corollary 1.3 |
| Theorems U, U': all real frequencies, constant 21, geometric mean | VALID, every line derived again | PROVED WITH 200 IN PLACE OF 21, by a different proof | Theorem 1.4 |
| Lemma Z, Corollary Z1 (zeros in strips) | VALID | PROVED | Lemma 2.1, Corollary 2.2 |
| Proposition M (moving zeros) | VALID | PROVED | Lemma 3.3 |
| Lemma K (moving the poles) | VALID | not a claim for B | Lemma 5.1 |

**Credit for Lemma Z and Corollary Z1** (added on 31 December 2026; found by auditor 1 of the paper on 30 December 2026). They are not new. Lemma Z is contained in Theorems 2 and 3 of M. Voorhoeve, *A generalization of Descartes' rule*, J. London Math. Soc. (2) 20 (1979), 446–456. The first bound in Corollary Z1 is due to Langer. The second one, at most n − 1 zeros if all gaps are at most π/l, is Corollary 3 of Voorhoeve, who states it for gaps smaller than π/l; the case of equality follows with smaller strips. The numbers are those of the preprint ZW 115/78, Mathematisch Centrum, Amsterdam, 1978. The paper gives this credit (Section 1.3 and Section 2, since version 1.1), and the sheet N129 gives it for the last bound, which it uses.

**On the constant 21.** *A later text has the constant 9: `../turan-constant-four-C3` (30 December 2026).* The inequality with some explicit constant has two independent proofs. The number 21 has one proof, checked line by line by the hostile auditor and by the integrator, who also recomputed it in interval arithmetic (`code_integration/const21.py`: 20.9809; with the rounded values of the paper 20.9875).

## Fixes required by the hostile audit

| issue | carried out |
|---|---|
| 1 (credit: Friedland, geometric mean; Nazarov, removal of a frequency) | paper, Section 1.3; sheet. Friedland's Theorem 1.2 was opened (arXiv) |
| 2 (Ganzburg 2001) | settled: STATUS.md of `paper/turan-measurable-progressions` records that two readers opened the paper on 29 December 2026 and found no explicit constant for general real frequencies. The integrator could not open it. So the reservation is not on the sheet |
| 3 (credit: moving zeros for polynomials) | paper, Section 1.3; sheet. Nazarov–Sodin–Volberg, Section 2, was opened (arXiv) |
| 4 (false remark on closing gaps for all lists) | not used; the counterexample is Remark 4.2 of the paper, computed again by the integrator (limit 2 sin((h\|I\| − 2π)/2)) |
| 5 (exact rate ρ(r)^(n−1)) | built into Theorems 1.1 and 1.2 (factor c_n(r)) |
| 6 (precision) | (b) Goluzin's inequality is proved in the paper (Lemma 3.2); (c) the gradient bound is quoted with its reason |
| 7 (remark: numerical room) | Remark 3.4 |

## Deviations of the paper from constructor_C.md

1. Theorems 1.1 and 1.2 have the proof of the blind reader: Lagrange interpolation and compression of E (Lemma 4.1) in place of the variational argument with Danskin's theorem. It is shorter and needs no extremal functions.
2. Lemma 2.3 (case of equality) comes from the blind reconstruction. Only the integrator has checked it.
3. The proof of Lemma 3.2 by the area method is new text of the integrator. The statement was tested by him (largest quotient 0.99993) and by the hostile auditor. *(Added on 31 December 2026, on 2 and 3: both auditors of `paper/turan-measurable-gaps` derived Lemmas 2.3 and 3.2 again: valid. The paper is final, version 1.1, 30 December 2026, 01:00 PT.)*

Tests of the integrator: `code_integration/check_paper.py` (Lemma 3.2: 20,000 cases; Lemma 4.1: 16,966 cases, no violation; Theorems 1.1, 1.2: linear programming).

## O1 (exact constants for progressions, Section 10 of `paper/turan-measurable-progressions`)

Claims 1 to 4 PROVED by a blind reader with his own proof (blind_reconstruction_O1.md, md5 77c597c551fbab5997b6864b11e73256); the printed proof was read by the integrator, no gap found.
