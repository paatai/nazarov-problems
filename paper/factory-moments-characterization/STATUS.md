Curated by Paata Ivanisvili

# Paper status: factory-moments-characterization (problem N186)

**Status: draft 1, before the paper audits.** Written on 22 December 2026, 05:45 to 06:25 PT. The blind reconstruction of the target was still running; if it finds something, the text has to be changed.

**Title:** Bernoulli factories with a finite moment: a characterization by local polynomial approximation
**Pages:** 24
**Target:** `targets/bernoulli-factory-moments-2/`; sheet `problems/N186-bernoulli-factories-with-a-finite-th-moment-of-t/`

| File | md5 |
|---|---|
| `main.tex` (1098 lines) | df96965d509e37187744af788a8f2657 |
| `main.pdf` (24 pages) | b892fbd88428bec17c78e2df24612edc |

Build: pdfTeX (TeX Live), three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes. Only `main.tex`, `main.pdf` and this file were written here. No git command that writes was run.

The writer read every proof line by line while transcribing it. The inequalities (2.1), (2.2), (b) and (c) of Section 2.1, those of Lemma 2.1(a), the claim in the proof of Lemma 2.2 and L <= 36 D in Lemma 3.4 were also tested at 400,000 random points in the form in which they are printed: no violation (control only, no part of the proof). Bibliographic data were checked with Crossref, zbMATH and arXiv on 22 December 2026, except [DL] and [An], which are taken from `paper/factory-moments`. The statements quoted from Nacu and Peres, Holtz, Nazarov and Peres, Taylor, Long, and Latuszynski et al. were read at the source; what is said about Abraham and Berk, Farrell, Le Cam and [An] is taken from the text of `paper/factory-moments`, which both of its audits checked.

## Sources (md5)

| File | md5 |
|---|---|
| `targets/bernoulli-factory-moments-2/constructor_A.md` | 9119fd8d710ef3ae6e020f95f2bda513 |
| `targets/bernoulli-factory-moments-2/audit_hostile_A.md` (all VALID; "N186 is solved") | 407c4159fcaf6c77ec71761f687bd0ff |
| `targets/bernoulli-factory-moments-2/blind_statements_A.md` | 67b6acae508250371b07793505cf94e4 |
| `targets/bernoulli-factory-moments-2/blind_hints_A.md` (not used) | 9f416fb09e7b8242a067a3284ceb71fb |
| `targets/bernoulli-factory-moments-2/SKETCH.md` | c999f1d986a8a2c7bb75dcc3ca11ac22 |
| `targets/bernoulli-factory-moments-2/blind_reconstruction_A.md` | did not exist at 06:22 PT |
| `problems/N186-.../problem.tex` | e0ca29f84fca982929d37127f02e56f3 |
| `paper/factory-moments/main.tex` (version 2, cited as [FM]) | 6bff08f852b01ee5894a64b21b8918cf |
| `paper/bernoulli-factory/main.tex` (cited as [BF]) | f345aa5d72266b4d59d91bfe0b150246 |
| `catalog/recheck/deep_check_N186_A.md` | 590b9b4a4d9acafaa9784cc1ae7584da |
| `catalog/recheck/deep_check_N186_B.md` (first characterization, by majorants; origin of Section 6) | f4bc5ae93d274b3bb588b96c01f2cb5e |

## Why a separate paper, and not version 3 of `paper/factory-moments`

1. Another theorem. The earlier paper studies one global condition, the sum of k^(2 alpha - 1) E_k(f): it is sufficient and not necessary; examples; a sufficient local condition. Its "Scope" says that it does not characterize the property. The new paper gives the characterization, for every alpha > 0, in the uniform and in the pointwise reading.
2. Another method. The earlier paper works with consistent polynomial envelopes. The new proof uses stopping rules, likelihood ratios and bounded unbiased estimators. No proof of the earlier paper is used; it is cited only for the facts on the classical conditions (Theorems A and B, Theorem 7.6, Proposition 7.9, Remark 7.10).
3. Length. The earlier paper has 25 pages and is finished; the new proofs need about 18 pages. A common paper would have more than 45 pages, and its main theorem would come at the end.
4. The earlier paper needs only a few changed sentences (list below).

## Contents, and where the statements come from

| Paper | Source (`constructor_A.md`) | Checks so far |
|---|---|---|
| Theorem 1.1, Theorem 1.4 (characterization; four equivalent forms; all alpha > 0; (U) and (P)) | Theorem 1, Sections 2 to 7 | hostile audit VALID; blind reconstruction running |
| Theorem 1.2 (bounded sums with tails of order 2 alpha, times a factor o((log log)^alpha), do not give (P)) | Theorem 2, Section 8 | same |
| Corollaries 1.5, 1.6, 1.7, 1.8, Proposition 1.9 | Corollaries A; B and C; D; E; F | same |
| Lemma 2.3 (fair tosses; the model of the source) | Section 2.5 | hostile audit |
| Theorem 6.1 (bounded unbiased estimator with the tail C M_n) | Section 6 | hostile audit |

**Statements that are not in `blind_statements_A.md`; each has a complete proof in the paper, and the paper audits must check it:**
- Remark 7.4 (for alpha > 1 the condition at the end points follows from the rest, uniform case): `constructor_A.md`, Section 7.2, Step 1; hostile audit.
- Remark 9.1 (weighted local sums with kappa < 2 alpha are sufficient): the statement is Theorem 7.6(a) of `paper/factory-moments` up to the form of the local errors (two checks there); the short derivation from Corollary 1.6(a) is new here and was checked only by the writer.
- Remark 9.2(b) (one-sided cusp, all alpha > 0): fix 2 of the hostile audit. Remark 9.2(c) (x^alpha and x log(e/x); the condition at the end points cannot be omitted for alpha <= 1): in `constructor_A.md`, Section 9, only as a test example without details; the proof here was checked only by the writer (and numerically, four cases, p down to 10^(-6): the sums stay below 0.4).
- Proposition 10.1 (in the uniform case the choice of the rankings can be removed by compactness; quasi-seminorm): remark of the hostile audit, found and proved by one reader; the writer checked the proof line by line. Second check of the statement: the writer only.

## Corrections of the hostile audit, all included

1. Credits for the construction in Section 6: Latuszynski, Kosmidis, Papaspiliopoulos and Roberts (coin from an unbiased estimator), Taylor and Koskela et al. (random choice of a correction), McLeish, Rhee and Glynn, Micchelli (Boolean sums of Bernstein operators): Section 1.6. Credit to Long (Theorem 2.1 and Proposition 2.4) directly after Corollary 1.6.
2. Integers alpha: the example is (x - 1/2)_+^(2 alpha), not |x - 1/2|^(2 alpha) (Remark 9.2(b)).
3. The literature is described as in the audit: dual characterization, necessity in the interior and failure of the local condition are due to Long (unrefereed preprint).
4. The free ranking of the scales is in the abstract; "windows of the size n^(-1/2) are not enough" in place of "the iterated logarithm is unavoidable".
5. Not claimed: that the criterion is a classical Besov condition (Section 1.5 says for each space what is true), that it is explicit, that the choice can be removed for (P).
Optional points used: Question 3 of Nacu and Peres (after Corollary 1.7), the remark on compactness (Proposition 10.1), one explanation of the form with a stopping rule (after Theorem 1.4).

## Deviations from the report

- Notation: the condition at the end points is called (E_alpha); probabilities phi_0, phi_1 instead of kappa_0, kappa_1; auxiliary times J_e instead of K_e; the factor in Theorem 1.2 is phi instead of omega; nodes of the tree are called t.
- Order: Theorem 1.1 states only the criterion with rankings; the four equivalent forms are Theorem 1.4.
- Small changes in proofs: moments of X_N - x from (2.1) and (2.3) instead of Rosenthal's inequality (Lemma 6.3); Lagrange interpolation instead of the inequality of Remez (Proposition 1.9(a)); a proof by mollification for the Lipschitz property (Corollary 1.7(b)); a(p) >= p/2 instead of p/4 (Lemma 7.1).
- Left out: the dual inequality with a maximal function (Section 10 of the report), and the exponent kappa = 2 alpha for the weighted local sums (Theorem C of `deep_check_N186_B.md`; one check only). Proposition 1.9(c) says only that this condition is not necessary.

## What a referee should check first

1. Lemma 3.2, Step 2: the iteration and the comparison with v^beta (nv)^(-gamma), uniformly as p tends to 0.
2. Lemma 3.4: the three cases, p much smaller or much larger than y near an end point.
3. Lemma 5.1, Step 2: on each level the total loss of undecided mass is at most log 2.
4. Theorem 6.1, Step 3: order of the parameters B, eps, lambda, K, kappa; (6.5); the two ranges of k.
5. Lemma 7.2(b): the function g near 0 for alpha > 1.
6. Lemma 7.3 (T3): the passage from the funnel at x to the funnels at p without monotonicity of the widths.
7. Section 8: one function f for all systems of widths; only the point p depends on the system.
8. Proposition 1.9(a): the ranking centred at min{m, |y - 1/2|^(-2)}.
9. Section 1.6: numbers of the theorems of Long, Taylor, [FM].

## Outdated places in `paper/factory-moments` (version 2; not changed here)

- Abstract, last sentence: "A characterization by the smoothness of f remains open."
- Section 1, "Scope": the reference to Section 7.5 for what remains open; a pointer to the new paper is needed.
- Section 7.5, last paragraph: "What remains open is an answer in the form expected in [HNP] ...".
- The sentence after Theorem 7.6 that the case kappa = 2 alpha is not known is not touched by the new paper (see "Left out").

## Open points named in the paper (Section 10.2)

A criterion without a free choice, for example a formula for the best rankings; the pointwise case without a choice even in the formal sense; functions that take the values 0 or 1.
