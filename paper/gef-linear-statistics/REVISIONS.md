Curated by Paata Ivanisvili

# Revisions of paper/gef-linear-statistics

## Final version (22 December 2026, 05:53 PT)
Two paper audits of draft 1 (`main.tex` md5 `f1056a0e3ad43167f31c78dc1c017e8a`), both ACCEPT WITH FIXES (FATAL 0, MAJOR 0; MINOR 6 and 5): `AUDIT_paper_1.md` (A1), `AUDIT_paper_2.md` (A2). All fixes are applied. No theorem, no constant and no number of a statement or formula has changed. 27 pages, 34 references (draft: 26 pages, 28 references).
After: `main.tex` md5 `2de233e2a0fe57c54ce408b78fb4d4c8`, `main.pdf` md5 `f78974a057e635c1d79e3632b48abb72`.

| Finding | Answer | Place |
|---|---|---|
| A1-1: for smooth h the upper bound e^(−c′r⁴) at t = cr³ has a published proof | Done, text of A1. [DLM, Theorem 1.2 and Example 3.5] and [SZZ, Theorem 1.5] compared with the arXiv texts by both auditors. These are upper bounds with an unspecified constant, so Theorem 5 stays new | Section 1.5, references |
| A1-2: the free energy does not depend on the shape of the domains | Done, text of A1. Checked: Proposition 5.1 with w = \|s\|1_E; for s > 0 Proposition 4.3(b), Lemma 3.2(a) and (4.3) | after Proposition 5.1 |
| A1-3: the interpolation theorem is not needed for the upper bound in Theorem A(ii); I_h(c) ≥ 4c/A₊ | Done, text of A1. Checked: Markov's inequality with θ = 4/A₊ and Proposition 5.2, the error o(r²) does not depend on t; v ≤ 0 gives ∫vΔh dA ≤ A₊∫\|v\|dA, and ∫\|v\|dA ≤ (π/2)𝓔(v) | after Proposition 5.2; after (9.2) |
| A1-4, A2-M1: the abstract is too long for arXiv | Both proposals combined: 1903 characters with the macros written out | abstract |
| A2-M1: the value p(−2/π) belongs to the centred field; the formula needs large t; the correlation inequalities are used for t ≍ r only | Done | abstract |
| A1-5: Step 3(ii) in Section 4.6 is too short | Done, text of A1 (Vandermonde determinant of z₁, …, z_n, z) | Section 4.6 |
| A1-6: ϱ is a radius and a measure | Done: dϖ for the measure | Section 4.6 |
| A2-M2: this paper proves t ≍ r and t ≍ r³, the other ranges are quoted | Done | Section 1.1 |
| A2-M3: no reference for the variance and the asymptotic normality; the Jancovici–Lebowitz–Manificat law is not mentioned | Done: [NS10, (1.1)], [ST04]; one paragraph with [JLM], [NSV], [ST05] | Sections 1.1, 1.5, references |
| A2-M4: ϱ (radius) and ρ (random length) in the same formulas | Done: the radius is R | Section 4.5 |
| A2-M5: article before "Theorems 2 and 5" and similar | Done, seven places | Sections 1.3, 1.5, 4.7, 7, 8 |

Not used: `code_audit1/optional.diff` (the case that Theorem 6 excludes, under a condition on the set {h ≠ 0}). It has no second check.

The same correction as A1-1: `paper/gef-deviations`, version 2.5, with a dated note; sheet N078, three places. The sheet also has the link to this paper.

## Draft 1 (22 December 2026, 04:44 PT)
`main.tex` md5 `f1056a0e3ad43167f31c78dc1c017e8a`, `main.pdf` md5 `92c60c0ef67e32b5aa6786cd7f8f8878`. Its sources and the differences from the proofs of the targets are listed in `STATUS.md`.
