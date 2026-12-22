Curated by Paata Ivanisvili

# Revisions of paper/bm-energy-real-variable

## Version 2, final (22 December 2026, 03:10 PT)
Two paper audits of the draft (`main.tex` md5 `3c787c1e06275e42922874860520dbb2`), both ACCEPT WITH FIXES (FATAL 0, MAJOR 0; MINOR 7 and 5): `AUDIT_paper_1_v2.md` (A1),
`AUDIT_paper_2_v2.md` (A2). All fixes are applied. No statement, proof or constant of the draft has changed. 16 pages (draft: 15).

| Finding | Answer | Place |
|---|---|---|
| A1-M1, A2-M4: [JZ, Theorem 3.2] is a quantitative form of the test, not of the majorant theorem | Done: moved to "Real-variable tests"; [Lis, Theorem 1.3] stays with the majorants, "for Hölder continuous Ω" | Section 1.4 |
| A1-M2, A2-M3: mainly increasing functions: the oscillation condition is on πσx + hu, not on hu | Done, wording of A2. Compared with the definition in [BaHa, § 1.5] | Section 1.4 |
| A1-M3: [Ko1, § 5] assumes ∫Ωx⁻²dx < ∞ | Done; confirmed in the source, formula (5.16). The same correction on the sheet N151 | Section 1.4 |
| A1-M4, A2-M5: the energy theorem is Theorems 7.17 and 7.18 of [Li] | Done | Section 1.4 |
| A1-M5, A2-M1: the finite energy of the example with log log singularities needs a reason | Done, text of A2 with a shorter form of the inequality: 0 ≤ v(sx) − v(x) ≤ log(1/s)/max{1, log(1/x)} | after Theorem 1.1 |
| A1-M6: reference to Remark 7.1 for the definition of hΩ₁ in [MNH] | Done | after Theorem 1.6 |
| A1-M7: number of [BaHa, Theorem 1.2] not confirmed | Confirmed in the Russian original (Funktsional. Anal. i Prilozhen. 40 (2006), no. 4, 3–21): Theorem 1.2 is the description of admissibility, Theorem 1.4 the one on mainly increasing functions. Reference to [MNH, § 3.5.4] added | Remark 3.1 |
| A2-M2: why exponents p < 1 are no restriction in [MP] | Done (entire functions of exponential type in L^p(ℝ) are bounded on ℝ) | Section 1.4 |
| A2, Section 7, optional: real-variable proof for phases with τ′ ≥ δ|x|^ν | **Included** as Theorem 1.7, proof in Section 6.4. It answers the question that stood in Section 1.5 of the draft. Found and written by the second paper auditor; checked line by line at the merge by the writer of the paper, no gap; not seen by the first paper auditor. Two changes of wording: the sentence in the abstract, the first sentence of Section 6 | abstract, Sections 1.4, 1.5, 6.4 |

## Version 2, draft (22 December 2026, 01:06 PT)
Basis: `targets/beurling-malliavin-real-variable/` (problem N151 solved). New title: *A real-variable proof of the Beurling–Malliavin energy theorem* (version 1:
*An obstruction to the two-step real-variable proof of the Beurling–Malliavin energy theorem*). The text is written anew; only the source quotations, the weight
of Theorem 1.6 and a part of the credits come from version 1.

**New.** Complete proof of the energy theorem (1 ≤ p < ∞, and all regularized weights e^(−P_ε*Ω)): one-sided test, one-sided majorant by a monotone iteration, second
proof with an explicit majorant, Theorem BM1 as a corollary.

**From version 1.**

| Version 1 | Version 2 |
|---|---|
| Theorem A (spike train without majorants with (hΩ₁)′ bounded above) | Theorem 1.6, same weight; (hΩ₁)′ ≤ C₁ in the sense of distributions, Remark 7.1 |
| Lemma 3.1 (Poisson bound), Remark 3.2 | contained in Lemma 2.1, applied to −Ω₁; no analytic functions |
| Proposition 3.3 (cost of spikes) | inside the proof of Theorem 1.6 |
| Lemma 4.1 (energy of a logarithmic spike, by Dirichlet's principle) | (7.1), by a direct computation |
| Problem 7.1 (the missing lemma) and Theorem 7.2 | solved; Remark 3.1 |
| Problem 7.6(b) (the case 1 ≤ p < ∞) | solved, Theorem 1.1(i) |

**Dropped,** because the energy theorem makes them superfluous or because they were steps towards it: Theorem B (one-sided Hölder class; known in substance, on the
sheet N151), Theorem C (quantized test for logarithmic spikes), Proposition D and Conjecture 7.4 (local form of the missing lemma), Problem 7.6(a), (c), Section 8
(computations). Complete proofs of these results remain in version 1 (git history) and in `targets/bm-energy-real-variable/constructor_A.md`.

**Removed sentences that called the question open:** last sentence of the abstract; Section 1.1, end; Section 1.3, end; Sections 1.5, 7.1, 7.3.

**Acknowledgments:** the sentence prescribed for new versions.

## Version 1 (10 December 2026)
Final after two paper audits (revision 2). `main.tex` md5 `00fea530c416f3a966f42c599a7268e9`, `main.pdf` md5 `54ac0c92cf7dbb5f3926385deea0f65e`, 14 pages. The history of its
revisions is in the STATUS.md of that version (commit ef79eb96).
