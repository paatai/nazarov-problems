Curated by Paata Ivanisvili

# AUDIT — target `abn-exponent-2` (problem N131; 29 December 2026, PT)

**Subject.** The best exponent κ* in the Amrein–Berthier–Nazarov inequality C(E,Σ) ≤ A_δ·exp((κ*+δ)|E||Σ|). Known before: π ≤ κ* ≤ 8 log 2. This target settles one more class of pairs, with an exact inequality. It does not change the bounds for two general sets.

## Verdict

**Theorem M2: hostile audit passed (VALID, no gap; `audit_hostile_M2.md`). Blind reconstruction finished (29 December 2026, 22:45 PT, `blind_reconstruction_M2.md`, md5 1330a38881f0b55b6907f19220431808): both claims PROVED at level 1, from the statements alone, with another proof (Hardy space functions and the prolate equation); its text was read a second time by a fresh reader.**

Theorem M2. Let E = E_1 ∪ E_2 with E_1 ⊂ [x_1−c, x_1], E_2 ⊂ [x_2, x_2+c], x_1 ≤ x_2, and let Σ be measurable, 0 < |Σ| < ∞. Then ‖P_ΣP_E‖ ≤ ‖P_IP_J‖ for intervals with |J| = 2c, |I| = |Σ|. In particular C(E,Σ) ≤ C(J,I) with |J| = |E| if E is a union of two intervals of equal length, at any distance. The same with E and Σ exchanged.

| Claim | Text (md5) | Hostile audit (md5 c94d8983…) | Blind reconstruction |
|---|---|---|---|
| M2, x_1 < x_2 | `A/section_M2.md` (00b30f29…) | valid; new as far as we can tell | PROVED, level 1 (`blind_reconstruction_M2.md`) |
| M2, x_1 = x_2 | same | valid; known (Abreu–Speckbacher 2026), new proof | PROVED, level 1 (`blind_reconstruction_M2.md`) |
| exponent π and the constant of two intervals for these pairs | same | valid, in the sense of I5 | PROVED, level 1 (`blind_reconstruction_M2.md`) |
| equality only for two intervals (paper, Theorem 1.2) | paper, Section 8 | not part of the audited text | none; confirmed by both paper audits (29 and 30 December 2026) |

**Independence.** The integrator is the reader who wrote the hostile audit. So the integration is not a third independent reading. The two paper audits should be given to other readers.

## Requirements of the audit and where they are carried out

| No. | Requirement | Sheet | Paper |
|---|---|---|---|
| I1 | reason for the bound of log⁺\|m∓β\|⁻¹ in the half-plane | Step 4 | Lemma 2.1(c) |
| I2 | absolute convergence of all integrals | Step 4 | proof of Proposition 6.2, first paragraph |
| I3 | E_1 ∩ E_2 is a null set; Σ_n with \|Σ_n\| = \|Σ\| exactly; C increases with the norm | first lines, Step 5 | Section 7 |
| I4 | N = 1: no poles | Step 1 | Lemma 2.1 |
| I5 | meaning of "sharp"; comparison interval of length 2c | theorem | after Theorem 1.2 |
| I6 | credit: x_1 = x_2 is the theorem of Abreu and Speckbacher | theorem | Section 1.2 |

## Further statements of the target (remarks on the sheet, not theorems)

| Statement (source) | State |
|---|---|
| Reduction to optimal pairs (`C/NOTE_C.md`, item 2) | proved up to the existence of optimal pairs. The second open point of the note, continuity of the infimum, is settled: 0 ≤ m_*(T′) − m_*(T) ≤ T − T′ for T′ < T |
| "R_1 + R_2 ≤ 2 for all pairs implies δ ≥ exp(−π\|E\|\|Σ\|)" (item 3) | implication proved; the condition is only tested numerically |
| "R_1 ≤ 1" (item 3) | false numerically. Recomputed with 40 digits for the printed sets: R_1 = 1.0267, R_2 = 0.7223 (the note has 1.022 and 0.719) |
| subadditivity of log 1/δ (item 4a) | false, proved (comb with two teeth) |
| ∂_s∂_ℓ log 1/δ ≤ π (item 4b) | would imply R_1 ≤ 1, so false numerically; not on the sheet |
| level-set inequality ∫_{\|F\|≤t}\|F\|² ≥ t²/(π\|E\|) (item 4c) | false, proved; the explicit function sin(πa√(y²−b²))/√(y²−b²) was added by the integrator |

Each of these was checked by the integrator; those that are on the sheet were also checked by paper auditor 1, who recomputed R_1 = 1.02673… and R_2 = 0.72225… with 40 digits. `constructor_B.md` (the version with arbitrary inner functions, "(D)", is false for unequal lengths) and the log `constructor_A.md` were not audited; nothing from them is used, except Theorem M2 itself.

## Credits
Boole 1857 (the map m; also Letac 1977); Slepian and Pollak 1961 (commuting differential operator); Donoho and Stark 1989, 1993 (conjecture for one interval); Abreu and Speckbacher 2026 (one interval); Zelent 2026 (equality case for one interval); Nazarov 1993 (inequality and question); Nicola and Tilli 2022 (level-set method, sheet only). Stein and Weiss 1959 (Lemma 3: the quotient B/A); Colzani, Laeng and Monzón 2010 (Boole's change of variable); Oganesyan 2025 (indicator functions of two intervals). The shorter positivity argument in Section 5 of version 1.1 of the paper is Lemma 3 of the blind reconstruction; paper audit 2 confirms it. The paper is final (version 1.2, 30 December 2026).

All checks were made by automated readers, not by human referees.
