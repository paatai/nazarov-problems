Curated by Paata Ivanisvili

# STATUS: paper/heat-smoothing-reversible-chains

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied).**

"Heat smoothing on spectral subspaces of reversible Markov chains". **Version 1.0**, 2:54 AM PT, 31 December 2026. Problem N213 (stays PARTIAL: the problem is about the cube; the paper decides nothing about the cube for p > 2). Target `targets/heat-smoothing-11`.

| | |
|---|---|
| Pages | 15, 20 references, `amsart` |
| `main.tex` | md5 `1d16efa76514ab4a9b969e981b0e699a` |
| `main.pdf` | md5 `6b3cfde0ed1d81edd69211de8a578e39` (contains a time stamp, changes with every build) |
| `AUDIT_paper_1.md` | md5 `91e578934131abb56141f77961e29bd0` (programs in `code_audit1/`) |
| `AUDIT_paper_2.md` | md5 `c4824c0eb1c88a59fb09bb66c69a8cae` (programs in `code_audit2/`) |

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull boxes. All 54 numbers of sections, statements and equations of version 0.95 are unchanged.

## The two paper audits

A1 = `AUDIT_paper_1.md` (31 December 2026, 1:03 to 1:24 AM PT), A2 = `AUDIT_paper_2.md` (1:03 to 1:34 AM PT). Both read version 0.95 (`main.tex` md5 956861aad014f791fce840cf5cf25122), derived every proof again and did not see each other's report. Both: 0 fatal, 0 major. A1: 4 minor, 3 cosmetic; A2: 3 minor, 1 cosmetic. All theorems, propositions, lemmas, constants and numbers are right as printed in version 0.95; no statement and no constant was changed. All readers of this project are automated.

**Text that only the writer had read in version 0.95, and what the auditors say:** Proposition 7.6, Theorem 7.4 in the sharp form, Lemma 4.3 with the exponent 1−2θ/π and a_p, Remark 7.7, the finite chains at the end of Section 4.4, Proposition 7.8 with the text after it, Remark 2.2, Step 3 of Section 5: A1 and A2 VALID.

## Fixes

O = optional change of a report. The exact old and new texts are in `code_merge/merged_fixes.py`.

| no. | place | source |
|---|---|---|
| 1 | Section 1.2, after Theorem 1.2 | A2-O4 (second half of the sentence: merger, the same point for Theorem 7.4) |
| 2 | Section 1.2, after Theorem 1.3 | A2-O2 (credit; the proof is checked by both auditors) |
| 3 | Theorem 1.4 | A1-5 |
| 4 | Section 1.2, after Theorem 1.4 | A2-O7 (credit) |
| 5 | Section 1.4, reference for (1.5) | A1-6, A2-N3 |
| 5a | Section 1.4, end of "All symmetric Markov semigroups" | A2-O8 (credit; placed at the end of the paragraph by the merger) |
| 6 | Section 1.4, "The cube, p > 2" | A1-1, A2-N4 |
| 7 | Section 1.4, "The mechanism" | A1-O3, A2-O3 (credit); "if it is not 0": merger |
| 8 | Section 4.4, choice of j_0 | A1-7 |
| 9 | Remark 5.1 | A1-2; "with d = lambda_1" and the last sentence: reader of the merge |
| 10 | Section 7.2, after Theorem 7.4 | A1-4, A2-N2 |
| 11 | Proof of Theorem 7.4 | A2-N1 |
| 12 | Proof of Theorem 7.4, last line | A2-O6; wording: reader of the merge |
| 13 | Proof of Proposition 7.6 | A2-O5 |
| 14 | Section 7.5, after Proposition 7.8 | A1-3, A2-O1; the inequality of Theorem 1.1 and the band: reader of the merge |
| 15 | References | A2-O7, A2-O8 (for 4 and 5a) |
| 16 | References, [IN22] | merger (for 6: the number of the corollary is that of the arXiv version) |

**The fixes of content.** (6) Complex hypercontractivity gives a better exponent of t only for p < 4+2√2. (9) Remark 5.1 needs (1.4), with d = λ_1, at every point; the mean of (1.4) over the cube is not excluded. (10) Theorem 7.4 is proved for polynomials; one sentence extends it to the domain of the generator, as the introduction says. (14) For the conclusion about certificates on the cube the eigenvalues have to be integers; they can even be even integers. (11) The notation of [GS] is in its Section 1.5. A2 has no objection to Remark 5.1; the new text of (9) is weaker than the old one, so both reports support it.

**Not applied (optional, in one report only):** A1-O1 and A1-O2 (a lower bound for p near 2; a shorter time in Theorem 1.3(b) for large L): both have a proof in report 1, but only one reader. A1-O4 (other letters for the constants a_p, A_p), A1-O5 (a proof of residual finiteness), A1-O6 ("at most about"): not needed.

**New text of the merge:** one more independent reader (automated, 31 December 2026, 2:45 to 2:52 AM PT) read all 17 changes, derived the mathematical sentences again and compared the quotations with the sources that he had. He found no false sentence, also not in the abstract and in Sections 1.2 to 1.4. Two new texts were incomplete and are replaced by his versions: in (9) the hypothesis (1.4) needs d = λ_1, and in (14) the inequality of Theorem 1.1 and the band [d,(1+δ)d] have to survive the small change. The last line of the proof of Theorem 7.4 (12) has his wording. He had no copy of [Str83]; the sentence of Strichartz was seen in extracted text by both paper auditors.

## Results (record of version 0.95), and where the written proof comes from
Reports: H1, H2 = `exchange/n213_negative_audit_hostile_1.md`, `_2.md`; N = `n213_negative_blind_reconstruction.md`; S1 to S4, S5 to S8 = `n213_speeds_blind_reconstruction_1.md`, `_2.md`.
1. Theorem 1.1 (Section 2): no linear rate for p > 2 on all reversible chains, also in a narrow band. Found by M, Q, P; here as a walk on a cycle, odd functions, duality with sine series (N).
2. Theorem 1.2 (Section 3): the same with curvature at least 1. Complete proof by compactness (S2). This is fix 1.
3. Theorem 1.3 (Section 4): a_p L^{-omega_p} <= c_p(L) <= A_p (log(eL))^{-2}, omega_p = (2/pi) arcsin(1-2/p) < 1-2/p. S1; the power of L is better than in S1 and in version 0.9, because the full sector of Liskevich and Perelmuter is used. (b): halving time 5L/d for 1 <= r <= infinity.
4. Theorem 1.4, Corollary 1.5 (Section 5): duality with a vector field (N4); integer eigenvalues (fix 2).
5. Theorem 1.6 (Section 6): transfer between p and p/(p-1), constant 2^{1+p-q} (N3).
6. Section 7: arbitrary speeds; the form without tail spaces (converse from S8); Proposition 7.3 for f >= 0 (S7); Theorem 7.4 in Gauss space in the sharp form of H1, Section 3.6 (constant p-1; exact for p = 2; p/2 as t -> infinity), which is stronger than S6; smoothed coordinates; involutions; the product rule.

## Left out
Theorem M3 (letter M, NOTES_M.md, Section 8) and the weights that are sums of squares (P4, Theorem 3). M3 needs Theorem N5 of heat-smoothing-7/NEGATIVE2_constructor_A.md, which is not in any paper, so there is nothing to cite, and a complete proof would need two to three more pages.

## What stays open
The heat smoothing conjecture on the cube for every p > 2. The order of c_p(L). Whether the product rule for all pairs of spectral subspaces implies the linear rate.

## Checks made by the writer
All proofs were derived again while writing. Numerical (`code/`): `transfer_check.py` (Theorem 1.6 in both directions, 4000 random chains, largest quotient to the bound .931), `formula_checks.py` (Lemma 4.1, the function of Section 4.4, Proposition 7.3), `gauss_check.py` (Theorem 7.4 and the inequality for polynomials in its proof), `involutions_check.py` (Proposition 7.6 for a small walk), `cycle_walk.py` (numbers of Remark 2.2). Eigenvalues and eigenfunctions of the cycle walk were checked with a separate small program.

## Sources not opened

By the writer and by both auditors: Clerc and Stein, Kesten, Turán, Bakry, Gentil and Ledoux, Meyer; their data were compared where the registry has them, and Lemma 4.1 (Turán) is proved in the text. A2 opened Davies, Simon and Taylor. Liskevich and Perelmuter, Strichartz, Cowling, Meda and Setti, and Mohanty, Ray, Sarkar and Sitaram were read as extracted text by an auditor. The proofs of the companion papers [GS] and [OL] were not checked again; Theorems 7.4 and 7.5 use [GS] (final, version 1.0).
