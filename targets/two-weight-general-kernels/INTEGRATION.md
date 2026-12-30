Curated by Paata Ivanisvili

# INTEGRATION — target `two-weight-general-kernels` (N017), 2026-12-29, 22:40 PT

**Superseded in (a), (c), (d), (e) by `targets/two-weight-general-kernels-lp/INTEGRATION.md` (version 2 of the package, 2026-12-30).** The rest of this file is unchanged, except that the blind reconstruction is entered (30 December 2026, 01:48 PT).

The blind reconstruction of the new proof is finished (30 December 2026, `blind_reconstruction.md`): all three claims are proved, Claims 1 and 3 with the statements of the key lemmas given. The words in brackets of the first version of this file are removed.

## (a) `problems.yaml`, entry N017

**our_status** (complete new field)

'verified (passed hostile audit and blind reconstruction) — partial. No unrefereed theorem is used. For p = 2 and all pairs of positive locally finite measures σ, w (common point masses allowed): (a) for every smooth kernel on ℝⁿ with |k(x,y)| ≥ c|x−y|^(−n), real, complex or vector-valued, for example the Beurling–Ahlfors kernel, boundedness from L²(σ) to L²(w) is characterized by the tests on polynomials of degree at most n times indicators of cubes; (b) for n = 1 and every such kernel, the two tests on indicators of intervals characterize boundedness; (c) for doubling measures and every smooth kernel that is elliptic in the sense of Stein, for example a single Riesz transform, the two tests on indicators of cubes characterize boundedness. No A₂ condition has to be assumed. The estimate behind this, for all smooth kernels by A₂ and tests on polynomials, is Theorem 3.1 of the unrefereed preprint of Li, Shen, Volberg and Wick (arXiv:2612.32079v1, December 2026); here it has an independent proof, which also covers matrix-valued measures without common point masses. For all 1 < p < ∞, all n and all measures: if |k(x,y)| is comparable to |x−y|^(−n) and k is continuous in a scale invariant sense, then the one-tailed A_p conditions follow from the two local tests on indicators of cubes. For kernels Ω((x−y)/|x−y|)|x−y|^(−n) with continuous Ω this is true if and only if Ω has no zero; if Ω has a zero (for example for one Riesz transform, n ≥ 2), these conditions are not even necessary for boundedness. For doubling measures and Stein elliptic kernels each of the two local tests implies the A_p condition. There are a smooth degenerate kernel, bounded on L²(dx), and a pair of measures for which all tests on polynomials are finite although the operator is unbounded. New as far as we can tell: the proof of the estimate for p = 2; (a); (b) for kernels that are not gradient elliptic; the proof of (c), which was announced in 2023 by Alexis, Sawyer and Uriarte-Tuero with A₂ as a hypothesis and weakened by their corrigendum of 2024; the statement on local tests for general kernels in dimension n ≥ 2 and its converse; the last example. Known: the Hilbert transform, p = 2 (Lacey, Sawyer, Shen, Uriarte-Tuero; Hytönen; Sawyer and Wick); by unrefereed preprints of December 2026 the vector of Riesz transforms, for p = 2 by tests on indicators and for all 1 < p < ∞ by quadratic tests (Li, Sawyer, Shen, Volberg, Wick). Open: a characterization for p ≠ 2 for other operators; for n ≥ 2 and arbitrary measures, whether tests on indicators suffice in (a); degenerate kernels and arbitrary measures; an analogue of the Cotlar–Sadosky criterion for other operators'

**short_title**: 'Two-weight singular integrals, p = 2: tests on polynomials characterize boundedness for all non-degenerate kernels, tests on indicators on the line and for doubling measures; all p: local tests imply the A_p conditions if the kernel has no zero direction'

**target**: two-weight-general-kernels. **progress / result**: partial / partial (unchanged). **literature_status**: PARTIALLY SOLVED (unchanged). **status_refs**: unchanged. **keywords**: add 'common point masses', 'matrix-valued measures'.

## (b) `catalog/openness/A1_bellman.md`, block P043-Q1 / P077-Q1, one new line

- 2026-12-29: status word unchanged (PARTIALLY SOLVED). *Own result, p = 2, now unconditional* (`targets/two-weight-general-kernels/AUDIT.md`; hostile audit and blind reconstruction passed): the bound for all smooth Calderón–Zygmund kernels by the one-tailed A₂ conditions and tests on polynomials times indicators of cubes (Theorem 3.1 of the unrefereed preprint arXiv:2612.32079v1) has an independent proof for all pairs of locally finite measures, common point masses included. So the three characterizations recorded on 2026-12-22 no longer depend on a preprint: non-degenerate kernels in ℝⁿ by tests on polynomials; non-degenerate kernels on the line by tests on intervals; doubling measures and Stein elliptic kernels by tests on cubes. Open: p ≠ 2 for other operators than the Hilbert and the vector Riesz transform; tests on indicators for n ≥ 2 and arbitrary measures; degenerate kernels; the Cotlar–Sadosky analogue.

## (c) What is still open in the printed question

The printed question has two parts. Source (b): a necessary and sufficient condition on the weights such that "a Calderón–Zygmund operator T: L^p(u) → L^p(v) is bounded"; source (a): a "real variable" condition for "more general Calderón–Zygmund operators", and, in the footnote, a generalization of the Cotlar–Sadosky condition to other operators.

| Part of the question | State after this target |
|---|---|
| p = 2, non-degenerate kernels, all measures | answered, by tests on polynomials of degree ≤ n; on the line by tests on intervals |
| p = 2, one elliptic direction (one Riesz transform), doubling measures | answered, by the two tests on cubes |
| p = 2, tests on indicators only, n ≥ 2, arbitrary measures, kernels other than the vector of Riesz transforms | open. This is a question about a better form of the condition, not about its existence |
| p = 2, degenerate kernels, arbitrary measures (one Riesz transform in ℝⁿ, n ≥ 2, is the main example) | open. By Theorem 2(iii), (iv) of the sheet neither "A₂ and tests" nor "tests" can be a characterization for all such kernels. What could replace them is not known. A single Riesz transform is a Calderón–Zygmund operator in the sense of the sources |
| p ≠ 2, non-degenerate kernels | open on the sheet. Known: tests imply the A_p conditions; scalar tests do not suffice (Alexis, Luna-Garcia, Sawyer, Uriarte-Tuero). For the Hilbert transform and the vector of Riesz transforms quadratic tests suffice (unrefereed preprint, not checked by us). A draft of constructor bc-cd9898e5 (`two-weight-general-kernels-lp/constructor_A.md`, md5 312c156f1c6cb78c39de083509b274c8, 22:36 PT) claims this for all non-degenerate kernels on the line and all 1 < p < ∞. It is not frozen, not audited, and not used here. Its log calls the case n ≥ 2 with arbitrary measures open |
| p ≠ 2, degenerate kernels | open |
| Analogue of the Cotlar–Sadosky criterion | open. Nothing in this target bears on it |

## (d) Should a panel vote on the label?

My opinion: not now. The label "partial" is right after this target. The new result removes a condition; it does not close one of the open rows above, and three of them belong to the printed text itself (p ≠ 2, degenerate kernels such as one Riesz transform, the Cotlar–Sadosky analogue). A vote makes sense if the case p ≠ 2 is settled for all non-degenerate kernels in every dimension, or at least on the line after its checks. Then the panel would have to decide two questions of reading: (1) is a theorem for non-degenerate kernels, together with Theorem 2(iii), (iv), an answer for "a Calderón–Zygmund operator"? (2) does the footnote on Cotlar and Sadosky belong to the question, or is it a remark? I am the integrator and the third reader of the proof, so I should not be a member of that panel.

## (e) Files (all under `EX/integration/n017/`, with the paths of the repository)

| File | Action |
|---|---|
| `problems/N017-real-variable-two-weight-characterization-for-ca/problem.tex`, `problem.pdf` | replace (the three places marked `% BLIND` are changed in version 2 of the package) |
| `paper/two-weight-general-kernels/main.tex`, `main.pdf`, `STATUS.md` | new |
| `targets/two-weight-general-kernels/AUDIT.md`, `INTEGRATION.md` | new; the constructor's files, the statements for the blind reader, the hostile audit with its code, and the blind report come from the exchange folder |
| `SHEET_READY.txt`, `STARTED.txt`, `DONE.txt`, `work/` | not for the repository |

## (f) Not done, and what follows for other files

1. `paper/two-weight-general-kernels` is final (version 1.0, two independent paper audits merged on 30 December 2026).
2. Proposed one-line additions (I did not edit these files): `targets/two-weight-t1-corollaries/AUDIT.md`, "Open", last item "a refereed proof of (H)": "(H) has now an independent proof in `targets/two-weight-general-kernels`"; the same in `targets/two-weight-tests-2/AUDIT.md`, where Corollary 4 is no longer conditional.
3. The coordinator's files `README.md`, `OPEN_STATUS.md`, `PROGRESS.md` mention N017 with the words "conditional" or "given a preprint"; they follow the yaml text above.
4. Sheets N013 and N019 cite the preprint only for the vector of Riesz transforms and for credits; no change is needed.
5. The paper cites the N013 paper (`paper/matrix-two-weight-cauchy`) as [MC], "unrefereed preprint". If its title changes, change it there.
