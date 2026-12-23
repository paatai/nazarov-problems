Curated by Paata Ivanisvili

# Sweep 5, letter D: priority search and newest postings (22 December 2026)

**FIRST VERSION, 16:43 PT** (start 16:10 PT). Pacific time throughout, except where UTC is written. Stage 2 (listing of 23 December) follows after 17:05 PT.

**Scope.** Stage 1: N005 and N004 for arbitrary coefficients (assigned to D); the other items of stage 1 belong to letters B and C. New source (message of 16:35 PT): the two public collections [V] and [M] of `/tmp/coord/NEW_SOURCE.md`, searched by content for N164–N209 and N226–N237. Stage 2: new postings for N164–N209 and N226–N237.

## 0. Result so far

- **No serious hit.**
- **N005/N004, arbitrary coefficients.** No earlier or simultaneous proof of (E1), the independence of the five conditions for some bounded sequence of coefficients. For (E3), the failure of the L^p Sawyer-type theorem for arbitrary coefficients: it is the sentence of the published source (p. 911, no proof), and the unpublished note of Nazarov reported by Vuorinen and by Alexis, Luna-Garcia, Sawyer and Uriarte-Tuero concerns a single operator or "general Haar multipliers". Both are already on sheet N004; nothing to change.
- **New source.** For the 58 problems of the list only one text concerns a problem: a later independent proof of the WAT conjecture (N166/N228) in [M], 22 December 04:18 PT; ours is of 7 December. Nothing else.

## 1. Stage 1: N005 and N004 with arbitrary coefficients

What was recorded today (`targets/five-conditions/AUDIT.md`, last section): (E1) for some bounded sequence a_I > 0 each of the five conditions of the published version of Nazarov–Treil–Volberg (J. Amer. Math. Soc. 12 (1999)) can fail while the other four hold; (E2) for 0 < inf a ≤ sup a < ∞ nothing changes; (E3) for p ≠ 2 the L^p version of the Sawyer-type theorem fails for arbitrary sequences, with testing uniform in the signs.

| Text | Date | Relation |
|---|---|---|
| F. Nazarov, S. Treil, A. Volberg, *Two weight inequalities for individual Haar multipliers and other well localized operators*, Math. Res. Lett. 15 (2008), arXiv:math/0702758 | 2007/2008 | Testing characterization for one fixed multiplier in L²; says nothing on the five conditions of 1999. Known. |
| E. Vuorinen, J. Fourier Anal. Appl. 22 (2016) and Studia Math. 237 (2017); T. Hytönen, E. Vuorinen, Mathematika 64 (2018); J. Lai, S. Treil, J. Funct. Anal. 275 (2018) | 2015–2018 | Quadratic testing in L^p; Nazarov's unpublished example for one operator. On sheet N004. |
| M. Alexis, J. L. Luna-Garcia, E. Sawyer, I. Uriarte-Tuero, J. Anal. Math. 156 (2025) (arXiv:2301.10046) and J. London Math. Soc. (2026), doi 10.1112/jlms.70385 (arXiv:2308.15739) | 2023–2026 | The L^p T1 theorem fails for the Hilbert transform and for one Riesz transform on doubling pairs; Remark 2 of the first paper refers to Nazarov's note for Haar multipliers. The second paper (read: abstract) has nothing new on Haar multipliers. The first is on sheet N004. |
| D. Chung, W. Huang, J. C. Moraes, M. C. Pereyra, B. Wick, *Weighted inequalities for t-Haar multipliers*, J. Geom. Anal. (2025), arXiv:2303.14556; D. Chung, J. C. Moraes, M. C. Pereyra, B. Wick, *Two-weight estimates for the square function and t-Haar multipliers*, J. Geom. Anal. (2025), arXiv:2501.16272 | 2023–2025 | Two-weight L² theory, uniform in the signs, for symbols σ_I (w(x)/⟨w⟩_I)^t; for w = 1 they recover the theorem of 1999. No statement on independence and no L^p result. Optional citation on sheet N005. |
| M. Alexis et al., *Haar basis testing*, arXiv:2309.03743; D. Chung, arXiv:2611.20497 (A₂ growth of dyadic paraproducts, 16 November 2026) | 2023, 2026 | Other operators. |

Sources: OpenAlex, works since 2024 that cite the 1999 paper (285 citing works in all), the 2008 paper, Vuorinen 2016 and 2017, Hytönen–Vuorinen, Lai–Treil and the 2025 paper of Alexis et al.; arXiv (five queries on Haar multipliers, martingale transforms and two weights); the stored lists of sweep 4 (arXiv since September, Hexagon, HAL, Zenodo through DataCite): no text since June 2026 on two-weight inequalities for Haar multipliers.

## 2. New source: the collections [V] and [M]

Searched by content (`rg`) over all texts of [V] (branches main, opus-research and work-research; 13,000 files; of the about 6,000 texts on `dot-research` only 28 data files are not in the copies, none on our subjects) and of [M] (all 682 entries, 2,274 files), and over the catalogue files: for every problem the names of the authors of the source and one to three key phrases of the question; also a list of all coauthors of Nazarov named in the collections, and 30 further author names (Kiselev, Shterenberg, Peller, Aleksandrov, Verbitsky, Frazier, Zumbrun, Holtz, Nacu, Keane, Mossel, Oberlin, Thiele, Shmerkin, Lyons, Craciun, Pantea, Ivanisvili, Volberg, Bowen, Kun, Sabok, Weilacher, Csóka, Hochman, Beckner, Ingham and others).

| Problem | Result |
|---|---|
| N166, N228 (WAT conjecture) | [M] `results/analysis-and-dynamical-systems/nazarov-shapiro-wat-conjecture/` (proof.md, note.tex), commit 1917e2d21, 22 December 2026, 12:18 UTC = **04:18 PT**: S^{*n} C_φ S^n → 0 weakly for every non-rotation φ (Herglotz representation of the diagonal coefficients, singular part excluded at parabolic boundary fixed points). Ours: 7 December, 18:31 PT. **Later independent proof**; one line on the sheets. Also in `sweep5_C.md`. |
| N167, N168 | [M] *Shapiro's hyperbolic commutant question* (22 December): another question. Nothing. |
| N193–N198 | [M] answers to questions of Lyons–Thom, Lyons–Steif and of Benjamini–Lyons–Peres–Schramm on factors of i.i.d. processes and determinantal processes (15 December); [V] measurable rounding of fractional matchings (Larson) and planar point processes without perfect matching (Holroyd). Other questions. Nothing. |
| N185, N186 | Only "Bernoulli factors" in ergodic theory (Boyle; Lyons–Thom). Nothing on Bernoulli factories. |
| N187 | [V] R456, a bounded orthonormal basis of Olevskii type: another question. Nothing. |
| N234 | [V] r390, a one-sided Turán bound on complex curves (Korevaar's problem): another question. Nothing. |
| N164, N165, N169–N184, N188–N192, N199–N209, N226, N227, N229–N233, N235–N237 | Nothing. |

## 3. Stage 2

Follows after 17:05 PT.

## 4. Limits

- The collections were searched by phrases and names; a text under unusual words can be missed. I did not read proofs, except the statement and the outline of the WAT note.
- Push times of [M] are those of the code host.
