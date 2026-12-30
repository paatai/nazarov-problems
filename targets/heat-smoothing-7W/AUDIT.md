Curated by Paata Ivanisvili

# AUDIT — target `heat-smoothing-7W` (N213, heat smoothing with the full linear rate in flat space and in Gauss space, all p ≥ 2; 30 December 2026, PT)

**Question.** Is there for p > 2 a constant c_p > 0 with ‖e^{−tN}f‖_p ≤ e^{−c_pdt}‖f‖_p for all n, d and all f without terms of degree less than d? N213 asks this on the Hamming cube. Statement (G) of the sheet, item (viii), is the same question in Gauss space.

## Verdict (30 December 2026, 07:58 PT): VERIFIED. In Gauss space the answer is yes, with c_p = 1/(p−1), for every p ≥ 2. On the cube the question stays open for p > 2; N213 stays **partial**

## Claims and checks
| Claim | Hostile audit | Blind reader 1 | Blind reader 2 |
|---|---|---|---|
| **W1** (torus, \|m\|² ≥ d): ‖e^{tΔ}f‖_p ≤ e^{−dt/(p−1)}‖f‖_p and the bound for the quadratic form, p ≥ 2, all n | VALID | PROVED, level 1 | PROVED, level 1 |
| **W2** (Gauss space, Hermite degrees ≥ d): the same | VALID | PROVED, level 1 | PROVED, level 1 |
| The same on ℝⁿ, spectrum in \|ξ\|² ≥ d | VALID, proof written out in issue 6 | not in the blind statements | proved as a remark (compact spectrum) |
| **W3**: σ ↦ log N*_σ(f) is convex | VALID, the key estimate derived a second time | PROVED, level 1 | PROVED, level 1 |
| N*_σ(f) ≤ ‖f‖_p, expansion at 0, decay for σ → ∞ | VALID | PROVED, level 1 | PROVED, level 1 |
| 1/(p−1) is best possible in flat space (all n together) | proof by the auditor, Section 3.3 | not given to the blind readers | not given |

**Three arrangements of the main step.** Constructor: tube domains and a ∂̄-estimate that keeps the gradient term of the Bochner formula. Reader 1: a regularised weight with a finite-dimensional space of test functions; an exact formula for the second variation, whose bound is exactly that of Hörmander's theorem. Reader 2: the same regularisation, gradient term, explicit solution of the dual equation.
**Third reading (integrator):** I read all three proofs, and I derived the proof of reader 1 again line by line, with all constants. No gap.

## Fixes (issues of the hostile audit, all carried out in `constructor_W.md`)
1 title and Remark 1 (what is known about the constant) · 2 integrability in Lemma 2 · 3 E(z) is finite (Lemma 4) · 4 sources for the density lemma and the Bochner formula, case n = 1 (5.2) · 5 order of the limits (5.5) · 6 proof for ℝⁿ (end of Section 8) · 7 uniqueness of the extremal function (6.2) · 8 credits (Section 9, no. 6). No statement of a theorem was changed.

## Values in a Hilbert space
The audit lists them as not covered. They follow from the scalar theorem with the same constant (remark of the integrator): for f = Σf_je_j apply it to Σg_jf_j with independent standard Gaussian g_j (complex ones in the complex case) and take the mean over g of the p-th powers; the mean of |Σg_jf_j(x)|^p is c_p|f(x)|^p, and Σg_jf_j satisfies the same condition on the degrees.

## Open
- The cube for p > 2. The theorem in Gauss space follows from the conjecture on the cube, not conversely.
- The best constant in Gauss space: between 1/(p−1) and 2/p (upper bound: Cortooms, preprint, Theorem 5).
- For 1 < p < 2 the statement is false (Heilman and Ivanisvili, arXiv:2612.36345).

## Credits
See `constructor_W.md`, Section 9, no. 6, and Section 5 of the audit.

## Files
| File | md5 |
|---|---|
| `constructor_W.md` | 0bb9b3b67a5ca543af8430180ced8889 |
| `audit_hostile_W.md` | be292d3c71a7f768ebb1650af809518b |
| `blind_reconstruction_W_1.md` | 650d3d11767651e4deedbf99ab6f3a8f |
| `blind_reconstruction_W_2.md` | 84383f0f0e665e4aeaeddb1c25c3edec |
| `blind_statements_W.md` | 06d2d40c91375f86274b409c668420a4 |
| `code_W/` | small numerical tests of the constructor; no proof uses them; not run again |

Audited version of the constructor text: md5 e42d52d71356839223a26f50383e9117. All checks were made by automated readers, not by human referees.

## Recorded

30 December 2026, 08:17 PT. Published in commit 87b1dc4ec (08:10 PT). Entered: `problems.yaml` (N213; its target is this folder now), `catalog/openness/G_prob_comb.md` (P125-Q2), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`, and dated notes in three final papers (`heat-smoothing-one-logarithm`, `heat-smoothing-iterated-averages`, `heat-smoothing-l4`). N213 stays **partial**, literature status PARTIALLY SOLVED; no count changed.
