Curated by Paata Ivanisvili

# AUDIT — target `heat-smoothing-7W` (N213, heat smoothing with the full linear rate in flat space and in Gauss space, all p ≥ 2; 30 December 2026, PT)

**Question.** Is there for p > 2 a constant c_p > 0 with ‖e^{−tN}f‖_p ≤ e^{−c_pdt}‖f‖_p for all n, d and all f without terms of degree less than d? N213 asks this on the Hamming cube. Statement (G) of the sheet, item (viii), is the same question in Gauss space.

## Verdict (30 December 2026, 10:15 PT): VERIFIED. In Gauss space the answer is yes for every p ≥ 2, with the best possible constant c_p = 2/p. On the cube the question stays open for p > 2; N213 stays **partial**

Two claims: **W** (torus, ℝⁿ and Gauss space, constant 1/(p−1); found first) and **W2** (Gauss space, constant 2/p; the same method, used directly in Gauss space). W2 contains the part of W on Gauss space. For the torus and ℝⁿ W is final, and 1/(p−1) is best possible there.
Together with Heilman and Ivanisvili (p < 2) this answers Problems 2.3 and 2.4 of the AIM list "Analysis on the hypercube with applications to quantum computing" (Gauss space, all 1 < p < ∞).

## Claims and checks, W2
| Claim | Hostile audit | Blind reconstruction |
|---|---|---|
| **W2.1**: ‖e^{−tN}f‖_p ≤ e^{−2dt/p}‖f‖_p for Hermite degrees ≥ d, p ≥ 2, all n | VALID | PROVED, level 1 |
| **W2.2**: τ ↦ log N*_τ(f) is convex | VALID | PROVED, level 1, **by another route**: from the convexity on the torus (W3) with the central limit theorem |
| ‖e^{−(p/2)τN}f‖_p ≤ N*_τ(f) ≤ ‖f‖_p, decay e^{−dτ} | VALID | PROVED, level 1 |
| 2/p is best possible for all d together, n = 1 (first proved by Cortooms, preprint, proof of Theorem 5) | VALID WITH FIXES (two lines were missing; done) | PROVED, level 1, by explicit functions H_d(x/√a)e^{(1−1/a)x²/2}, on which e^{−tN} acts exactly |

The readers of W2 are the hostile auditor of W and blind reader 2 of W; the blind reader knew the statements and his own report on W only.

**Issues of the hostile audit of W2, all carried out in `constructor_W2.md`:** 1 complete proof of the estimate for the maximum in Lemma 6.1, density in the duality step · 2 "best possible" means for all d together; better constants for d = 1 (Heilman–Mossel–Oleszkiewicz) · 3 the dual norms on Ω_R are positive and Lipschitz in τ · 4 flat case: Fejér means and the full functional on the torus · 5, 6 constants · 7 credit: (2.3) is a special case of a theorem of Janson · 8 values in a Hilbert space; W2.1 implies the theorem of W on the torus with its sharp constant.

**Paper.** `paper/heat-smoothing-gauss-space`, version 1.0, 14 pages, final. Two paper auditors derived all proofs again (ACCEPT WITH FIXES, no gap). It contains one proof for both claims (cases G and T); the optimality of 2/p is proved there with the explicit functions of the blind reader.

## Claims and checks, W
| Claim | Hostile audit | Blind reader 1 | Blind reader 2 |
|---|---|---|---|
| **W1** (torus, \|m\|² ≥ d): ‖e^{tΔ}f‖_p ≤ e^{−dt/(p−1)}‖f‖_p and the bound for the quadratic form, p ≥ 2, all n | VALID | PROVED, level 1 | PROVED, level 1 |
| Corollary W2 *of the text W* (Gauss space, Hermite degrees ≥ d; constant 1/(p−1), now superseded by claim W2) | VALID | PROVED, level 1 | PROVED, level 1 |
| The same on ℝⁿ, spectrum in \|ξ\|² ≥ d | VALID, proof written out in issue 6 | not in the blind statements | proved as a remark (compact spectrum) |
| **W3**: σ ↦ log N*_σ(f) is convex | VALID, the key estimate derived a second time | PROVED, level 1 | PROVED, level 1 |
| N*_σ(f) ≤ ‖f‖_p, expansion at 0, decay for σ → ∞ | VALID | PROVED, level 1 | PROVED, level 1 |
| 1/(p−1) is best possible in flat space (all n and d together) | proof by the auditor, Section 3.3; the version in the paper was read by both paper auditors | not given to the blind readers | not given |

**Three arrangements of the main step.** Constructor: tube domains and a ∂̄-estimate that keeps the gradient term of the Bochner formula. Reader 1: a regularised weight with a finite-dimensional space of test functions; an exact formula for the second variation, whose bound is exactly that of Hörmander's theorem. Reader 2: the same regularisation, gradient term, explicit solution of the dual equation.
**Third reading (integrator):** I read all three proofs, and I derived the proof of reader 1 again line by line, with all constants. No gap.

## Fixes (issues of the hostile audit, all carried out in `constructor_W.md`)
1 title and Remark 1 (what is known about the constant) · 2 integrability in Lemma 2 · 3 E(z) is finite (Lemma 4) · 4 sources for the density lemma and the Bochner formula, case n = 1 (5.2) · 5 order of the limits (5.5) · 6 proof for ℝⁿ (end of Section 8) · 7 uniqueness of the extremal function (6.2) · 8 credits (Section 9, no. 6). No statement of a theorem was changed.

## Values in a Hilbert space
The audit lists them as not covered. They follow from the scalar theorem with the same constant (integrator; also audit of W2, Section 3.4; read by both paper auditors): for f = Σf_je_j apply it to Σg_jf_j with independent standard Gaussian g_j (complex ones in the complex case) and take the mean over g of the p-th powers; the mean of |Σg_jf_j(x)|^p is c_p|f(x)|^p, and Σg_jf_j satisfies the same condition on the degrees.

## Open
- The cube for p > 2. The theorem in Gauss space follows from the conjecture on the cube, not conversely.
- For 1 < p < 2 the statement is false (Heilman and Ivanisvili, arXiv:2612.36345).

## Credits
See `constructor_W.md`, Section 9, no. 6, and Section 5 of the audit.

## Dual form
By duality W2 says: for 1 < q ≤ 2 the distance in L^q(γ) of e^{−tN}g to the polynomials of degree less than d is at most e^{−2dt/q′} times the distance of g, and 2/q′ is the best constant (Corollary 1.3 of the paper `heat-smoothing-gauss-space`, read by both paper auditors).

## Files
| File | md5 |
|---|---|
| `constructor_W.md` | 28734614eced79b06519ef352931826a |
| `audit_hostile_W.md` | be292d3c71a7f768ebb1650af809518b |
| `blind_reconstruction_W_1.md` | 650d3d11767651e4deedbf99ab6f3a8f |
| `blind_reconstruction_W_2.md` | 84383f0f0e665e4aeaeddb1c25c3edec |
| `blind_statements_W.md` | 06d2d40c91375f86274b409c668420a4 |
| `constructor_W2.md` | c4686bf929c2be39808138de8030fe81 |
| `audit_hostile_W2.md` | 570f951d99ba14c4fbeaa060c2706ca1 |
| `blind_reconstruction_W2.md` | faa9987ac6961ec08773b5bdc0d51d8f |
| `blind_statements_W2.md` | 385e1d1b072c260d060df781639a7b2b |
| `code_W2/` | small numerical tests of the writer of W2; no proof uses them |
| `code_W/` | small numerical tests of the constructor; no proof uses them; not run again |

Audited versions: W md5 e42d52d71356839223a26f50383e9117, W2 md5 0bbf7e29fba954ec60c5a0e8c3235b11. All checks were made by automated readers, not by human referees.

## Recorded

Claim W: 30 December 2026, 08:17 PT. Published in commit 87b1dc4ec (08:10 PT). Entered: `problems.yaml` (N213; its target is this folder now), `catalog/openness/G_prob_comb.md` (P125-Q2), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`, and dated notes in three final papers (`heat-smoothing-one-logarithm`, `heat-smoothing-iterated-averages`, `heat-smoothing-l4`). N213 stays **partial**, literature status PARTIALLY SOLVED; no count changed.

Claim W2, the paper `heat-smoothing-gauss-space` (final) and the corrected notes: 30 December 2026, 10:59 PT. Published in commit 0ee2840b1 (10:39 PT). Entered: `problems.yaml` (N213), `catalog/openness/G_prob_comb.md` (P125-Q2), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N213 stays **partial**; no count changed.
