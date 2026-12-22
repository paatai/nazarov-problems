Curated by Paata Ivanisvili

# STATUS — paper/disc-capacity, version 2

- **Title:** Capacity of sublevel sets of logarithmic potentials in the disc: the sharp order. 14 pages.
- **Status: draft 2 of version 2, after paper audits 3 and 4** (22 December 2026, 03:57 PT). Both verdicts: ACCEPT WITH FIXES, no FATAL and no MAJOR issue. All fixes are applied, and four additions of the auditors are included (table below). The reports `AUDIT_paper_1.md` and `AUDIT_paper_2.md` in this folder belong to version 1; the numbers in `AUDIT_paper_3.md` and `AUDIT_paper_4.md` belong to draft 1 (`main.tex` md5 db1e4327d24de3380870af47058557d9).
- **Problem:** N147 (Borichev, Nazarov and Sodin, Math. Scand. 95 (2004), §6.2, last paragraph, p. 58), solved in the precise form.
- **Why a new version:** versions 1 to 1.2 contained partial results only and stated the main inequality as an open problem. It is now the main theorem. List of all changes: `REVISIONS.md`, section "Version 2".

## Files
| File | md5 |
|---|---|
| `main.tex` | dd80369c093969cb4ce81c8f9ece7232 |
| `main.pdf` | 01762cd1c27b65cd0f155be435d0033e |
| `code/check_numbers.py` | 2c3399f0f4d0e1d8a32f3249fb73485b |
| `code/check_numbers_output.txt` | cca870daa1f056be92e23fbf65666a98 |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. The script (6 s, one process, all checks pass) is evidence only; the paper does not mention it.

## Sources
| File | md5 |
|---|---|
| `targets/disc-capacity-2/constructor_A.md` (with errata) | f6490ae4392f4879c91ccf029c4be6b0 |
| `targets/disc-capacity-2/audit_hostile_A.md` | 9bb117a5579e2b4d44758cbfc4eede10 |
| `targets/disc-capacity-2/blind_reconstruction_A.md` | b07ff298c9233c1c20e1d89b7e4a2af9 |
| `targets/disc-capacity-2/AUDIT.md` | 98e62a037bfe072a51ee69d2d774c0f5 |
| sheet N147, `problem.tex` | fa594204e5486737b696895dca590951 |
| version 1.2 of this paper, `main.tex` | 454531e23b04aaa07b1c672614cb32b5 |

## Statements and how they were checked
"Both checks" = hostile audit and blind reconstruction of `targets/disc-capacity-2`. "Version 1" = both checks of `targets/disc-capacity` and two paper audits.

All statements of draft 1 were also checked line by line in paper audits 3 and 4.

| Item | Statement | Checked by |
|---|---|---|
| Theorem 1.2 | cap A_{cδ} ≥ k (cap E)^c min{1, δ/log(1/cap E)}^{1−c}, k absolute, all δ > 0 | both checks |
| Corollary 1.3 | cap A_{cδ} ≥ (cap E)^{c+ε} for δ ≥ δ₀ and small cap E | both checks |
| Theorem 1.4(a), (b) | exact order (cap E)^c ρ^{1−c} for δ ≤ log(1/cap E); upper bound with the factor C/c, and without 1/c if cδ ≥ ρ | both checks, with R_* in place of ρ; see D1 |
| **Theorem 1.4(c)** (new in draft 2) | upper bound without the factor 1/c for all c, so the order is known up to absolute constants | proof: audit 4, addition 1; checked line by line by the writer, who also has an independent proof (`/tmp/coord/N146_N147_followups.md`, A) |
| Corollary 1.5 | the ideal bound is false for every fixed δ; no exponent below 1 uniformly in δ | both checks; in (ii) the constant 2C/c became 2C by Theorem 1.4(c) |
| Proposition 1.6 | δ ≥ log(1/cap E): exact order min{1, e^{(1−c)δ} cap E} | A1 of the audit, paper audits 3 and 4 |
| Proposition 1.7 | spreading lemma in the disc | A3 of the audit, paper audits 3 and 4 |
| Corollary 1.8 | polynomials | direct consequence of Theorem 1.2 (A4 of the audit; also on the sheet) |
| **Theorem 1.9** (new in draft 2) | area: \|A_{cδ}\| ≥ k\|E\|^c min{1, δ/log(1/\|E\|)}^{2(1−c)}, sharp order for fixed c and δ | proof: audit 4, addition 2; checked line by line by the writer, who also has an independent proof (same note, B) |
| **Proposition 4.2** (new in draft 2) | the upper bound of Theorem 1.4(b) is attained by polynomials | proof: audit 3, optional addition 2; checked line by line by the writer |
| **Section 6.3** (new in draft 2) | the lower bounds hold for sets E in the closed disc | proof: audit 4, addition 3; checked by the writer; audit 3 has another proof (optional addition 1) |
| Theorem 1.10, Lemma 5.1, Remark 5.2 | ideal bound for the Green capacity; known in substance | version 1; proof shortened |
| Corollary 5.3 and the paragraph after it | logarithmic capacity away from the circle, no bound for the mass; the order η^{1−c} is sharp | version 1 (Theorem B, Corollary B1, Remark 6.4); proof shortened |
| Remark 3.6 | only u ≤ log⁺\|z\| on \|z\| ≤ 3/2 is used | constructor §7.6, checked in the hostile audit |
| Proposition 6.1 | counterexample if every harmonic summand is allowed | version 1 (Proposition 3.4), same functions; proof shortened |
| §6.4 | one atom: v(a) ≤ m log(e/m) | statement: version 1 (Lemma S(ii)), here for admissible u only; proof of three lines, checked in paper audits 3 and 4 |

## Deviations from the report
- **D1.** The number R_*, the solution of R(Λ − log(1/R)) = δ with Λ = log(1/cap E), is replaced by the explicit ρ(δ, ε) = δ/log(1 + δ/ε), ε = cap E. If y = δ/ε = xe^x, then R_* = δ/x and x ≤ log(1 + y) ≤ 2x, so R_*/2 ≤ ρ ≤ R_*. The theorem is therefore equivalent to the checked one. The paper proves it directly with ρ (Section 3.3; Section 4, Steps 1 to 3); this is shorter. The condition cδ ≥ ρ for the bound without 1/c is slightly weaker than cδ ≥ R_*.
- **D2.** In Theorem 1.4(b) one triple serves all c. This is clear from the construction, since a does not depend on c.
- **D3.** Lemma 1 of the report (u ≤ log⁺|z|) is a case of Lemma 2.2, with the argument of the blind reconstruction (no removable singularities, no non-thinness). Lemma 2.2 also gives the case of large δ and the bound (1.4).
- **D4.** The capacity of the part of a superlevel set that lies in the disc is a separate statement (Proposition 3.3). It does not contain u or R; the step that moves mass uses R = ½ only. Proof as in the report (Lemmas 3 and 4, Proposition 5).
- **D5.** Theorem 1.2 for δ > Λ is reduced to δ = Λ by scaling.
- The fixes F1 to F5 of the hostile audit are included: F1 (range and factor of the exact order), F2 (the false clause is not used), F3 (references), F4 (case L ≤ log(1/R), negative facts), F5 (the two false sentences of version 1 are gone).

## Changes by the writer in the merge that nobody else has read
1. Corollary 1.5(ii): 2C in place of 2C/c, by Theorem 1.4(c) and ρ(ε,ε) = ε/log 2 ≤ 2ε.
2. Section 6.3, last sentence: the upper bounds are the same for sublevel sets in the closed disc, because u = 0 on the circle in the examples (after audit 3, optional addition 1).
3. Section 7: the paragraphs on the factor 1/c and on the area are gone; one question on the area for variable c and δ is new.

## References
Quotation: compared with the journal PDF (pp. 57–58). Theorem 1.1 of Cuyt–Driver–Lubinsky and Theorem 1.1 of Lubinsky: read in the authors' copies. Andrievskii 2001 and 2005, Malinnikova: abstracts and introductions. Garnett–Marshall, Section III.9: table of contents and lecture notes based on the book. Benelkourchi–Guedj–Zeriahi, Corollary 2.5: checked for version 1. Ransford and Saff–Totik: books not at hand; cited by section, and Theorem 2.3.1 of Ransford as in version 1. Bibliographic data: Crossref. Literature searched again on 22 December 2026 (arXiv, ten queries; paper audits 3 and 4: about 60 further queries): nothing new.

## To be updated elsewhere when this version is accepted
- Sheet N147, last paragraph (title, version and pages of the paper; there (Q) is now Corollary 1.3 and Theorem 1 is Theorem 1.2). The sheet can also be strengthened: the factor 1/c in the exact order is not needed (Theorem 1.4(c)), and the version with area is Theorem 1.9.
- `paper/sublevel-logarithmic-potentials`: reference [N147] can be replaced by this paper.
- `README.md`, `REPORT.md`, `STATE.md` (title, pages).

## Earlier versions
| Version | Date | `main.tex` md5 | Pages | State |
|---|---|---|---|---|
| 1 | 7 December 2026 | 96191c6350debf3cba7814361d8c1290 | 11 | passed two paper audits |
| 1.1 | 22 December, 00:20 PT | 53a14741988065fdde452ed1f3354500 | 12 | status sentences changed |
| 1.2 | 22 December, 00:22 PT | 454531e23b04aaa07b1c672614cb32b5 | 12 | two false sentences corrected |
