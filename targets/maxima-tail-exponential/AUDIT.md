Curated by Paata Ivanisvili

# AUDIT — target `maxima-tail-exponential` (problem N067, part (b); follow-up of `basin-counts-chains`; 22 December 2026, PT)

**Claims.** f is the Gaussian entire function, U = log|f| − ½|z|², and the basins are those of the gradient flow of U towards the zeros. M(p) is the number of basins whose closure contains the local maximum p, A(p) is the set of points whose gradient curve starts at p, |·| is area, and P⁰ is the Palm probability of the local maxima.
1. (Theorem 1) P⁰{M ≥ m} ≥ e^{−Cm} for all integers m ≥ 1, with an absolute constant C. With the upper bound Ce^{−cm} of `../basin-counts-chains`, −log P⁰{M ≥ m} is of order m.
2. (Theorem 2) e^{−Ca} ≤ P⁰{|A(p)| ≥ a} ≤ Ce^{−ca} for all real a ≥ 1.
3. (Theorem 3, deterministic) For every a ≥ 1 there are an entire function F of Fock norm² ≤ Ca, a connected compact set S with |S| ≥ a and tolerances of total cost ≤ Ca, such that every entire f that is close to F within these tolerances has no zeros and exactly one critical point p in S, a nondegenerate local maximum with |p| ≤ C, and S∖{p} ⊂ A(p).

## Files
| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | b182b07af4f2f8a47037fc456003df10 (d357f1d1d1828040059847be03a0f161 before the errata; this is the audited version) | statements and proofs |
| `audit_hostile_A.md` | 3e5e17f100258837ffde2ac934277d74 | hostile audit |
| `blind_reconstruction_A.md` | 5e4ab102da72755e5b54b626edaed864 | blind reconstruction, level 1 (final version) |
| `blind_statements_A.md` | a325c5b2716367d99668469131bbd891 | the statements given to the blind reader |
| `code_A/`, `code_audit_A/`, `code_blind_A/`, `code_third_reading/` | | numerics (evidence only; the numbers of Lemma 4.1 are proved in ball arithmetic in `code_audit_A/lemma41_arb.py`) |

## Verdicts: VERIFIED
- **Hostile audit A** (finished 22 December 2026, 03:42 PT): Theorems 1, 2, 3 VALID; three corrections F1–F3 of wording or of an estimate that is not needed. Two complete readings; Lemma 4.1 proved again in ball arithmetic; the exact function F evaluated for trees with two generations of side crests; a direct test that the disturbance of the main crest is of second order.
- **Blind reconstruction A** (level 1, from `blind_statements_A.md`; verdicts 04:37 PT, final version with complete proofs 05:10 PT): Theorems 1, 2, 3 VALID, own complete proofs, no correction of the statements. The reader says that Theorem 1 answers part (b) as it is posed.
- *Third reading* (recorder, 05:23–05:30 PT). Read completely: both proofs. Derived again by hand: in the blind reconstruction, Sections 1–5 lemma by lemma; its Lemma 1 also on own grids (`code_third_reading/`; all signs hold with a reserve, and the drop at a branching is 3599, as τ² = 3600 suggests). In the constructor's file: the local form (5.4)–(5.5), the position of the zeros of C+P outside the neck, the absence of critical points there, the comparison of exponents after (6.10), the sums of the costs in Section 7, and the corrections F1, F2. Not derived again: the numbers of Lemma 4.1 (proved by the auditor in ball arithmetic) and the list of cases (A)–(C) in Proposition 6.1. No error found.

**The two proofs are different.** Common: S is a thin neighbourhood of a tree of crests, U rises by a fixed amount at each branching point on the way to the root, the number of high crests is small, ∇U points into S at every boundary point; the shift inequality and Šidák's inequality.
| | constructor | blind reader |
|---|---|---|
| tree | a crest has 2K side crests, K = ⌈e^{4.1X²}⌉, at right angles; lengths grow by a factor of order K^{1/2} | binary tree, lengths in the ratio 3 : 5 |
| why the total cost is O(a) | e^{2δ} < (2K)^{1/2}: many side crests against a fixed rise δ | the rise is made small: ΔU = −2 is invariant under U ↦ w²U(·/w) |
| branching point | superposition of coherent states; a start function with a zero of high order; the phase i makes the disturbance of the main crest second order | (log F)′ is given by functions log(1+e^z) |
| from the pieces to an entire function | F is an explicit sum | ∂̄-correction with Hörmander's estimate and a weight that is large off the tree ("screening", Lemma 5) |

## Fixes
F1 (Lemma 5.5(a), twin), F2 (size of X), F3 (a formulation in Section 5.4): in `constructor_A.md`, "Errata after the audit". The sheet says that the constants are absolute, not explicit and extremely bad.

## Known / new
- *Known:* basins have area π; single crests, and the way to bound the probability that f is close to a given function (Nazarov–Sodin–Volberg 2007, Theorem 1.2 and Section 9). From `../basin-counts-chains`: M(p) ≥ |A(p)|/π and the upper bound.
- *New as far as we can tell:* Theorems 1–3. Searches of 22 December 2026: auditor 03:23–03:28 PT; recorder 05:03–05:22 PT (web, OpenAlex with the 71 works that cite the source and the 15 that cite Abreu 2022 by title, Crossref, arXiv). No bound for the tail of M was found. The blind reader made no search.
- The heuristic argument for the order m log m in `../basin-counts-chains/constructor_A.md`, Section 8, is refuted. (It was never on a sheet.)

## Status word and what stays open
**N067: solved.** Part (a), "prove that E⁰M = 8", has a negative answer: E⁰M < 8, while the mean number of boundary curves that end at the maximum is 8 (`../gef-basins/AUDIT.md`). Part (b), "determine the order of decay of P⁰{M > m}": the order is e^{−Θ(m)}, in the sense of the theorems of the source (two-sided bounds with different constants in the exponent). These are all questions of the sheet.
*Not asked and open:* the limit of m^{−1} log P⁰{M ≥ m}; explicit constants of a reasonable size; the exact value of E⁰M. N066 (tail of the number of neighbours) is not touched.

A third construction with the same conclusion, `../basins-at-maximum-order/`, has passed both checks as well (blind reconstruction final at 05:36 PT) and is recorded on the sheet; it is not needed for the status.

Recorded on the sheet N067, 22 December 2026.

## Outdated sentences in earlier texts (true, but no longer the best bound; not changed)
- `paper/gef-basins/main.tex` (version 1.1), line 907, dated note on the tail of M: e^{−Cm log m} ≤ P⁰(M ≥ m) ≤ Ce^{−cm}. Now the lower bound is e^{−Cm}.
- `../basin-counts-chains/AUDIT.md`: claim 1 and "open is the factor log m" (a dated line has been added there).
