Curated by Paata Ivanisvili

**22 December 2026, 19:39 PT: a note on the sharp rate.** Section "What stays open": the sheet N148 has a second lower bound for two degrees (Theorem 4) and bounds from both sides for the largest level sets in the Bernstein classes (Theorem 5); the dated note states them. In general the sharp rate is still not known up to a factor. New reference [N148]; the numbers of the later references have moved by one. No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. `main.tex` md5 `3a6ac161f04963ab0a54b37be4647cef`, `main.pdf` md5 `564cad207549c0fddca1442114a454b4`, 15 pages. The text before (commit 807d3bcb): `main.tex` md5 `d080c3450ea786f2d77b48be3553d19c`, `main.pdf` md5 `54842e9c74071fdee2b3285619b1a529`. Other md5 sums and page numbers in this file are older.

# Beurling's quasianalyticity theorem for Bernstein classes: a constructive proof and quantitative forms

- Pages: 15
- Targets: `targets/beurling-constructive` (a) and `targets/beurling-sharp` (b); problem N148.
- Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)
- Final version of 21 December 2026 (Pacific time). The results passed the hostile audit and the blind reconstruction of both targets and are recorded on the problem sheet N148.
- md5 of `main.tex`: d080c3450ea786f2d77b48be3553d19c
- md5 of `main.pdf`: 54842e9c74071fdee2b3285619b1a529

## Paper audits

| Audit | Verdict | md5 of the report | md5 of the patch |
|---|---|---|---|
| `AUDIT_paper_1.md` | ACCEPT WITH FIXES (0 fatal, 1 major on credit and novelty wording, 7 minor) | da0c759dace9bdc720d08fb3e2ac6ab8 | 93c4602d3247446ed98fdd045bf163fc |
| `AUDIT_paper_2.md` | ACCEPT WITH FIXES (0 fatal, 1 major on credit and novelty wording, 7 minor) | 802dd374e4d93a57ee8df35a9720f226 | 3effff1ce4e86feba5d2b2fe04a142d3 |

Both audits read md5 13ba01800c40783684f36121be6c239a and found no mathematical error. No theorem and no proof was changed.

Applied fixes:
- Major point of both audits (Section 1.7, bibliography): "new as far as we know" is replaced by "we have not found the following in the literature"; the paper says that the works of Beurling, Bernstein (1926), Mergelyan (1951) and Plesniak (1977) were not seen; the first bound in (1.2) is compared with the proof in Koosis' book (the factor theta in the exponent is at most C|E|^(1/2); this step was checked again in the merge); Beurling's general theorem is cited after the source, and Koosis only for the "if" part.
- Abstract: hypothesis e_n decreasing to 0 and the interval; potential theory is named. Theorem 1: quantifiers. Pointer to Remark 3.5. Section 1.6: Theorem 3 together with Theorem 1(a). Section 1.7: earlier results named by Mandelbrojt, Plesniak, Brudnyi, reduction to real functions, comparison lemma on the circle. Section 2.1: "inequalities of this form are known". Reference to Beurling's lectures corrected; four references added.
- Merged by hand: Section 1.7, first, second and last paragraph. The sentence of audit 1 that no comparison with (1.2) was made is replaced by the comparison of audit 2.
- Not applied, because optional: O1 (one check only) and O2 of audit 1.

## Sources used (md5)

| File | md5 |
|---|---|
| (a) `constructor_A.md` | e7aa015f5ae15a9f735746381c44ea90 |
| (a) `audit_hostile_A.md` | a7c92c603783657902b3a5ead011f504 |
| (a) `blind_reconstruction_A.md` | a7fa371cd1d2af4ab21e3123f3c4d0c5 |
| (b) `constructor_A.md` | 4e77d7081b645e1c95d400187c09113a |
| (b) `audit_hostile_A.md` (version of 17:22 PT) | 4c48a9f7d28af156cade4ac8489ec2cf |
| (b) `blind_reconstruction_A.md` | d74e8c26194eb257cdfe351f44e3ffcc |
| sheet `problems/N148-*/problem.tex` (version of 17:24 PT) | 2395d73946ab01ad7dec77aee05f0f38 |

## Where each statement comes from

| Paper | Reports |
|---|---|
| Theorem 1(a) | (a) Theorem 1, (1.1), (1.2) |
| Theorem 1(b), (c) | (a) Theorem 2(a), (b) |
| Corollary 2 | (a) Corollary 3 |
| Theorem 3 | (b) Theorem 1 |
| Theorem 4 | (b) Theorem 2 |
| Theorem 5 | (b) Theorem 3 |
| Theorem 6, Corollary 7 | (b) Theorem 5, Corollary 6 |
| Section 9 | (a) Corollary 4 and fix F4; (b) Section 9 and fix F2 |

## Deviations from the reports

1. Section 3 follows constructor (a), with q_k = min(mu_k/N_k, 1) instead of min(0.86 mu_k/N_k, 1). So the numbers in Lemmas 3.2-3.4 are different (6000, 800, 74, 19000, 15 instead of 5400, 400, 66, 17000, 17.5). All were recomputed.
2. Lemma 2.1 (Remez's inequality on the circle) has the interpolation proof of the blind reconstruction (a), constant 45 instead of 256 pi.
3. Theorem 1(c) is proved by the example of the blind reconstruction (a), Section 6(b): constant sequence, n_0 = 1.
4. Theorem 5 is proved as in the blind reconstruction (b), Section 4.1, which is shorter than the proof of constructor (b) (no reduction to N(Lambda_1) < infinity, no case N_1 = n_0). The factor 0.9 there is removed by treating Lambda <= Lambda_1 and Lambda > Lambda_1 separately (Step 4 of Section 8); this small step is new; it was checked in both paper audits and again in the merge.
5. The key lemma for Theorem 3 is the disc lemma of constructor (b), not the Poisson-Jensen lemma of the blind reconstruction, because it is shorter.
6. Corollary 7 uses the weaker lower bound beta/8 for the contribution of the indices n_j <= n <= 2n_j (fix F7).
7. Left out: (a) Corollary 5 and Theorem 2(c) as a separate statement; (b) Corollary 4 and Proposition 7 (one check only); the third example in (b), Section 9; everything the audits call optional (S1, S2, and Section 7 of the audit of (a)).

## Fixes of the audit of (b)

F1: Section 1.6, first item (no sign of equivalence; both constants; the case S(5) > c(A)). F2: Section 9.1, last item. F3: Section 1.7, second paragraph, and Section 1.6. F4: Section 1.6, last item, and Section 1.8. F5: Section 1.8. F6: Section 1.7, third paragraph. F7: the double logarithm occurs only for arguments greater than e; beta/8 in Corollary 7; the lower bound for p_j in Section 6.2; level sets are called L_s(f).
Fixes of the audit of (a): F1-F3 (scope of the sharpness statements) in Section 1.6, F4 in Section 9.1, F7 and F8 (credits, novelty) in Section 1.7.

## What a referee should check first

1. Lemma 3.2 and Lemma 3.3 (growth of the good arcs; the count of the levels of type (a) in one dyadic class).
2. Lemma 5.1 (boundary values of v; direction of the inequalities) and the use of all p >= 1 in the sum over the components.
3. Section 6.2, Steps 1 and 2 (dependence of the constants on A only; the induction for (6.1)).
4. Section 8, Step 3, second case (n - m >= n_0', use of (R')) and Step 4.
5. Section 1.7, second paragraph: the derivation of Theorem 4 from Theorem B of part I is only indicated there. It is proved in both checks of (b), was checked in both paper audits, and is not used in the paper.

Before the paper is sent anywhere, somebody should look at Beurling's Collected Works, Vol. 1, Chapter III, Section 7 (pp. 416-420), at Mergelyan's memoir of 1951, Chapter VII, and at Bernstein's book of 1926.

## Bibliography

Checked: Crossref (Borichev-Nazarov-Sodin, Nazarov-Sodin-Volberg, Jaye-Mitkovski, Hoeffding, Ransford, Koosis, Brudnyi), title page (Bernstein 1924), Numdam (Mandelbrojt), arXiv (the two parts of the source, Jaye-Mitkovski, Brudnyi, Rainer 2606.08183 and 2610.21725), table of contents of the volume (Beurling), Math-Net (Mergelyan), EuDML and the author's list (Plesniak). Bernstein 1926, Nadirashvili and Remez are cited as in the source paper. Not seen: the lectures of Beurling, Bernstein 1926, Mergelyan 1951, Plesniak 1977 (contents only), Nadirashvili, Remez, Ransford.
