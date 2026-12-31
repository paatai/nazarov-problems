Curated by Paata Ivanisvili

# STATUS: paper/sparse-information-loss

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied), version 1.2: the dated note of version 1.1 was revised on 22 December 2026, 19:35 PT

**Version 1.2.** The note in Section 10 now says, in addition: for all real-analytic kernels the best power of [w]_{A_p} is known (`paper/sparse-loss-one-weight`, Corollary 3); the bound sup‖A_𝒮‖ ≤ C‖T‖² for one Riesz transform is proved without the logarithm (Theorem 5 and Remark 9.3 there); item 7 is answered in part for m-linear operators on one weight (Section 14, item 6 there). No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `acaea414c89787b0c3fce3f7ff3e1a79`, `main.pdf` md5 `4f5b8d0a5f3d7ced537bb03440d7582f`, 26 pages. The text before (commit 807d3bcb): `main.tex` md5 `52533a72406977ed888086f9799b76d8`, `main.pdf` md5 `40a7c6fe2b583a08471db3cc27ab6561`.

**The note rests on `targets/sparse-information-loss-2/` and `-3/`** and on `paper/sparse-loss-one-weight/` (final). Both checks of both targets are finished: hostile audit and blind reconstruction VALID (`AUDIT.md` in these folders), except that one case of a theorem on kernels in the plane was not covered by the blind reconstruction of part 3 (exceptional families, Theorem 6 of that paper); the note does not use this case. When version 1.1 was written, the blind reconstruction was not finished yet; the reservation made here at that time no longer applies. `note_v1.1.diff` is the change from the first final version to version 1.1; it does not apply to version 1.2.

- **Title:** On the information lost when Calderón–Zygmund operators are replaced by sparse operators. **Pages:** 26, 41 references (40 in the first final version). **Date:** 22 December 2026, 04:34 PT; versions 1.1 and 1.2: see above.
- **Problem:** N028 (Lerner and Nazarov, *Intuitive dyadic calculus: the basics*, Section 14), labelled partial since 31 December 2026 (open-ended question; from 29 to 31 December 2026 the label was "solved"). This paper answers four precise versions of it.
- **Target:** `targets/sparse-information-loss/` (see `AUDIT.md` there).
- **Paper audits:** `AUDIT_paper_1.md` e23e776917c3d041d25334eb51e10d63 (0 fatal, 0 major, 11 minor); `AUDIT_paper_2.md` dcf6654f987cac5d9ad600ef0b6e114c (0 fatal, 1 major, 15 minor; the major point concerns credit and scope). Both read draft 1 (22 pages, `main.tex` md5 62fd607aba36de1232a82e97d5b93fe9), and both found all proofs complete and correct.
- **Optional additions of the auditors:** all three are in the paper, after a complete check: `SECOND_CHECK_optional.md`.
- **Changes against the audited draft:** `REVISIONS.md`.

## Deviations from the audits

None in substance. (1) Lemma 1.4 of Aimar, Forzani and Martín-Reyes is replaced by an elementary example, because the paper was not accessible. (2) The comparison with Theorem A of Nieraeth stands in Section 1.4 only. (3) One reference more than requested: Green, Petrov and Wick.

## Files

| file | md5 |
|---|---|
| `main.tex` (version 1.1) | 52533a72406977ed888086f9799b76d8 |
| `main.pdf` (version 1.1) | 40a7c6fe2b583a08471db3cc27ab6561 (changes with every build) |
| `note_v1.1.diff` | 40102338f38432bfe09f59e231c0897b |
| `main.tex` of the first final version | eaf16e99c44e3de667e6dea1eacea7c2 |
| `code/optional_check.py`, `code/optional_check.txt` | 5eac8d71dfeee62176ae39ba7058baa9, ec854193180b1b4484fbefafa896f39c |

Build: pdfTeX, three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. `code/`: numerical checks in dimension 1 (evidence only, not mentioned in the paper).

## Statements, sources and checks

C = `constructor_A.md`, H = `audit_hostile_A.md`, B = `blind_reconstruction_A.md`, S = `second_check_supplements.md`, all in the target folder. All statements of draft 1 were checked again line by line in both paper audits.

| paper | source | checks before the paper audits |
|---|---|---|
| Theorem 1, Proposition 1.1, Remark 3.3 | C Theorem 1, Proposition 1; B 3.4 | hostile audit and blind reconstruction |
| Theorem 2, Proposition 1.2 | C Theorems 2, 3, Proposition 4 | both |
| Theorem 3 (a), (b) | C Theorem 4 | both |
| Theorem 3 (c) | H, Supplement A | one proof, one line-by-line check |
| Theorem 4 (a) for martingale transforms, (b) | C Theorem 5 | both |
| Theorem 4 (a) for the class 𝒦₀, Theorem 5 | C Theorem 5 (a), Theorem 6 | hostile audit; now also both paper audits |
| Theorem 6 | S, Section 5 | one proof, one line-by-line check |
| **Theorem 7, Lemma 8.3** (all p) | paper audit 1 | not in draft 1: one proof, one line-by-line check (`SECOND_CHECK_optional.md`) |
| **Remark 6.2** (dependence on Λ) | paper audit 1 | the same |
| **Remark 9.4** (one-sided operators) | paper audit 2 | the same |

## Deviations of the paper from the reports of the target

1. One construction and one estimate for all examples (Sections 4, 5).
2. Theorem 2 (c) has a new short proof: T_𝒮 = T₀ + Π_b + Π_b^* and part (a).
3. Theorem 4 (b): slightly different weight. Theorem 4 (a): sorting lemma with the principal cubes as hypothesis, for both classes.
4. Theorem 6: the estimates (B1)–(B3) of H and Lemma S2 of S are merged into Proposition 9.2.
5. In Theorem 3 (b), (c) the family satisfies (i) with r + 3 (sheet: r + 2), and in Proposition 1.2 the constant is c_n (sheet: 1/12), because of the new cells.
6. Not in the paper: Theorem 1′ of C (measures in place of weights).

## Later work

`paper/sparse-loss-one-weight/` (target `targets/sparse-information-loss-2/`) answers items 1 and 2 of Section 10 in part. The outdated places are listed in `REVISIONS.md`, version 1.1. The abstract is not outdated: it makes no statement about other operators or about Theorem 6 for p ≠ 2.
