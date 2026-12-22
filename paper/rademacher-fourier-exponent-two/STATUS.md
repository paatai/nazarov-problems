Curated by Paata Ivanisvili

## Version 1.1 (02:58 PT, 22 December 2026): a note on the exponent 4/p; the paper stays FINAL

In Section 7.2, item (3), Nazarov's exponent 4/p + ε for spectra whose differences form a Λ(p) set is quoted. The ε can be dropped (sheet N133); a dated note says so. Reference [4] = sheet N133 added, so the numbers of the later references went up by one.
No theorem, proof or number of a statement changed. The author line is unchanged, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.1".
Acknowledgments: standard acknowledgment sentence.
10 pages. `main.tex` md5 `c061031673d9bde659a4aac9840b8dc9`, `main.pdf` md5 `3aea9dad54aa1d72127a40e29edbd8da`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The version before: `main.tex` md5 `06a8f24b5fdd29a4c37ce44152befcec`, `main.pdf` md5 `2ad32e20e89b2b5ea1b11631c6d9f000`; its record follows.
**For the next version:** `main_with_theorem3.tex` does not have this note. If it replaces `main.tex`, the note in item (3) of its last list of questions, the reference to sheet N133 and the version line have to be carried over.

# STATUS — paper/rademacher-fourier-exponent-two

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

Tuesday 22 December 2026, 00:45 PT

- Title: "The sharp exponent in the distributional inequality for Rademacher Fourier series". 10 pages, `amsart`.
- Target: `targets/rademacher-exponent-2` (problem N080; question of Nazarov, Nishry and Sodin 2013; Nishry's thesis, Section 6).

| File | md5 |
|---|---|
| `main.tex` | 06a8f24b5fdd29a4c37ce44152befcec |
| `main.pdf` (10 pages) | 2ad32e20e89b2b5ea1b11631c6d9f000 |
| `main_with_theorem3.tex` (13 pages; not the paper, see below) | 23d15c3d54a00f0c61123b14f06d6eac |
| `AUDIT_paper_1.md` (ACCEPT WITH FIXES; 0 FATAL, 0 MAJOR, 10 MINOR) | db4de5fab136f04c4cf3f05772b0a078 |
| `AUDIT_paper_2.md` (ACCEPT WITH FIXES; 0 FATAL, 0 MAJOR, 10 MINOR) | bbe8cbf946ff45200447fa4b44c59631 |

Both audits were made on draft 1 (`main.tex` 0f90649b8bc54e2039f6afd7bd7e6bff).

## Taken out: the result on Hadamard gaps (Theorem 3 and Section 7 of the draft)
Hostile audit A of `targets/hadamard-log-power`: VALID. Blind reconstruction A, level 1 (final text of 00:37 PT, md5 8df3136a429268a361f8f81dd555f4d8): Theorem 1 **not reconstructed** for arbitrary measurable sets E; proved there for sets that contain an arc or consist of arcs of length ≥ |E|^A on half of their measure; the lower bound 2 is confirmed; no gap in the claim found.
So the result has a positive hostile audit and a positive opinion in paper audit 1 (every estimate of Section 7 recomputed), but no successful reconstruction. By the merge rule it is not claimed: Theorem 3, Section 7 and the sentences on it in the abstract and in Sections 1, 2 are removed, and Section 7.2(3) mentions the case as an expectation that is not claimed. Theorems 1, 2 and the general theorem do not use it.
`main_with_theorem3.tex` is the merged text with Theorem 3 (all fixes applied; its Section 7 is the audited text, unchanged). If a second check succeeds, it can replace `main.tex`.
Numbers: Theorem 4 of the draft is now Theorem 3, Section 8 is now Section 7.

## Applied fixes (all minor points of both audits; no other theorem or proof changed)
Abstract ("main ingredients"); reason for "any number β < 1 in place of 1/20"; order of the conditions in Theorem 2(b); comparison with Corollary 2.2 of the source; credit to Zygmund, constant of the 1995 note (the exception of the last statement of the draft's Theorem 3 from "new" is in `main_with_theorem3.tex`); Λ ⊂ ℤ in Lemma 2.2; thesis p. 51 in Remark 3.2;
origin of ϑ, Θ, of the repeated integration (Nazarov 1993, Ch. III, Lemma 3.2, checked in the original) and of the projection of 1_{E′}b; Section 7.1: D_*(ν), measurable φ; Section 7.2: case b = 0, "as far as we know", Section 1.2 instead of a page number, Nazarov's Theorem 2 of 1995 for Λ(p) difference sets.

## Choices where the audits differ
- Abstract: "main ingredients" (audit 2) instead of "a short proof, by relative entropy, of" (audit 1).
- After Theorem 1: the reason is given by the inequality (1−β)²‖f‖² (audit 1), because δ_* (audit 2) is not defined there.
- Section 7.2(2): "Section 1.2" (audit 1); "p. 3" is right for the preprint only (audit 2).
- Not applied, because they are optional new statements: `code_audit1/optional_doubling.diff`, `code_audit2/optional.diff` (doubling inequality with polynomial cost, two proofs), and items 2–5 of Section 9 of `targets/hadamard-log-power/audit_hostile_A.md`.

## Checks
| Statement | Checks |
|---|---|
| Theorems 1, 2 | target `rademacher-exponent-2` (hostile audits A, S; blind reconstruction A); the combined proof printed here: line by line in both paper audits |
| Theorem 3 (general systems), Remark 3.2, Section 7.1 | both paper audits, line by line |

Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull lines. Auxiliary files removed. The disclosure sentence appears exactly once.
