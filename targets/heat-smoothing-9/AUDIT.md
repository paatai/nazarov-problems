Curated by Paata Ivanisvili

# AUDIT — target `heat-smoothing-9` (N213, text D1: an L^p inequality with the exact constant for functions with mean zero, every p ≥ 2, every finite reversible Markov chain; 30 December 2026, PT)

**Question.** N213: is there for p > 2 a constant c_p > 0 with ‖e^{−tN}f‖_p ≤ e^{−c_pdt}‖f‖_p for all n, d and all real f on the Hamming cube without Walsh terms of degree less than d? The text is about d = 1, where the answer is known (Heilman, Mossel, Oleszkiewicz).

## Verdict (30 December 2026): VERIFIED. The question of N213 is NOT answered: N213 stays **partial**

What it gives: for a stationary reversible Markov chain with spectral gap g and E f = 0 we have E|(f(X_0)+f(X_1))/2|^p ≤ (1−g/2)E|f(X_0)|^p for every p ≥ 2. For p = 2 this is the definition of g; so the gap in L² gives the same constant in L^p. On the cube: Σ_j‖E_jf‖_p^p ≤ (n−1)‖f‖_p^p and E|f(εx)|^p ≤ ρE|f|^p, with equality for f = x_1. New is the exact constant, not the fact that such an inequality holds with some constant. The decay rate of the semigroup for d = 1 is not improved.
Consequence for item (xiii) of the sheet: the open inequality (SC) is true for d = 1.

## Claims and checks
Audited text: `constructor_D1.md`, md5 e9ad511940adb171c12569ae18d4e840. The blind reader had only `blind_statements_D1.md` (S3 to S5).

| Claim | Hostile audit (12:26–12:46 PT) | Blind reconstruction (12:26–12:40 PT), level 1 |
|---|---|---|
| **Theorem 1** / S3: E\|f\|^p ≤ ΣK(x,y)G_p(f(x),f(y)) for finite Ω, E f = 0, values in a Hilbert space | VALID | PROVED, with the additional term κ(1−κ)Var(\|f\|^{p/2}), κ = 1−2/p |
| **Corollary** / S4: Σ_j‖E_jf‖_p^p ≤ (n−1)‖f‖_p^p | VALID | PROVED; for p > 2 equality only for f = vx_j |
| **Corollary** / S5: E\|f(εx)\|^p ≤ ρE\|f\|^p | VALID | PROVED |
| Lemma 1 (two-point inequality) | VALID; true with κ in place of κ², and κ is optimal | PROVED with κ |
| Lemma 2 (\|E F(f)\|² ≤ κ²Var\|f\|^{p/2} if E f = 0) | VALID, κ² is optimal | PROVED, κ² is optimal |
| "every reversible chain with a spectral gap" | VALID WITH FIXES (F1): right for finite chains | finite Ω only (remark: E\|f\|^p < ∞ is enough if the hypothesis holds for all h in L²) |
| Section 3: reduction for general d to a condition (KEY_d) | VALID WITH FIXES (F2): the reduction is right, the condition with κ² and the exact d is false for d = 3 | not in the statements |

**Third reading (integrator).** I derived all proofs again, in the form of the blind reader (shorter for Lemma 2). No gap. Own programs: `code_integrator/check_D1.py` (the theorem, (SC) for d = 1, the counterexample to (KEY_3), biased bits).

## Fixes, all carried out in `constructor_D1_v2.md` (marked [F1] … [F4])
F1 infinite chains: the hypothesis (P) must hold for all bounded functions, not only on the domain of the form · F2 Lemma 1 with the optimal constant κ (new Lemma 1′); Section 3 rewritten: the condition with κ² is replaced by the inequality that is called (SC) on the sheet · F3 definitions, a fixed unit vector where X = 0; the program `chkD1.py` is unchanged, its last branch says nothing · F4 credit to Heilman, Mossel and Oleszkiewicz. The proofs of Lemmas 1, 2 and Theorem 1 were not changed.

## Statements on the sheet with fewer readers (each is marked there)
- For p > 2 the conjecture is equivalent to Σ_j‖E_jf‖_p^p ≤ (n−cd)‖f‖_p^p for all tail functions f of level d, with some c = c(p) > 0: hostile auditor (his Section 5), derived again by the integrator; not proved by the blind reader. Two later texts of this project treat this inequality in detail; they are not part of this target.
- (SC) implies this inequality with c = 1, and (SC) is true for d = 1: both follow from displayed lines in both reports (Lemma 1 with κ, summed over the edges; the last display in Section 3 of the blind report). The remark itself is by the integrator; the author of the text has it in his log, too.

## Limits
- For biased bits the inequality for the E_j is false (hostile audit, D4, exact example with p = 4, n = 2; repeated by the integrator). The theorem for chains is not affected.
- For d ≥ 2 the exact inequality Σ_j‖E_jf‖_p^p ≤ (n−d)‖f‖_p^p is open, and so is (SC).

## Credits
S. Heilman, E. Mossel, K. Oleszkiewicz (Trans. Amer. Math. Soc. 369 (2017)): the case d = 1 of the conjecture, also for general Markov semigroups with a spectral gap (Theorems 1.2, 1.17, 1.18), and the scheme of the proof (Lemmas 2.3, 2.4). For 1 < p ≤ 2 and f ≥ 0 a related tensorization is due to R. Latała and K. Oleszkiewicz (Lecture Notes in Math. 1745 (2000), 147–168), see S. Boucheron, O. Bousquet, G. Lugosi, P. Massart, Ann. Probab. 33 (2005), 514–560. No source for the exact constant for p > 2 was found (short searches of the hostile auditor and of the integrator).

## Files
| File | md5 | |
|---|---|---|
| `constructor_D1.md` | e9ad511940adb171c12569ae18d4e840 | audited version |
| `constructor_D1_v2.md` | 35cc12da9f9abd3bb5913b1180449a7d | with the fixes F1 to F4 |
| `audit_hostile_D1.md` | 088e12a83ad0848608240c6f1c3697c9 | hostile audit |
| `blind_reconstruction_D1.md` | eef31769d9357ab45ab261ee098549ed | blind reconstruction |
| `blind_statements_D1.md` | 62180f159fc8797dbf90fd0200ef4fdd | input of the blind reader |
| `code_D1/` | – | program of the author |
| `code_audit_D1/`, `code_blind_D1/` | – | programs of the two readers |
| `code_integrator/` | – | check of the integrator with output |

No proof uses a program. All checks were made by automated readers, not by human referees.

## Recorded
30 December 2026, 14:47 PT. This folder (text D1) was published in commit 6de8abee7 (14:38 PT). Entered: `problems.yaml` (N213), `catalog/openness/G_prob_comb.md` (P125-Q2), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N213 stays **partial**; no count changed.
