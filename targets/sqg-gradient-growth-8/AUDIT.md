Curated by Paata Ivanisvili

# AUDIT: targets/sqg-gradient-growth-8 (N165, exponents above 1 for the growth of the gradient)

Written by the integrator, 30 December 2026, 09:35 PT. All checks were made by automated readers, not by human referees.

**Result.** No new bound for G(M). N165 stays partial. The theorems say what an exponent above 1 needs, and how much of it can be reached now. Every theorem on the sheet has passed a hostile audit and a blind reconstruction.

| file | md5 |
|---|---|
| constructor_A_audited.md (the text that was audited, 30 December 2026) | f226658b5e009fdebc74d8afaa5f9169 |
| constructor_A.md (the same text with the fixes; every change is marked) | 9c38020e5b10390d552993d9234208f3 |
| audit_hostile_A.md (07:12 to 07:31 PT) | 3ecf7a17a049ea0b85d8b3204666a763 |
| blind_statements_A.md (what the blind reader got at level 1) | 29a447b6df4a168f81d9c909015ec6fa |
| blind_hints_A.md (level 2 input for Statement 9, read at 08:20 PT) | 3ecdb0076e83dedc6d044951b0de27bb |
| blind_reconstruction_A.md (07:14 to 09:07 PT) | 46f8169d76c485feead20e4e917274bc |
| uses_sqg-gradient-growth-6_constructor_A.md (earlier text; the proof of Theorem H quotes four places of it) | c54e880b03b508863e4862a1c605e944 |

## Verdicts

Level 1: the reader knew the statements only. Level 2: he also knew definitions, the set-up of the proof and the statements of the main lemmas, but no proofs.

| claim in constructor_A.md | on the sheet N165 | hostile audit | blind reconstruction |
|---|---|---|---|
| Theorem D and its Corollary | Theorem C with its consequence | VALID | Statements 1, 2: PROVED, level 1 |
| Theorem D′ (small content) | last part of the consequence | VALID | Statement 11: PROVED, level 1 |
| Theorem B (single fronts) | Theorem D | VALID (credit F6) | Statement 3: PROVED, level 1, with log M in place of log(kM) |
| Theorem E | mechanism of Theorem E | VALID | Statement 5: PROVED, level 1 |
| Corollary E1 | – | VALID | Statement 6: PROVED, level 1 |
| Theorem E′ | – | VALID | Statement 7: PROVED, level 1 |
| Theorem E2 | – | VALID, with a longer time interval (F2) | Statement 8: PROVED, level 1; the longer interval in part IV.2 of the report |
| **Theorem H** (compression M^β, β < 2/3) | **Theorem E** | **VALID WITH FIXES** (F1: the statement must name the direction) | **Statement 9′ (the corrected form): PROVED, level 2**, from Lemmas 7.1 and 7.2 |
| Theorem A (reduced system) | – | VALID | Statement 4: PROVED, level 1, for the parts that were asked (see below) |
| Theorem S (steady collision states) | one sentence | VALID | Statement 10: (a), (b) PROVED, level 1; (c) PROVED after a correction of the statement |
| Propositions 1, F, I, Lemma J, formula (4.3), growth bound 0.118a | – | VALID | not asked |
| Section 4 otherwise | – | heuristic, not judged | – |

## Theorem H: who proved what

1. *The statement.* As printed in the audited text it allowed every unit vector e. Then it follows in two lines from the known lower bound for the gradient (Theorem A of the sheet), even with every β < 1: in a thin front the velocity along the front changes quickly across it, and this shear gives a large value of −e·∂_eu for e at 45° to the front. The corrected statement (hostile auditor, F1) speaks about the normal of a level line and has two cases (A) and (B). The blind reader proved this corrected form.
2. *The proof in constructor_A.md* was checked line by line by the hostile auditor, together with the four places of the earlier text that it quotes: Lemmas 7.1, 7.2, 7.4 and formula (7.6), and their version on the torus. All correct. It is in this folder as `uses_sqg-gradient-growth-6_constructor_A.md` (md5 c54e880b03b508863e4862a1c605e944); only the four places named here are checked, the rest of it is not.
3. *The blind reader* could not do this theorem at level 1; there he proved two reductions only. Then he got the level 2 input: the flow with walls, the datum, the splitting of the solution, the scales, the statements of two key lemmas, and Lemmas 7.1, 7.2, 7.4 and (7.6). He proved both key lemmas, the way of the layer to the wall and the end of the proof himself. He did not use Lemma 7.4 and (7.6). He used Lemmas 7.1 (the steady flow and its properties) and 7.2 (coercivity of the quadratic form, with corollary and decay) as given facts.
4. *Lemmas 7.1 and 7.2* therefore rest on the constructor, his helper, the hostile auditor and the integrator, who read both proofs line by line on 30 December 2026: no gap. There is no independent proof of them.
5. *Quoted by the blind reader without proof:* standard regularity theory for the critical equation at the scale κ^7, named (REG) in his report.

## Are the published statements exactly the proved forms?

The integrator compared every statement of the blind report with constructor_A.md and with the sheet.

| Statement | difference that was found | what was done |
|---|---|---|
| 1, 5, 6, 7, 11 | none | – |
| 2 | the solutions must have the same period in both variables (only then does the scaling lead to 𝕋²) | added in the Corollary [blind 2] and on the sheet |
| 3 | log M is proved, the text had log(kM) | log M in both places [blind 3]; the proof in the text gives it, too |
| 4 | asked and proved: the closure (i); the times of breakdown for V = V(t) and V = λy; the statements on the width for V = V(t). Not asked: the third breakdown time in (ii), the general inequality in (iii) | noted here; not on the sheet |
| 8 | asked with an interval ≥ h₀/b; the text has ≥ 200Λ₀ρ/b (F2) | proved in part IV.2; the second bound in Theorem E2 (for u₁(x,0,t), x ≤ ρ) was not asked |
| 9′ | (B) did not connect ρ with the rate; so "a long time" did not follow from the statement alone, only from both proofs | (B) has now a ≥ 0.01κ^ε/ρ [blind 9]; Theorem E of the sheet names the rate r and the time c·r^(−1)·log M |
| 10 (a) | F(ψ) = 1 on {x,y > K} and the scaling to other heights were not asked; the first one is in his proof | noted here |
| 10 (c) | false for g ≠ 0 that live on {V = 0} | corrected [blind 10]; the sheet says "of finite energy" |

## Fixes of the hostile audit, and where they are

| fix | content | constructor_A.md | sheet |
|---|---|---|---|
| F1 | Theorem H names the direction e and the kind of the point; remark on the shear | status (3), Claims, Ledger, Section 3d | Theorem E |
| F2 | Theorem E2: time interval ≥ 200Λ₀ρ/b in place of h₀/b | Claims, Section 3c′ (statement, last lines of the proof), end of 3d | the time c·r^(−1)·log M in Theorem E |
| F3 | the loss is exp(C(log log(R₀/h₀))²), not a power of the logarithm | status (3) | no number is given |
| F4 | "compression of level lines" in place of "strain"; the old sentence of the sheet on ‖∇u‖_∞ was true but empty | status (3), Section 3d | remark on the exponent 1 after Theorem A; third open question |
| F5 | definition of χ₁ | Section 3d, Step 3 | – |
| F6 | credit: N. Ju, J. Differential Equations 226 (2006), 54–79, Theorem 3.2 | Section 5 | after Theorem D |
| C1 to C5, C8 | small corrections | Sections 3d (Steps 1, 3, 4, 5) and Claims | – |
| C6 | Proposition I if F has flat pieces | before Lemma J | – |
| C7 | "smooth periodic solutions"; hypotheses of Theorem D′ | – | consequence of Theorem C |

Better constants of the blind reader (Statement 5: 9b/(4π) in place of 3b/(4π); Statement 7: 0.48b in place of 0.01b) are not used.

## What the integrator did

He read the audited text, both reports, both proofs of Theorems B and D, and Lemmas 7.1 and 7.2 with corollary and decay (line by line). He applied the fixes, compared the statements (table above), and checked again: the formula behind the remark on the shear (the symbols of ∇Θ and of the symmetric part of ∇u), the length of the interval in F2, the numbers in case (B) of Theorem H, and Theorem B with log M. He read the level 2 proof of Statement 9′ once, for its statement and its structure; this was not a check line by line. He did not check Section 4 or the numerical programs.

**Not in this package:** the stronger form of Theorem H for every β < 1 ("H+"). Its checks were not complete when this file was written. *(Added on 30 December 2026, 11:23 PT: both checks are complete, see `AUDIT_Hplus.md`; Theorem E of the sheet now has this form.)* The program `t_moving_reference.py`, which belongs to it, is left out here.

## Recorded

30 December 2026, 09:45 PT. Published in commit 58a752daf (09:37 PT). Entered: `problems.yaml` (N165; its target stays `sqg-gradient-growth-7`, because the bound for G comes from there), `catalog/openness/F_operators_pde.md` (P039-Q2), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`, and dated notes in `paper/sqg-gradient-growth-2` (Remark 8.1) and `targets/sqg-gradient-growth-7/INTEGRATION.md`. N165 stays **partial**, literature status PARTIALLY SOLVED; no count changed.

Theorem H for every β < 1 (`AUDIT_Hplus.md`): published in commit 62cf844aa (11:37 PT), entered at 11:41 PT in `problems.yaml` (N165, one passage), `catalog/openness/F_operators_pde.md` (P039-Q2), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. No new bound for G; no label and no count changed.
