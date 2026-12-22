Curated by Paata Ivanisvili

# Forward audit 11: N186, N188, N196

FIRST VERSION (15:44 PT, 22 December 2026; started 15:26 PT). Rules: hostile reading of the entries that are counted as "solved here". None of the three problems is own earlier work of this reader.

| Problem | Verdict | Question fully answered? | Audit / blind files | Own attack, one line | Text changes |
|---|---|---|---|---|---|
| N186 | **KEEP, TEXT** | Yes, in both readings (sup over p; every p), every α > 0, all f:[0,1]→(0,1), "if and only if". The condition contains a free choice (rankings); this is said in the sheet head, in `our_status` and in the README row | `audit_hostile_A.md` (VALID); `blind_reconstruction_B.md` (Theorem 1 complete: necessity level 1, sufficiency level 2); `blind_reconstruction_A.md` (all the rest). Theorem not changed since. One item (Corollary F(b)) has the hostile audit only; the sheet says so | Tested on polynomials, x^β at 0, cusps, kinks, B^{2α}_{∞,1}, one sequence of bumps: no contradiction | Credit to C. D. Long: one sentence claims too much, two debts are not named, one phrase is too narrow (T1, T2); one outdated status line (T3); two sentences in the papers (T4, T5) |
| N188 | **KEEP** | Yes, "no", under the two literal readings (N1) and (N2) of "without resonance"; open under (N3), and this is said in the sheet head, in `our_status` and in the README row | `audit_hostile_A.md` (VALID); `blind_reconstruction_A.md` (level 1, Theorems 1–3); `blind_reconstruction_A2.md` (level 1, second part). Main theorem not changed since | All constants recomputed; example (3) also by exact counting of coincidences at finite level (n = 16 is enough) | none |
| N196 | **KEEP** | Yes: "if and only if" for every infinite finitely generated group and every finite generating set; both questions (the only exception? every one-ended Cayley graph?) | `audit_hostile_A.md` (VALID); `blind_reconstruction_A.md` (level 1, own complete proof). Theorem not changed since | Parity argument for ℤ⋉Δ, dihedral and even cases, cliques with one outgoing edge per vertex, main steps of Theorem 2: no gap | none |

## N186

1. *Source.* arXiv:0808.1936 v3, p. 28: the quotation is exact and complete; there f:[0,1]→(0,1), and N counts the tosses of the p-coin and of the fair coin; the sheet covers this model.
2. *Is anything claimed that is Long's?* The list of his results on the sheet is exact, and none of his theorems is claimed. But "New are the disjoint bumps" is too much: in the proof of his Theorem 2.5 the supports are already disjoint; only his Proposition 2.7, for (P), has overlapping trees (T1).
3. *Debts that are not named.* The key step of the necessity was "suggested" by his Lemma 2.6 (our own words in `catalog/recheck/deep_check_N186_B.md`, Section 5.9; `paper/factory-moments-characterization/AUDIT_paper_1.md`, line 58, calls it an averaged form of our lemma). The inequality |f(x)−f(0)| ≤ E₀min{1,xN} is in the proof of his Proposition 1.2. Neither the sheet nor the paper says this (T1, T4).
4. *Label.* A reader who takes "which functions f" literally can say that his Theorem 1.1 (12 December) already is a necessary and sufficient condition. The sheet answers this fairly: it is dual to the definition, and he writes himself that it is no "characterization by intrinsic smoothness". I keep "solved", with the ranking in the headline.
5. *Preprint today:* still version 1. New submissions on Bernoulli factories up to 22 December 2026: nothing on moments.

## N188

1. *Source.* arXiv:0905.3850, pp. 18–19: quotation exact. The question has no condition for several ratios; the sheet lists three, and "disproved" holds for the condition that is used for sets in the sentence before the question.
2. *Strongest objection:* all examples contain an exact relation between the ratios, so they do not touch the reading (N3). This is said at every place where the label stands.
3. *Prior art.* arXiv:2611.00962 (still version 1) asks for a Diophantine condition, calls a bound for slices under (N3) alone "plausible" and has no example in which the L^q identity fails; the description on the sheet is right.

## N196

1. *Sources.* arXiv:0911.0092 v3, p. 2, and arXiv:2106.01988 v2, Section 1 and Question 1.5: quotations exact.
2. *Dependence on others:* non-amenable groups (refereed), bipartite graphs (preprint of 2021, not yet published in a journal; the case that is used has a complete proof in our paper). Both are named on the sheet and in `our_status`.
3. *Different question:* Borel matchings at every point; it is separated clearly.

## Text changes (exact old and new text: `/tmp/coord/forward/11.md`)

T1 sheet N186, "Credit". T2 sheet N186, item on Long's preprint. T3 `catalog/openness/G_prob_comb.md`, status line of P047-Q2, then rebuild `OPEN_STATUS.md` (its table still says UNCLEAR). T4 `paper/factory-moments-characterization/main.tex`, Section 1.6 (credit). T5 `paper/factory-moments/main.tex`, Section "What remains open" (the characterization exists now).
