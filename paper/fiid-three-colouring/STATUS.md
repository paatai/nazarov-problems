Curated by Paata Ivanisvili

**22 December 2026, 19:35 PT: a note on question (2).** Section 1.5, question (2): for d = 7 and d = 10 the smaller value is right, χ_FIID(T₇) = 4 and χ_FIID(T₁₀) = 5 (`paper/fiid-two-phase-colourings`, Theorem 1.1 and Corollary 1.2). The other four values of d are open. New reference [13]; the later references have moved by one. No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 `01922547d2cfa688465cb4c5458adf32`, `main.pdf` md5 `b062852e06ae65caee29590e98e54318`, 13 pages. The text before (commit 807d3bcb): `main.tex` md5 `04aaae7dd6634bfa250ea3216bee0326`, `main.pdf` md5 `8efa1ef9d3da751edddadbb0c78fe617`. Other md5 sums and page numbers in this file are older.

# STATUS: paper/fiid-three-colouring

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

- Title: *Factor of i.i.d. colourings of regular trees and the measurable chromatic number of F₂*. Problem N193.
- 13 pages, 19 references. Final version of 00:40 PT, 22 December 2026.

| file | md5 |
|---|---|
| `main.tex` | 04aaae7dd6634bfa250ea3216bee0326 |
| `main.pdf` | 8efa1ef9d3da751edddadbb0c78fe617 |
| `code/check.py` (unchanged; exact arithmetic, a few seconds; output `code/check.out`) | 1a2b28e86ab46945a17234615fb1c7a0 |
| `AUDIT_paper_1.md` (0 fatal, 2 major, 8 minor) | bcc99b05cfe4ab3f26223e0177194637 |
| `AUDIT_paper_2.md` (0 fatal, 0 major, 7 minor) | 1f434b44d502b0d11dfa5a18ff48e075 |

Audited version: `main.tex` 8fd20217b7ea4d0ccdc6e99b76ad5ce5. The changes are listed in `REVISIONS.md`. No theorem, proof or number of a statement has changed, except that a missing half-line was added in the proof of Proposition 3.5 and hypotheses were written out in Theorem 1.5 and Remark 2.6.

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. The PDF contains a time stamp, so its md5 changes with every build.

Sources: `constructor_A.md` (0c404de87c9f95dfb927f045b95a6f54), `audit_hostile_A.md` (232145102756582d598dd95752ac890f), `blind_reconstruction_A.md` (bbc3b04b8f8caa24325821209e79f0cc), `audit_extension_B.md` (version of 23:27 PT, 21 December, 4a60b2a0b2443a6e114f49eb592381b1) in `targets/fiid-three-colouring`.

## What is known and what is new
- **Known:** χ_FIID(T_d) = (1+o(1)) d/log d, also for the full group Aut(T_d) (upper bound: Bernshteyn, Invent. Math. 233 (2023), Theorem 3.9; lower bound: Rahman and Virág). The greedy algorithm with forced colours and its range k log k on random graphs (Achlioptas and Molloy, FOCS 1997, Theorem 2). The lower bound of Theorem 1.5 in substance (Molloy and Reed; Aronesty).
- **New as far as we know:** exact 3-colourings of T_4, 4-colourings of T_5 and T_6, and the other upper bounds in Theorem 1.3; the explicit condition d − 1 ≤ k log k for every d; the criterion of Theorem 1.1.

## Who checked what
Every statement of the paper was checked by both paper auditors, in addition to the writer. This includes the statements that only the writer had checked before (Lemma 3.4, Proposition 3.5, Remarks 2.5 and 2.6, Corollary 1.4 for the approximate number and for general base spaces).

Not in the paper, because only one reader checked it or because it needs another method: 6 colours for d = 13 (on the sheet N193, two checks, other method); the exponential speed of convergence and the lead for a finitary 3-colouring of T_4 (`AUDIT_paper_2.md`, Sections 7 and 8; one reader); the limits of the method for other pairs (d,k) (`audit_extension_B.md`, Section 7, added later; one reader).

## Deviations from the audits
1. Where both audits treat the same point (credit to Bernshteyn, credit to Achlioptas and Molloy, Problem 6.61, questions of Thornton, Proposition 3.5), one merged text is used. Bernshteyn's result is cited as Theorem 3.9; his Theorem 1.2 is the same statement.
2. Achlioptas and Moore: both proposed texts say more or less than the source. According to its abstract, random graphs of average degree at most 4.03 are almost surely 3-colourable, and only a constant fraction of the 4-regular graphs. The paper now says this.
3. Remark 2.5 quotes the simulations of both auditors (10⁵ to 4·10⁶ vertices, eight runs, 71.9 % to 74.1 %).
4. Small additions that no audit asked for: two half-sentences in the abstract and one in Section 1.4 with the same credits; two unused macros removed.
5. The optional patch of audit 2 (`code_audit2/optional.diff`) is not applied.
