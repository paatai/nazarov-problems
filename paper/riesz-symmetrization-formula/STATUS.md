Curated by Paata Ivanisvili

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

# STATUS: paper/riesz-symmetrization-formula

"An exact symmetrization formula for Riesz kernels". **Version 1.1, final**, 30 December 2026, 11:37 PT. A note of 3 pages, 9 references, `amsart`. Problems N041, N045, N050 (background; it settles nothing there, they stay PARTIAL). Target `targets/riesz-near-planes`, Part 2.

| | |
|---|---|
| `main.tex` | md5 `8c48332e3c3f75be23c2b726b42633cc` |
| version 1.0, read by both auditors (commit 5251227ed) | md5 `d0051a2b2f09796137b5931abc5628b3`, 3 pages |
| `AUDIT_paper_1.md` (A1), program in `code_audit1/` | md5 `c91a61a7300797ddac2407fe71b5aa42`: 0 fatal, 0 major, 1 minor, 1 cosmetic |
| `AUDIT_paper_2.md` (A2), programs in `code_audit2/` | md5 `0b72c181bec193996a91925545c620ab`: 0 fatal, 1 major (credit), 1 minor, 2 cosmetic; with a correction of 11:37 PT on equation numbers |
| Build | `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, four runs; no undefined references, no overfull boxes |
| Source of Theorem 1.1 | `targets/riesz-near-planes/constructor_D6_audited.md`, Theorem A (hostile audit VALID, blind reconstruction PROVED at level 1) |

**What is known. The formula of Theorem 1.1 must not be called new.** In another notation it is the relation of A. I. Davydychev and J. B. Tausk, Phys. Rev. D 53 (1996), arXiv:hep-ph/9504431, (42), and of O. V. Tarasov, Phys. Rev. D 54 (1996), arXiv:hep-th/9606018, (32) (numbers of the arXiv versions; the journal versions could not be opened), between two-loop vacuum Feynman integrals in the dimensions 3−s and 1−s, with the sides of the triangle as masses (found by A2). Also known: p₁ = c²/2 (Melnikov); for 0 < s < 1 positivity and two-sided bounds with explicit constants (Prat 2004, Lemma 4.2); the change of sign for s > 1 (Prat; Mateu, Prat and Verdera); no non-negative analogue for real s > 1 (Farag 1999 and 2000).

**What the note adds.** The connection of this relation with the symmetrization of the Riesz kernels (not found in the literature by either auditor); a short proof by Green's formula; for 0 < s < 1 the comparison of p_s with a positive integral, which gives Prat's bounds again up to the constants (Corollary 1.2(b)); for s > 1 an identity for measures (Corollary 1.3).

**Readers.** Both auditors derived the formula and all three corollaries again and found no error. No theorem, no proof and no number of a statement or formula changed. The merger is the author of audit 2. All readers are automated readers, not human referees.

## Fixes of the two audits (all applied, all outside of the proofs)
Exact texts: `REVISIONS.md`.

| No. | Source | Class | Place | What |
|---|---|---|---|---|
| 1 | A2-C1a (major), request of the coordinator | major, credit | Abstract, second to fourth sentence | the formula is known in another notation; what is new |
| 2 | A1-2, A2-C3 | cosmetic | Abstract | for s < 1 the integrand is a sum, not a difference; for collinear points the first function is zero |
| 3 | A1-1b | minor, credit | Abstract | the constants of Prat do not follow |
| 4 | A1-1a, A2-C2 | minor, credit | Section 1, second paragraph | Prat's explicit constants and her statement on the change of sign; Farag's theorems: all constant coefficients, any number of points, and all real s > 1 (second paper) |
| 5 | A2-C1b, request of the coordinator | major, credit | Section 1, end of the second paragraph (new paragraph) | the formula is not new; what the note adds |
| 6 | A2-C1c, with the bijection of A1-O1 | major, credit | Section 1, end (new part without number) | translation into the notation of Feynman integrals |
| 7 | A2-C1d | major, credit | References | new entry [DT96] |
| 8 | A2-C1e, A2-C2 | major/minor, credit | References | new entries [Far00], [GKV00] |
| 9 | A2-C4 | cosmetic | References, [Mel95] | English title as printed by the publisher |
| 10 | A2-C1f | major, credit | References | new entry [Tar96] |

Where both reports had a text for the same place, the texts are joined (No. 2, No. 4, No. 6).

## Not applied
Optional items that stand in one report only (the rules ask for both readings): A2-O1 (closed form for s = 2), A2-O2 (Corollary 1.2(a) without Melnikov's formula), A2-O3 (I_s as an integral over ℝ^(3+s)), A2-O5 (value for collinear points), A2-O6 (one more reference). A1-O1 (symmetric form of N_w) is contained in No. 6; A1-O2 concerns the sheet N041.

## Version 1.0 (30 December 2026, 10:34 PT)
Draft of the integrator of the target. It named four points to attack first. Answers: (1) Corollary 1.2(b) and (2) Corollary 1.3 are VALID (A1, A2); (3) the credits are corrected (No. 3, 4, 8, 9); (4) the formula is known (No. 1, 5, 6). The sentence "The formula is new as far as the hostile auditor's search shows" of the old STATUS is withdrawn.
