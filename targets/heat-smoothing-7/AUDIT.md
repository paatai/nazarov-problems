Curated by Paata Ivanisvili

# AUDIT — target `heat-smoothing-7` (problem N213; 29–30 December 2026, PT)

Two parts: the text A (exponents 2 < p ≤ 4, one logarithm; sheet item (ix)), and at the end of this file the text LARGEP (exponents p ≥ log d, the full linear rate; sheet item (xvii)).

**Subject.** The heat smoothing conjecture of Mendel and Naor (Publ. Math. IHÉS 119 (2014), Remark 5.5), exponents p > 2: is ‖e^{−tΔ}f‖_p ≤ e^{−c_p dt}‖f‖_p for all functions f on {−1,1}^n without Fourier terms of degree < d? Known before: the rate (p−1)d/(256p²(1+⌊log₂d⌋)²)
for all p ≥ 2, also for the form E|f|^{p−2}fΔf and for Hilbert space values (Cortooms, preprint, 17 December 2026). For 1 < p < 2 the conjecture is false (Heilman–Ivanisvili, preprints).

## Verdict (30 December 2026, PT): VERIFIED (hostile audit and blind reconstruction passed). The problem stays PARTIAL.

Notation: T_d = functions on {−1,1}^n without Fourier terms of degree < d; Δw_S = |S|w_S; c > 0 absolute.

1. **Theorem A.** For 2 ≤ p ≤ 4, n ≥ d ≥ 1, f ∈ T_d: ‖e^{−tΔ}f‖_p ≤ exp(−c d t/log(e/t))‖f‖_p for 0 < t ≤ 1 and ≤ exp(−c d t)‖f‖_p for t ≥ 1; ‖Δf‖_p ≥ c (d/log(ed))‖f‖_p.
2. **Theorem B.** For 2 ≤ p ≤ 4, f ∈ T_d: E|f|^{p−2}fΔf ≥ c (d/log(ed))E|f|^p and ‖e^{−tΔ}f‖_p ≤ exp(−c d t/log(ed))‖f‖_p for all t ≥ 0. (Stated by the constructor for 2 < p ≤ 4 with c_p; both checks gave an absolute constant.)
3. **Theorem C.** For 1 < q ≤ 2, f ≠ 0, B(t,T) = E(e^{−TΔ}((e^{−tΔ}f)²))^q, on every line T = T_1+L(t−t_1), L, T_1 > 0: 𝒬 = −(1/(2q))(d/dt)log B satisfies 0 ≤ 𝒬(t) ≤ (1−e^{−2T_1})^{−1/L}𝒬(t_1) for t ≥ t_1.
4. **Extensions.** Values in a real or complex Hilbert space; Gauss space (Ornstein–Uhlenbeck operator, finite Hermite expansions with degrees ≥ d).

So for 2 < p ≤ 4 one of the two logarithms of the rate of Cortooms is removed. **Not claimed:** the rate c_p d for any p > 2; anything new for p > 4; that the last logarithm is necessary.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | b2bf1cf2ccb2adfe1698e4ca880d9e5f | audited text (original md5 bd85a3eaa0077a230614b4e4d46b521c, 29 Dec, 22:12 PT) with dated notes [N1]–[N6] |
| `blind_statements_A.md` | fb683ae2093522afe539dcb5dbc025d8 | statements given to the blind reader |
| `audit_hostile_A.md` | 2c1fa7975548facf0862819b34194e55 | hostile audit, 30 Dec, 00:41–00:57 PT |
| `blind_reconstruction_A.md` | d8f5f39ec719f3aa4ad3b0d023d67b7c | blind reconstruction, level 1, 30 Dec, 00:41–01:00 PT |
| `code_A/`, `code_audit_A/` | – | numerical checks of single steps, no proof value |

The integrator is the hostile auditor of this target; so the paper needs readers who did not take part. `notes_A.md` of the constructor (attempts at the full rate, work in progress) is not part of this record.

## Verdicts claim by claim

| Claim | Hostile audit | Blind reconstruction (level 1) | In the paper |
|---|---|---|---|
| Theorem A (A1), (A2) | VALID; c = 1/(18e) for t ≤ 1 | PROVED, c = 1/27 and 1/28 | Theorem 1.1 (a), (b) |
| Theorem B (B1), (B2) | VALID; constant can be absolute (issue 1) | PROVED with the absolute constant 1/75 | Theorem 1.1 (c) |
| Theorem C | VALID | PROVED as stated; sharper factor ((1−e^{−2T(t)})/(1−e^{−2T_1}))^{1/L} | Theorem 1.2 |
| Hilbert space values | VALID WITH FIX (issue 2) | PROVED with the same constants | Theorem 1.3 (i) |
| Gauss space, Theorems A and B | VALID | not in the statements file | Theorem 1.3 (ii) |
| Gauss space, Theorem C | one sentence missing (issue 3) | not in the statements file | Theorem 1.3 (ii); **new proof, not checked** |
| "The conjecture is not proved for any p > 2" | correct | consistent (remark 4) | Section 1.4 |

## Fixes of the audit and where they were carried out

1. *Absolute constant in Theorem B.* Note [N1] in the constructor text; paper: Lemma 6.1 (bounds 3/4 and 2 for all p ∈ [2,4], from the blind reconstruction) and Theorem 1.1 (c); sheet (ix).
2. *Two-point inequality for vectors.* [N2]; paper Section 7.1 uses the argument of the blind reconstruction (both sides are affine in the cosine of the angle).
3. *Theorem C in Gauss space.* [N3]; paper Section 7.2 (convexity of log B in a new variable passes to the limit).
4. *Sheet text.* Item number (ix); "decreases by at most"; constants. Not used in the form of Section 8 of the constructor; the sheet has a new text with the ideas of the blind reconstruction.
5. *Credit for the form inequality and Hilbert space values to Cortooms.* Sheet (ix) and Credits; paper Section 1.1 (formula (1.2)).
6. *Constant for t ≤ 1.* [N6]; not needed in the paper (constant 1/27).

## Differences between the paper and the audited texts (for the paper auditors)

- The proofs of Theorems 1.1 and 1.2 and of Lemmas 3.1, 3.2 and 6.1 follow the blind reconstruction, because they are shorter: no averages with respect to the measure π, no variance identities, no inequality κ ≤ 8𝒩, no averaging over a diagonal; Theorem B without a case distinction. The hostile audit checked the constructor's proofs of the same statements, and the integrator checked the blind proofs line by line on 30 December 2026.
- New in the paper: Theorem 1.2 in Gauss space (Section 7.2), the density argument for L^p(γ_m; H), the remark that log‖P_tf‖_p^p is not convex in t for p > 2, and Remark 8.2.
- Section 5 of the constructor text (heuristics on the last logarithm) and `notes_A.md` are not used.

## Credits

M. Mendel and A. Naor (the question); P.-A. Meyer (first bound for p ≥ 2, through Mendel and Naor); S. Heilman, E. Mossel, K. Oleszkiewicz (d = 1); A. Eskenazis and P. Ivanisvili, P. Ivanisvili and F. Nazarov (other powers of d); **B. Cortooms** (rate c_p·d/(log d)² for all p ≥ 2, also for E|f|^{p−2}fΔf and for values in a Hilbert space; upper bound (2/p+o(1))d for the rate); **S. Heilman and P. Ivanisvili** (the conjecture is false for 1 < p < 2); C.-C. Poon (parabolic frequency function); Stroock and Varopoulos (two-point inequality).

Integration: 01:02–01:16 PT, 30 December 2026. See `INTEGRATION.md`.

**Note of 30 December 2026, 02:06 PT.** The paper `paper/heat-smoothing-one-logarithm` is final (version 1.1, two independent paper audits). Both paper auditors checked all proofs of the paper, also the case of Gauss space (Theorem 1.3(ii)), which was not among the statements for the blind reader. Credit added by the audits: the two-point inequality (Lemma 6.1) and the comparison of the quadratic forms for the bound with E|f|^{p−2}fΔf are due to Cortooms.

---

# Part LARGEP: the full linear rate for exponents p ≥ log d (30 December 2026, afternoon)

## Verdict: VERIFIED (hostile audit VALID, blind reconstruction PROVED at level 1). The problem stays PARTIAL.

**Theorem 8 of the text.** For all p ≥ 2, n ≥ d ≥ 1 and all real f ∈ T_d: E|f|^{p−2}fΔf ≥ (2/(17p))·d^{1−1/p}·E|f|^p, hence ‖e^{−tΔ}f‖_p ≤ exp(−(2/(17p))d^{1−1/p}t)‖f‖_p for t ≥ 0. For p ≥ log d the rate is at least d/(24p), and the order d/p is best possible.
So the inequality of the conjecture holds with the constant 1/(24p) for all levels d ≤ e^p. **Not claimed:** the full rate for a fixed p > 2 and d → ∞; there d^{1/p} is lost, and for very large d the bounds with powers of log d are better.

| Claim | Hostile audit (15:52–15:58 PT) | Blind reconstruction (15:56–15:59 PT), level 1 |
|---|---|---|
| Lemma 1 (e^{−zΔ} is a contraction of L^r in a sector, also for values in ℓ²) | VALID; known (Liskevich, Perelmuter 1995) | not used: he interpolates between L² and L^∞ in a lens with the corners ±1 |
| Lemma 2 (maximum principle in the sector) | VALID (F2, one sentence) | replaced by the conformal map of the lens |
| **Lemma 3** / L3 | VALID (F1, one trivial case) | PROVED, in a stronger form: E R(1−e^{−sΔ})R in place of s·E RΔR |
| **Theorem 8**, all p ≥ 2 / L1 | VALID with the stated constants | PROVED, with 2/(8.4p) in place of 2/(17p) |
| **Theorem 8**, p ≥ log d / L2 | VALID with the stated constant | PROVED, with 12 in place of 24 |
| Remark (i): the order d/p is best possible | VALID (F4: for d = 1 known) | not in the statements |
| Remark (ii): the exponent is 1−(2/π)arcsin(1/p) | VALID (F5: wording) | found by himself, with a constant c_p |
| values in a Hilbert space | not claimed in the text; TRUE with the same constants (F3) | not in the statements |

**Third reading (integrator).** I derived all steps again, also F3, and found no gap. `code_integrator/check_LARGEP.py`: no violation; the smallest value of p·E|f|^{p−2}fΔf/(d^{1−1/p}E|f|^p) for n ≤ 5 is 2, the claim is 2/17.
**Fixes.** F1 to F6 are carried out in `LARGEP_constructor_A_v2.md`; none of them concerns the truth of a statement. Added there: the credits, the case of values in a Hilbert space, and the remark that the theorem contains the bound E RΔR ≥ c·min(p,d)·E R² of `targets/heat-smoothing-9` (text SC).
**Few readers.** Values in a Hilbert space (F3): hostile auditor and integrator. The ranges of d in F5: hostile auditor; I recomputed the values for p = 2, 3, 4.
**Credits.** Liskevich and Perelmuter (the sector); B. Cortooms (Section 6 of his preprint: the scheme with a zero of order d and the maximum principle in a sector with vertex 1; the best rate before for small t and these p and d, (p−1)d/(256p²(1+⌊log₂d⌋)²)); Meyer, Mendel and Naor (for t ≥ t₀ > 0 a rate of the order d/p is contained in their formula (105), so the new range is small t, and the inequality for E|f|^{p−2}fΔf); Heilman, Mossel and Oleszkiewicz (d = 1; the example of Remark (i) for d = 1; the averaging argument in F3). New as far as we can tell (short searches of the hostile auditor and of the integrator, 30 December 2026): the splitting |f|^{p−1}sgn f = A_+²−A_−² with both factors in L^{2p'}, and the theorem.

| File | md5 | |
|---|---|---|
| `LARGEP_constructor_A.md` | ceab187f6d36f7f5b2c3b2cee5faac06 | audited version |
| `LARGEP_constructor_A_v2.md` | 92bc296e89861ae64975431af76a4447 | with F1 to F6 |
| `audit_hostile_LARGEP.md` | d31ece21bbb680080313c22375fd75a9 | hostile audit |
| `blind_reconstruction_LARGEP.md` | ca60a757d1e3b297894485128cd62f63 | blind reconstruction |
| `blind_statements_LARGEP.md` | 153610562545c8cb5afcca6ddffcbcf5 | input of the blind reader |
| `code_LARGEP/`, `code_audit_LARGEP/` | – | programs of the author and of the hostile auditor |
| `code_integrator/check_LARGEP.py`, `.out` | – | check of the integrator |

All checks were made by automated readers, not by human referees.

**Recorded, part LARGEP:** 30 December 2026, 18:23 PT. Published at 17:57 PT in commit ae7bef682. Entered: `problems.yaml` (N213), `catalog/openness/G_prob_comb.md` (P125-Q2), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N213 stays **partial**; no count changed.
