Curated by Paata Ivanisvili

# N169, first independent check: finite-time blow-up for the inviscid SQG equation from smooth data

**Version 1 (first pass), Monday, December 21, 2026, 22:40 (Pacific time). The check continues; the verdict below is preliminary.**

**Preliminary verdict: the manuscript contains a complete human-readable proof (56 pages, Sections 2-13); in the first line-by-line pass no gap was found.** Second pass (uniformity of constants, functional-analytic details, numerical spot checks) in progress.

## 1. Source

L. Silvestre, *Formation of singularities for the surface quasi-geostrophic equation*, preliminary version, December 2026, 56 pp., https://math.uchicago.edu/~luis/sqg.pdf (file dated Monday, December 14, 2026; md5 `bac21976bf7f10e9092c22ad02768911`). Unrefereed; the author states that he does not intend to submit it. Automated assistance disclosed by the author; a machine-checked formalization is announced, it was not used in this check.

## 2. Match with the sheet

Theorem 1.1: there is $\theta_0\in C^\infty(\mathbb T^2)$ with zero average such that the maximal time of existence $T_*$ of the smooth solution of $\theta_t+u\cdot\nabla\theta=0$, $u=\nabla^\perp(-\Delta)^{-1/2}\theta$, is finite; in particular $\int_0^{T_*}\|\nabla\theta\|_\infty dt=+\infty$. This is the question of the sheet, periodic alternative, answered in the affirmative. The plane is not treated.

## 3. First-pass table

| Statement | First pass |
|---|---|
| 2.1-2.4 kernels, parameters, moving frame, (2.11), (2.15)-(2.19) | re-derived, correct |
| Prop. 2.1, 2.2 | statements consistent with their use in 3-5; proofs in 11.5 and 13 |
| Lemma 3.1 (stretching ODE) | re-derived, correct |
| Lemma 4.1, 4.2, 4.3, Remark 4.4 (comparison with the true solution) | re-derived, correct |
| 5.1 (local theory, continuation) | standard, correct |
| 5.2-5.4, Lemma 5.1 (compact convex set, Schauder-Tychonoff, projections inactive at the fixed point) | re-derived, correct |
| 5.5 (contradiction at time $T$) | correct |
| Lemma 6.1, 6.2, Remark 6.3 (graph equation) | algebra re-derived; estimates plausible, second pass |
| Lemma 7.1, 7.2, Cor. 7.3, 7.5 (linear instability of a strip) | re-derived, correct |
| Lemma 8.1 (approximate wave) | re-derived, correct |
| Prop. 9.1 (passage through marginal stability) | re-derived, correct; second pass for uniformity |
| Lemma 10.1, Prop. 10.2 (two-point problem on the last interval) | re-derived, correct |
| Lemma 11.1, 11.2-11.5 | re-derived, correct |
| Lemma 12.1 (slow part) | re-derived, correct |
| Lemma 13.1, 13.1-13.5 | re-derived, correct |

(Full table with details, the proof in own words, attacks, repairs, provenance and the text for the sheet follow in the next version.)
