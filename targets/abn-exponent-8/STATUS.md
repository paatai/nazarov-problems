Curated by Paata Ivanisvili

# STATUS: target `abn-exponent-8` (problem N131)

State: 31 December 2026. Continuation of `targets/abn-exponent-4` to `targets/abn-exponent-7`. Record of the checks: `AUDIT.md`. N131 stays **partial**: the exponent π for all pairs of finite unions of intervals, question (A) of the sheet, is open.

| Part | Text | Content | Checks |
|---|---|---|---|
| A | `A_theorem_A_blind/` | the two reports on Theorem A (scales up to a power of T), a step in the proof that finite unions are enough (`targets/abn-exponent-7`, part A): blind reconstruction finished | proved, level 2, by two readers, each with an own proof of the accounting step |
| D | `D_determinant/DETERMINANT_v2.md` | **−log det(1−P_EP_{τΣ}P_E) ≤ (π²/8)(τ\|E\|\|Σ\|)²(1+o(1)) for all pairs of finite unions, with equality for two intervals**: two intervals are the worst case for all eigenvalues together, to leading order. This gives no useful bound for the largest eigenvalue alone | hostile audit; blind reconstruction, level 1, from the reflection theorem |
| Q | `Q_one_interval/ONE_INTERVAL_v2.md` | one interval against an arbitrary measurable set: another short proof of the exponent π, with C(E,Σ) ≤ 2e^{π\|E\|\|Σ\|} and a form with a weight. The sharp theorem for this case is due to Abreu and Speckbacher (arXiv:2607.19192) | hostile audit; blind reconstruction, level 1, for finite unions |
| P | `P_common_peak/COMMON_PEAK_v2.md` | an exact inequality for pairs with a common peak: exponent π\|E\|\|Σ\| up to a term of the order K² log(...), K = number of components; it applies if one set is symmetric and the other one is optimal for it. No new class of pairs | hostile audit; blind reconstruction, level 1 |
| L | `L_short_components/` | two texts on short components and on large gaps, against every finite union; both contained in theorems that were on the sheet already (dust (ii), simple bound). Recorded for their independent proofs; a comparison theorem of Talenti's type as a tool | hostile audits; blind reconstructions, level 1 |

**On the sheet (versions 7c, 7d):** part D is an item in Section 3.1, part Q a remark at the end of Section 3.4; rows in the table of Section 3.3. Part P (version 7d) is an item in Section 3.1. No program is used. No paper yet.
