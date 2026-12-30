Curated by Paata Ivanisvili

# STATUS: `paper/constant-maximal-sections-symmetry`

Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)

**Dated notes of 30 December 2026, 03:14 PT; the paper stays FINAL.** The exceptional case of Theorem 1.4(b), Sp(3) and F₄ on a proper subspace, is settled in `targets/constant-maximal-sections-2` (text A9; hostile audit and blind reconstruction passed; sheet N110, item (ix)(3)). The paper says so now after Theorem 1.4, in comment (4), in question (2) of Section 11 and in the reference [N110]. **The new sentences were not read by the paper auditors.** No theorem, proof or number of a statement changed. Exact text: `REVISIONS.md`.
`main.tex` md5 `349777365766bc02aaeb801583004af4` (version 1.0 without the notes: `4326a9e4928b6c55e316ecddc0fea2c3`), `main.pdf` md5 `ab4b37ac4620f544ac47c52288082e0c`, 19 pages; no errors, no undefined references, no overfull boxes.

**Dated note of 30 December 2026, 10:29 PT; the paper stays FINAL, `main.tex` and `main.pdf` are unchanged.** Question (3) of Section 11 has a first answer. For SU(4), acting by conjugation on the Hermitian 4×4 matrices with trace zero, also on a subspace of ℝ^d, an invariant convex body with constant P_K and M_K is a ball (`targets/constant-maximal-sections-2/AUDIT.md`, Part IV, text A16; hostile audit and blind reconstruction passed; sheet N110, item (xvi); paper `constant-maximal-sections-su4`, final since 10:47 PT). Together with the theorems of this paper and with the result on Sp(3) and F₄ this gives the list of the connected polar groups that are still open: every irreducible factor is SO(n), n ≥ 4, SU(n), n ≥ 5, or Sp(n), n ≥ 4, on the Hermitian matrices with trace zero, SO(n)×SO(n) on the real n×n matrices or SO(2n) on the skew-symmetric 2n×2n matrices, n ≥ 5 odd, or of type E₆. Question (1) is unchanged.

- **Title:** Convex bodies with partial symmetries, constant maximal sections and constant projections. **Version:** 1.0, 30 December 2026, 02:24 PT (draft 1: 01:27 PT). **Pages:** 19, 25 references, `amsart`.
- **Problem:** N110 (Bonnesen's question). **The question stays open**; the abstract, Sections 1.1, 1.2 (1) and 11 say so.
- **Target:** `targets/constant-maximal-sections-2/` (text A5).

| File | md5 |
|---|---|
| `main.tex` | 4326a9e4928b6c55e316ecddc0fea2c3 (draft 1: e7a0b8b9bc6c6bbd82f8df10e5105765) |
| `main.pdf` | changes with every build |
| `AUDIT_paper_1.md` (0 fatal, 0 major, 3 minor, 3 cosmetic) | 760ad3f7866b89e6a2922667c281678d |
| `AUDIT_paper_2.md` (0 fatal, 0 major, 4 minor, 1 cosmetic) | c0b126e2d25d67d92beb5f68b2c329ea |

The programs of the audits are in `code_audit1/` and `code_audit2/` (in the reports: `n110_paper_audit_symmetry_1_code/`, `n110_paper_symmetry_audit2_code/`); evidence only.

## Fixes

"1.2" means issue 2 of audit 1, "2.o3" the optional improvement 3 of audit 2. Old and new texts: `REVISIONS.md`. No statement, constant or number of a statement was changed (numbering compared with the label file of draft 1).

| Issue | Where | What |
|---|---|---|
| 1.1 = 2.1 | Section 10 | reason why every level set of Φ is one orbit; text of audit 2, with "to a fixed side" and "connected" added |
| 1.2 | Section 3.1, after (3.1) | [Dad85, Theorem 5] for (3.1); exact places in [PT88] |
| 1.3 | Section 1.4 | the ratio tends to 1 for fixed θ′ inside the chamber |
| 1.4 | Section 4.3; proof of Lemma 9.3 (b) | the action is irreducible, not E |
| 1.5 = 2.o5 | proof of Lemma 9.11 | margin for the best i: smallest value 3.59 percent, and where |
| 1.6 | abstract | orthogonal transformations in place of rotations |
| 2.2 | Section 1.2, after Theorem 1.4 | bodies with a centre of symmetry were known, too |
| 2.3 | Section 1.4; proof of Lemma 9.11; sheet N110, (ix) | the two programs are no longer called independent |
| 2.4 | `code/pair_inequality.cpp` | the range starts at the double below 0.02; run again, same numbers |
| 2.5 | `code/check_su3.py` | number (6.4) in the header |
| 1.o1 | Section 1.3, references | [BGH16] on invariant convex sets in polar representations |
| 1.o2 | before (9.10) | the functions J_i are those of Lemma 9.8 |
| 2.o1 | proof of Theorem 1.1 | why a regular ξ in Σ exists |
| 2.o2 | Section 1.2 | "The main new case" |
| 2.o3 | Section 1.2 | what is used from the theory of polar actions (see below) |
| 2.o4 | Section 9, first lines | behaviour of c, b, D under (θ,θ′) → (−θ,−θ′) |

**Applied with another text.**
1. 2.3 (a): audit 2 proposed "which use different arithmetics and different algorithms for the elliptic integrals". The second half is not correct for K: the library Arb computes K with the arithmetic-geometric mean, too (documentation of `acb_elliptic_k`); only E is computed in another way. The paper says "which use different arithmetics".
2. 2.o3: the draft said that the paper uses general facts, "not this classification". The sources do not support this. Dadok derives from his Proposition 6 that W is a reflection group, and calls this proposition a consequence of his classification; [PT88, Corollary 5.6.18] rests on the same theorem. The paper now says that this fact is a consequence of Dadok's theorem.

**Not applied:** nothing.

**Worded at the merge, not read by the other auditor** (the reports gave only the idea, or another text): changes 2, 8 (the places in [PT88]), 9, 11, 13, 14 and the two additions in 16 of `REVISIONS.md`. None of them changes a statement.

**Corrections to report 1** (by its author, the merger). (a) It says that both programs cover the range of κ without gaps. For `pair_inequality.cpp` this was wrong: the numbers between 0.02 and 0.02 + 4.2e-19 were missing (found by audit 2; the other program covers them). (b) The test with 10^7 random elements of SU(3) is in `mc_su3.py`, not in `own_checks.py`; it tests the distribution function at the beginning of Section 6.1 and E|X|, and (6.2) only through them. `mc_su3.py` and `wall_limits.py` (limits for issue 1.3) were added to the folder at the merge. (c) A wrong number of a formula in the text of `own_checks.py` was corrected ((9.10)).

## Statements and checks

Both auditors report that they derived every proof of the paper again, also the parts that only the integrator had read before. All statements VALID; Theorem 1.4 after the addition 1.1 = 2.1, Lemma 9.11 with the second program after 2.4.

| Statement | Source of the proof in the paper | Checks before the paper audits |
|---|---|---|
| Theorem 1.1 (polar groups) | blind reconstruction, Section 1 | statement (weaker: K is a ball if both functions are constant) in the hostile audit with another ending of the proof; the conclusion "K is O(E)-invariant" in the blind reconstruction and read by the integrator |
| Theorem 1.2 for SO(3) | blind reconstruction, Sections 2 to 6 (local proof) | the statement of A5 (constancy on the whole S(E)) has two different complete proofs: constructor (hostile audit VALID) and blind reconstruction. The local proof used here was read line by line by the integrator only; now also by both paper auditors |
| Theorem 1.2 for SU(3) | Section 6: coefficients from Harish-Chandra's formula in the scheme of Section 4 | the statement: hostile audit and blind reconstruction (both by integration of `constructor_A3.md` of `maximal-sections-cartan` over the slices). The text of Section 6 is by the integrator; now read by both paper auditors |
| Lemma 9.11 (computer-assisted) | `code/verify_bulk.py` (blind reconstruction, ball arithmetic) and `code/pair_inequality.cpp` (integrator, interval arithmetic) | two programs with different arithmetics. The author of the second one knew the reconstruction from which the first one comes. Both were read and run by the integrator and by both paper auditors |
| Theorem 1.4 | A5, Corollary 28; blind reconstruction, Section 8 | hostile audit and blind reconstruction. The exceptional case is stated with orbits, so no classification of groups is needed |

The integrator was the hostile auditor of A5. The merger was paper auditor 1; he had audited the texts A3, A4 and A6 of the same target before, but not A5.

**Sources (md5):** `constructor_A5.md` 108543b58c1775d563179cbbc36bc70c; hostile audit `audit_hostile_A5.md` dcbf30bf080bbd1797f4413785a42660; blind reconstruction `blind_reconstruction_A5.md` b0a69d13210e8211587a0b7d85cc9b06. For SU(3) also `paper/constant-projections-maximal-sections` (Section 8).

## Programs

`code/verify_bulk.py`, `code/pair_inequality.cpp` with outputs: Lemma 9.11. Tests only: `check_identities.py` (Lemma 7.6, symbolic), `check_expansion.py` with `loc.py` (Lemma 5.4 for SO(3)), `check_su3.py` ((6.4)). Exploration only: `check_other_groups.py` with output (Section 1.2, comment (4): for Sp(3) and F₄ the coefficient D is negative for some pairs of orbits; not a proof).

## References

- **Opened by the auditors or the merger:** [Dad85] and [PT88] (texts; Theorem 5, Proposition 6 and Corollaries 5.6.18, 5.6.24 compared), [BGH16] (arXiv version, first pages; data from Crossref), [NRZ13], [GRYZ12], [ANRY23] (authors' preprint), [RYZ12] (authors' version).
- **Not opened by them:** [Hum90], [Roc70], [Gro96], [Sch14], [Mun80], [Mun81], [Car39], [IZ80], [HC57], [Bon26], [NRZ14], [Gar06], [Gar26], [Joh17]. The integrator had not opened the first eight either (standard facts, data as in the other papers of the repository or from memory), and had seen the abstract page of [Joh17].
- **Companion papers:** the numbers cited here ([CPMS], [CS], [RAP]) are correct. `paper/constant-projections-maximal-sections` cites Theorem 1.2 and Corollary 1.3 of this paper: numbers unchanged. `paper/constant-maximal-sections-rotations` (merged at the same time) cites this paper once, without a theorem number and with the correct title; this paper does not cite it. All 12 references that the two papers have in common agree word for word.

**Build:** three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no warnings, no undefined references, no overfull or underfull boxes. After the merge every changed place was read again in the PDF, with the pages before and after (pages 1 to 8 and 13 to 19).
