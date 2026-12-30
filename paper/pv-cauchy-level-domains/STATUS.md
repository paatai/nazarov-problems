Curated by Paata Ivanisvili

# STATUS: paper/pv-cauchy-level-domains (problem N054)

Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)

**30 December 2026, 07:16 PT: note on a later paper.** Dated note in Section 1.6: the solutions, positive measures in this paper, are described by folded combs and conformal embeddings of them (`paper/cauchy-combs`, Theorem 1.6, version 1.1, final). One reference added; no theorem and no proof changed. `main.tex` md5 5b982ec9a59034e1da327be396be3b23 (before: b3288facb8063c72e279ca720c3ccbd6), `main.pdf` 15 pages.

"A geometric criterion for positive measures with vanishing Cauchy transform". **Version 2**, 30 December 2026, 01:06 PT, 15 pages, amsart, 20 references. Target: `targets/cauchy-transform-zero-2`.

| file | md5 |
|---|---|
| main.tex | b3288facb8063c72e279ca720c3ccbd6 |
| main.pdf | 4166a679e4515d8de84b41cefd5e2f3a (contains a time stamp) |
| main.tex of version 1, the object of both audits | 577053215132a268a13d4be5e21b6be4 |
| AUDIT_paper_1.md (2 minor, 6 cosmetic issues) | 0a7c8e336f9b7986caf701b651ec8af6 |
| AUDIT_paper_2.md (3 minor, 4 cosmetic issues) | d4801bd14f172a0a17d862a115dccdfe |

No fatal and no major issue in either report. Both auditors worked independently, read every proof line by line and derived the main steps again. Every statement of version 1 was found valid. No constant and no number of a statement or equation has changed; in Theorem 1.8 the scope of the last statement is now written out. Programs of audit 1 with outputs: `code_audit1/` (numerical tests only; no proof uses a computation).

Build: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs: no errors, no warnings, no undefined references, no overfull boxes.

## Fixes of the paper audits (version 1 to version 2)
A1 = audit 1, A2 = audit 2, with the number of the issue. Exact old and new texts: `REVISIONS.md`.

| fix | place (page of version 2) | change |
|---|---|---|
| A1.1, A2.3(b) (minor) | abstract (p. 1); Section 1.6, "Atoms" (p. 4) | the condition at the atoms is stated exactly: the gradient of the logarithm of the inner radius tends to 0; the cells belong to the measure without the other charge near the atom; it is the equation in a geometric form; at the scale of the cell nothing would be required |
| A1.2, A2.1 (minor, credit) | Section 1.6, "Points without mass" (pp. 3, 4) | for densities the condition is known: [Z, Theorem 4], equilibrium and S-property; three new references [GR], [MFR], [Sta]; about the solutions themselves (S) says nothing new |
| A1.2, A2.2 (minor) | end of Section 1.6 (p. 4) | the criterion through the square of the Cauchy transform applies to positive measures, too, without a hypothesis |
| A2.3(a) (minor) | first paragraph of Section 1.6 (p. 3) | no claim that the test is easier to carry out than the equation |
| A2, optional | end of Section 1.6 (p. 4) | which sets carry solutions on a line, and complex solutions in the plane [S, Theorem 4] |
| A1.3 | Section 1.2 (p. 2) | "inner radius" only for the conformal radius, which is now defined |
| A1.4 (credit) | Section 1.2 (p. 2) | who uses the name conformal centre, and for which domains |
| A2.6 | Section 2.1 (p. 4) | on which sets the two theorems of Tolsa give Theorem 2.1(a) |
| A1.8 | Theorem 1.8 (p. 3) | the last statement is made for sets with (i) to (iii) |
| A1.5, A1.6, A2.5 | Section 7.2 (p. 13) | factor 2πi; why the arcs are simple |
| A1.7, A2.4 | Section 8.1 (p. 14) | why ψ(y) tends to 0 |
| A2.7 | preamble | two unused macros deleted |
| A1, optional 1, 2, 3 | Sections 1.2, 1.7, 6.1 (pp. 1, 2, 4, 11) | ∂ defined where it is first used; "for all t near −∞"; the second theorem of [TV] in its full strength; R(α) for the radius of the curve (6.2) |

At three places the two reports differ. They were decided by a proof or by the text of the source; see `CHANGES.md` of the merge and `REVISIONS.md`.

**Not applied:** A1, optional 4 (the letter Λ has two meanings, in Sections 1.5 and 8 and in Section 7.2; each is defined where it is used).

**Read again in the PDF after the changes:** pages 1 to 5 and 10 to 15.

## What is proved, whose proof is printed, who has checked it
A = constructor_A.md (md5 56fc418c564079e1e1d01a991c4b4d99) with supplement_A.md (3c7af2d31d1f04a2cdef376eb8999cb4); H = hostile audit (aabc99dfc6d933b299f07c1ecb67d349, VALID WITH FIXES); B = blind reconstruction (6183125cd2c587c8f479ef8ab3860594, all claims PROVED); I = integrator; P1, P2 = the paper auditors, who have read every printed proof.

| statement | printed proof | checked before by |
|---|---|---|
| Theorem 1.3(a), "balanced ⇒ C(ν)=0", pointwise ν-a.e. (Section 5, Lemmas 2.2–2.5) | A, with Issue 1 of H built in; written for the set of the balanced points only | A's statement: H, B (B with a different proof, also pointwise), I |
| Theorem 1.3(a), "C(ν)=0 ⇒ balanced", strips (Section 4) | B, Section 3.1 (no covering lemma is needed) | H (A's proof), I |
| Theorem 1.3(b), Lemma 3.1 | A, with Issue 5 of H | H, B, I |
| Theorem 1.4 (constant 8) | B, Section 5 (equilibrium measure in place of A's covering lemma) | H (A's proof, own numerical test), I |
| Corollary 1.5 | B, Section 8 | H, I |
| Theorem 1.6 (masses) | B, Section 6(a) (finite systems, lower bound for the gaps) | H (A's proof), I |
| Theorem 1.7 (completion) | A | H (own numerical example), B (own variant), I |
| Theorem 1.8 (line) | A and B combined; the balance at an atom is A's | H, B, I |
| Remark 8.2 (divergent field at an atom) | H, Issue 9 | H, I |
| Limit displayed in Section 1.6 | I, from the computation in Section 4 | nobody |

Before the paper audits the pointwise form of "balanced ⇒ C(ν)=0" had been read by the integrator only, and the printed proofs in Sections 4, 6.1 and 7.1 by their author and the integrator only. P1 and P2 read these places with special care and found them complete.

## Deviations from the audited text of the target
1. Theorem 1.3(a) is stated point by point. 2. Level domains are bounded (Lemma 2.2(a); from B). 3. 𝓑 is a Borel set (Lemma 2.3). 4. A's covering lemma is not used. 5. Theorem 8 and Corollary 9 of `supplement_A2.md` (approximation of positive solutions with atoms) are not in the paper: they depend on an approximation theorem that is in no paper, and they have the hostile audit only. 6. Credits: [MPV] on infinite discrete measures, Haegi, Ogawa, Bandle–Flucher, Stieltjes. 7. Section 1.6 was rewritten on 30 December 2026 after the vote on the status of N054 (2 to 1 for "partial"; `catalog/recheck/panel_N054_A2.md`, `_B2.md`, `_C2.md`), and completed after the paper audits.

## Not in this paper
Complex measures: `paper/pv-cauchy-complex-atoms` (target `cauchy-transform-zero-3`), cited as [A]. That paper cites Theorems 1.2, 1.6 and 1.7 of this one; the numbers are unchanged.

## Version history
Version 1, 30 December 2026, 00:16 PT, 15 pages, 17 references: draft, the object of both audits. Version 2: all fixes of both audits.
