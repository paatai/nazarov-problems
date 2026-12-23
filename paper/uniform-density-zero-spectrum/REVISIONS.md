Curated by Paata Ivanisvili

# Revisions — paper/uniform-density-zero-spectrum

Draft 1: `main.tex` md5 f62bc7b28ce7e754944c16a339c26422, 18 pages. Final version of 22 December 2026: `main.tex` md5 8b0baae7143930867a965993da13abd3, 19 pages.
Sources of the changes: `AUDIT_paper_1.md` (nos. 1–13), `AUDIT_paper_2.md` (M1–M6), `targets/density-zero-spectrum-3/audit_hostile_A3.md` (F1–F4; the changes for the paper are in `code_audit2/fixes_from_audit_A3.diff`).
No theorem and no proof changed, except for the range of R in Theorem 3(a).

| Place | Change | Source |
|---|---|---|
| Abstract | no function in the Schwartz class with ω(R) = O(log R) (before: o(log R)) | audit 1 no. 13, F2 |
| Section 1.2, after Theorem 2 | the condition ω(R) → ∞ is necessary (before: "the order of growth … is the best possible") | audit 1 no. 1, M4 |
| Section 1.2, condition (iii) | reason: ∫F = 0, so sup\|F−f\| ≥ δ^(−1)\|∫f\| | audit 1 no. 2 |
| Section 1.2, before Theorem 3 | "but not by a constant multiple of log R" (before: "it cannot be o(log R)") | F2 |
| **Theorem 3(a)** and Section 6.1, "Counting" | R ≥ 3 (before: R ≥ 2); one sentence on the constant | M1, F4 |
| Section 1.3, correction theorems | in [KP] the partial Fourier integrals are only bounded uniformly | audit 1 no. 3, M3 |
| **Section 1.3, new paragraph; new item [Ka2]** | credit to P. P. Kargaev, 1985: correction theorem for absolutely convergent Fourier series; the old item [Ka] is now [Ka1] | F1 |
| Section 1.4 | [Iv, Problem 2] (before: Problem 3) | M2 |
| Section 1.4 | why the two forms of the hypothesis are equivalent | M5 |
| Section 1.5 | "is contained in finitely many intervals"; "at most like a power" | audit 1 nos. 12, 4 |
| Section 2.2 | every admissible function is a Schwartz function | audit 1 no. 5 |
| Section 5.2, Step 2 | constant C′ in the place of C₁, which has another meaning in Lemma 4.2 | audit 1 no. 6, M6 |
| Proof of Lemma 6.1 | why (4.14) can be used for the other numbers T_p | audit 1 no. 7 |
| Section 7.1, last paragraph | explicit condition that ensures (a) | audit 1 no. 8 |
| Proof of Theorem 4, Step 3 | the two bounds are written separately | audit 1 no. 9 |
| Section 8, after Problem 2 | larger than log R and at most a power of log R | audit 1 no. 10 |
| Remark 8.3 | called a sketch on which nothing depends | audit 1 no. 11 |
| **Remark 8.4 (new)** | on Problem 3: Theorem 2 for f in C⁴ with compact support; F has an integrable Fourier transform; for some continuous f there is no such F | optional diffs of both audits, see `STATUS.md` |
