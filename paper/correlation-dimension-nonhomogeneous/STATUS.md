Curated by Paata Ivanisvili

# STATUS — paper/correlation-dimension-nonhomogeneous

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

- Title: "Non-homogeneous self-similar measures whose convolutions lose correlation dimension". 17 pages, `amsart`.
- Target: `targets/correlation-dimension-nonhomogeneous` (problem N188; question in Nazarov–Peres–Shmerkin, Israel J. Math. 187 (2012), Section 5). Target verdict: `AUDIT.md` there, VERIFIED, 21 December 2026, first part 21:43 PT, second part 22:38 PT.
- Final version: 21 December 2026, 23:33 PT.

| File | md5 |
|---|---|
| `main.tex` (701 lines) | ba3397796031423d8acecdf34559469b |
| `main.pdf` (17 pages) | 1cdb366f6badb3c5580e0dc8d8c42cd3 |
| `code/constants.py` | 8b6654a600f5540a463d5264fbbc0025 |
| `main.tex`, draft 1 (read by both auditors) | 6bf09482877ec74ffe7975f359030451 |
| `additions.tex` (read by both auditors; now in `main.tex`, file removed, last in commit 731647a8) | a11c1922e3899044b2d2994b8a682c93 |

- Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no errors, no warnings, no undefined references, no overfull or underfull boxes. Auxiliary files removed.
- `code/constants.py` (Python standard library, a few seconds): all decimal expansions in the text, by interval arithmetic with rational end points. The proofs that the identities fail do not use it.

## Paper audits

| Audit | Report (md5) | Verdict on draft 1 | `additions.tex` |
|---|---|---|---|
| 1 | `AUDIT_paper_1.md` (2e1564a67386c319ed4aea844cc20763), `code_audit1/fixes.diff` | ACCEPT WITH FIXES: fatal 0, major 0, minor 16 | read line by line: correct, no change needed |
| 2 | `AUDIT_paper_2.md` (3bff2981ebd410781cbc86f618a02f38), `code_audit2/fixes.diff` | ACCEPT WITH FIXES: fatal 0, major 0, minor 15 | read line by line: correct, no change needed |

**Applied.** Audit 1: items 1–16. Audit 2: M1–M8, M10–M15; M9 is void, because z_q no longer occurs. `additions.tex`: all blocks, word for word (new Theorem 8 with the closed-form bound, one residual set for all q, exact value for q = 2; new Section 7; upper bound in Lemma 4.1; the two sentences after Theorems 4 and 5). Remark 7.1 of draft 1 is dropped.

**Where the audits overlap.**
- Hausdorff dimension of a measure (item 4 and M3 differ): inf{dim A : ν(A) > 0} as in M3. This is the definition in Hochman–Shmerkin, in the survey of Shmerkin and in Bárány et al.
- Abstract (items 1–3, M1, M2): the shorter wording of audit 1, with the two sentences of M2. "Drops" is replaced by "is not as large as possible", because M2 asks for an explanation of the word.
- Items 6 and M6 are combined; items 7 and M7: M7; items 10 and M8: M8 with the reference of item 10.
- Slices of planar sets (item 11 and M10): one remark (Remark 7.1), text of item 11 with "upper box dimension" from M10. Both auditors found and proved it independently.

**Small differences from the audits.**
1. Item 10: Hochman–Shmerkin, Theorem 1.6, assumes strong separation, so the text says "see … for strongly separated systems".
2. Remark 7.1: the attractor of the homogeneous system is called A, because E is used for the system in Theorem 8.
3. Two changes that the fixes made necessary: "If the hypothesis on the sequences does not hold" after Theorem 5 (the old "it" had lost its reference), and a full stop in (4.2).
4. All new citations were compared with the sources before they went in (Hutchinson, Sections 3.1 and 4.4; Nazarov–Peres–Shmerkin, Theorem 4.1; Rapaport, Theorem 1.1; Shmerkin 2019, Theorem 8.2 and Corollary 8.3; Wu, Theorem 1.6; Simon–Solomyak, abstract; Algom–Rodriguez Hertz–Wang, Section 1). No error found.
5. Optional remarks without replacement text were not applied: the form of the bound in Theorem 2(a) without D(μ); unnumbered displays; Theorem 6.5 of Shmerkin–Solomyak; other letters for the weights in Lemma 2.3. The comment in `code/constants.py` was corrected.

**Left out on purpose:** the exact value in Theorem 8(c) for all 1 < q ≤ 2, and for λ > 1/40 (checked only by the writer).

## Source versions

C = `constructor_A.md` (md5 695db88dd32cd87719bf6c2f197005ba, the audited version; the present file, md5 8131cddb14bcc04c4f295339b03c2dd8, differs only by the errata at the end); C2 = `constructor_A2.md` (md5 e39334126e63009335d01bc98ab52085); H = `audit_hostile_A.md` (md5 8198ae4e923b88cb39a6c89e42bd564f); B = `blind_reconstruction_A.md` (md5 a5a376da2a2c85cd13464f5c879de1f2); B2 = `blind_reconstruction_A2.md` (md5 9f0eabf408f7a98f862468c200aa1e58).

## Map: statements, sources, checks before the paper audits

"Twice" means: hostile audit and blind reconstruction. Both paper auditors then checked every statement and proof line by line; so every statement has at least three checks, except Remark 7.1, which has two (both paper auditors).

| Paper | Source | Checks before the paper audits |
|---|---|---|
| Theorem 1 (a), (b) | C Theorem 1; B Lemma 2, Sections 2–3 | twice |
| Theorem 1 (c) | C Theorem 2; B Section 4 | twice |
| Theorem 2 (a) | C Proposition 3″; B Extra 1 | twice |
| Theorem 2 (b)(i) | C Theorem 3; B Section 5 | twice |
| Theorem 2 (b)(ii) | C Theorem 3′; B Extra 1; closed form: audit 1, item 5 | twice |
| Theorem 2 (c) | B Extra 2 (with the explicit bound); C2 Theorem B and Corollary D′ (strict drop) | twice for the strict drop; explicit bound: B |
| Proposition 3 | C Proposition 4; B2 Fact B, Section 3 (iii), Lemma 4 | twice |
| Theorem 4 | C2 Theorem A (i)–(iii); B2 Section 3; the example after it: B2 Section 8.5(a) | twice |
| Theorem 5 | C2 Theorem B; B2 Section 4 | twice |
| Corollary 6 | C2 Corollary D; B2 Section 5 | twice |
| Proposition 7, the equivalence | C2 Proposition C; H Section 8 (shorter proof); B2 Section 5 | twice |
| Proposition 7, second assertion, and the remark after the proof | C2 Proposition C | once |
| Theorem 8 (a) | C2 Theorem E; B2 Sections 6, 8.1 | twice (bound of draft 1); the sharper bound: B2 and the third reading in `AUDIT.md` |
| Theorem 8 (b) | C2 Theorem E; B2 Sections 6, 8.4 | twice |
| Theorem 8 (c) | B2 Section 8.2 | B2 and the third reading in `AUDIT.md`; other directions than e_0: from (7.2) |
| Remark 4.2 (ratios 1/20, 1/21, 1/420) | H Section 7 | once |
| Remark 5.1 (slices of products) | C Proposition 5 | pairs of Theorem 1: twice; pairs of Theorem 2(b): once |
| Remark 7.1 (slices of planar sets) | both paper audits, independently | — |
| Lemmas 2.1–2.5 | B Facts A, B, Lemma 1; C Lemmas A, B; B2 Fact B, Lemma 2 | twice |
| Lemma 4.1, Proposition 9 | B Section 5 and Extras 1, 2 (pinned walk), written for general q and general weights; upper bound in Lemma 4.1: writer | the stated cases: twice |

## Deviations from the sources

1. Theorem 2 is proved with all balanced words and the pinned random walk (B) instead of first-return words (C). Proposition 9 treats all q > 1 and all weights at once.
2. Theorem 1 uses the sub-system bound (C) and the hand computations of B.
3. Corollary 6: the proof that the two sequences meet is shorter than in C2. Proposition 7: the proof uses only the numbers of letters of the words.
4. Theorem 8 (a): words of fixed length in classes of 2^L words, and Lemma 4.1, instead of the generating function in B2. Theorem 8 (c): the upper bound in Lemma 4.1 replaces the eigenfunction 3^{−k/2} of B2.
5. Not in the paper: C2 Corollary D′, Theorem E′, Proposition 4.1 (a sufficient condition for q = 2; it is on the sheet), Lemma 4.2; all numerical experiments.

## Bibliography

All 17 entries are cited. New against draft 1: Algom–Rodriguez Hertz–Wang, Rapaport, Simon–Solomyak, Wu. Data checked on 21 December 2026 (Crossref, arXiv, publishers' records). Results are quoted in the numbering of the arXiv versions. No journal reference was found for arXiv:2308.11399, 2501.13729, 2509.07888, 2609.36035 and 2611.00962; they are called unrefereed preprints.
