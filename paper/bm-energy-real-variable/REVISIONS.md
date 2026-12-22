Curated by Paata Ivanisvili

# Revisions of paper/bm-energy-real-variable

## Version 2, draft (22 December 2026)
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
