Curated by Paata Ivanisvili

# AUDIT — target `cantor-convolution-explicit-pair` (problem N189; bears on N190(a))

## Verdict (2026-12-22 00:09 PT): VERIFIED. Status word for N189: partial

**Statement.** There is an algorithm that computes a real number a* outside the exceptional set E of Shmerkin's theorem (Geom. Funct. Anal. 24 (2014), Theorem 1.3). So μ_{a*} ∗ (μ_b ∘ S_r^{−1}) has an L² density for every r ≠ 0 whenever b < 1/2, log b/log a* ∉ ℚ and d_{a*}+d_b > 1, for example for b = 1/3 and b = 1/4.

**Why "partial".** The source asks whether μ_a∗μ_b is absolutely continuous *whenever* d_a+d_b > 1 and log b/log a ∉ ℚ. It asks about all pairs, not for an explicit pair; so no single pair, computable or in closed form, answers it. A theorem for pairs of integers would be partial too, but it would be the first result inside E×E.

## Files

| File | md5 | Time (PT) |
|---|---|---|
| `constructor_A.md` (audited version) | a270417ff278b80ad96c238ccfaad805 | 21 Dec 23:03 |
| `constructor_A.md` (now, with "Errata after the audit") | bd6c732b4700af81c6cc425bcab4ccd3 | 22 Dec 00:09 |
| `audit_hostile_A.md` | 57f4ff34b736b22dfb0201994368fa57 | 22 Dec 00:02 |
| `blind_reconstruction_A.md` | 8d4c45b0e5dacfbac54bccb262b605ab | 21 Dec 23:47 |
| `blind_statements_A.md` | fc80b8dbd03cda8ada5ad476d5c61dcd | 21 Dec 22:54 |
| `code_A/check_constants.py` | 070d694fc163031a40c39286798474d1 | |
| `code_A/compute_theta.py` | 955cd95351c8a4f465e80ac6ea9c157e | |

## Checks

1. **Hostile audit A:** Theorem A, Corollary A, Corollary B VALID; the document VALID WITH FIXES (credit, one heuristic remark in the wrong direction, wording). Constants recomputed independently; the bisection repeated with an independent program (same 3885 intervals and 91 steps at truncation level 200); quoted theorems compared with the sources.
2. **Blind reconstruction A (level 1, statements only):** Theorem A, Corollary A, Corollary B VALID, with an own proof and a different algorithm (a*^{−1} ∈ [2.07, 2.17], powers θ^k, no computer-assisted step). It also checked the extension of the theorem of Nazarov, Peres and Shmerkin to homogeneous systems with more than two maps, which Shmerkin's proof uses. Disclosure by its author: before the work, a search for another word had printed the beginnings of lines 191 and 192 of `constructor_A.md` (remarks on algebraic and rational a, not part of the proof).
3. **Third reading (recorder):** the proof of the blind reconstruction was read line by line and its constants were recomputed; no error. This proof is the one on the sheet. The auditor and the recorder are the same reader.

## Corrections

| Correction | From | Applied |
|---|---|---|
| Credit: bisection and effective null sets are classical (Schnorr; Lerma; Turing; Becher–Figueira) | audit, blind | errata 1; sheet |
| Remark on θ* = 17/4 had the wrong direction | audit | errata 2; sheet says that this is not known |
| "computable" instead of "explicit"; the computed digits are those of the starting end point | audit | errata 3; sheet |
| N190(a): only pairs outside the thickness range matter | audit | errata 4; sheet N190 |
| At least two maps in Theorem A (2) | audit, blind | errata 5; sheet |
| 0.45883 < a* for 3 ≤ M ≤ 536 (0.4588 gives M ≤ 533) | blind | errata 6; the number on the sheet satisfies a* ≥ 100/217, which gives 3 ≤ M ≤ 722 |
| Rational end points; examples of limits | audit | errata 7, 8 |

The two algorithms may give different numbers a*. On the sheet: a* ∈ [100/217, 100/207], 3 ≤ M ≤ 722; outside the thickness range for 17 ≤ M ≤ 722. In `constructor_A.md`: a* ∈ [(19/4)^{−1/2}, (17/4)^{−1/2}], 3 ≤ M ≤ 536; outside the thickness range for 19 ≤ M ≤ 536.

## Known, new, open

- **Known:** absolute continuity for all pairs with a ∉ E (Shmerkin 2014); the counting argument (Erdős, Kahane; Peres–Schlag–Solomyak 2000); the passage from an effective null set to a computable point (Schnorr 1969). Shmerkin noted in 2014 and 2019 that no explicit parameter outside the exceptional sets was known.
- **New as far as we can tell:** a computable number is proved to lie outside E.
- **Open:** the question of N189 for all pairs with a, b ∈ E, in particular (1/4, 1/3); any pair in closed form.
- **Not checked by a second reader:** Section 9 of `audit_hostile_A.md` (a transcendental computable a*, for which every algebraic b with d_{a*}+d_b > 1 is allowed). It is not on the sheet. *Update (22 December 2026, 21:36 PT):* checked since then. That a* can be transcendental is Remark 5.2 of `paper/cantor-sums`; both paper audits found the proof complete and correct.

## Recorded

Sheets N189 (partial) and N190 (one sentence; its status does not change), index entry for N189, openness file, progress log: 2026-12-22 00:09 PT.
