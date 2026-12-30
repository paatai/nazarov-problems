Curated by Paata Ivanisvili

# STATUS: paper/turan-measurable-gaps (problem N129)

Status: DRAFT, paper audit pending

"Turán's lemma for measurable sets: frequencies without large gaps". Version 1, 30 December 2026, 00:17 PT, 10 pages, amsart, 13 references. Target: `targets/turan-measurable-all-ratios`.

| file | md5 |
|---|---|
| main.tex | f8c1298b853955379442a32d41575718 |
| main.pdf | 53b9bd8ac133428243b7ee9000762fd9 (contains a time stamp) |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull boxes.

## Sources

| source | md5 |
|---|---|
| C: constructor_C.md | cde07cbbd718a64d9069a11e55d4a11f |
| H: hostile audit, n129_C_audit_hostile.md | 215f40f4c29378d16cdd5c0a6a8b9520 |
| B: blind reconstruction, n129_C_blind_reconstruction.md | e6e801dd27035ba2f774e5deb6889712 |

I = integrator, the author of this text; he took part in none of the checks.

## What is proved, and where the printed proof comes from

| statement | name in C | printed proof | checked by |
|---|---|---|---|
| Lemma 2.1, Corollary 2.2 | Lemma Z, Z1 | B | H (proof of C), I |
| Lemma 2.3 (case of equality) | not in C | B | I |
| Lemma 3.1 (univalence) | Lemma 6.2 | C, B | H, I |
| Lemma 3.2 (Goluzin, bilinear form) | (6.3) | I (area method; C and B quote the inequality) | statement: H, test; **printed proof: I only** |
| Lemma 3.3 (sign rule) | Lemma 6.3, Proposition M | B | H (proof of C), I |
| Lemma 4.1 and the choice of the nodes | not in C (C closes the gaps by a variational argument, Proposition 7.1) | B | I |
| Theorem 1.1 | Theorem G; factor c_n(r) from H, Issue 5 | B | H (proof of C), I |
| Theorem 1.2 | Theorem S; c_n(r) from H | B | H (proof of C), I |
| Corollary 1.3 | Theorem F | C, B | H, I |
| Theorem 1.4, constant 21 | Theorems U, U' | C | H (every line), I; **B proves it with 200 in place of 21, by another proof** |
| Remark 4.2 (closing gaps fails for some progressions) | H, Issue 4 | H, shortened | I |

## Points that a paper auditor should attack first

1. Lemma 3.2: the area argument, the branch of Ψ at ∞, the sign in Green's formula, the limit R → 1.
2. Lemma 2.3: strict inequality if a coefficient is 0; the use on real intervals.
3. Lemma 4.1: order of the moves; Lemma 3.3 is used with x* = t_j. The map σ of E' onto J.
4. Proof of Theorem 1.2: alternation in V₀; the sign of ℓ_j(x; t'); all evaluation points are brought to x by Lemma 2.3.
5. Section 5: the case k = m near c = b; the case x* = c*; (5.4) for the cut set; the numbers in 5.6 (interval check: `code_integration/const21.py`).
6. Sections 1.1 and 1.3: opened by I: Friedland (arXiv, Theorem 1.2), Nazarov–Sodin–Volberg (arXiv, Section 2). Data checked in Crossref: Carnicer–Mainar–Peña, Langer, Nehari, Troch. Not opened: Goluzin, Boole, Turán, Remez, Nazarov 1993 (quoted from the sheet and the companion papers).
