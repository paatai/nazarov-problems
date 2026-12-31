Curated by Paata Ivanisvili

# STATUS: paper/sparse-information-loss-multilinear

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)** (version 1.0, 29 December 2026, 20:00 PT).

"Multilinear sparse operators and multilinear Riesz transforms on a weighted space". 29 pages (draft: 28), 23 references (draft: 21), `amsart`. Problem N028 (Lerner and Nazarov, *Intuitive dyadic calculus: the basics*, Section 14), labelled partial since 31 December 2026 (open-ended question; from 29 to 31 December 2026 the label was "solved"). This paper: m ≥ 2, all functions carry the same weight. Target: `targets/sparse-information-loss-5/` (record: `AUDIT.md` there).

| | |
|---|---|
| `main.tex` | md5 a7fe03fe42e3dea4f53a186463b12eaf (audited draft: 55b6d389a9a1c0b09b2bf111725dbe59) |
| `main.pdf` | md5 506eb16bb6b654d4b7bc569bc74f4e41 (changes with every build) |
| Audit 1 | `AUDIT_paper_1.md`, md5 e89e27d527ed5adb15d21c48932db42e: ACCEPT WITH FIXES (0 fatal, 0 major, 8 minor, 7 cosmetic, 2 optional) |
| Audit 2 | `AUDIT_paper_2.md`, md5 bdea735189de65fa7ea78ba4b5d3b734: ACCEPT WITH FIXES (0 fatal, 0 major, 6 minor in the paper and 6 on the sheet, 7 cosmetic, 5 optional); programs in `code_audit2/` (evidence only) |

Build: pdfTeX, four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no warnings, no undefined references, no overfull or underfull boxes. The numbers of all theorems, lemmas, equations and sections are the same as in the draft (139 labels compared); the numbers in the bibliography have changed ([LSU], [RS] are new). No estimate, exponent or constant was changed. No proof uses a computation.

## Fixes of the two audits (merged by paper auditor 2)

| Item | Place | What was done |
|---|---|---|
| A1 M6 (minor) | Theorem 2, first sentence | the quantifier "for every w" now belongs to (a), (b) only |
| A1 C7 (cosmetic) | Theorem 3(d) | the assertion is written out, so that it covers p = 2 |
| A1 M7 = A2 M5 (minor) | abstract | "best exponents" in place of "largest losses" (for all components the lower bound has a logarithm); text of audit 1 |
| A1 M1 = A2 M3 (minor) | Section 1.4, "Qualitative equivalence" | the proof of Cao's theorem gives the power 6m/(m−1) of N_1(w); both auditors found this independently; text of audit 1 |
| A1 M2, A2 M1 (minor) | Section 1.4, end of "Bounds in terms of the weight" | the bound that follows from [LMS] and [KN]; [ML] and the proof in [Cao] are named as earlier results; text of audit 1 |
| A1 M3 = A2 M2 (minor) | the same paragraph | the best power for equal weights is justified: weights of audit 1 with its test functions |
| A1 M4, A2 M1 (minor) | Section 1.4, "This project" | what [ML, Theorem 3] contains; text of audit 1 |
| A1 M4 (minor) | Section 1.5, idea (2) | [ML, Theorem 1] used two random signs before |
| A2 M4 (minor) | Section 1.5 (two places), first lines of Section 5, bibliography | credits: the examples and the slab argument for m = 1 [OW], [SIL]; Lacey–Sawyer–Uriarte-Tuero, Reguera–Scurry; Lemma 5.1 repeats a step of [OW, Lemma 4.2] |
| A1 M5 = A2 C2 | Section 1.3, after the table | [OW, Theorems 1 and 2, Corollary 3] |
| A1 C1 = A2 C1 | Section 1.3, before Theorem 2 | reference to Remark 5.5; text of audit 1 |
| A1 C2 = A2 M6 | Remark 6.2 | all places where m ≥ 2 is used; text of audit 1 |
| A1 C3 | Section 1.4, "Necessary conditions" | the denominator in [KN, Example 6.19] |
| A1 C4 = A2 C6 | Corollary 4, last sentence | the infima in the last sentence of (c) are attained, too; text of audit 1 |
| A1 C5 = A2 C7 | Section 1.3, table | the table is a display and stays with its sentence |
| A2 C3 | Section 8.2, "The cubes" | "words I for which D_I is maximal" |
| A2 C4 | Section 1.5; first lines of Section 6 | "slab" in place of "thin slab" |
| A2 C5 | Section 8.5 | the norms tend to infinity by Lemma 2.3 |
| A1 O1 (optional) | Section 9, item 3 | applied: a first upper bound against one component. The proof is one line ([LMS] and Lemma 2.3); auditor 2 checked it in the merge |
| A1 M7, M8, C6; A2 S1–S6 | sheet N028 | all applied, see `CHANGES.md` |

**Not applied (optional only):** A1 O2 (a heuristic model for (9.2), not a proof); A2, optional list, 1–5 (remarks on style and tightness; not needed).

## Wording of the points that are not treated here

Two further texts on N028 were being checked when this version was made: all components for p < 2 (`targets/sparse-information-loss-5/constructor_A2.md`) and different weights (`targets/sparse-information-loss-5B/`). They are not part of this paper and get their own integration. The sentences that called these points open now say that they are not treated (or not determined) here, so they stay correct in every case: Section 1.6, last sentence; title of Section 9 (before: "What remains open"); Section 9, item 1 (best exponent and best power for p < 2; inequality (9.2)) and item 5 (different weights); on the sheet: item (5) of the header, title and two items of the list at the end of Section 3. If the texts are verified, a reference can be added at these places. (2026-12-29, 22:16 PT: both texts have been integrated: `paper/multilinear-llogl`, final since 22:57 PT, and `paper/sparse-information-loss-different-weights`, draft.)

## Statements, sources of the proofs, readers

C = constructor, H = hostile audit, B = blind reconstruction (level 1, own complete proofs), I = integrator, P1, P2 = paper auditors (both derived every proof again). All statements were found correct by P1 and P2; only the wording of Theorem 2 (quantifier) and of Theorem 3(d) (case p = 2) was repaired.

| statement | proof in the paper from | read by |
|---|---|---|
| Theorem 1(a); Theorem 1(c) | B, Part II; Theorem 3(a), (b) | C, H, B, I, P1, P2 |
| Theorem 1(b), first power of the logarithm | B, II.4 | B, I, P1, P2 (with the square of the logarithm also C, H) |
| Theorem 2(a), first inequality; 2(b), first inequality | C, Lemma 5, with B, Lemma 2: new combination | C, H, B (statement); I, P1, P2 (this text) |
| Theorem 2(a), second inequality for p > 2, no logarithm | the same; B, end of IV.3 | B, I, P1, P2 |
| Theorem 2(b), second inequality | I: the two bounds in (5.2) | C (remark), H, I, P1, P2 |
| Theorem 2(c), first inequality, (log)^{−1/(mp+s)} | C, Section 7, with Lemma 8.1 | B, I, P1, P2 |
| Theorem 2(c), other inequalities | C, Section 7 | C, H, I, P1, P2; the second and third one also B |
| Theorem 3(a) | B, Part III, type P (statement known from `targets/sparse-information-loss-4`, Theorem 3(b)) | B, I, P1, P2 |
| Theorem 3(b), (c), (d); Corollary 4 | B, Part III; C, Section 7; Section 8.5 | C, H, B, I, P1, P2 |

---

## Record of the draft (29 December 2026, 18:28 PT; shortened)

- `main.tex` md5 55b6d389a9a1c0b09b2bf111725dbe59, 28 pages, 21 references. Written by the integrator of the target from `constructor_A.md` (md5 8bf0e039801f336754077cead527b6a8), `audit_hostile_A.md` (bd38e01e3fa5c4b05c7d6af9202eb411), `blind_reconstruction_A.md` (c139ea7a4c7c4ad454117146a6d98906), `blind_statements_A.md` (7866bbb4bc4a528dc5cfde777f0cf2c4). Not used: `constructor_A2.md`, `constructor_B.md`.
- Why a new paper: the results stand on their own, and the complete proofs need about 23 pages. The older papers on N028 (`paper/sparse-information-loss`, `paper/sparse-loss-one-weight`) treat m = 1; they are final and were not changed.
- The draft named eleven points for the auditors (new combination in Section 5; signs in Lemma 2.1(b); two families of stopping cubes; hidden sets F_P; the left-right argument (6.9) and the constants that depend on λ; trivial bound for κ_a; absorption of X; scales in Section 7; peak nodes and Lemma 8.1; main terms in Sections 8.3 and 8.4; Section 1.4). Both auditors examined all of them; only Section 1.4 needed changes.
- Evidence (no proof uses it): `targets/sparse-information-loss-5/code_integrator/`.
