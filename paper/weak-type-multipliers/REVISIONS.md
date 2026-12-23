Curated by Paata Ivanisvili

# REVISIONS: "Martingale transforms by signs and by multipliers in [−1,1]: the weighted weak-type constants coincide"

| Version | `main.tex` | Remark |
|---|---|---|
| draft 1 (02:51 PT, 22 December 2026, 14 pages) | `3cad5455de7355e494a0af7f3a149263` | read completely by both paper auditors |
| **version 1.0, final** (04:26 PT, 22 December 2026, 19 pages) | `7ee7a2dc39ed1f03029e3ded2fcf8fba` | this version |

## A. Fixes of the two paper audits

A1 = `AUDIT_paper_1.md` (8 minor points), A2 = `AUDIT_paper_2.md` (12 minor points). Both: ACCEPT WITH FIXES, fatal 0, major 0. All points are applied. No proof of draft 1 had an error.

| Place | Change | A1 | A2 | Text used |
|---|---|---|---|---|
| Abstract | "another step function, signs, and a rearranged weight"; the maximum principle holds away from two points; the example | 8 | 7 | both, written again |
| Section 1.2, before Theorem 3 | the points x₃ = \|x₁\|x₅ of the domain of [NRVV18] | 5 | 6 | not needed any more, the theorem holds there too (B2) |
| Section 1.3 | averages of transforms by signs: [Bu84, Lemma 2.1] | – | 4 | A2 |
| Section 1.3 | [SW, Lemma 2.3]; [NRVV18, Theorem 2.4 and Corollary 2.7]; [Os14, Section 4] | 6 | 8 | both |
| Section 1.3 | w ≡ 1: the upper bound is due to [Bu79] | 3 | – | A1 |
| Section 1.3 | who found the formula for w ≡ 1 and one-sided level sets | – | 2 | A2 |
| Section 1.3 | upper bounds: Q log(e+Q); [LOP] is about Calderón–Zygmund operators; [Os17] uses L^p estimates and extrapolation | 2 | 5 | both |
| Section 1.3 | lower bounds: s < 1/5 is not proved for signs in [NRVV15]; the order Q log Q is due to [LNO] | 1, 2 | 1 | A1 |
| Section 1.4 | coordinates p, q and the cone: [NRVV18, Section 2.2] | – | 3 | A2 |
| Proposition 2.3 | 0 < η ≤ 1 | – | 11 | A2 |
| Lemma 3.2 | axis-parallel pairs are treated first; then all inequalities are strict | 4 | – | A1 |
| after (4.4) | "all three members of this chain" | – | 10 | A2 |
| Proposition 4.7 | the set M is now Λ₀ | – | 9 | A2 |
| Section 7, (1) | ψ = φ−x₁+x₂ | – | 11 | A2 |
| Proposition 8.1 (i) | which expression is maximal | 7 | 10 | A1 |
| Remark 8.3 | the second weight is now ϱ | – | 12 | A2 |
| References | new: [Bu79], [LNO], [RVV] | 2, 3 | 1, 2 | both |

Compared with the sources before use: [NRVV15, (3.2), Theorems 3.2 and 3.8, Section 3.4]; [NRVV18, (3.1), (3.2), Section 2.2, Theorem 2.4, Remark 2.5, Section 2.6]; [Bu84, Theorem 1.3, Lemma 2.1]; [Os14, Sections 2 and 4]; [Os17, Theorems 1.2 and 5.3]; [IV, Theorem 3.2]; [LNO], first pages; the title page and the main theorem of [RVV].

## B. New mathematics (optional additions of the auditors, checked completely before use: `SECOND_CHECK_optional.md`)

| | Place | Old | New | Source |
|---|---|---|---|---|
| B1 | **Theorem 4, Section 6** | Section 1.5: for a single weight "we do not know the answer" | the best constants of the two classes are equal for every single weight, for one- and two-sided level sets, on intervals and on the line; proof by counting linear equations | A2, addition 4 |
| B2 | Theorem 3, end of Section 7 | x₃ > \|x₁\|x₅ | the whole domain of [NRVV18], x₃ ≥ \|x₁\|x₅ | A2, addition 2 |
| B3 | Proposition 8.2 | an example only for two-sided level sets | also for one-sided level sets | A2, addition 1 |
| B4 | Remark 4.2 | – | g_J = −V_J | A2, addition 3 |
| B5 | Section 1.3, last sentence of the last paragraph | – | w ≡ 1, two-sided: the coincidence can be read off from [Os14, (4.1)] | A1, optional addition |

## C. Wording by the merger

- Section 1.1: "yes in both cases, even for every single weight"; Section 1.4: a paragraph on the proof of Theorem 4; Section 1.5 is shorter, because its question is answered.
- After Theorem 4: how the four theorems are related. After Proposition 6.2: what the count gives if both means are prescribed.
- Section 8: first paragraph, which says what Theorems 1 and 4 keep and that one cannot always keep the weight and both means.
- Lemma 6.1 and the last proof of Section 6 are a little longer than in the diff of the auditor.

Numbers that changed: Definition 4.2 → 4.3, Lemmas 4.3, 4.4 → 4.4, 4.5, Propositions 4.5, 4.6 → 4.6, 4.7, Remark 4.7 → 4.8; Section 6 → 7 (Bellman functions), Section 7 → 8 (examples), Proposition 7.1 → 8.1, Remark 7.2 → 8.3. The numbers of Theorems 1–3 and of the statements in Sections 2 and 3 did not change.
Build: three pdflatex runs, no warnings, no overfull or underfull boxes, no undefined references.
