Curated by Paata Ivanisvili

# AUDIT — target `heat-smoothing-7V` (N213; two texts with joint reports: "Gauss", heat smoothing in Gauss space with the exact constant, and "V", log-convexity of weighted norms on the cube; 30 December 2026, PT)

**Question.** N213: is there for p > 2 a constant c_p > 0 with ‖e^{−tN}f‖_p ≤ e^{−c_pdt}‖f‖_p for all n, d and all real f on the Hamming cube without Walsh terms of degree less than d?

## Verdict (30 December 2026): VERIFIED, both texts. The question of N213 is NOT answered: N213 stays **partial**

- **Gauss.** The analogue in Gauss space is true for every p ≥ 2 with the best constant 2/p. This is not new here: it is item (xii) of the sheet and Theorem 1.1 of `paper/heat-smoothing-gauss-space` (final; target `heat-smoothing-7W`, claim W2). The text found the theorem a second time; its author knew only the first version of that line, with 1/(p−1). So there are now two more complete readings. New is a stronger bound for large t, see "Addendum".
- **V.** New and unconditional: for q > 2 and every weight F ≥ 0 on the cube t ↦ log‖e^{−tN} : L^q → L²(F)‖ is convex. The consequence for the conjecture (Theorem B) needs a hypothesis (POS_λ) that is not proved, and that is false for fixed λ and large n according to numerical computations of the author. So V proves nothing about the conjecture; the text says so.

## Claims and checks
Audited texts: `GAUSS_constructor_A.md`, md5 444873e83ee7b5fcb810672bbffde553; `constructor_V.md`, md5 7354d26472efda7d115a691f856b3675. The blind reader had only the two statement files.

| Claim | Hostile audit (11:57–12:21 PT) | Blind reconstruction (11:57–12:36 PT), level 1 |
|---|---|---|
| **Gauss, Theorem G** / Statement 1: rate 2d/p and the bound for the quadratic form, p ≥ 2, all n, d, complex functions | VALID | PROVED; for the first step he has a sharper relation of the times, e^{2σ(t)} = 1+(2/p)(e^{2t}−1) |
| **Gauss, Theorem G′** / Statement 2: σ ↦ log N*_σ(f) is convex | VALID | PROVED |
| **Gauss, Corollary** / Statement 3: values in a Hilbert space | VALID (issue 3, cosmetic) | PROVED |
| Gauss, 2/p is best possible | VALID WITH FIXES (issues 1, 2: a passage to L^p was missing) | not in the statements |
| **V, Lemma 3** / S1, S2: four-point inequality, all pairs of flips | VALID | PROVED by another identity; equality exactly if g(x)g(x^ij) = g(x^i)g(x^j) |
| **V, Theorem A** / S3: log-convexity of ‖R_t : L^q → L²(F)‖ and of Θ_r(R_t𝖡R_t) | VALID | PROVED (both forms) |
| **V, Theorem B** / S4: under (POS_λ) the conjecture follows with a constant | VALID as a conditional theorem | PROVED as a conditional theorem |
| **V, Proposition C** / S5: without positivity log-convexity can fail | VALID, given Heilman–Ivanisvili | PROVED, given Heilman–Ivanisvili |

**Third reading (integrator).** I derived again the blind reader's proof of Theorem A (the four-point identity, the backward flow of the maximizer, the two corollaries), his contraction lemma G2 in Gauss space, and the chain of Theorem G. No gap. Checks with own programs: `code_integrator/`.

## Fixes of the hostile audit, all carried out in the files `…_v2.md` (marked [issue 1] … [issue 6])
Gauss: 1 extension from polynomials to all f in L^p(γ) · 2 sharpness: what exactly is quoted from Cortooms, and that 2/p is best possible for all d together · 3 complex Gaussian variables for complex scalars · 4 credits. V: 5 the case of equality in Lemma 3 · 6 which generators are allowed on the left in Theorem B. No theorem was changed.
The audit also proposes two small changes in item (xii) of the sheet; both are carried out there.

## Addendum (`ADDENDUM_all_times.md`)
(A) ‖e^{−tN}f‖_p ≤ (1+(2/p)(e^{2t}−1))^{−d/2}‖f‖_p for all t ≥ 0: blind reader, derived again by the integrator; on the sheet, with this note. (B) This is exact to exponential order for every t, and (C) ‖f_d‖_p ≤ (p/2)^{d/2}‖f‖_p for the lowest component: one reader (integrator); **not** on the sheet. A remark for the final paper is prepared there; it needs one more reader first.

## Does the Gauss theorem need a paper of its own?
No. It is Theorem 1.1 of `paper/heat-smoothing-gauss-space` (version 1.0, final). The proofs here use the same method. The addendum could go into a version 1.1 of that paper as one remark.

## Not checked by anybody but the author
The numerical statements on (POS_λ) in Section 6 of text V; the construction in Remark 8.1 of the Gauss text (not used). The working notes of both authors are not in this folder.

## Open
The conjecture on the cube for p > 2. For V: a condition that is true for tail functions and can replace (POS_λ).

## Credits
Method of the Gauss text: Berndtsson; Berndtsson and Păun; Hörmander (as on the sheet, item (xii)). Upper bound 2/p for the constant: Cortooms (preprint, Theorem 5). One variable and analytic polynomials: Eskenazis and Ivanisvili. d = 1: Heilman, Mossel and Oleszkiewicz. False for p < 2: Heilman and Ivanisvili. For 𝖡 = |φ⟩⟨φ| with φ ≥ 0 Theorem A says that log‖e^{−tN}φ‖_s is convex in t for 1 < s < 2; for the Gaussian measure this is a theorem of Wu and Yu (preprint, see item (x) of the sheet). Theorem A for general weights and Lemma 3: no earlier source found (short searches of the hostile auditor and of the integrator).

## Files
| File | md5 | |
|---|---|---|
| `GAUSS_constructor_A.md` | 444873e83ee7b5fcb810672bbffde553 | audited version |
| `GAUSS_constructor_A_v2.md` | 3cb891854b20e6ac93dc5ef50ad3f17e | with the fixes 1 to 4 |
| `constructor_V.md` | 7354d26472efda7d115a691f856b3675 | audited version |
| `constructor_V_v2.md` | 76ac9114b96bfb34ecba56de7edd115f | with the fixes 5, 6 |
| `ADDENDUM_all_times.md` | ebba8aabc463ab10eda21c857101eeb3 | integrator |
| `audit_hostile_VG.md` | c3bd1bbb96ab840b21c9e23723b138a3 | joint report on both texts |
| `blind_reconstruction_VG.md` | d28c2cb7e2e00fcb374d73c0d460cc45 | joint report on both texts |
| `blind_statements_GAUSS.md` | e8a3a4dafbf18e9f3f1565d9677c8fd0 | input of the blind reader |
| `blind_statements_V.md` | 93c3fb5d0be5407afb008a991acb0834 | input of the blind reader |
| `code_V/`, `code_GAUSS/` | – | programs of the authors that the texts name (the first line of `chk4.py` was added) |
| `code_audit_VG/` | – | programs of the hostile auditor with outputs |
| `code_integrator/` | – | checks of the integrator with outputs |

No proof uses a program. All checks were made by automated readers, not by human referees.

## Recorded
30 December 2026, 14:47 PT. This folder (texts V and Gauss) was published in commit 6de8abee7 (14:38 PT). Entered: `problems.yaml` (N213), `catalog/openness/G_prob_comb.md` (P125-Q2), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N213 stays **partial**; no count changed.
