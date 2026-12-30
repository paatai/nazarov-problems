Curated by Paata Ivanisvili

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

# Status of the paper "Reflectionless measures on undulated layers and crossing hyperplanes" (P2, problem N060)

Version 1.1, 30 December 2026, 01:53 PT, 11 pages.

| File | md5 |
|---|---|
| main.tex | 1b3194e83b90b77aed3407542cd09e00 |
| main.pdf | 5838a4aadbb8ce8038ca31291e83b9a1 (changes with every build) |
| AUDIT_paper_1.md | 45e760058f0bb057c31d5c7cf9109491 |
| AUDIT_paper_2.md | 60803a72dd7d81b23fa24357d2bac909 |

Audited: version 1, main.tex md5 24c1b1da703f49182e4494e8d7ed44e9. Build: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull boxes.

## Audits

Both reports: 0 fatal, 0 major. Both auditors derived all statements again, independently of each other; Theorem 1.3, which had had no hostile audit before, was read with special care by both: VALID. All fixes of both reports are carried out; the table is in REVISIONS.md. The numbers of all theorems, lemmas, formulas and old remarks are unchanged (checked with the label file); Remarks 8.5 and 8.6 are new. Merger: auditor 1. After the merge every changed place was read again in the PDF.

**Not applied (all optional).**
1. Report 1, improvement 1: in Theorem 1.3 one can take a < 1 for every m, not only for m = 2. The proof is in report 1, but nobody else has read it. The paper has the case m = 2 (Remark 8.6), which both reports confirm.
2. Report 1, improvements 2 to 4 (is a unique; a formula in Section 1.3; expansion of k(ε)): only numerical, or not needed.
3. Report 2, optional 1 (another letter for T in Section 7): the different uses of T can be told apart by their arguments.
4. Report 2, optional 3 concerns the sheet: see CHANGES.md of the merge.

**Blind reconstructions** (`targets/reflectionless-full-description/AUDIT.md`, in an earlier form of the text): the existence of the family of Theorem 1.1 and the fact that its measures are not products (statements S2, S3, U1, U2). Theorem 1.1(c) and Corollary 1.2 were not among the blind statements; they have the hostile audit and both paper audits. Theorem 1.3 was found and proved by the blind reader; its proof has been checked line by line by the integrator and by both paper auditors.

## Content

Theorem 1.1: for every d >= 2, d-1 < s < d and every even L, a real-analytic family mu_{w,eps} of reflectionless measures on undulated layers near equally spaced hyperplanes (L masses near 1 and one amplitude); not products for eps != 0. Corollary 1.2: the reflectionless non-products are not contained, up to rigid motions, in countably many families with a bounded number of parameters (locally Lipschitz dependence). Theorem 1.3: for every s and m >= 2 a measure dist(X,E)^a on m hyperplanes through a (d-2)-plane E with equal angles.

## Older records (version 1, 30 December 2026, 00:41 PT)

**Sources.** `targets/reflectionless-full-description/constructor_R.md` (md5 771dfea1cfdafad048c62183963e7d34) and `constructor_R3.md` (md5 a98b50b7f7c3c202d0c81c83c186359f), both after the fixes of the hostile audit; Theorem 1.3 and Remark 8.2 come from `blind_reconstruction_R.md` (md5 6d20d4b0b002ac5cc737582d4c3a5e70). Quoted: only the definition of [JNRT] and standard tools.

**Deviations from the audited texts:** one proof for all w and L; the amplitude is divided out before the implicit function theorem is applied; Lemma 2.1 is a new formulation of the criterion; Proposition 4.2 is proved with Poisson summation and without numerical values; Corollary 1.2 uses Brouwer's theorem; Theorem 1.3 has been in no constructor text. Both auditors read these places as part of the whole paper.

## Programs
`code_audit1/`, `code_audit2/`: tests of the two auditors in floating point (zeros a of T(a), values of xi_0, the symbol, the nonlinear problem for equal weights, the pairing (1.1) for the crossing lines). They are not a part of any proof. In the programs of auditor 2 only the search path was changed.
