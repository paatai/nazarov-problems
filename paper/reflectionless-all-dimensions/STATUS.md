Curated by Paata Ivanisvili

# STATUS: paper/reflectionless-all-dimensions

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

**30 December 2026, 07:57 PT: note on a later paper.** Dated notes in Sections 1.3 and 10: Question 10.4 of Jaye and Nazarov is answered with yes for all d ≥ 3 and all s ∈ (1, d − 1), integer or not (`paper/reflectionless-growth-remaining-orders`, version 1.1, final); the strong form ε = s/2 is open. One reference added; no theorem and no proof changed. `main.tex` md5 c677cdad0bd287dde214803adab7b159 (before: 0762338ae2357282338cfe63bd26d7b5), `main.pdf` 30 pages.

**30 December 2026, 07:07 PT: note on a later paper.** Dated note in Section 1.1: there is no nice reflectionless measure except 0 for s slightly smaller than d − 1 and for s slightly larger than many integers (`paper/reflectionless-below-codimension-one` and `paper/reflectionless-near-integers`, both final), and for s = d − 1 every one is a multiple of the Hausdorff measure on a hyperplane (`paper/reflectionless-codimension-one-growth`, version 1.0, draft of 30 December 2026). Three references added; no theorem and no proof changed. `main.tex` md5 0762338ae2357282338cfe63bd26d7b5 (before: 74ebac04b2ed469010cdfd62cf7f5efa), `main.pdf` 30 pages.

**30 December 2026, 04:49 PT: note on a later paper.** Dated note in Section 10: Question 10.4 of Jaye and Nazarov is answered for many orders, for example for all s ≠ 3 if d ≤ 11 (`paper/reflectionless-growth-all-radii`, version 2.0, final). One reference added; no theorem and no proof changed. `main.tex` md5 74ebac04b2ed469010cdfd62cf7f5efa (before: 2cda61ae5a592345b68024710a7d49ee), `main.pdf` 30 pages.

**29 December 2026, 23:38 PT: notes on a later paper.** Dated notes: for 1 < s <= 3, s = 2 included, growth along a sequence of radii with the exponent 2s/3, and for all large radii with every exponent below 2s/(s+3) (new paper `paper/reflectionless-growth-small-order`, then a draft, final since 30 December 2026). One reference added; no theorem and no proof changed. `main.tex` md5 2cda61ae5a592345b68024710a7d49ee (before: 54ad2fd7d0a925ba7f224498d2a5a6c7).

"Reflectionless measures for Riesz transforms in all dimensions: a virial inequality for positive measures, Wolff energy and growth". Version 1.1, 29 December 2026, 22:03 PT (audited draft: version 1, 29 December 2026, 21:03 PT). Problems N041, N045, N050, N055, N060 (all stay partial with this paper; N055 is solved since 30 December 2026, see the note above); it also concerns N052. No new pair (s,d) of N041, N045 or N050 is settled. No proof uses a computation.

| | |
|---|---|
| Pages | 30 (audited draft: 29), 28 references (25), `amsart` |
| `main.tex` | md5 `2cda61ae5a592345b68024710a7d49ee` (audited draft: `cf87ff32ddaf8a6b7f750aca744bbc0c`) |
| `main.pdf` | md5 `f5ca00a72c04ac85718a6f61076a00b6` (contains a time stamp, changes with every build) |
| Audit 1 | `AUDIT_paper_1.md`, md5 `21464675983876e635f5aa60fa5ac7af`: 0 fatal, 0 major, 6 minor, 3 cosmetic; programs in `code_audit1/` |
| Audit 2 | `AUDIT_paper_2.md`, md5 `7c84d60cb0a2de66291656124594e277`: 0 fatal, 0 major, 3 minor, 6 cosmetic; programs in `code_audit2/` (called `n041_paper_audit2_code/` in the report) |
| Changes | `REVISIONS.md`; `code_audit1/merged_fixes.diff` (audited draft against this version) |

No theorem, lemma, proposition, corollary, formula or proof step changed; the numbers of all statements, sections and formulas are the same (compared automatically). One sentence was added inside a proof (Lemma 9.4, why Fubini's theorem can be used); Remark 9.6 now says that delta depends also on the metric. Merged by paper auditor 1; every changed place was read again in the compiled PDF.

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory: no errors, no warnings, no undefined references, no overfull boxes; all fonts Type 1.

## What is new (as far as we can tell)

1. Theorem 1.1: a nonzero reflectionless measure has infinite Wolff energy; all 1 < s < d, no upper density bound (for d-1 < s < d and for nice measures there is no nonzero one, known).
2. Theorem 1.2: growth along a sequence of radii with an exponent larger than s/2, for all s > 2 and all d. For s < d-1 it is new only if s > 5 (for s <= 5: `paper/reflectionless-growth`, Theorem 3(i)). The existence of an exponent above s/2 is new for a part of 8 < s < d-7, d >= 23. Question 10.4 of Jaye and Nazarov as printed (all large R) stays open for the s that are not covered by `paper/reflectionless-cubic-identity`, Corollary 4(a).
3. Theorem 1.3(b): coercivity of the virial form on positive measures for kappa = (s+1)/2, s >= 7, in all dimensions. Part (a) for kappa <= 4 (signed measures) was known with constants that depend on d (`paper/reflectionless-growth`, Lemma 14.4(a), Proposition 14.9); the proof here is short, and the constants do not depend on d.
4. Theorem 1.4: failure of the Wolff energy bound gives a random reflectionless measure with the weight (density)^2.
5. Theorem 1.5 (if a ball is light compared with the far masses, all but a small part of its mass lies outside a smaller ball or near an affine subspace of dimension at most s+1) and Theorem 1.6 (cones; orthogonal planes).
6. Theorem 1.7: dense balls with few light balls satisfy a packing condition (s not an integer). Known method and known main ingredient (Vihtila). For d-1 < s < d another quantitative form of Vihtila's theorem is known: Jaye, Nazarov, Volberg, arXiv:1204.2135, Proposition 3.1; neither statement contains the other. Minor.
7. Theorem 1.8 and Corollary 1.9: the force at one scale.

## Fixes of the two paper audits

(A1.n, A2.n = issue n of audit 1, 2. Complete table with the optional items: `CHANGES_merge.md`.)

| Issue | Place | What was done |
|---|---|---|
| A1.5 = A2.2 | abstract | "although for s > 7 the same quadratic form is indefinite ..." (for s = 7 the form is positive on signed measures, too) |
| A1.1 | Section 1.1; Section 7.4 | there is no nice reflectionless measure for d-1 < s < d [JN19] and for 1 < s <= 4/3 [RM, Theorem 1]; "in general an open question" |
| A1.2 = A2.3a, 3c | Section 1.3; Section 10 (1) | the known cases of Question 10.4 for all large R ([RM, Corollary 4(a)], [Gr, Theorem 1]); one text from both reports; Section 10 (1): text of audit 2 |
| A1.3, A2.3b | Section 1.3 | [Gr, Theorem 3(i)] contains s <= 5 and assumes s < d-1, so Theorem 1.2 is new only for s > 5 (s < d-1); exponent (2/3)*ceil(s) of [RM, Theorem 3]; one text from both reports |
| A1.4 | Section 1.4 | positivity in Theorem 1.3(a) with constants depending on d is known, [Gr, Lemma 14.4(a), Proposition 14.9] |
| A1.6 = A2.4 | after (1.7) | d <= 58; [JNRT20] proves the conjecture, not (1.7) (audit 1); numbers of the theorems in [SF], [SFR] (audit 2) |
| A1.7 | Section 1.3, references | Chen, Liu, Liu, arXiv:2609.32179, Theorem 1.1 |
| A1.8 | Section 7.2, references | uniform measures with a flat blow-down, Preiss 1987, Corollary 3.16; what is new in Pigati's version |
| A2.1 | after Theorem 1.7; Section 1.3; references | Jaye, Nazarov, Volberg, arXiv:1204.2135, Proposition 3.1 (I compared the text with the source). Small changes of the proposed text: "the set of all x ... has a mu-measure of at most", and "For integers s Theorem 1.7 is false", because "the theorem" had become ambiguous |
| A2.5 | abstract; after Theorem 1.5 | what Theorem 1.5 says about the light parts |
| A2.6 | after (1.14) | Mecke's theorem with its hypotheses (compared with [LTh, Section 2]) |
| A2.7 | proof of Lemma 9.4 | one sentence on Fubini's theorem |
| A2.8 | after the proof of Theorem 1.3(b) | the statement on a constant independent of s, which had no proof or reference, is removed |
| A1.9 = A2.9 | sheet N041 | in the list for the sheets, N041-1 (text of audit 1, it names the range s >= 9) |
| A2.1d, 1e | sheets N041, N045 | in the list for the sheets, N041-2, N045-1 |

Optional items applied: A1 O2, A2 1, 3, 5. Not applied: A1 O1, O3, A2 2, 4 (reasons in `CHANGES_merge.md`).

**Open point (literature).** Neither auditor could open Vihtila's article; its theorem is quoted as in [JN13], [JN19] and [JNRT20], and Lemma 8.2 has a direct proof in the paper.

## Sources

| file | md5 |
|---|---|
| `targets/riesz-all-dimensions-3/constructor_C.md`, version 1 (audited) / 2 / 3 | 46b67c5984487c3c15a1c8483a12514a / 36d6f606947c04d24ca1c3929f95f02a / dbf21b72f3127dd09f64ef05f7c801c9 |
| hostile audit of C, `n041C_audit_hostile.md` | b8bb63912db0751893615525d609de7b |
| blind reconstruction of C, `n041C_blind_reconstruction.md` | 9153fb5f3eff695f03cb0ee3c055cd63 (first used in the version 12155784857b05646ef34ba0fb317b8d) |
| `targets/riesz-all-dimensions/constructor_A.md` | 4870bcea350fcec02e2f9127efd9755a |
| hostile audit of A, `n041_audit_hostile_A.md` | b109713f422b59614ff5e230d206943c |
| blind reconstruction of A, `n041_blind_reconstruction.md` | 1997592c4c37cf03c03c4721f114bfb7 |
| `targets/riesz-all-dimensions/constructor_A2.md` | 0478c683dfdf18344d68a26203097711 |
| hostile audit of A2, `n041A2_audit_hostile.md` | 7a665bceb49e21bf47c5bca50b42ef49 |
| blind reconstruction of A2, `n041A2_blind_reconstruction.md` | a9e2eed1762e2aec3ffb8e60bdbd1243 |
| constructor B, `one_scale_rigidity.md` (Theorem R) | e7e2a191981378adf27ae0116920c3fd |

## Map, and who checked what

"Audit" = hostile audit, "blind" = blind reconstruction, "integrator" = the author of the draft. The integrator was the hostile auditor of text C, so for the parts from C he is no independent third reader; for A and A2 he is. **Both paper auditors read every statement of the paper and derived it again**, in particular the parts that only the integrator had read before (Lemma 3.4, Remark 3.5, the products in Theorem 1.6(b), Theorem 1.7(a), (b), the common form of Theorem 1.8, Remarks 9.6 and 9.7). All checks were made by automated readers.

| Result | Source of the proof in the paper | Checks before the two paper audits |
|---|---|---|
| Lemmas 2.1, 2.2 | C, Section 2, and blind C (Lemma B1, D1); JN II, Lemma 10.1 | audit, blind |
| Lemma 3.1, Theorem 1.3(a) | C, Section 3 | audit; blind (other proof) |
| Lemma 3.3 | blind C (Lemma C1), simplified by the integrator: product formula for the Gamma function in place of digamma estimates, direct computation at y = 0 | blind; audit for the constructor's version (other kernel) |
| Lemma 3.4, Theorem 1.3(b) without computer | integrator (constant η(s) not explicit); blind C, Part G, has another computer-free proof | integrator only; the statement: audit, blind |
| Remark 3.5 (range up to κ ≤ s/2+1) | blind C, Proposition G1 | integrator |
| Corollary 3.6, Lemma 3.7 (regularized fields) | blind C (A5, B1) | blind; the constructor's version: audit |
| Theorem 1.1, s > 3 | C with the simplifications of blind C | audit, blind |
| Theorem 1.1, s ≤ 3 | blind C (B2), with the kernel and the positivity from [SF]; strong convergence replaces fix F1 of the audit | blind; audit for the constructor's version |
| Theorem 1.2 | C, version 2, Section 4.6; rewritten with E(R) = ∫_{B(0,R)} U dμ | audit (with version 2); blind for g < min{4, s−1} (2 < s < 7) and g < G*_s, (s+1)/2 ≤ G*_s ≤ s/2+1 (s ≥ 7). The larger exponents for s > 5 had one check only; both paper audits derived them again |
| Theorem 1.4 | blind C (Part E) | audit, blind; W = ∞ for all s by Theorem 1.1 |
| Theorem 1.5 | A, Theorem 1 (fixes F8, K1) | audit, blind |
| Theorem 1.6(a) | A, Theorem 3 (with F1, K6 and the auditor's remark on ∇F(0,1)) | audit, blind |
| Theorem 1.6(b) | A, Theorem 4; the products ν_s ⊗ m_j are an addition of the integrator | audit, blind; the products: integrator only |
| Section 7.4 | A with F7 | audit |
| Lemma 8.1 | standard, integrator | – |
| Lemma 8.2 (Vihtilä) | A2, Lemma 5 | audit, blind (other proof) |
| Theorem 1.7(a), (b) | audit of A2, F5 (packing form); the Riesz system estimate is proved directly | the auditor and the integrator; **not reconstructed blindly** |
| Theorem 1.7(c) | A2, Theorem 3, derived from (a) | audit, blind |
| Theorem 1.8, Proposition 9.1 | audit of A2, Section 3 (common form): Step 2 of constructor B, Lemma 4 of A2; Lemma 9.4 in the form of the blind reader | (a), (b) as in A2: audit, blind (other proof). The common form: the auditor and the integrator |
| Corollary 1.9 | A2, Corollary 2 | audit, blind |
| Remark 9.6 (integer s) | audit of A2, Section 3 | the auditor and the integrator |
| Remark 9.7 (lattices) | audit of A2, F1 and F2 | the auditor and the integrator |

## Not in the paper

Theorems 2, 5, 6 of constructor A (exact identities for random measures; (MD), which by F10 is equivalent to the non-existence of nice reflectionless measures); the heuristic parts of A, A2 and C; the integrator's own unaudited remark on growth for all large R (Section 10 of the audit of C); the counterexamples of constructor B to two auxiliary inequalities.
