Curated by Paata Ivanisvili

# REVISIONS — paper/nodal-variance-manifolds

| Version | `main.tex` | Remark |
|---|---|---|
| draft 1 | e56711e62a6feaad9b203b918933a06c | 31 pages (22 December 2026, 06:56 PT); read completely by both paper auditors |
| **final** | 9dc514f4613ae37faff16b9b33882f60 | 32 pages (22 December 2026, 07:32 PT) |

## Changes against draft 1

A1 = `AUDIT_paper_1.md` (F1–F8), A2 = `AUDIT_paper_2.md` (F1–F11). These are all changes. No theorem and no constant in a theorem changed. Three auxiliary points were made precise: the last statement of Lemma 2.3 got the hypothesis that its proof uses, the range of c₃ in (T4) was extended, and the application of Lemma 2.3 in the proof of Proposition 6.4 was explained.

| Place | Change | Source | Text used |
|---|---|---|---|
| Abstract | tame ensembles: o(L^(2m)) for sufficiently smooth kernels, nothing better in this generality; infinite variance is possible for m ≥ 4 without the additional smoothness (the old sentence could be read as a statement on all tame ensembles) | A1-F1, A2-F10 | A1, "the variance" in place of "it" |
| Section 1.4, stationary fields | McAuley's theorem assumes C⁴ paths | A1-F2 | A1 |
| Section 1.4, stationary fields | the covariance formula used in [BMM25, McA26] goes back to [BMR20] ([BMM24] uses martingales) | A1-F3 | A1 |
| Section 1.4, stationary fields; bibliography | Hirsch and Lachièze-Rey, Ann. Appl. Probab. 36 (2026) | A2-F8 | A2 |
| Section 1.4, closed manifolds | "see [NS20]" for the bound n^(4−2/15) | A2-F9 | A2 |
| Section 1.4, local functionals; bibliography | Gayet and Welschinger (2014, 2016) for the mean number of components of random real hypersurfaces | A1-F5 | A1 |
| Section 1.4, unbounded components | in R^m the change at a critical point is the same for all large cubes [McA26, Lemma 4.4]; why Proposition 7 is needed on a closed manifold | A2-F11 | A2 |
| Section 1.4, other points | [NS16, Section 1.1.1] in place of 1.2.1 | A1-F4, A2-F2 | — |
| Section 2.1 | L may be assumed to run through a countable set (measurability of limits) | A2-F4 | A2, shorter |
| Lemma 2.3, last statement | B ⊂ int B′ | A1-F6, A2-F3 | A1 |
| (T4), second item | c₃ ∈ [−4,4] (the proof of Lemma 4.3 uses a negative c₃) | A2-F1 | A2 |
| Proof of Proposition 6.4 | h may be cut off outside a neighbourhood of the cube before Lemma 2.3 is applied with Y = R^m | A2-F5 | A2 |
| Section 8.3 | D_j ⊂ B_(1/2), so that φ has compact support in B_1 | A2-F7 | A2 |
| Proof of Theorem 5 | X′ is intersected with X° | A1-F7 | A1 |
| Lemma 10.2 | the constants depend on X, A and a | A1-F8, A2-F6 | — |

## Optional steps of audit 1 (not applied)

A: a weaker form of (H3) — L^(−m)∬ of K_L² over the pairs with d_L ≥ b tends to 0 — which is equivalent to the convergence of L^(−m)∬K_L² to ∫∫k_p², and a shorter verification for the examples. B: asymptotic normality of N(f_L) without the second part of (H3), if Var N(f_L) ≥ cL^m. C: a direct proof that σ² > 0, so that Theorem 4 of the companion paper [IvL] is not needed. Read line by line by audit 2, complete and correct: `code_audit2/OPTIONAL_check.md`. `code_audit2/optional_A_on_final.diff` (32 pages) and `code_audit2/optional_ABC_on_final.diff` (33 pages) apply to the final `main.tex`.

## Other files changed at the merge

- Sheet N094: link to this paper.
