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
2. **Lemma 2.3(b) of the paper, found by the integrator:** for a large spread the mean cost of one step is at most β(δ) + η with β(δ) = (1/δ)∫_0^δ log(1/sin(πv/2)) dv ≤ log(2/δ), in place of (log 2)/δ. This is exact for one step. So Theorem H holds for all b > β(δ), and (T4) holds without a factor if the relative density of E on all long intervals is at least θ|E|/|I|, θ > ½ fixed.
3. **Theorem 1.3 of the paper** (idea: `../turan-constant-four-P/audit_hostile_P.md`, Section 6, item 6): the constant is at most A > 2 for all measurable sets if no interval of length K(A)n/|I| contains more than θ(A)n frequencies.

Points 2 and 3 have one proof and one reader (the integrator). `code_integration/check_step.py` tests point 2; no violation. The sheet marks them.

## Later text, not part of this record

Constructor C froze a second text at 04:38 PT (in the exchange: `n129_C2b_audit_version.md`, md5 190745438e52d6ad7b6adfbbe12f53a5). It contains one removal step for the canonical measure at the cost log(4/δ) − 0.23, gaps ≤ 0.65/|I| without a factor, a theorem on mixtures of different kinds of lists, and an inequality for sets of almost full measure. **Its checks began at 04:52 PT and were not finished when this record was written.** So nothing from it is used here, in the papers or on the sheet. Its author calls it `constructor_C2.md`; the file with this name in the present folder is the first text.

## Recorded

30 December 2026, 06:15 PT. Published in commit 5374beaf8 (05:54 PT). Entered: `problems.yaml` (N129; its target stays `turan-exact-l2`), `catalog/openness/E1_uncertainty.md` (P004-Q5), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N129 stays **partial**, literature status STILL OPEN; no count changed.
