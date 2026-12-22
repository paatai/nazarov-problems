Curated by Paata Ivanisvili

# STATUS: `paper/zygmund-dust-sets`

Status: draft 1, before the paper audits

- **Title:** The quantitative Zygmund theorem for sets with holes at many scales
- **Pages:** 11 (5 references)
- **Problem:** N133 (Nazarov 1993, Section 3.4: the optimal power of 1/|E| in the quantitative Zygmund theorem). The paper answers Problem 8.4 of `paper/zygmund-exponent`. The power 2 for general sets is not improved; the paper says so in the abstract and in Sections 1.2 and 1.4.
- **Target:** `targets/zygmund-exponent-4/`
- **Draft 1:** 22 December 2026, 13:20 PT

**md5**
- `main.tex`: 94af66c5b6d07a62de2f2150691ac8c2
- `main.pdf`: e86d9f7064e2b0899f34dc0aba0e8acf

Build: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no errors, no warnings, no undefined references, no overfull or underfull boxes. The paper does not rely on a computation, so there is no `code/` folder. No git command that writes was run.

## Results

- **Theorem 1.** E = an arc I without at most one hole of length ≤ ρ_j·d_j in every cell of length d_j, j = 1, …, L, at arbitrary places; integer ratios. If (a) ρ_j ≤ c₀, or (b) ρ_j ≤ 1/64 and ratios ≥ 8, or (c) ρ_j ≤ 1/2 and ratios ≥ 256, then log C(E,Λ) ≤ C(R/|E|)(1 + log(2R/|E|)·Σρ_j), and more precisely ≤ C·R(1/|I| + log(2R/|E|)·Σρ_j/μ_j). L, the ratios, the places and |I|/|E| do not occur.
- **Corollary 2** (Problem 8.4). At most Kn scales, ρ_j ≤ 1/(n+1), 1 ≤ R ≤ Kn|E|: log C(E,Λ) ≤ CK²·n·log(2Kn) for every placement.
- **Corollary 3.** In cases (b) and (c), if all uncovered cells of level j have a hole of length ≥ κρ_j·d_j: log C(E,Λ) ≤ (C/κ)(R/|E|)·log(2R/|E|).
- **Section 1.4.** Every finite union of dyadic intervals is dust with ratios 2 and ρ_j = 1/2. If the mean hole size could replace the largest one in Theorem 1, the power 1 (with a logarithm) would follow for all measurable sets.

## What has been checked, and by whom

**The paper claims more than the sheet and more than the target reports.** The reason: one proof covers all cases, and it is shorter than the separate proofs. The parts marked NEW were checked only by the writer. They have complete proofs in the paper and need a check line by line in both paper audits.

| Paper | Source | Checks so far |
|---|---|---|
| Lemma 3.1 | Lemma 1 of `constructor_A.md` | hostile audit; blind reconstruction |
| Lemma 3.2 | Proposition 4 of `constructor_A.md`, here with the average over t | fixed t: hostile audit and blind reconstruction; average: as in Theorem 6 and Theorem X |
| Lemma 2.3 (one arc) | statement: sheet N133, K = 1 | statement checked on the sheet; **NEW: short proof** (reflection of roots, no logarithm) |
| Theorem 1 with ρ_j ≤ c₀/A and an additional factor A = \|I\|/\|E\| | Theorem X | author (the auditor) and second reader |
| Theorem 1 (b) with factors A and the additional term AΣ1/Q_j, Q_j ≥ 16A | Theorem 6 of `constructor_A2.md` | hostile audit; blind reconstruction |
| Theorem 1 (b) with the additional term Σ1/Q_j, if I has at least four cells of level 1 | Theorem 2 of `blind_reconstruction_A.md` | author (the writer) and second reader |
| Theorem 1 (a) without A, ratios ≥ 8 | Theorem Y, `check_theorem_X.md`, Section 4 | only its author (the writer) |
| **Theorem 1 (a) without A for ratios 2 to 7; (b) without the term Σ1/Q_j; case (c); the form (1.6)** | — | **NEW: only the writer** |
| **Corollary 2** for every placement and without A | X2 has it with A, and for random places | X2: author and second reader; **the stronger form: only the writer** |
| **Corollary 3, Section 1.4** | — | **NEW: only the writer** |

*If an auditor finds a gap in a new part:* Theorem X (ρ_j ≤ c₀/A, with the factor A) and Theorem 2 of the blind report remain, and Corollary 2 with the factor A. In the proof this means: replace Lemma 4.1 by the bound |I|/d_j for the number of holes of level j. Case (c) can be removed separately: delete the third row of the table (4.1) and the second half of the proof of Lemma 4.2 (iii). (The clusters of two holes are used in case (b), too.)

*Numerical evidence (not in the paper, not in the repository):* `/tmp/dust/constants2.py` checks all numerical inequalities of Sections 4 to 6 in exact rational arithmetic (all hold). `/tmp/dust/geom2.py` tests Lemmas 4.1, 4.2, 5.1, the confinement of the chains and (6.1) on 1477 random and adversarial sets in exact arithmetic (no violation; several constants are attained).

## Deviations from the reports

1. One theorem instead of Theorem X, Theorem 6 and Theorem 2 of the blind report.
2. The holes are counted from the coarse levels to the fine ones in terms of what is left (Lemma 4.1). This removes the factor A and all conditions on d₁.
3. The levels are grouped into blocks from the fine levels to the coarse ones. Holes, not neighbourhoods, count as unknown (Theorem X). This removes the term Σ1/Q_j.
4. Corollary 2 needs no lower bound for |E|/|I|. So neither the probabilistic statement in X2 nor `addendum_density.md` is used. The addendum was not checked and is not needed.
5. For n < 1/c₀ Corollary 2 uses the bound CR²/|E|² of the sheet N133. All other proofs use only Turán's lemma on the circle from the literature (Nazarov, Theorem 1.4).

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

*Sheet N133* (md5 d667f28729e0f24a787639e2039ffabb), after the audits of this paper: "Still open … dust that is sparse in I, that is, A large, or holes of relative size larger than c₀/A together with ratios Q_j < 16A" becomes outdated. Open are hole sizes between c₀ and 1/64 with ratios 2 to 7, and larger holes with ratios below 256.

## Literature

- [Ko]: data agree with Crossref (22 December 2026). [Zy]: Zbl 0032.06301, checked in the audits of `paper/zygmund-exponent`. [Na]: Theorems 1.4 and 3.6 and Section 4.3 are cited as quoted in `paper/zygmund-exponent`, whose audits compared them with the text.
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
| `AUDIT.md` | a310d05bd68e5cb47033fad087360073 |
| `addendum_density.md` (not used) | d5fba3b9e3a570c6865760dda5f3bf1c |
