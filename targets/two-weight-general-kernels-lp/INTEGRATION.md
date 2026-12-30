Curated by Paata Ivanisvili

# INTEGRATION — N017, version 2 of the package (theorem on the line, all 1 < p < ∞), 2026-12-30, 00:13 PT

This file replaces (a), (c), (d), (e) of `targets/two-weight-general-kernels/INTEGRATION.md` (package 1) and adds to its (b) and (f). The blind reconstruction of the proof for p = 2 is finished (30 December 2026, 01:28 PT, `targets/two-weight-general-kernels/blind_reconstruction.md`): no gap. The words in brackets of the first version of this file are removed (30 December 2026, 01:48 PT).

## (a) `problems.yaml`, entry N017

**our_status** (complete new field)

'verified (passed hostile audit and blind reconstruction) — partial. No unrefereed theorem is used. For p = 2 and all pairs of positive locally finite measures σ, w (common point masses allowed): (a) for every smooth kernel on ℝⁿ with |k(x,y)| ≥ c|x−y|^(−n), real, complex or vector-valued, for example the Beurling–Ahlfors kernel, boundedness from L²(σ) to L²(w) is characterized by the tests on polynomials of degree at most n times indicators of cubes; (b) for n = 1 and every such kernel, the two tests on indicators of intervals characterize boundedness; (c) for doubling measures and every smooth kernel that is elliptic in the sense of Stein, for example a single Riesz transform, the two tests on indicators of cubes characterize boundedness. No A₂ condition has to be assumed. The estimate behind this, for all smooth kernels by A₂ and tests on polynomials, is Theorem 3.1 of the unrefereed preprint of Li, Shen, Volberg and Wick (arXiv:2612.32079v1, December 2026); here it has an independent proof, which also covers matrix-valued measures without common point masses. On the line, for all 1 < p < ∞ and all pairs of measures: (d) for every smooth kernel with |k(x,y)| ≥ c/|x−y|, boundedness from L^p(σ) to L^p(w) is characterized by the two local quadratic (ℓ²-valued) tests on indicators of intervals; (e) for every smooth kernel, degenerate or not, the norm is bounded by the quadratic tests and the two quadratic Muckenhoupt–Poisson conditions. The passage from p = 2 to p ≠ 2 follows the method of the unrefereed preprint of Li, Sawyer, Shen and Wick (arXiv:2612.37913v1, 22 December 2026), with complete proofs; the case p = 2 is the estimate above. For all 1 < p < ∞, all n and all measures: if |k(x,y)| is comparable to |x−y|^(−n) and k is continuous in a scale invariant sense, then the one-tailed A_p conditions follow from the two local tests on indicators of cubes. For kernels Ω((x−y)/|x−y|)|x−y|^(−n) with continuous Ω this is true if and only if Ω has no zero; if Ω has a zero (for example for one Riesz transform, n ≥ 2), these conditions are not even necessary for boundedness. For doubling measures and Stein elliptic kernels each of the two local tests implies the A_p condition. There are a smooth degenerate kernel, bounded on L²(dx), and a pair of measures for which all tests on polynomials are finite although the operator is unbounded. New as far as we can tell: the proof of the estimate for p = 2; (a); (b) without the A₂ hypothesis for kernels that are not gradient elliptic; (d) for p ≠ 2 and all kernels other than 1/(x−y); the proof of (c), which was announced in 2023 by Alexis, Sawyer and Uriarte-Tuero with A₂ as a hypothesis and weakened by their corrigendum of 2024; the statement on local tests for general kernels in dimension n ≥ 2 and its converse; the last example. Known: the Hilbert transform, p = 2 (Lacey, Sawyer, Shen, Uriarte-Tuero; Hytönen; Sawyer and Wick); by unrefereed preprints of December 2026 the vector of Riesz transforms, for p = 2 by tests on indicators and for all 1 < p < ∞ by quadratic tests, which contains (d) for the Hilbert transform (Li, Sawyer, Shen, Volberg, Wick); for p = 2 and real smooth kernels on the line (e) is Corollary 5.5 of the second preprint. Open: for n ≥ 2 and p ≠ 2 a characterization for operators other than the vector of Riesz transforms; for n ≥ 2, p = 2 and arbitrary measures, whether tests on indicators suffice in (a); degenerate kernels and arbitrary measures; an analogue of the Cotlar–Sadosky criterion for other operators'

**short_title**: 'Two-weight singular integrals with general kernels: on the line quadratic tests on intervals characterize boundedness for all 1 < p < ∞; in ℝⁿ, p = 2, tests on polynomials; for doubling measures, p = 2, tests on cubes'

**target**: two-weight-general-kernels (the second target, two-weight-general-kernels-lp, is named on the sheet).
**papers**: two-weight-general-kernels, two-weight-quadratic-tests-line (new field).
**progress / result**: partial / partial (unchanged). **literature_status**: PARTIALLY SOLVED (unchanged).
**keywords**: add 'quadratic testing', 'common point masses', 'matrix-valued measures'.
**status_refs**: in the entry of arXiv:2612.37913 the new locator 'Thm 1.1; Cor. 5.5 (p = 2, real smooth kernels on the line, A₂ conditions and tests)'. New entry:

```yaml
  - label: 'E. T. Sawyer, B. D. Wick, Mathematika 73 (2027); Hilbert transform, 4/3 < p < 4: quadratic tests, under extended energy conditions and without common point masses'
    url: https://doi.org/10.1112/mtk.70158
    locator: abstract
```

## (b) `catalog/openness/A1_bellman.md`, block P043-Q1 / P077-Q1

First the line of package 1 (its (b)), then this new line:

- 2026-12-30: status word unchanged (PARTIALLY SOLVED). *Own result on the line for all 1 < p < ∞* (`targets/two-weight-general-kernels-lp/AUDIT.md`; hostile audit passed, blind reconstruction of the main theorem passed; both given the case p = 2, which has passed a hostile audit and a blind reconstruction too): for every smooth Calderón–Zygmund kernel with |k(x,y)| ≥ c/|x−y| and all pairs of locally finite measures, the two local quadratic tests on indicators of intervals characterize boundedness from L^p(σ) to L^p(w). For the Hilbert transform this is contained in the unrefereed preprint of Li, Sawyer, Shen and Wick (arXiv:2612.37913, Theorem 1.1), whose method is used; Corollary 5.5 there treats p = 2 and real smooth kernels on the line, with A₂ conditions as a hypothesis. Open: n ≥ 2 and p ≠ 2 for operators other than the vector of Riesz transforms; p = 2, n ≥ 2, arbitrary measures: tests on indicators; degenerate kernels and arbitrary measures; the Cotlar–Sadosky analogue.

## (c) What is still open in the printed question

| Part of the question | State after version 2 |
|---|---|
| The line, all 1 < p < ∞, non-degenerate smooth kernels, all measures | answered, by quadratic tests on intervals (p = 2: one interval at a time) |
| ℝⁿ, p = 2, non-degenerate kernels, all measures | answered, by tests on polynomials of degree ≤ n; whether tests on indicators suffice for n ≥ 2 is open (known for the vector of Riesz transforms, preprint) |
| ℝⁿ, p = 2, one elliptic direction, doubling measures | answered, by the two tests on cubes |
| **n ≥ 2, p ≠ 2, operators other than the vector of Riesz transforms** | open, for doubling measures too. The proof on the line does not extend; the constructor's notes (`log_A.md`, not audited) say where it stops |
| Degenerate kernels, arbitrary measures (one Riesz transform in ℝⁿ, n ≥ 2, is the main example), all p | open. "A_p and tests" cannot be a characterization for all such kernels (Theorem 2(iii), (iv) of the sheet). On the line Theorem 4(ii) gives a sufficient condition |
| Analogue of the Cotlar–Sadosky criterion | open |

## (d) Label

My opinion: "partial" stays, and no panel is needed now. The printed questions speak of a Calderón–Zygmund operator without a restriction on the dimension or on the kernel. Two rows of the table that belong to them are open (n ≥ 2 with p ≠ 2; degenerate kernels). On the line the question of the second source, a condition for L^p(u) → L^p(v), is answered for every non-degenerate smooth kernel and every 1 < p < ∞.

## (e) Why an own short paper

1. `paper/two-weight-general-kernels` (26 pages) is finished and waits for its checks. A new part of about 11 pages would open it again.
2. The method is different, and so are the credits: Sections 3 to 6 of the new paper follow Sections 2 and 3 of arXiv:2612.37913, while the first paper is independent of that preprint. In a paper of its own this can be said clearly.
3. The new proof uses the first paper only once, as a black box (Theorem 1.1 there for n = 1). If the check of that theorem fails, only one sentence changes: Corollary 5.5 of arXiv:2612.37913 is a second source.

`paper/two-weight-quadratic-tests-line`: 15 pages, complete proofs, version 1.0 (final, two paper audits merged).

## (f) Files (all under `EX/integration/n017v2/`, with the paths of the repository)

| File | md5 | Action |
|---|---|---|
| `problems/N017-real-variable-two-weight-characterization-for-ca/problem.tex`, `problem.pdf` | 18ff45911f2e1bf6a15a03184fa73f1b | replace (final; the three places marked `% BLIND` are changed) |
| `paper/two-weight-quadratic-tests-line/` (`main.tex`, `main.pdf`, `STATUS.md`, `REVISIONS.md`, two audits, `code_audit1/`) | c77f74545263b57efe55e5d1bad83205 | new, version 1.0 |
| `paper/two-weight-general-kernels/main.tex`, `main.pdf`, `STATUS.md` | 3cba0d8b09abbad214d9b5705bc10694 | version 0.91 in place of version 0.9 of package 1 (credits and one reference only; `work/paper/gk_edit.py` makes the same changes in a later version) |
| `targets/two-weight-general-kernels-lp/` | see its `AUDIT.md` | new, complete |
| `targets/two-weight-general-kernels/AUDIT.md`, `INTEGRATION.md` | – | as in package 1, with the result of the blind reconstruction and a reference to this target |
| `targets/two-weight-general-kernels/blind_reconstruction.md`, `code_blind/` | 92c6d3441d896c27511da1a55e90149f | new |
| `SHEET_READY.txt`, `PROGRESS_integrator.md`, `DONE.txt`, `work/` | – | not for the repository |

## (g) Not done, and what follows for other files

1. `paper/two-weight-quadratic-tests-line` is final (version 1.0, two independent paper audits merged on 30 December 2026); the audits of `paper/two-weight-general-kernels` are not merged yet. Theorem 1 of the constructor (all kernels, sheet Theorem 4(ii)) was not given to the blind reader; the sheet and AUDIT.md say so.
2. Items 2 to 5 of (f) in the INTEGRATION.md of package 1 stay valid.
3. Sheets N004 and N019 and the paper `bumps-for-measures` mention the quadratic tests for the Hilbert transform and the Riesz transforms with a reference to N017. No change is needed.
4. The two papers cite each other: [QL] in `two-weight-general-kernels`, [GK] in `two-weight-quadratic-tests-line`. If a title or the number of a theorem changes (Theorems 1.1, 1.2, 1.3, 1.4 and Proposition 8.2 of the first paper are quoted), change it in both.
