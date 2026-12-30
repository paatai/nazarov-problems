Curated by Paata Ivanisvili

# STATUS: `paper/zygmund-dust-sets`

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

**Dated notes added.** 29 December 2026, 23:00 PT: dated notes: the exponent β* is 1 (paper `zygmund-exponent-one`). No theorem and no proof changed. Now `main.tex` md5 b20d596b40a187427131e834fc220456, `main.pdf` md5 db06379b1c379ce85f5e17682ac01140 (other values in this file belong to the version before).

- **Title:** The quantitative Zygmund theorem for sets with holes at many scales
- **Pages:** 11 (5 references)
- **Problem:** N133 (Nazarov 1993, Section 3.4: the optimal power of 1/|E| in the quantitative Zygmund theorem). The paper answers Problem 8.4 of `paper/zygmund-exponent`. The power 2 for general sets is not improved; the paper says so in the abstract and in Sections 1.2 and 1.4.
- **Target:** `targets/zygmund-exponent-4/`
- **Draft 1:** 22 December 2026, 13:20 PT. **Final version:** 22 December 2026, 14:02 PT

**md5**
- `main.tex`: bda8d19748cf9d47c8a6c807afea1f79
- `main.pdf`: 0394fe9ebe43054444f8b2d522de060c

Build: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no errors, no warnings, no undefined references, no overfull or underfull boxes. The paper does not rely on a computation, so there is no `code/` folder. No git command that writes was run.

## Paper audits

| Audit | Verdict | FATAL / MAJOR / MINOR | md5 |
|---|---|---|---|
| `audit1.md`, `code_audit1/` | ACCEPT WITH FIXES | 0 / 0 / 7 | f8243ccb47b55dd10eb016595f1776e7 |
| `audit2.md`, `code_audit2/` | ACCEPT WITH FIXES | 0 / 0 / 8 | 4b866fcc47b35a6b11b8eb640b96c403 |

Both audits were made for draft 1 (`main.tex` 94af66c5b6d07a62de2f2150691ac8c2), independently of each other. Both checked every proof line by line, also all parts that only the writer had checked before, and found no gap. Both tested the combinatorial lemmas with programs of their own in exact arithmetic (158 and 1200 sets).

*Fixes (all applied, 12 places; no statement and no step of a proof changed):* credit for the case K = 1 of (1.4) and a precise description of the two weaker theorems on the sheet N133; the conventions of Problem 8.4 (Q ≥ 2 an integer, I a union of cells); I = 𝕋: any division into cells; "As far as we can tell, the results are new"; the reason for the inversion formula in Lemma 2.3; N and w in Lemma 3.2 are real numbers; the reason for H′ ⊄ Y₀ in Lemma 4.2 (ii); for small n Corollary 2 follows also from the published bound of Kovrizhkin; three corrections of the language.

*Where the audits differ in the wording:* for the novelty sentence and for the sentence on Kovrizhkin's bound the text of audit 1 was taken; the sentence "It remains to consider case (c) with B heavy and |I| ≤ 2d₁" in Lemma 4.2 (iii) combines both. *Not changed:* audit 1 remarks, without asking for a fix, that the letters λ, N and S have more than one meaning.

*Not in the paper (one check only):* `code_audit2/optional.diff`, a remark on the last sentence of Section 1.4: every union of cells [k/N,(k+1)/N) is dust with two scales, ratio 2 and ρ₁ = ρ₂ = 1/2; so (1.5) for all dust with ρ_j ≤ 1/2 would give the power 1, up to a logarithm, for all measurable sets. The sentence in the paper is correct as it stands. If a second reader confirms the remark, the patch can be applied to the final `main.tex` (tested: 12 pages, builds without warnings).

## Results

- **Theorem 1.** E = an arc I without at most one hole of length ≤ ρ_j·d_j in every cell of length d_j, j = 1, …, L, at arbitrary places; integer ratios. If (a) ρ_j ≤ c₀, or (b) ρ_j ≤ 1/64 and ratios ≥ 8, or (c) ρ_j ≤ 1/2 and ratios ≥ 256, then log C(E,Λ) ≤ C(R/|E|)(1 + log(2R/|E|)·Σρ_j), and more precisely ≤ C·R(1/|I| + log(2R/|E|)·Σρ_j/μ_j). L, the ratios, the places and |I|/|E| do not occur.
- **Corollary 2** (Problem 8.4). At most Kn scales, ρ_j ≤ 1/(n+1), 1 ≤ R ≤ Kn|E|: log C(E,Λ) ≤ CK²·n·log(2Kn) for every placement.
- **Corollary 3.** In cases (b) and (c), if all uncovered cells of level j have a hole of length ≥ κρ_j·d_j: log C(E,Λ) ≤ (C/κ)(R/|E|)·log(2R/|E|).
- **Section 1.4.** Every finite union of dyadic intervals is dust with ratios 2 and ρ_j = 1/2. If the mean hole size could replace the largest one in Theorem 1, the power 1 (with a logarithm) would follow for all measurable sets.

## What has been checked, and by whom

**The paper claims more than the target reports.** The reason: one proof covers all cases, and it is shorter than the separate proofs. The parts marked NEW were checked by the writer and then line by line by both paper audits.

| Paper | Source | Checks so far |
|---|---|---|
| Lemma 3.1 | Lemma 1 of `constructor_A.md` | hostile audit; blind reconstruction |
| Lemma 3.2 | Proposition 4 of `constructor_A.md`, here with the average over t | fixed t: hostile audit and blind reconstruction; average: as in Theorem 6 and Theorem X |
| Lemma 2.3 (one arc) | statement: sheet N133, K = 1 | statement checked on the sheet; **NEW: short proof** (reflection of roots, no logarithm); both paper audits |
| Theorem 1 with ρ_j ≤ c₀/A and an additional factor A = \|I\|/\|E\| | Theorem X | author (the auditor) and second reader |
| Theorem 1 (b) with factors A and the additional term AΣ1/Q_j, Q_j ≥ 16A | Theorem 6 of `constructor_A2.md` | hostile audit; blind reconstruction |
| Theorem 1 (b) with the additional term Σ1/Q_j, if I has at least four cells of level 1 | Theorem 2 of `blind_reconstruction_A.md` | author (the writer) and second reader |
| Theorem 1 (a) without A, ratios ≥ 8 | Theorem Y, `check_theorem_X.md`, Section 4 | its author (the writer); both paper audits |
| **Theorem 1 (a) without A for ratios 2 to 7; (b) without the term Σ1/Q_j; case (c); the form (1.6)** | — | **NEW**; both paper audits |
| **Corollary 2** for every placement and without A | X2 has it with A, and for random places | X2: author and second reader; **the stronger form: NEW**; both paper audits |
| **Corollary 3, Section 1.4** | — | **NEW**; both paper audits |

*Numerical evidence (not in the paper):* `code_audit1/constants.py`, `code_audit1/trees_exact.py`, `code_audit2/constants.py`, `code_audit2/dust_sets.py`, `code_audit2/lemmas_numeric.py`: all inequalities of Sections 4 to 6 in exact arithmetic; Lemmas 4.1, 4.2, 5.1, the chains of Lemma 5.2 and (6.1) on random and adversarial sets; Lemmas 2.3, 2.4, 3.1 numerically. No violation; several constants are attained.

## Deviations from the reports

1. One theorem instead of Theorem X, Theorem 6 and Theorem 2 of the blind report.
2. The holes are counted from the coarse levels to the fine ones in terms of what is left (Lemma 4.1). This removes the factor A and all conditions on d₁.
3. The levels are grouped into blocks from the fine levels to the coarse ones. Holes, not neighbourhoods, count as unknown (Theorem X). This removes the term Σ1/Q_j.
4. Corollary 2 needs no lower bound for |E|/|I|. So neither the probabilistic statement in X2 nor `addendum_density.md` is used. The addendum was not checked and is not needed.
5. For n < 1/c₀ Corollary 2 uses the bound CR²/|E|² of the sheet N133; the published bound of Kovrizhkin with a logarithm is also sufficient. All other proofs use only Turán's lemma on the circle from the literature (Nazarov, Theorem 1.4).

## Points a referee should check first

1. Lemma 4.1: the induction from coarse to fine, and the count of the cells that contain an end point of a coarser hole.
2. Lemma 4.2 (ii): the number of clusters with the same parent (at most four adjacent intervals), and the contraction factor 5/8. For ratio 8 in case (b) there is no room: 5/8 is attained.
3. Lemma 5.1 (iii): the sum 1/9 + 4/15 < 2/5. Case (b) is the tightest (about 0.37 against 0.4).
4. Lemma 5.2: W as an interval on the line; the chain does not leave W; C₁ does not depend on θ₀.
5. Section 5.2: the levels g_b, …, i_b lie in three consecutive blocks; at most two blocks have g_b = 0.
6. Lemma 4.2 (iii) in case (c) if I has only one or two cells of level 1.
7. Lemma 2.3: the reflection of the roots keeps the norm, and 1 ≤ 2^m·|leading coefficient|.
8. Section 1.4: the mean hole size and the approximation of measurable sets.

## Sentences of `paper/zygmund-exponent/main.tex` that become outdated

Version 1.4, md5 b53171a0d4dba47f1c1f6ae4bc58dc6d. No theorem of that paper changes. Nothing was changed in that folder.

| Lines | Text | State after this paper |
|---|---|---|
| 725–727 | Problem 8.4 (multi-scale dust), asked as open | **Answered: yes.** Suggested note at the end of the problem: "(Note added in December 2026: the answer is yes, for all positions of the holes and all integers Q ≥ 2, with O(n log n) in place of o(n²); see [new reference, Corollary 2].)" |
| 153 | "Sets with structure at many scales and no periodicity (`multi-scale dust') are the remaining obstacle" | **No longer correct in this generality:** dust with small holes, or with separated scales and holes up to half a cell, is not an obstacle. What remains are sets with large holes in a small part of the cells at many scales with bounded ratios (Section 1.4 of the new paper) |
| 730 | Problem 8.5: the sets of examples for β* > 1 "cannot be periodic Swiss-cheese sets satisfying the hypotheses of that corollary" | correct, but now also dust as in Theorem 1 with bounded Σρ_j is excluded |
| 47, 141, 733 | power 1 for periodic Swiss cheese with at most n levels and side conditions | correct, with explicit constants. Without explicit constants neither periodicity, nor the side conditions, nor the bound for the number of levels are needed if Σρ_j is bounded |
| 595 | Remark 5.10 (1): for general L an additional term L·log(3n²) | correct, but superseded for bounded Σρ_j |
| 696 | Remark 7.2: (ML1) is verified on the periodic sets | correct; the bound now holds also for dust with bounded Σρ_j |

*Sheet N133:* the stronger form of the theorem on multi-scale dust and the link to this paper were added on 22 December 2026, and the sentence "Still open … dust that is sparse in I … or holes of relative size larger than c₀/A together with ratios Q_j < 16A" was replaced. Open are holes of relative size between c₀ and 1/64 with ratios 2 to 7, and larger holes with ratios below 256.

## Literature

- Compared with the text in the paper audits: [Na], Theorems 1.4 and 3.6, Sections 3.4 and 4.3; [Ko, Lemma 1] (journal version). Data of [Ko] as in Crossref; [Zy]: MR0026685, Zbl 0032.06301.
- The numbers cited from [Iv] (Corollaries 4.3 and 5.9, Remarks 4.4 and 5.10, Proposition 6.2, Problem 8.4) agree with the PDF of version 1.4.

## Checksums of the sources

| File in `targets/zygmund-exponent-4/` | md5 |
|---|---|
| `theorem_X.md` | dfec462199900d78ca4b88cfd0b2e637 |
| `check_theorem_X.md` | 8f33270088e70d61169b3158553e5e42 |
| `constructor_A.md` | 56505f9c3fa765d0ffe2b23b0ecc4d07 |
| `constructor_A2.md` | ddf82602a46362313233ab93584e65f8 |
| `blind_reconstruction_A.md` | 3a288c9828deeab7e8e2ff7f3439a991 |
| `check_blind_theorem_2.md` | 363fe66ec3e592876dc6d4d54231d7c5 |
| `audit_hostile_A.md` | 448e7166e3b507ca47ff1f009a866a80 |
| `audit_hostile_A2.md` | a4b6280b0e6ca68c5e234e8fb4956583 |
| `AUDIT.md` | a310d05bd68e5cb47033fad087360073 (with the dated update of 22 December 2026, 23:18 PT: cb4f0f6f267545b750ea2740aee7deaf) |
| `addendum_density.md` (not used) | d5fba3b9e3a570c6865760dda5f3bf1c |
