Curated by Paata Ivanisvili

Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied; Appendix A, which was written at the merge, was read afterwards by auditor 1: ACCEPT WITH FIXES, four added half-sentences, all applied).

# STATUS: Power-law local asymmetry of Laplace eigenfunctions on smooth manifolds of dimension at least three (problem N084, part (b))

Version 3, 29 December 2026, 20:40 PT. 35 pages, `amsart`, 27 references. Problem N084 (P034-Q4), Nazarov, Polterovich and Sodin, Amer. J. Math. 127 (2005), Section 7.4, eigenfunctions in dimension n ≥ 3, smooth metrics.

`main.tex` md5 e744c308104e3825051c7bc7d3692b8d; `main.pdf` md5 e25dbfc2cc307fa3cd65f80a70a3277c (changes with every build). Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, warnings, undefined references, overfull or underfull boxes.

| Report | md5 | Verdict |
|---|---|---|
| `AUDIT_paper_1.md` | bbf6345ade051adda16e41b5f9436896 | ACCEPT WITH FIXES: 0 fatal, 0 major, 4 minor, 2 cosmetic |
| `AUDIT_paper_2.md` | e104da4f5f51afb92887b38c95043d21 | ACCEPT WITH FIXES: 0 fatal, 0 major, 3 minor, 5 cosmetic |
| `appendixA_reading.md` (Appendix A of version 2, main.tex md5 ad581c7565ade3fb949efa194c9976ae) | 96e6f1c9c34c1d0706b43db6442dcbe1 | ACCEPT WITH FIXES: 0 fatal, 0 major, 2 minor, 2 cosmetic |

Both auditors derived all proofs of Sections 4 to 17 again. No proof, no constant and no number of a theorem, lemma or equation was changed by the merge.

## Contents

* **Theorem 1.1.** n ≥ 3. There is c = c(n) > 0 such that every C^∞ neighbourhood of the round metric on S^n contains a smooth metric with eigenfunctions f_j, eigenvalues λ_j → ∞, and metric balls D_j centred at zeros of f_j, with radii ϱ_j, ϱ_j√λ_j → 1/128, such that Vol({f_j>0}∩D_j) ≤ λ_j^{−c}Vol(D_j) for all j.
* **Corollary 1.2.** α_2 = 0 (Nazarov, Polterovich, Sodin) and 0 < c(n) ≤ α_n ≤ (n−1)/2 for n ≥ 3 (upper bound: Mangoubi).
* **Theorem 4.2** (Part 1): stratified profiles. **Proposition 11.1** (Part 2): one step of the construction. Section 17: one metric. Section 18: doubling exponents, open questions.
* **Theorem A.1** (Appendix A, written in version 2, read and slightly completed in version 3). For every closed connected smooth (M,g), n ≥ 3, the fraction is at least a(log λ)^{−n−1}λ^{−(n−2)/4}. Hence α_n ≤ (n−2)/4.

## Appendix A: where it comes from, and what was checked

The statement is Theorem 4 of the sheet N084. It passed a hostile audit and a blind reconstruction (`targets/centres-revolution-positivity`, Part C, claim C2; the blind proof has the power n of the logarithm). Those proofs need about six pages in the style of the paper. The appendix has the same plan and two shorter steps, which are **not** in the audited texts:

1. **Step 3.** The concentration of f on a sphere in a band of degrees of width N^{1/2} is derived from Rellich's identity (A.3) and from Dirichlet's principle, used twice. The audited proofs compare the Dirichlet-to-Neumann operator with the square root of the Laplacian.
2. **Step 5.** The double counting uses pairs of centres z^± with a common midpoint and the Cauchy–Schwarz inequality; the audited proofs use the convex hull of all directions and its centroid. The price is one more power of log λ (n+1 instead of n). It plays no role for the exponent.

Reading of 29 December 2026 (auditor 1, `appendixA_reading.md`): every step was derived again, among them (A.2), (A.3) with their error terms, the two inequalities from Dirichlet's principle, (A.8) and the order of the constants C_2, K, (A.9), the change of variables before (A.10), the choice of ω_1 and the slab in (A.11). All are correct; the theorem and all numbered formulas are unchanged. Added in version 3: H > 0 (Step 1), the choice of K (Step 4), the reason for a zero in every ball of radius C_1λ^{−1/2} (reduction), the continuity of T(·,r) (Step 5). Sanity tests: `code_audit2/appendix_A_frequency.py`, `appendix_A_pairs.py`, `appendix_A_double_counting.py` ((A.11) for sums of exponentials, n = 3, N up to 160: the constant stays between 8 and 11).

## Fixes of the two audits

| Fix | Content | Where |
|---|---|---|
| A1-1 | radii of balls are less than the injectivity radius (as in [23]); "for which f has a zero in ½D" (= A2-4) | Sections 1.1, 1.2 |
| A1-2, A2-2 | Mangoubi's bound holds for balls centred at a zero; doubling exponent of the smaller ball | Section 18.1 (text of A1) |
| A1-3, A2-3 | why a positive nodal domain has its maximum outside D_j, for large j | Section 1.3, "Single nodal domains" (text of A1, slightly shorter) |
| A1-4, A2-3 | [6] improves the logarithmic factor of [7] | same place |
| A1-5 | new reference [27] (Xu, Yau, Zhang); its abstract and introduction were read again | Section 1.3, "Nodal sets"; bibliography, last entry |
| A1-6 | why the metrics of Theorem 3 are not real-analytic | sheet N084 |
| A2-1 | credit: the starting function Re(x_1+ix_2)^N, the larger envelope in a tube and the crossing at r = t are in [2] | Section 1.4 (first item, and the sentence "New in the present paper"); sheet N084 |
| A2-5 | "the metrics that we construct" | Section 1.2 |
| A2-6 | the waves on an island are bounded only up to a power of the frequency | Section 2.2 |
| A2-7 | Case A of Lemma 12.3: reason for points outside the chart | Section 12.4 |
| A2-8 | derivatives of the profile are Euclidean | Section 11.1 |
| A1, optional 2 and 4 | "points x of the chart"; the first island is the tube I_0 of Section 12 | Lemma 12.2; Section 1.3 |

Not applied, because they are optional: new labels for (W1)–(W4) in Proposition 13.6, the unused bound for ρ_1 in Lemma 8.2 (A1, optional 1, 3); further references and remarks (A2, optional 1 to 5). A1, optional 5 concerns two other papers; see `CHANGES.md` of the merge.

The auditors differ in one point: A1 calls the list of borrowed ideas in Section 1.4 complete, A2 misses the starting point in it. The item was added; it is correct in any case.

## Older records (shortened)

**Version 1** (29 December 2026, 19:04 PT, 31 pages, `main.tex` md5 5d2ea16e4e096da46c2e8eec0a7229fc) is the text that both paper auditors read. Before that a first complete version (md5 d1038f0a89dabbaf8e63f72aca6f9946) had been read by two automated readers: `reader_report_part1.md`, `reader_report_part2.md` (19 and 13 points, no gap). Auditor 2 compared their replacement texts with version 1 by a program: all are carried out; the only missing half-sentence (Section 18.1, doubling exponent of the smaller ball) is contained in fix A1-2.

**Why a new paper.** `paper/positivity-volume-analytic` treats real-analytic metrics and harmonic functions; `paper/local-asymmetry-sharp` and `paper/quasisymmetry-scale` treat surfaces.

**Sources** in `targets/positivity-volume-smooth/` (md5): `constructor_A.md` afb6911f71c2709fd44ecef46bcd4a01, `audit_hostile_A.md` 3a3ff4bf20ee1c3c8661d28b37159fb0, `blind_reconstruction_A.md` 28df41da94fbc44a98e150e13814c3a1 (Part I); `constructor_B.md` cf1981f7b5a32c3edbc061a4e970c775, `audit_hostile_B.md` 26e7801834a6bd50db2a1b3dc66e7b27, `blind_reconstruction_B.md` dc5b13c1de353d3d6f640783d07b77e7 (Part II). The table "Which proof is used in the paper" is in `AUDIT.md` of that folder. For Appendix A: `targets/centres-revolution-positivity/blind_reconstruction_A.md` (C1, C2), md5 26692b0cc9def2f04ecd77b3defe7fd9.

**Steps of the merged proof that are not word by word in these sources** (Definition 4.1; Lemmas 6.1, 7.1, 9.1; Sections 10.1, 10.3, 12.1; Lemmas 12.3, 13.4, 13.5; Sections 14.2, 14.3; Remark 15.4; the exponent c_V/84; Remark 1.3; Sections 18.1, 1.3). Both paper auditors checked all twelve; all are correct (`AUDIT_paper_1.md`, Section 2; the table in `AUDIT_paper_2.md`).

**References.** Records of all entries with a DOI checked (Crossref, DataCite, zbMATH). Opened at the quoted places: [2], [3] (public copies, md5 54fcf6ed6f0c5c357c2441d58df56b73 and 34fb50258a68923ec1aeba6444940586; all quoted numbers are correct), [4]–[7], [9], [10], [15]–[23], [25]–[27], the companion papers [12]–[14], and the theorems of [11] (A1). Not opened: [1], [8], [24] (used through other sources). New quotation in Appendix A: [19, Theorem 5.2] for the doubling estimate of [8]; checked.

No computation is used in the proofs. The programs in `code_audit2/` are sanity tests.
