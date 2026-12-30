Curated by Paata Ivanisvili

# AUDIT — target `heat-smoothing-7` (problem N213; 29–30 December 2026, PT)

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
