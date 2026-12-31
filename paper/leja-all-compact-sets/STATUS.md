Curated by Paata Ivanisvili

# STATUS: paper/leja-all-compact-sets

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

**30 December 2026, 16:25 PT: later results; the paper stays FINAL.** Dated note added: polynomial growth is false for connected sets in general, also for the Leja sequences themselves (tau = 1): a continuum and all Leja sequences with one suitable first point (N162, theorem on connected sets on the sheet; `targets/leja-general-3/constructor_B10_v2.md`). The note also names the best bounds for the largest growth, exp(C log^2 n (1+loglog n)^7) from above and, for a continuum, exp(c (log n)^{5/4} (loglog n)^{-1/2}) from below (`constructor_B8_v2.md`, `constructor_B12_v2.md` there). This replaces the sentence on tau = 1 in the note of 14:38 PT below. No theorem and no proof changed. Place: Section 7, questions 1 and 3. `main.tex` md5 1e6e48b7e78c3701a9f4c229e0f20df0 (before: cbe04c5205cef7f8c33bbe3e2949ac51).

**30 December 2026, 14:38 PT: later results; the paper stays FINAL and is not changed.** Not in a paper: `targets/leja-general-3/constructor_B8_v2.md` and `constructor_B9_v2.md` (sheet N162, "The best known upper bound" and "Connected sets"). (1) For all uniformly perfect sets Lambda_n <= exp(C log^2 n (1+loglog n)^7), n >= 3. This improves Corollary 3 by one factor log n. Theorem 1 stays true, and its bound is still the better one if delta_n is extremely small. (2) For tau <= e^{-6} polynomial growth is false for tau-quasi Leja sequences of some continuum; for the Leja sequences (tau = 1) of connected sets the question is open. Older than these results: Section 7, questions 1 and 3, as far as they name the best bound.

*Lebesgue constants of Leja points in the plane: an upper bound for all compact sets*. **Version 1.0, final**, 30 December 2026, 12:48 PT. Problem N162 (solved, the answer is no; this paper treats the size of the growth, a question of our own; after V. Andrievskii, F. Nazarov, J. Approx. Theory 275 (2022), arXiv:2111.04607).

| | |
|---|---|
| Pages | 15, 15 references, `amsart` |
| `main.tex` | md5 cbe04c5205cef7f8c33bbe3e2949ac51 |
| version 0.9, read by both auditors | md5 55bd4de6554bb777cc4ea5e9218ad6b5 |
| `AUDIT_paper_1.md` (A1) | md5 5320bc0dc4ce6ba0da2923c6da6f078f: 0 fatal, 0 major, 1 minor, 5 cosmetic, 2 optional |
| `AUDIT_paper_2.md` (A2) | md5 f5136ed6c49e26269074bc597e33c79a: 0 fatal, 0 major, 6 minor, 1 cosmetic, 6 optional |
| Build | three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull or underfull boxes |
| `code/` | programs of the paper, unchanged (evidence only) |
| `code_audit1/`, `code_audit2/` | tests of the two auditors with output (evidence only) |

**Readers.** Both auditors derived every proof again with all constants and found no error, also at the points that only one reader had seen in version 0.9. No theorem became weaker, no proof changed except for one letter (No. 11), no number of a statement or formula changed. The merger is the author of audit 1. All readers are automated readers, not human referees.

## Main results

- **Theorem 1.** For every infinite compact K, every tau-Leja sequence, n >= 2, k < n: ||w_n|| <= diam K (e diam K/delta_n)^{s_n} |w_n'(x_k)|, s_n = C(tau) log^2 n log(2+log n), delta_n = smallest distance between two of x_0,...,x_n; the same bound for Lambda_n; a lower bound for |w_n(z)| at all points z of the plane.
- **Corollaries 2, 3.** Regular sets with n G(d) <= 1: Lambda_n <= exp(C log(e/d) log^2 n log(2+log n)), and the points in all windows of indices are distributed like the equilibrium measure up to the same error; uniformly perfect sets: exp(C log^3 n loglog n).
- **Theorem 4.** Weighted Leja sequences: (a) the exponent C(1+log(1/tau)) sqrt(n) for every weight; (b) no exponent smaller than c sqrt(n)/log n is possible for weights that depend on n; (c) an Ahlfors regular continuum with the loss exp(c log^2 n).
- **Corollaries 5, 6.** One fixed continuous weight: exp(C sqrt(n) log n). The quotient I_tau of the Key Lemma for separated points of the plane: log I_tau <= C(1+log(1/tau))(D/Delta)log(eD/Delta), and log I_1 >= c D/Delta occurs.

## Fixes of the two audits (all applied; exact texts in `REVISIONS.md`)

| No. | Source | Class | Place | What |
|---|---|---|---|---|
| 1 | A1-C2 | cosmetic | abstract, third sentence | log log n needs n >= 3 |
| 2 | A2-6 | minor | abstract, last but one sentence | the lower bound is for weights that depend on n; the constant in the upper bound does not depend on the weight |
| 3 | A1-C3 | cosmetic | Section 1.2, sentence before Theorem 1 | the exponent of the theorem, for all n >= 2 |
| 4 | A2-5 (A1-O2) | minor | Section 1.3, before Theorem 4 | why the trivial bound holds for weighted sequences, and with which factor |
| 5 | A1-C4 | cosmetic | Theorem 4(c) | the constants c and C are introduced |
| 6 | A2-4 | minor | Section 1.3, after Corollary 5 | the case Q = 0 is a result of the companion paper [PL]; merger: 'In Corollary 5' instead of 'In the corollary', because the new sentence ends with Corollary 3 |
| 7 | A2-3 | minor | Section 1.4, first paragraph | credit: the average over choices of the reference points is in [AN, Section 5] |
| 8 | A1-C1 | cosmetic | Section 1.4, end of the first paragraph | the additional cost for tau < 1; wording by the merger |
| 9 | A1-M1 | minor | Section 1.4, formula (1.6) | the middle term is not what the proof gives |
| 10 | A2-1 | minor | Section 1.4, end of the paragraph on weighted sequences | credit: the configuration is from [PC, Section 8] |
| 11 | A2-7 | cosmetic | proof of Lemma 4.4 | the letter of the Lebesgue constant is not used for a second purpose: Lambda becomes theta at all 11 places of this proof |
| 12 | A1-O1 | optional | remark in Section 4.5 | why K may be finite (stated in Section 1.2) |
| 13 | A2-2 | minor | Section 6.3, before Lemma 6.2 | credit: the case \|zeta\| = 1 of part (b) is known, too |
| 14 | A1-C5 | cosmetic | Section 7, question 3, last sentence | why (3.4) is a statement on weighted sequences, too |
| 15 | A2-4 | minor | references | new entry [PL] |

**Differences from the texts of the reports.** No. 4: both reports have a text for this place; the one of A2 is used, because it gives the reason. No. 6: "In Corollary 5" instead of "In the corollary". No. 8 and 12: small changes of wording by the merger, who wrote both proposals.

**Not applied** (optional items of A2; none of them concerns the correctness):
- 1 (a shorter proof of the second part of Lemma 6.2(c), for |zeta| >= 2) and 2 (an explicit constant in Proposition 4.1): the printed statements are correct and sufficient; new text would need one more reader.
- 3 (one more sentence on [AN] in the introduction) and 4 (such d exists for every n, because G(d) tends to 0): not necessary; no exact text in the report.
- 5 (the base e diam K/delta_n in the abstract): settled by No. 1. For n >= 3 four points of the plane have diam K/delta_n >= sqrt 2, so the factor e goes into the constant.
- 6 concerns a note in `paper/leja-planar-sets`, not this paper.

**Sheet N162.** Changed: the twin of formula (1.6) (A1, S1) and the labels of this paper. Not carried out: the proposal S1 of A2 for the sheet (a sentence before the outline of the older proof of Theorem 4 and Corollary 6 in `targets/leja-general-3`, which is not the proof of this paper); it is left to the publisher.

**Checks of the merger.** The new PDF was compared word by word with version 0.9: only the listed places differ. All 65 labels have the same numbers; the references [8] to [14] are now [9] to [15]. Every changed place was read again in the PDF. The four credits were compared with the sources: [AN, Section 5] ("multiplicative average"), [Po, Section 3.1] ("probabilistic reformulation"), [Ch, Theorem 2.2] (maximum on the circle), [PC, Section 8] (radii 3^(k-L)); also [PL, Theorem 3]. No. 4 was derived again. Not opened by any reader: [CP], [CT], [TT], [To].

## Older records (version 0.9)

| | |
|---|---|
| Sources | `targets/leja-general-3/constructor_B7.md` (md5 43a177755d6ccec3049dfb1761fca4d4) and `blind_reconstruction_B7.md` (md5 77ad3e560641f3c5346b5274d932b38c); for Section 6 `constructor_B5_v2.md` and `blind_reconstruction_B5.md` |
| Checks of the sources | `targets/leja-general-3/AUDIT.md`, Sections 8 to 12 (B5) and 13 to 17 (B7) |

## What comes from where, and how it was checked

| Paper | Source | Checked before the paper |
|---|---|---|
| Lemma 2.1, Lemma 2.2 | B7, Lemmas 1, 2(a), with other numbers (100 and 50 in place of 22 and 20) | hostile audit |
| Lemma 2.3(a) | B7, Proposition 1(a); new short proof by reciprocity (Lemmas 2(b), 3 of B7 are not needed) | statement: hostile audit; proof: one reader |
| Lemma 2.3(b), (c) | **new** (exact formula for the sum of p_t^2 lambda_t; it replaces the energy argument of B5, Theorem 3) | one reader, numerical test |
| choice eps = delta^2/100, bounds (2.5) | **new**; it makes all self-energies comparable to log(10/delta) and gives log(2+log n) instead of log(2+L_n log n) | one reader, numerical test |
| Proposition 3.1, Lemma 3.2 | B7, Proposition 1(b), (c), Lemma 4 | hostile audit |
| Lemmas 4.2, 4.3, 4.4 | B7, (3.1), (3.2); the count of the cells follows the blind reader (his Lemmas A4, A5 and Section A.5) | both reports; this combination: one reader |
| Theorem 1(ii) for all z, (iii) without regularity | **new** (short) | one reader |
| Corollary 2(i)-(iii), Corollary 3 | B7, Theorem 2, Remark 1 of its Section 5; blind reader, Part B | both reports |
| Corollary 2(iv) | method of `leja-planar-sets`, Section 8, with the new bound | one reader |
| Theorem 4(a) | B5, Theorem 3 (greedy chains), new proof | statement in an equivalent form: both reports on B5 |
| Theorem 4(b), (c) | construction of the blind reader of B5 (Statements 3, 4); in (c) the simpler set of B5 with circles of radii 4^{-i} | both reports on B5 have this type of statement; the present set: one reader, numerical test |
| Corollary 5 | **new** | one reader |
| Corollary 6, Remark 6.4 | `constructor_B5_v2.md`, Section 7; (c) with the present set K_o | one reader |

## Not in this paper

The criterion "no crowds" and the chain inequality with discs of natural size (text B6) and the theorem on nodes on all segments (B5, Theorem 1) belong to the question on connected sets and to `leja-graphs-cantor`. They are on the sheet N162, results (j) and (b).
