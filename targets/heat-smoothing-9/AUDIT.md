Curated by Paata Ivanisvili

# AUDIT — target `heat-smoothing-9` (N213; texts D1, SC and STAR; 30 December 2026, PT)

**Overview.** Three texts on the open case of N213, the cube for p > 2. All three are VERIFIED. **The question of N213 is NOT answered: N213 stays partial.**
| Part | Result in one line | Sheet |
|---|---|---|
| D1 | functions with mean zero: an L^p inequality with the exact constant, every p ≥ 2, every finite reversible Markov chain | item (xiv) |
| SC | level d: the linear rate up to the factor log(2‖f‖_∞/‖f‖_p), uniformly in p; the rate d/p for p ≥ d; reduction to functions with small influences | item (xvi) |
| STAR | the inequality Σ_j‖E_jf‖_p^p ≤ (n−cd)‖f‖_p^p: equivalent to the conjecture; true for homogeneous f; true in integrated form for a fixed proportion of averaged coordinates; one road is closed | item (xiv) |

# Part D1 (an L^p inequality with the exact constant for functions with mean zero, every p ≥ 2, every finite reversible Markov chain)

**Question.** N213: is there for p > 2 a constant c_p > 0 with ‖e^{−tN}f‖_p ≤ e^{−c_pdt}‖f‖_p for all n, d and all real f on the Hamming cube without Walsh terms of degree less than d? The text is about d = 1, where the answer is known (Heilman, Mossel, Oleszkiewicz).

## Verdict on D1 (30 December 2026): VERIFIED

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
- For p > 2 the conjecture is equivalent to Σ_j‖E_jf‖_p^p ≤ (n−cd)‖f‖_p^p for all tail functions f of level d, with some c = c(p) > 0: hostile auditor (his Section 5), derived again by the integrator; not proved by the blind reader of D1. **Since the package of the texts SC and STAR (30 December, afternoon) this statement has both checks**, see part STAR.
- (SC) implies this inequality with c = 1, and (SC) is true for d = 1: both follow from displayed lines in both reports (Lemma 1 with κ, summed over the edges; the last display in Section 3 of the blind report). The remark itself is by the integrator; the author of the text has it in his log, too.

## Limits
- For biased bits the inequality for the E_j is false (hostile audit, D4, exact example with p = 4, n = 2; repeated by the integrator). The theorem for chains is not affected.
- For d ≥ 2 the exact inequality Σ_j‖E_jf‖_p^p ≤ (n−d)‖f‖_p^p is open, and so is (SC).

## Credits
S. Heilman, E. Mossel, K. Oleszkiewicz (Trans. Amer. Math. Soc. 369 (2017)): the case d = 1 of the conjecture, also for general Markov semigroups with a spectral gap (Theorems 1.2, 1.17, 1.18), and the scheme of the proof (Lemmas 2.3, 2.4). For 1 < p ≤ 2 and f ≥ 0 a related tensorization is due to R. Latała and K. Oleszkiewicz (Lecture Notes in Math. 1745 (2000), 147–168), see S. Boucheron, O. Bousquet, G. Lugosi, P. Massart, Ann. Probab. 33 (2005), 514–560. No source for the exact constant for p > 2 was found (short searches of the hostile auditor and of the integrator).

# Part SC (level d: the rate up to the logarithm of the flatness)
Audited text: `constructor_SC.md`, md5 6e9fa00818a9e5328e6eefc2397b1562. The blind reader had only `blind_statements_SC.md`. Notation: R = |f|^{p/2−1}f, r = |R|, k_p(f) = ⟨NR,R⟩/‖R‖_2², T_d = functions without terms of degree less than d; k_p(f) ≥ cd on T_d for some c = c_p > 0 is equivalent to the conjecture for p.

| Claim | Hostile audit (14:43–14:57 PT) | Blind reconstruction (14:48–15:00 PT), level 1 |
|---|---|---|
| Section 1 / S1: sharp two-point inequality, and Σ_j(‖f‖_p^p−‖E_jf‖_p^p) ≥ ⟨NR,R⟩+(1−2/p)⟨Nr,r⟩ | VALID, the constant 1−2/p is best possible | PROVED |
| **Theorem 2** / S2: d ≤ C k_p(f) log(2‖f‖_∞/‖f‖_p) in every finite product space, C absolute | VALID (C = 28800) | PROVED, C = 1600, by a shorter proof |
| **Corollary 3** / S3: on the cube the same with the norm of order max(p, Ck) in place of ‖f‖_∞, and k_p(f) ≥ c·min(p,d) | VALID; first inequality with the norm of order Ck: VALID WITH FIXES | PROVED (c = 1/3200) |
| **Section 4** / S4: decision tree, reduction to small influences | VALID WITH FIXES (depth for odd d; last sentence) | PROVED in a precise form: leaves with small influences and energy ≤ 8k carry at least a quarter of E\|f\|^p |

**Third reading (integrator).** I derived Theorem 2, Corollary 3 and Section 4 again, in both forms. No gap. The sheet follows the proof of the blind reader.
**Fixes** (hostile audit, issues 1 to 8), all carried out in `constructor_SC_v2.md`: 1, 2 the two sentences after Theorem 2: a bound for f itself, not for the decay at all times; which functions are flat · 3 the case Ck < p · 4 why k ≥ 1/2 · 5 what Corollary 3 says for p ≥ d, comparison with Cortooms · 6 depth ⌈d/2⌉ · 7 the reduction as a precise statement · 8 cosmetic.
**What is known.** For a fixed p Theorem 2 is known in substance: Hölder's inequality as in Proposition 1.8 of Domelevo, Durcik, Fragkiadaki, Klein, Oliveira e Silva, Slavíková and Wróbel, with a perturbation argument (hostile audit, 3.1). New is that C does not depend on p. Cortooms (preprint, formula (3)) has k_p(f) ≥ d/(1024(1+⌊log₂d⌋)²) for all p ≥ 2; Corollary 3 removes the logarithms if p ≥ d. The hypercontractive inequality is Bonami's.

# Part STAR (averages over single coordinates)
Audited text: `STAR_constructor_A.md`, md5 e10d0c4a92d0cc9ebb31970420da4324 (joint hostile report with SC). The blind reader had only `blind_statements_STAR.md`. (★_c): Σ_j‖E_jf‖^p ≤ (n−cd)‖f‖^p on T_d(n); this is (AV) on the sheet. F_f(σ) = mean of ‖E_Af‖^p over random sets A of density σ.

| Claim | Hostile audit (14:43–14:57 PT) | Blind reconstruction (14:46–14:49 PT), level 1 |
|---|---|---|
| **Theorems 1, 2** / S1 to S3: E⟨f*,Nf⟩ ≤ Σ_j(‖f‖^p−‖E_jf‖^p) ≤ pE⟨f*,Nf⟩; (★_c) implies heat smoothing; **(★_1) for homogeneous f** | VALID | PROVED |
| **(★_c) for some c > 0 is equivalent to the conjecture for p** | stated (issue 12) | PROVED (his Section 5, "By-product of S1") |
| **Theorem 3(a), (b)** / S4, S5: (★_c) means F_f(σ) ≤ (1−σ)^{cd}‖f‖^p; a constant factor can be removed | VALID | PROVED |
| **Theorem 3(c)** / S6: interpolation of the tail spaces would give (★_c) | implication VALID, but **EMPTY**: the hypothesis is false for all 2 < p < q ≤ ∞ | PROVED as an implication; hypothesis not discussed |
| **Theorem 4** / S7: F_f(σ) ≤ e^{−γd}‖f‖^p, γ = γ(p,σ) > 0 | VALID; explicit γ = σ²/3 in a supplement | PROVED, with another explicit γ |
| **Theorem 5** / S8: n = 2, d = 1 | VALID (contained in D1) | PROVED |

**Fixes** (issues 9 to 13), all carried out in `STAR_constructor_A_v2.md`: 9 Theorem 3(c) is presented as a closed road, with the proof that its hypothesis fails · 10, 11 improvements of Theorems 1 and 4 · 12 the equivalence is stated · 13 cosmetic.
**Supplements of the hostile auditor** (his Sections 3.4 to 3.6; Section 6 of version 2): the hypothesis of 3(c) is never satisfied; F_f(σ) ≤ e^{−dσ²/3}‖f‖^p; the factor p/2 in Theorem 1 for p ≥ 3; the dual form Σ_j‖D_jg‖^p ≤ k‖g‖^p for deg g ≤ k. He asked for a second reader. **I derived all four again, line by line, with a numerical check. So they have two readers; the blind reader did not have them.**

# All parts

## Files
| File | md5 | |
|---|---|---|
| `constructor_D1.md` | e9ad511940adb171c12569ae18d4e840 | D1, audited version |
| `constructor_D1_v2.md` | 35cc12da9f9abd3bb5913b1180449a7d | D1 with the fixes F1 to F4 |
| `constructor_SC.md` | 6e9fa00818a9e5328e6eefc2397b1562 | SC, audited version |
| `constructor_SC_v2.md` | ed3a053b2f9dc8aa4d44f69bdb86c82a | SC with the fixes 1 to 8 |
| `STAR_constructor_A.md` | e10d0c4a92d0cc9ebb31970420da4324 | STAR, audited version |
| `STAR_constructor_A_v2.md` | cfbd38359d4c51d1fd91f943ee6b79c3 | STAR with the fixes 9 to 13 and the supplements |
| `audit_hostile_D1.md` | 088e12a83ad0848608240c6f1c3697c9 | hostile audit of D1 |
| `audit_hostile_SC_STAR.md` | 02d2bc2f674679bda3ba5840b17da273 | hostile audit of SC and STAR |
| `blind_reconstruction_D1.md` | eef31769d9357ab45ab261ee098549ed | blind reconstruction of D1 |
| `blind_reconstruction_SC.md` | 8acc388c9c2e8e083c7ed97a03a64750 | blind reconstruction of SC |
| `blind_reconstruction_STAR.md` | f709b4aeebbcaf1927f2a5621bef2345 | blind reconstruction of STAR |
| `blind_statements_D1.md` | 62180f159fc8797dbf90fd0200ef4fdd | input of the blind reader of D1 |
| `blind_statements_SC.md` | ed6bb6f67a82b04e1514f771f625aa75 | input of the blind reader of SC |
| `blind_statements_STAR.md` | a5414158cb1ba1e12d44154eb41f2b86 | input of the blind reader of STAR |
| `code_D1/` | – | program of the author |
| `code_audit_D1/`, `code_blind_D1/`, `code_audit_SC_STAR/` | – | programs of the readers |
| `code_integrator/` | – | checks of the integrator with outputs |

No proof uses a program. All checks were made by automated readers, not by human referees. Not used and not checked: newer theorems that the author of SC added to his working file after the audited version (a two-sided form of Theorem 2, a stability form of the conjecture, functions on decision trees).

## Recorded
Text D1: 30 December 2026, 14:47 PT. This folder (text D1) was published in commit 6de8abee7 (14:38 PT). Entered: `problems.yaml` (N213), `catalog/openness/G_prob_comb.md` (P125-Q2), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N213 stays **partial**; no count changed.

Texts SC and STAR: 30 December 2026, 15:55 PT. Published at 15:50 PT in commit 0ba36fc9c. Entered: `problems.yaml` (N213), `catalog/openness/G_prob_comb.md` (P125-Q2), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N213 stays **partial**; no count changed.
