Curated by Paata Ivanisvili

# REVISIONS — paper/allocation-tails

| Version | `main.tex` | Remark |
|---|---|---|
| draft 1 | 0cfba75866969c84a1928b02ec931fb8 | 1339 lines, 29 pages (06:31 PT, 22 December 2026); read completely by both paper auditors |
| **final** | d6c2fb2007d3f2cf66b78ee34a041718 | 1343 lines, 29 pages (07:34 PT, 22 December 2026) |

## Changes against draft 1

A1 = `AUDIT_paper_1.md` (MINOR 1 and 2, `code_audit1/fixes.diff`), A2 = `AUDIT_paper_2.md` (issues 1–9, `code_audit2/fixes.diff`). These are all changes. No theorem changed. The numbers of sections, statements and formulas are the same as in draft 1.

| Place | Change | Source | Text used |
|---|---|---|---|
| **Lemma 5.3(b)** | range of the entrance heights \|y\| ≤ 6λ₀; before: \|y\| ≤ λ₀/4. The inner separatrix can arrive at a height ỹ up to 5λ₀, and Section 5.7 needs the statement near ỹ | A1-1, A2-1 (found independently) | both |
| Proof of Lemma 5.3, Conclusion | the height at x = −2 is at most 7λ₀ ≤ λ₂, so Steps 1 and 2 apply | A1-1, A2-1 | both |
| Lemma 5.9 | the same range: ỹ_v < y ≤ 6λ₀, and −6λ₀ ≤ y < ỹ_v for the other child | A2-1 | A2 |
| Section 5.7, modified paths | "since \|ỹ\| ≤ 5λ₀, the exit point of the separatrix is a limit of exit points in Lemma 5.9 and satisfies the same inequalities" | A1-1 | A1, with Lemma 5.9 in place of Lemma 5.3(b) and the proof of Lemma 5.9 |
| Proof of Lemma 5.3, Step 1 | the perturbation is small near 𝒦 ∪ [x_s, x_b]; before: near 𝒦 only, which does not contain the outer separatrix | A2-2 | A2 |
| Section 2.5 | "All moments are finite by a general theorem" removed. New: the second moment of the number of local maxima in a square is finite by Gass–Stecconi, Theorem 1.1, applied to f′ − z̄f; it also follows from Haimi–Odelius–Romero, Theorem 1.1 | A1-2, A2-3 | combined |
| Section 1.1 | reference [5] of the quotation is cited ([DSZ04]); the mean numbers there are for a closely related model of Gaussian polynomials | A2-7 | A2 |
| Section 1.2, after Theorem 2 | "the order of −log P{N_z > N} lies between N and N^(7/5)"; before: "the exponent lies between 1 and 7/5" (it is not proved that there is an exponent) | A2-8 | A2 |
| Section 1.2, after Theorem 4 | false half of a sentence removed (N_z ≥ N does not need N separate places) | A2-4 | A2 |
| Section 1.3, Tails | "in a disc of radius about ½" | A2-5 | A2 |
| Section 6.1, after Lemma 6.1 | range (log R)² ≤ D ≤ R² of [NSV07, Theorem 4.3]; no covering argument is needed | A2-6 | A2 |
| Bibliography | new entries [DSZ04] and [HOR25] | A2-7, A1-2 | A2, A1 |
| Preamble | two unused macros removed | A2-9 | A2 |

## Checked by the merger before use

- The repaired range, line by line: by Step 3 the height y₀ at x = −2 satisfies |y₀| ≤ 6λ₀ + 0.05(|y₀| + λ₀) + (small), so |y₀| ≤ 7λ₀ ≤ λ₂, and Steps 1 and 2 hold for all heights up to λ₂. The places where Lemmas 5.3 and 5.9 are used (Section 5.7, Lemma 5.11, Propositions 5.12–5.14) were read again. In Sections 5.8 and 5.9 all curves arrive at heights at most λ₀/8, so nothing changes there.
- [HOR25], arXiv:2510.06821v2: formula (1.6) in Theorem 1.1 gives E[N(N−1)] ≍ ρ⁴ for the number N of critical points in a disc of radius ρ < 1. A unit square is covered by finitely many such discs, so the second moment for the square is finite. Title, authors and year agree with arXiv; no journal version was found.
- [DSZ04], arXiv:math/0402326: Corollary 5 has the mean numbers of saddles and local maxima; the bibliographic data agree with library data.
- [GS24], arXiv:2305.17586v2: Theorem 1.1, the condition holds for the second moment and fails for the higher ones.
