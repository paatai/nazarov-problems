Curated by Paata Ivanisvili

# STATUS — paper/flat-reflectionless-measures

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

**30 December 2026, 07:30 PT: citation of a withdrawn preprint deleted.** Section 1.3 cited arXiv:2503.23318 (L. Cheng, L. Wang, Proposition 6.11 of the first version) for the case of Theorem 4 in which u is constant on the support. The preprint was withdrawn on 16 May 2025, because its main result was known (Tavares and Terracini 2012; Tavares, Terracini and Verzini 2010; comment on the arXiv page). The sentence names only arXiv:2611.25345 (Lemma 2.11) now, next to Tavares and Terracini, and the entry in the references is deleted. No proof used the preprint; no theorem and no proof changed. `main.tex` md5 8d57882a64fc79c0c0715197e58ca449 (before: 8d0a4d5a75ab430a90ea8a75de503b1e), `main.pdf` 16 pages, 17 references.

**30 December 2026, 07:01 PT: note on a later paper.** Dated notes in Sections 1.2 and 1.5: for n = d − 1 the question of Tolsa has a positive answer without a lower mass bound (`paper/reflectionless-codimension-one-growth`, version 1.0, draft of 30 December 2026). One reference added; no theorem and no proof changed. `main.tex` md5 8d0a4d5a75ab430a90ea8a75de503b1e (before: 78e1248686ea3304008118bb7c45750e), `main.pdf` 16 pages.

- Title: "Ahlfors–David regular reflectionless measures of codimension one are flat". 16 pages, `amsart`, 17 references. Final version of 22 December 2026, 02:52 PT.
- Target: `targets/constant-potential-flat` (problems N051 and N052(b)); verdict there: `AUDIT.md`, 22 December 2026, 00:03 PT. Linked from the sheets N051 and N052.

| File | md5 |
|---|---|
| `main.tex` | 78e1248686ea3304008118bb7c45750e |
| `main.pdf` (16 pages) | aec8be4c15742dbe31b72b8636e3722b |
| `AUDIT_paper_1.md` (ACCEPT WITH FIXES; 0 fatal, 0 major, 11 minor) | ea70c857aad6865a92d09cd92fc9a546 |
| `AUDIT_paper_2.md` (ACCEPT WITH FIXES; 0 fatal, 0 major, 11 minor) | f43dfbae8a3ddb448a2e19ecb9e683de |
| `main.tex`, draft 1 (read by both auditors) | 5d2149ab82bd61e9a1d5584308251f6f |

- Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull or underfull boxes. Auxiliary files removed. The paper does not depend on a computation.

## Fixes of the paper audits (all applied)

- Audit 1: items 1–11. Audit 2: items 1–11. No theorem was changed. The only false sentence of the draft concerned the zero measure: the definition of AD-regular measures and the class 𝓡 now require μ ≠ 0.
- Same point in both audits: zero measure; null sets in Lemma 2.1; the case n = 1, d ≥ 3 (Section 1.3); hypotheses of Chen, Liu and Liu (both corrections); |∇u|² for n ≤ d − 2 (Section 1.5); list in Section 8.2; abstract (wording of audit 2).
- Only audit 1: no mass near {|x − y| = ρ} (Lemma 3.4); credits in Sections 1.3 and 8.1; Section 8.3 is mentioned in Section 1.5; two unused macros.
- Only audit 2: credit to Jaye and Nazarov, Part I, for Lemmas 2.1 and 2.2 and Proposition 4.1; range of the scales in Lemma 5.1(c); "we may assume that 0 ∈ H" in Section 8.3.
- For Theorem 4 with u constant on the support the audits name two different preprints; both are cited (since 30 December 2026 only one of them, because the other one is withdrawn, see above).
- New citations compared with the sources: arXiv:1409.8556 (Section 3.8, Lemma 7.1, Corollaries 7.2 and 8.5), arXiv:2503.23318v1 (Proposition 6.11), arXiv:2611.25345v1 (Lemma 2.11), arXiv:2607.16457 (the sentence after Question 4.10), arXiv:2609.32179 (Definition 2.1, Theorems 1.2 and 1.3).

## Deviations from the audits

1. Wording only: in Section 1.5 "need not be subharmonic for the corresponding potential u"; in Lemma 5.1(c) the corrected sentence is split into two.
2. Not included: the optional Section 8.4 that each audit proposes (`code_audit1/optional_dimension_one.diff`, `code_audit2/optional_dimension_one.diff`): for n = 1 every AD-regular reflectionless measure is flat, in every dimension d ≥ 2. The two proofs are different; both auditors ask for a second check first. The writer has read the proof of audit 2 line by line (22 December 2026, 02:55 PT): complete and correct; it uses Menger's curvature, Lemma 2.2 and Theorem 3. The statement is not in this version, because the rules of the merge leave optional additions to the coordinator. Section 1.3 says what is in the literature for n = 1.

## Correspondence

| Paper | Sources |
|---|---|
| Theorem 1 (codimension one) | constructor Theorem 1; proof of the blind reconstruction, Sections 4 and 5 (subharmonic extension of the squared gradient, exit scale) |
| Corollary 2 (Nazarov–Tolsa–Volberg) | Jaye–Nazarov 2019, Proposition 3.1 (source checked), and Theorem 1 |
| Theorem 3 (one flat blow-down, every codimension) | constructor Theorem 2; proof of the blind reconstruction, Sections 1 and 2 |
| Theorem 4 (infimum on the support) | constructor Theorem 3; proof of the blind reconstruction, Section 6 (frequency function) |
| Proposition 4.1 (potential) | Proposition 4; proof of the blind reconstruction, Section 3 |

Three points of the draft were in neither check of the target: Lemma 3.1 for two arbitrary planes, the factor 1/2 on [r/4, r] in Lemma 3.4 (with Corollary 3.5(i)), and the statement of Section 8.3 (support in an affine (n+1)-plane). Both paper audits checked them: proofs complete and correct.

Source files: `constructor_A.md` 1a49dee919d4feaf073ec4914068af4d, `audit_hostile_A.md` b788d3655260a7b3d028cd628df54658, `blind_reconstruction_A.md` 71f21cd24cbeeb1fb0df4247ee0e3d44.
