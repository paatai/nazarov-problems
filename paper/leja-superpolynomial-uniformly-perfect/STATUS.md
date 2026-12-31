Curated by Paata Ivanisvili

# STATUS: paper/leja-superpolynomial-uniformly-perfect

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

**30 December 2026, 16:25 PT: later results; the paper stays FINAL.** Dated note added: polynomial growth is false for connected sets in general, also for the Leja sequences themselves (tau = 1): a continuum and all Leja sequences with one suitable first point (N162, theorem on connected sets on the sheet; `targets/leja-general-3/constructor_B10_v2.md`). The note also names the best bounds for the largest growth, exp(C log^2 n (1+loglog n)^7) from above and, for a continuum, exp(c (log n)^{5/4} (loglog n)^{-1/2}) from below (`constructor_B8_v2.md`, `constructor_B12_v2.md` there). This replaces the sentence on tau = 1 in the note of 14:38 PT below. No theorem and no proof changed. Place: Section 9.2(a) and (b). `main.tex` md5 a1d267ee7e3687ff03786141a0a98fa1 (before: c8a7f15b51ada77816d9c255e4ed9f50).

**30 December 2026, 14:38 PT: later results; the paper stays FINAL and is not changed.** Not in a paper: `targets/leja-general-3/constructor_B8_v2.md` and `constructor_B9_v2.md` (sheet N162, "The best known upper bound" and "Connected sets"). (1) For tau <= e^{-6} polynomial growth is false for tau-quasi Leja sequences of some continuum; for the Leja sequences (tau = 1) of connected sets the question is open. Question (a) in Section 9.2 concerns tau = 1 and stays open. (2) For all uniformly perfect sets Lambda_n <= exp(C log^2 n (1+loglog n)^7), n >= 3. It replaces exp(C log^3 n loglog n) in the notes in Sections 1.3 and 9.2(b).

**30 December 2026, 11:36 PT: a better upper bound; the paper stays FINAL.** Note added that the bound for all uniformly perfect sets is now exp(C log^3 n loglog n) (N162, theorem on the upper bound on the sheet; paper `leja-all-compact-sets`, draft at that time, final since 13:19 PT). No theorem or proof changed. Place: Section 1.3 (upper bounds for general sets) and Section 9.2(b). `main.tex` md5 c8a7f15b51ada77816d9c255e4ed9f50 (before: 7c596c564904d9421037a6148e71b3f6).

*A uniformly perfect plane set whose Leja points have Lebesgue constants of superpolynomial growth*. **Version 1.0, final**, 30 December 2026, 10:56 PT. Problem N162 (solved, the answer is no; after V. Andrievskii, F. Nazarov, J. Approx. Theory 275 (2022), arXiv:2111.04607, Section 2).

| | |
|---|---|
| Pages | 28, 11 references |
| `main.tex` | md5 7c596c564904d9421037a6148e71b3f6 |
| version 0.91, read by both auditors | md5 c62217dc404cc824e9ef58ee66a6c72d |
| `AUDIT_paper_1.md` (A1) | md5 8ea3640ce12e71139823e9dc58fabddc: 0 fatal, 0 major, 2 minor, 1 cosmetic |
| `AUDIT_paper_2.md` (A2) | md5 ff34812a626d1f56613c89b84ef08821: 0 fatal, 0 major, 3 minor, 1 cosmetic; its own programs were not delivered |
| `code_audit1/` | 15 further runs of the packaged program, made for this merge |

**Readers.** Both auditors derived every proof with all constants and found no error in a proof. No theorem became weaker, no proof changed, no number of a statement or formula changed. The merger is the author of audit 1. All readers are automated readers, not human referees.

## Main results

- **Theorem 1.** There is a uniformly perfect compact K in the plane such that for every Leja sequence of K and every A > 0 there are infinitely many n with min_(k<n)|w_n'(x_k)| <= n^(-A)||w_n||, hence Lambda_n >= n^A/diam K. K is totally disconnected.
- **Theorem 2.** Finite unions of arcs in the closed unit disc, uniformly perfect with one absolute constant, with log n <= C_1 M/sqrt(p) + 6 log M and a loss of at least e^M.
- **Not claimed:** the inequality for all large n; connected sets; a rate; tau-Leja sequences with tau < 1.

## Fixes of the two audits (all applied)

| No. | Source | Class | Place | What |
|---|---|---|---|---|
| 1 | A1-M1 | minor | Theorem 2 | normalization of K: "in the closed unit disc" |
| 1b | A1-M1 | minor | end of Section 6, proof of Theorem 2 | one sentence of proof for the normalization |
| 2 | A1-M1, A2-1 | minor | Section 1.2, after Theorem 2 | what follows from Theorem 2: no bound C n^C with C depending on the constant of uniform perfectness only; the lower bound for the Lebesgue constant; why a normalization is needed |
| 3 | A2-1 | minor | Section 1.3, after the list | the same correction: not "the exponents are not bounded" |
| 4 | A1-M2 | minor | Section 1.3, after the list | "not contained in a finite graph" was false (a totally disconnected compact plane set lies on a Jordan arc); true for the graphs, curves and arcs of the list |
| 5 | A2-2 | minor | Section 4.1, before (4.4) | the constants in eps_1 and in the products C_a eps_1 are absolute (by Section 1.5 they could have depended on eps_0) |
| 6 | A2-3 | minor | Section 8, last sentence | which runs are recorded in the folder code |
| 7 | A1-C1, A2-4 | cosmetic | proof of Lemma 5.1, last sentence | the central cluster never occurs for mu = M |

## Optional items (applied)

| No. | Source | Place | What |
|---|---|---|---|
| 8 | A1-O2 (A2, Section 2, item 1) | Section 1.2, after Theorem 1 | the numbers n do not depend on the Leja sequence; what is not claimed |
| 9 | A2-O1 | Section 1.3, first item of the list | one more class with polynomial growth: convex arcs [PL] |
| 10 | A2-O2 (A1, Section 4, item 8) | proof of Lemma 6.1, through the corridor | the condition on alpha written out |
| 11 | A2-O3 | end of the proof of Lemma 6.1 | the lower bound for M depends on p |

**Not applied** (reasons also in `REVISIONS.md`):
- A1, O1 (for every fixed tau in (0,1] a set K_tau that works for all tau-Leja sequences): the proof is complete in `AUDIT_paper_1.md`, but only one reader has seen it. It can be added in a later version after a second check.
- A2, optional item 4 (a column "margin" in Table 3): the two numbers, gain and d, stand side by side in the table.
- A2, Section 5, "one line on page 25 is about 3 pt too long": TeX reports no overfull box, also with a tolerance of 0.1 pt; the 3 pt come from the ligature "ff" in the text extraction.

**Checks of the merger.** The text of the new PDF was compared word by word with version 0.91: only the listed places differ. All 131 labels have the same numbers. Item 9: abstract of `paper/leja-plane` ([PL]). Item 10: B_0 >= 24 e^10 in the proof of Lemma 2.4, so alpha < 0.002. Section 8: the parameters of the 16 runs outside of Table 3 are not known to the merger; instead of them `code_audit1/more_runs.txt` has 15 documented runs with p = 4, 6, 8, 12, 16 and margins from 0.22 to 0.78. In all 15 the first pM returns are in the main clusters, layer after layer.

## Older records (version 0.91)

Source: `targets/leja-general-2/constructor_A2_up.md` (md5 17bed3ac62c782bebee8254feac3065b) with `constructor_A2_up_errata.md`; checks of the source: `targets/leja-general-2/AUDIT_U.md`.

### The issues of the two hostile audits of the target

| Issue | Place in the paper | Since |
|---|---|---|
| A1 F5 = A2 1, p >= P_0 | Lemma 2.4 | 0.9 |
| A2 2, factor 2 | first line of Section 3; (3.2) | 0.9 |
| A2 3, partial layers | (3.10) with proof, for every subset S of a layer; explicit form of Lemma 3.1(b) | 0.9 |
| A1 F1 = A2 4, radius 1.95 | proof of Lemma 6.1 | 0.9; reason added in 0.91 |
| A2 5, dependence on the outer clusters | Table 1, Steps 4 to 6 | 0.9; explicit list in 0.91 |
| A2 6, conditions on eta; choice of M | (E1), (E2), parts (b), (c) in the proof of Lemma 7.1 | 0.91 |
| A2 7 = A1 F4, supremum finite and attained | Step 3 | 0.91 |
| A1 F2, N <= e^(M/4) not used in Proposition 5.2 | no such remark in the paper | 0.9 |
| A1 F3, Harnack constants | Lemma 5.1 | 0.9 |
| A1 F6, K totally disconnected | Remark 7.3(b); after Theorem 1 | 0.9; 0.91 |

### Correspondence with the target

| Paper | Target | Remarks |
|---|---|---|
| Lemmas 2.1, 2.2, 2.3, 2.4 | Lemmas 1, 2, 3, 4 | |
| Section 3, Lemma 3.1 | Section 2, Lemma 5 | (b) has a new explicit form: excess = (a/2)k^2 + O(1+k) for k layers outside, 2\|k\| + O(1) inside, a = p log X. The three claims of the target follow, see (3.16), (3.17) |
| Lemmas 4.1, 4.2 | Lemma 6 and the text after it | the zeros of w are found by counting (N different zeros, degree N) |
| Lemma 4.3 | (3.5) | with proof |
| Lemma 4.4 | Lemma 7 | all sums written out |
| Lemma 5.1 | "Harnack chains" before Proposition 8 | new formulation: domain, removed discs, admissible points, dependence of the constant |
| Proposition 5.2, Steps 1 to 6 | Proposition 8, Steps 1 to 6 | same proof |
| Lemma 6.1, Proposition 6.2, Lemma 6.3 | Lemma 9, Proposition 10, Lemma 11 | the way through the corridor is proved with the strong Markov property |
| Lemmas 7.1, 7.2, proof of Theorem 1 | Lemma 13, (7.1), construction | same proof |

Notation: P_0, g, D_I, Lambda, Lambda_1, K_I, h_I of the target are B, Delta, N_I, L, R (sans serif), J_I, chi_I in the paper.

### Points without a proof in the paper

- Theorems quoted from other papers: Section 1.1 to 1.3 and 9.2 (all from published papers, from the preprint of Pouchol, or from final papers of this project). None of them is used in the proofs of Theorems 1 and 2. The consequences (a), (b) in Section 1.2 use the Hoelder continuity of the Green function (Carleson, Totik), the distances of the nodes ([PS], Section 2.3) and an inequality of the source.
- Section 1.4 explains the mechanism without proofs. Section 9.1 is a remark on the method.
- Section 8: 22 runs of small models; 18 with the predicted order, 4 not. The six runs of Table 3 were repeated with the packaged program on 30 December 2026.
- The mention of the unaudited Theorem 10 (`constructor_A2_single.md`) in Section 9.2 of version 0.9 has been deleted. Nothing in the paper refers to Theorems 8, 9, 10 of the target.

### References

The data of all entries are copied from the final papers `leja-planar-sets` and `leja-graphs-cantor` of this project; their STATUS files say which sources were opened. For this paper I did not open them again.
