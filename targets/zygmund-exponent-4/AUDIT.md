Curated by Paata Ivanisvili

# AUDIT — target `zygmund-exponent-4` (N133; 22 December 2026, PT)

## Object

β* is the infimum of the β for which log C(E,Λ) ≤ B(R,β)|E|^(−β) holds for all Λ ⊂ ℤ with R(Λ) ≤ R and all measurable E, |E| > 0; known 1 ≤ β* ≤ 2. *Dust:* an arc I that is a union of cells of length d₁; for j = 1, …, L at most one interval (hole) of length ≤ ρ_jd_j is removed from every cell of length d_j in I, at an arbitrary position; Q_j = d_j/d_(j+1) are integers ≥ 2; E is what is left, μ = |E|, A = |I|/μ; R ≥ 1, R(Λ) ≤ R.

1. **Lemma 1** (`constructor_A.md`): in an approximate recurrence of order n whose coefficient vector has norm 1, the values at N unknown positions, anywhere, cost a factor (C₀(n+1))^(2N−1).
2. **Theorem 2, Corollary 3, Proposition 4** (`constructor_A.md`): dust with L scales, with an additional term L; superseded by 3.
3. **Theorem 6, Corollary 7** (`constructor_A2.md`): log C(E,Λ) ≤ C(R/μ)(1 + AΣρ_j + AΣ1/Q_j) log(2AR/μ) if d₁ ≤ μ/4, ρ_j ≤ 1/64, Q_j ≥ 16A; any number of scales.
4. **Theorem X** (`theorem_X.md`, found in the audit): log C(E,Λ) ≤ C(R/μ)(1 + AΣρ_j·log(2R/μ)) if ρ_j ≤ c₀/A, for all integer ratios ≥ 2 and any number of scales. (The hypothesis d₁ ≤ μ/4 in the file is not needed, see the note at its end.) It answers Problem 8.4 of `paper/zygmund-exponent` completely (next section).
5. **Theorem 2 of the blind report** (`blind_reconstruction_A.md`, Section 6, found in the reconstruction): the bound of 3 without the factors A, for Q_j ≥ 8, ρ_j ≤ 1/64 and at least four cells of length d₁.
6. **Lemma D** (`addendum_density.md`, found while recording): if ρ_j ≤ 1/(n+1), L ≤ n, n ≥ 63 and all ratios are ≥ 2, then μ ≥ |I|/5 for every placement.
7. **Theorem Y of the second reader** (`check_theorem_X.md`, Section 4): the bound of 4 without the factor A and for ρ_j ≤ c₀, if all ratios are at least 8.

On the sheet: 1, 3, 4. Items 5, 6 and 7 are not on the sheet (see "Results that are not on the sheet").

| File | md5 |
|---|---|
| `constructor_A.md`, audited version | 0ab722f300847d65e66a4d826f675eec |
| `constructor_A.md` with the errata at the end | 56505f9c3fa765d0ffe2b23b0ecc4d07 |
| `constructor_A2.md`, audited version | a5aaf3db93d227896dd76785c78341c8 |
| `constructor_A2.md` with the errata at the end | ddf82602a46362313233ab93584e65f8 |
| `blind_statements_A.md` | 9e958124e8b7b7c49eb1353728291a1a |
| `blind_statements_A2.md` | f87d4cdaddab0e539e4d7370c1f96810 |
| `audit_hostile_A.md`, final | 448e7166e3b507ca47ff1f009a866a80 |
| `audit_hostile_A2.md`, final | a4b6280b0e6ca68c5e234e8fb4956583 |
| `blind_reconstruction_A.md`, final | 3a288c9828deeab7e8e2ff7f3439a991 |
| `theorem_X.md`, checked version | 9c8cdadfd6406e4dab5c358c9add009a |
| `theorem_X.md` with the note after the check | dfec462199900d78ca4b88cfd0b2e637 |
| `check_theorem_X.md` | 8f33270088e70d61169b3158553e5e42 |
| `check_blind_theorem_2.md` | 363fe66ec3e592876dc6d4d54231d7c5 |
| `addendum_density.md` | d5fba3b9e3a570c6865760dda5f3bf1c |

## What this means for Problem 8.4 of `paper/zygmund-exponent`

**Answered completely: yes, in the positive.** The question (`main.tex`, lines 725–727): from an arc I one removes, at each of L ≍ n levels d_j = d₁Q^(1−j), one hole of length d_j/(n+1) in each d_j-cell, at independent uniform positions, n ≍ R/μ. Is log C(E,Λ) = o(n²), with high probability and uniformly in Q and Λ ∈ 𝒵_R?

*Answer.* Let K ≥ 1, n ≥ 63, L ≤ Kn, and let all ratios be integers ≥ 2 (they may differ). With probability at least 1 − 2·9^K/(n+1)² we have μ ≥ ½·3^(−K)|I|, and then log C(E,Λ) ≤ C_K·n·log n for all R with 1 ≤ R ≤ Knμ and all Λ ∈ 𝒵_R. The constant C_K depends only on K; the exceptional event depends neither on R nor on Λ; there is no condition on d₁, M or |I|.

- *All parts of the question are covered:* L ≍ n and n ≍ R/μ with any constants (n = [8R/μ], the choice of the paper, is contained); every integer Q ≥ 2, as in the paper's definition of its sets; uniformity in Λ; probability tending to 1 as n → ∞, uniformly in Q.
- *More than was asked:* n·log n in place of o(n²). For R = 1 and short arcs this is the right order up to the logarithm: C(E,Λ) ≥ C(I,Λ) because E ⊂ I, and item (5) of the last subsection of the sheet has B₂ spectra with log C(I,Λ) ≥ c/|I|. Whether the logarithm is needed is not known (and was not asked).
- *For a fixed placement* the bound is C·K²·A·n·log(2Kn) with A = |I|/μ. That A is bounded for every placement is Lemma D (item 6), which has not been checked and is not used. *Update (22 December 2026, 23:18 PT):* the bound is known for every placement, and without the factor A: Corollary 2 of `paper/zygmund-dust-sets`, whose proof does not use Lemma D.
- *What it does not mean.* A positive answer was necessary for β* < 2. So a possible obstacle to β* < 2 is removed, but β* < 2 is not proved. The other problems in Section 8 of the paper are not touched.
- *Where the proof is:* `theorem_X.md` (Theorem X; statement (P) for the probability; items 2 and 3 of the note at its end for the constants K). Checked in `check_theorem_X.md`, which says "Answer to Problem 8.4: YES"; its remark 2 is the case L ≤ Kn.

## Checks

| Check | Time | Result |
|---|---|---|
| Hostile audit A (`audit_hostile_A.md`) | first version 11:58 PT, final 12:16 PT | Lemma 1, Theorem 2, Corollary 3, Proposition 4 VALID; three fixes of wording |
| Hostile audit A2 (`audit_hostile_A2.md`) | first version 12:02 PT, final 12:16 PT | Lemmas 8 and 9, Theorem 6, Corollary 7 VALID; fixes of wording |
| Blind reconstruction, level 1 (`blind_reconstruction_A.md`) | proofs saved 11:49 PT, final 12:13 PT | all statements of both reports VALID, own complete proofs, no correction; Q_j ≥ 8A is enough in Theorem 6. Its proof is different: the coarser holes are enlarged a little instead of attaching finer holes to them |
| Second reading of Theorem X (`check_theorem_X.md`) | own proof saved 12:22 PT, final 12:30 PT | own complete proof of Theorem X (different organisation of the scales); proof in the file VALID, no fix; Corollaries X1, X2 VALID; Problem 8.4 answered: YES. Two remarks: the hypothesis d₁ ≤ μ/4 is superfluous; one sentence for L ≤ Kn. Both are on the sheet |
| Second reading of Theorem 2 of the blind report (`check_blind_theorem_2.md`) | 12:20 PT | VALID, no correction |
| Second reading of Lemma D | — | not done |

*Who is who.* The recorder is the author of the two hostile audits, of Theorem X and of Lemma D. The author of the blind reconstruction is the author of items 5 and 7 and the second reader of item 4; the recorder is the second reader of item 5. So Theorem X has an author and a second reader, who first found another proof (he had seen the statement and the section titles of the first proof; the idea of trees of holes was suggested by a title). It did not have a hostile audit and a blind reconstruction by two further persons. The sheet says who checked what. The recorder has also read the second proof line by line and found no gap. The recorder opened the blind report only after both audit reports were final. By his own disclosure the blind author did not open the reports of the constructor, the audits or their code before his final version.

## Fixes

| Fix | State |
|---|---|
| F1 "settles Problem 8.4" holds only for ratios ≥ max(n,8A) | erratum E1 of `constructor_A.md`; the sheet states the problem exactly |
| F2 missing hypotheses in the proposed sheet text | erratum E2; hypotheses on the sheet |
| F3 "Still open" | rewritten on the sheet |
| G1 "the factor log(2K) is not needed" → "is replaced by log(2R/μ)" | on the sheet; erratum E2 of `constructor_A2.md` |
| G2, G3 hypotheses and probability for Problem 8.4 | on the sheet; errata E3, E4 |
| wording in 4.2 of `constructor_A2.md` | erratum E1 |
| correction of the recorder's own first remark on item 5: for bounded ratios and holes of fixed relative size the bound for unions of K arcs gives the power 1 with one logarithm as well | `check_blind_theorem_2.md` |

## Changes against the reports (recorder)

- The sheet has the complete proof of Lemma 1 (short) and the ideas of the other proofs.
- Theorem X is on the sheet without the hypothesis d₁ ≤ μ/4, which the second reader found superfluous; the recorder checked the two places where it was used.
- Problem 8.4 is stated on the sheet with a constant K (L ≤ Kn, 1 ≤ R ≤ Knμ); in Corollary X2 the probability is given for L ≤ n and 8R(Λ) ≤ nμ. The step from one to the other is two lines (note at the end of `theorem_X.md`, items 2 and 3; written by the recorder, item 2 also in the second reader's remarks).
- The theorem on small periodic holes, which was on the sheet before, is contained in Theorem X (there A ≤ e^1.2). It is now a paragraph; its proof is in `targets/zygmund-exponent-3/audit_hostile_A.md`, Section 5.
- Two relative references ("the previous subsection") in the subsection on dense regions were made explicit.

## Known and new

- New as far as we can tell: Lemma 1 (a short consequence of Turán's lemma and Parseval's formula), Theorem 6, Theorem X, item 5. Searches of 22 December 2026 (arXiv, OpenAlex, Crossref, web), by the audit and by the blind report: nothing on spectra of Zygmund type and sets with holes at many scales.
- Not new: few bad directions and the relation between shifts (Nazarov 1993), the bound for one arc (Mandelbrojt), Turán's lemma on the circle (Nazarov 1993, Theorem 1.4; read in the original).
- Averages over many steps and batches of scales were used before in `targets/zygmund-exponent-3` for periodic holes.

## What stays open

- β* ∈ [1,2] is unchanged. No bound for general sets is improved.
- Dust that is sparse in I (A large): the theorem on the sheet says little there. Items 5 and 7 remove the factor A for ratios ≥ 8. For all ratios ≥ 2 the recorder has only a sketch: in the notation of `theorem_X.md` let N_B be the number of components from the batches up to B and μ_B the measure of I without their holes. A hole of the batch B is attached, or its cell contains an end point of an earlier component, or its cell does not meet the earlier components. So N_B·d_B⁺ ≤ γ·N_(B⁻)·d_B + μ_(B⁻) with γ = 1/Θ + 2ε + 0.06 ≤ 1/4, hence N_(B⁻)·d_B ≤ 4μ_(B⁻), which would replace the count |I|/d_j. This would give log C(E,Λ) ≤ CR(1/|I| + log(2R/μ)·Σρ_j/μ_j) for ρ_j ≤ c₀ and all integer ratios ≥ 2. Not written out, not checked. *Update (22 December 2026, 23:18 PT):* this is proved since then; see the update in the next section.
- Holes of relative size between c₀/A and 1 at many scales with small ratios (for bounded ratios the bound for unions of arcs is available).

## Results that are not on the sheet

- **Item 5** (Theorem 2 of the blind report). It has an author and a second reader (VALID). It was not part of the results that were released for recording, so it stays here until this is decided. It is stronger than Theorem 6: no factor A, Q_j ≥ 8 only.
- **Item 7** (Theorem Y of the second reader). One author. Nobody else has checked it. It would contain most of item 5 (for small holes, without the terms 1/Q_j).
- **Item 6** (Lemma D). One author; not confirmed by a second reader when this was recorded. With Theorem X it would give the answer to Problem 8.4 for every placement, without probability. 

*Update (22 December 2026, 23:18 PT):* items 5 and 7 and the sketch under "What stays open" are contained in Theorem 1 of `paper/zygmund-dust-sets` (cases (a) and (b), and the form (1.6)), which has no factor A and no terms 1/Q_j; the sheet N133 has it since 14:13 PT. Both paper audits read the proof line by line and found it complete and correct; there is no separate blind reconstruction. Corollary 2 there answers Problem 8.4 for every placement, without probability. Lemma D (item 6) is not needed for it and still has one author and no second reader.

## Statements in papers of the project

None becomes false. In `paper/zygmund-exponent/main.tex` (version 1.4, final; not changed):
- line 725–727, Problem 8.4 (multi-scale dust): answered completely, in the positive, by Theorem X; a dated note there would be useful;
- lines 141, 595, 696, 730 and 733 speak of periodic holes with at most n levels: correct, but Theorem X needs no periodicity and no bound on the number of levels (for holes of relative size ≤ c₀/A). In line 730 the sets excluded as examples for β* > 1 could be extended.
`targets/zygmund-exponent-3/AUDIT.md`, line 57 ("Holes at irregular places …" under "What stays open") is outdated.

Recorded on the sheet N133 on 22 December 2026, 12:36 PT (status unchanged: partial).
