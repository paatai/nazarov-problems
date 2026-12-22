Curated by Paata Ivanisvili

# STATUS — paper/rademacher-fourier-exponent-two

Status: FINAL except for the pending reconstruction of that result (Theorem 3 and Section 7, series with Hadamard gaps). Both paper audits: ACCEPT WITH FIXES, all fixes applied. Tuesday 22 December 2026, 00:17 PT

- Title: "The sharp exponent in the distributional inequality for Rademacher Fourier series". 13 pages, `amsart`.
- Target: `targets/rademacher-exponent-2` (problem N080; question of Nazarov, Nishry and Sodin 2013; Nishry's thesis, Section 6). Theorem 3 and Section 7: `targets/hadamard-log-power`.

| File | md5 |
|---|---|
| `main.tex` | 23d15c3d54a00f0c61123b14f06d6eac |
| `main.pdf` (13 pages) | 234cbabdefdc28301177d1a3d9ade444 |
| `AUDIT_paper_1.md` (ACCEPT WITH FIXES; 0 FATAL, 0 MAJOR, 10 MINOR) | db4de5fab136f04c4cf3f05772b0a078 |
| `AUDIT_paper_2.md` (ACCEPT WITH FIXES; 0 FATAL, 0 MAJOR, 10 MINOR) | bbe8cbf946ff45200447fa4b44c59631 |

Both audits were made on draft 1 (`main.tex` 0f90649b8bc54e2039f6afd7bd7e6bff).

## Applied fixes (all minor points of both audits; no theorem and no proof changed)
Abstract ("main ingredients"); reason for "any number β < 1 in place of 1/20"; order of the conditions in Theorem 2(b); comparison with Corollary 2.2 of the source; credit to Zygmund, constant of the 1995 note, last statement of Theorem 3 excepted from "new"; Λ ⊂ ℤ in Lemma 2.2; thesis p. 51 in Remark 3.2;
origin of ϑ, Θ, of the repeated integration (Nazarov 1993, Ch. III, Lemma 3.2, checked in the original) and of the projection of 1_{E′}b; Section 8.1: D_*(ν), measurable φ; Section 8.2: case b = 0, "as far as we know", Section 1.2 instead of a page number, Nazarov's Theorem 2 of 1995 for Λ(p) difference sets.

## Choices where the audits differ
- Abstract: "main ingredients" (audit 2) instead of "a short proof, by relative entropy, of" (audit 1).
- After Theorem 1: the reason is given by the inequality (1−β)²‖f‖² (audit 1), because δ_* (audit 2) is not defined there.
- Section 8.2(2): "Section 1.2" (audit 1); "p. 3" is right for the preprint only (audit 2).
- Not applied, because they are optional new statements: `code_audit1/optional_doubling.diff`, `code_audit2/optional.diff` (doubling inequality with polynomial cost, two proofs), and items 2–5 of Section 9 of `targets/hadamard-log-power/audit_hostile_A.md`.

## Checks
| Statement | Checks |
|---|---|
| Theorems 1, 2 | target `rademacher-exponent-2` (hostile audits A, S; blind reconstruction A); the combined proof printed here: line by line in both paper audits |
| Theorem 4, Remark 3.2, Section 8.1 | both paper audits, line by line |
| Theorem 3, Section 7 | hostile audit A of `targets/hadamard-log-power` (VALID, no fixes), audit 1 of this paper (opinion: no gap); **the blind reconstruction is still running**. If it is negative or not finished by 05:00 PT, the result leaves the paper as a claim (version prepared) |

Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull lines. Auxiliary files removed. The disclosure sentence appears exactly once.
