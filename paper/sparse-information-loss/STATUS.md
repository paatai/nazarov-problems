Curated by Paata Ivanisvili

# STATUS: paper/sparse-information-loss

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

- **Title:** On the information lost when Calderón–Zygmund operators are replaced by sparse operators. **Pages:** 26, 40 references. **Date:** 22 December 2026, 04:34 PT.
- **Problem:** N028 (Lerner and Nazarov, *Intuitive dyadic calculus: the basics*, Section 14), partial: four precise versions of the question are answered.
- **Target:** `targets/sparse-information-loss/` (see `AUDIT.md` there).
- **Paper audits:** `AUDIT_paper_1.md` e23e776917c3d041d25334eb51e10d63 (0 fatal, 0 major, 11 minor); `AUDIT_paper_2.md` dcf6654f987cac5d9ad600ef0b6e114c (0 fatal, 1 major, 15 minor; the major point concerns credit and scope). Both read draft 1 (22 pages, `main.tex` md5 62fd607aba36de1232a82e97d5b93fe9), and both found all proofs complete and correct.
- **Optional additions of the auditors:** all three are in the paper, after a complete check: `SECOND_CHECK_optional.md`.
- **Changes against the audited draft:** `REVISIONS.md`.

## Deviations from the audits

None in substance. (1) Lemma 1.4 of Aimar, Forzani and Martín-Reyes is replaced by an elementary example, because the paper was not accessible. (2) The comparison with Theorem A of Nieraeth stands in Section 1.4 only. (3) One reference more than requested: Green, Petrov and Wick.

## Files

| file | md5 |
|---|---|
| `main.tex` | eaf16e99c44e3de667e6dea1eacea7c2 |
| `main.pdf` | 61c4f0ddc44640c00758775e91753292 (changes with every build) |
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

A new target, `targets/sparse-information-loss-2/`, studies one single operator on one weight in dimension n ≥ 2 (Section 10, item 1). If it is completed, that item, the sentence on Riesz transforms and possibly the abstract have to be revised.
