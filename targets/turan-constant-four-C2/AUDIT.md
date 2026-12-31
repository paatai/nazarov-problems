Curated by Paata Ivanisvili

# N129, the constant 4 in the lemma of Turán for measurable sets, line C2 (conditions on the set): record of the checks

Target: sup_I|p| ≤ (4|I|/|E|)^{n−1} e^{o(n)} sup_E|p| for all sums p of n exponentials with real frequencies and all measurable E ⊂ I. This is called (T4). The target proves it for sets that are dense on many scales, without a condition on the frequencies. **The question for all lists and sets stays open.** Label of N129: partial.

| File | md5 | Time (30 December 2026, PT) |
|---|---|---|
| `constructor_C2.md` (audited text) | 9abe8be75f7151be84743677c29c901d | frozen 02:35 |
| `blind_statements_C2.md` | b7a331c9d999c2d485c246d8c7f82306 | 02:35 |
| `audit_hostile_C2.md` | c4932ad3977a86e8f782d5875292b8cd | 02:38–03:10 |
| `blind_reconstruction_C2.md` | 988a27bff52607e1f166b27b8c942cef | 02:53–04:03 |

## Claims and verdicts

| Claim | Hostile audit | Blind reconstruction |
|---|---|---|
| Theorem H: \|E∩J\| ≥ δ\|J\| for all J with \|J\| ≥ r(δ,b)\|I\| implies the bound e^{b(n−1)}, for b > max(C_0, (log 2)/δ), C_0 = 1.278… | VALID | PROVED, level 1 |
| Corollary H1: \|E\| ≥ δ_1\|I\| implies the constant 3.6 | VALID, **not new** | PROVED, level 1 |
| Corollary H2: relative density 0.55 on all scales ≥ r_2\|I\| implies (T4) without a factor | VALID | PROVED, level 1 |
| Theorem L: one-sided comparison with polynomials on the same set, with a weight | VALID, constant 2 | PROVED, level 1, constant √2 |
| Theorem L2: at most two intervals, \|E\| ≥ ¾\|I\| | VALID, factor Cn⁴; short proof without a computer | PROVED, level 1, factor n² |
| Lemmas 6.1, 7.1 | VALID | PROVED, level 1 |
| Proposition 8.1, Corollary 8.2: a large spread is not the difficulty for finite unions of intervals | VALID | PROVED, level 1 |

No error was found in the statements.

## Fixes and where they are carried out

`constructor_C2.md` is not changed. The fixes are in the paper `paper/turan-constant-four-sets` (called "paper").

| Issue of the hostile audit | Carried out |
|---|---|
| 1. Corollary H1 is contained in `paper/small-exceptional-sets`, Theorem 1.1 | H1 is not in the paper and not on the sheet; paper, Section 1.4 |
| 2. Remark (3) of Section 1 cites a formula (3.6) that does not exist | the remark is replaced by Lemma 2.3(b) of the paper, which holds for all δ |
| 3. Credit: the function F is from the third report of constructor B; removal of one of two farthest frequencies with geometric means: Friedland, arXiv:2606.24823 | paper, Section 1.4; the first part here |
| 4. Meaning of o(m') in Corollary 8.2 | paper, Corollary 5.3: explicit numbers ω(m) |
| 5. Division of E into intervals in Proposition 8.1 | paper, proof of Proposition 5.2 |
| 6. The input (U) follows from the theorem of Nazarov | paper, (2.1): only the theorem of Nazarov is used |
| 7. Part (ii) of `checkH.py` prints rounding errors (21.3887, 6.6859) | the program is kept as a record; **these two numbers are wrong** |
| 8. The gaps of E must have length ≤ (1−δ)r\|I\| | paper, Section 1.3(a) |
| 9. Comment (2) of Section 4 has no proof | replaced by the proof of Theorem 1.1 in the paper |

Correction in the hostile report itself (made by the same auditor in `../turan-constant-four-P/audit_hostile_P.md`, Section 8): in its Section 4 "4715 random cases" must be "7068 random cases" (an index error in `test_theoremL.py`, corrected program).

## What the paper adds

1. C_0 is not necessary (hostile report, Section 8; read and written again by the integrator; the constructor has the same statement in a later text).
2. **Lemma 2.3(b) of the paper, found by the integrator:** for a large spread the mean cost of one step is at most β(δ) + η with β(δ) = (1/δ)∫_0^δ log(1/sin(πv/2)) dv ≤ log(2/δ), in place of (log 2)/δ. This is exact for one step, and in all steps at the same time for p = (1 − e^(iSt))^(n−1) (both paper audits). So Theorem H holds for all b > β(δ), and (T4) holds without a factor if the relative density of E on all long intervals is at least θ|E|/|I|, θ > ½ fixed.
3. **Theorem 1.3 of the paper** (idea: `../turan-constant-four-P/audit_hostile_P.md`, Section 6, item 6): the constant is at most A > 2 for all measurable sets if no interval of length K(A)n/|I| contains more than θ(A)n frequencies.

Points 2 and 3 had one proof and one reader (the integrator) when this part was written. `code_integration/check_step.py` tests point 2; no violation. **Since 06:23 PT two independent paper auditors have derived both again: VALID.** They corrected one remark of the paper (Remark 5.1) and one sentence on the sheet: the number r in the statement on dense sets may depend on the constant A > 2/θ. **30 December 2026, 07:37 PT:** both audits are merged, and the paper is final (version 1.1). Theorem 1.3 has now the geometric mean of |p| over E on the right side.

# Second text of the constructor (C2b): record of the checks

One removal step for the canonical measure at a cost below log(4/δ) for all ratios δ = |E|/|I|, small gaps without a factor, mixtures of different kinds of lists, sets of almost full measure. **The inequality for all lists is not proved.**

| File | md5 | Time (30 December 2026, PT) |
|---|---|---|
| `constructor_C2b.md` (audited text; its author calls it `constructor_C2.md`) | 190745438e52d6ad7b6adfbbe12f53a5 | frozen 04:38 |
| `statements_C2b.md`, `blind_statements_C2b.md` | fc88ce474691470869ccbf41c0ddef46, c1c7e6ea4dd31297e114a760b72bf4df | 04:37 |
| `audit_hostile_C2b.md` | 7f944f13e5c6420db8959641445200b7 | 04:52–05:17 |
| `blind_reconstruction_C2b.md` | 1bdffe2301e8668743d4ce9ee1845070 | 04:52–05:49 |

| Claim | Hostile audit | Blind reconstruction |
|---|---|---|
| Theorem H⁺, Corollaries A1, A2 (Section A) | VALID | not in the statements; contained in `paper/turan-constant-four-sets`, Theorem 1.1 |
| Proposition B: a removal step costs at most log(4/δ) − 0.23 + η if S ≥ K(η)m, for all E | VALID | PROVED, level 1, K(η) = Cη^{−6} |
| Theorem C, Corollary C′: gaps ≤ 0.65/\|I\|, no factor | VALID | PROVED, level 1 |
| Theorem E (mixtures) | VALID | PROVED, level 1, factor e^{8εn} |
| Theorem E, last statement (gain e^{−θn/10}) | VALID WITH FIX 1 | not in the statements |
| Corollary E1: well spread lists, constant smaller than 4, all E | VALID WITH FIX 1, factor e^{−0.04(n−1)} | PROVED, level 1, factor e^{−0.1(n−1)} |
| Corollary E2: all vague limits purely atomic | VALID | **not in the statements: one independent reader** |
| Theorem F (missing frequencies at a fixed ratio) | VALID | PROVED, level 1 |
| Theorem G: \|I∖E\| = ε\|I\| | VALID, factor n⁴ | PROVED, level 1, n·exp{6(n−1)√ε + 7.5εS\|I\|} for ε ≤ 1/30 |
| Lemma H (near-optimal triples) | VALID WITH FIX 3 | not in the statements; not used |

## Fixes for the second text and where they are carried out

`constructor_C2b.md` is not changed.

| Issue | Carried out |
|---|---|
| Hostile 1. In a removal step the block B_j can lose many elements at once, so "J ≥ θn − 1" is false | new text in the hostile report, Fix 1 (the lost elements gain log 4 each). The blind proof counts with the exact lists and does not need it. The last statement of Theorem E is not on the sheet |
| Hostile 2. Overlap with the sheet N234: Corollary A1 and the last sentence of Theorem G follow from it; new is the rate in G | sheet N129, Section 3.2, text after the first theorem. Proposal for one sentence on N234: `INTEGRATION.md` of the package, part (c) |
| Hostile 3. Lemma H, choice of b | not used |
| Hostile 4. Proposition B, Step 0: approximate with the same extreme frequencies | here |
| Hostile 5. Example (1): gaps ≥ 2K/\|I\| in place of K/\|I\| | the sheet has another example, with gaps ≥ ω_n/\|I\|, ω_n → ∞; proof below |
| Hostile 6. Source of (0.1) | short proof in the hostile report, point (a); another one in the blind report on Z, Section 1.1 |
| **Blind: (Q6) does not say where c lies** | (Q6) is Proposition 3.2 of `paper/turan-constant-four-lists`. There all frequencies of q lie in [−S/2, S/2]. **So c is the midpoint between the smallest and the largest frequency of q.** For other c, far from the frequencies, (Q6) would be useless. The constructor's proof of Lemma D1 uses this c. The blind reader proves his own version (4.1) without c |

*The example on the sheet.* Let Λ be the union of n/2 frequencies in an interval of length o(n/|I|) (the cluster) and n/2 frequencies whose gaps are at least ω_n/|I|, ω_n → ∞. Let |B| ≥ εn, and let j be the number of elements of B that are not in the cluster. If j ≥ κ₀n, then the spread of B is at least (κ₀n − 1)ω_n/|I| ≥ K|B|/|I| for large n: property (1). If j < κ₀n, then one interval of length o(n/|I|) ≤ κ₁(1)n/|I| contains all but at most κ₀n elements of B: property (4). (Integrator.)

## A second proof of the transition inequality

Section 4.5 of `blind_reconstruction_C2b.md` contains a proof of the inequality (4.1) for sums with k different frequencies that uses no theorem on the Gaudin model. It shows |det(v(a), v′(a), …, v^{(k−2)}(a), v(b))| ≤ |b−a|^{k−1}|γ| ∏ max(|a−t_s|, |b−t_s|)/(k−1)! for real a, b by a maximum principle for a system of Toda type. This is the case of k−1 equal points of the determinant inequality in `paper/turan-constant-four-lists`, Theorem 2.1, and it is sufficient for Theorems 1.2 and 1.4 of that paper, and for Theorem 1.1 with a larger constant in the logarithm; for the blocks of a progression (Theorem 1.5) complex points are necessary. The integrator has read this proof; it is correct. Recommended for a remark in the paper.

## Not used

The third text of the constructor (`constructor_C3.md`: every base point, few changes of a list, runs of a progression, a smaller absolute constant for all ratios) was not checked when this record was written. **It has now its own checks and its own folder: `../turan-constant-four-C3`.** Its Theorem 4 is the improved form of Theorem E.

*Name of the folder (added 31 December 2026, 13:33 PT).* Some texts name `targets/turan-measurable-all-ratios-2`. This was the working folder of the constructor. Its texts are in this folder and in `../turan-constant-four-C3`; its log is not stored.

## Recorded

30 December 2026, 06:15 PT. Published in commit 5374beaf8 (05:54 PT). Entered: `problems.yaml` (N129; its target stays `turan-exact-l2`), `catalog/openness/E1_uncertainty.md` (P004-Q5), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N129 stays **partial**, literature status STILL OPEN; no count changed.

30 December 2026, 06:41 PT. The second text was published in commit 45dc4edc0 (06:34 PT). Entered: `problems.yaml` (N129; its target stays `turan-exact-l2`), `catalog/openness/E1_uncertainty.md` (P004-Q5), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`, and the better rate of Theorem G in item (i) of the sheet N234. N129 stays **partial**, literature status STILL OPEN; no count changed.

30 December 2026, 07:37 PT. The paper `turan-constant-four-sets` is final (version 1.1, commit 706f5837d, 07:36 PT). Entered: `problems.yaml` (N129), `catalog/openness/E1_uncertainty.md` (P004-Q5), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`.
