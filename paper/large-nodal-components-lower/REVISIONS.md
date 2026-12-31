Curated by Paata Ivanisvili

# REVISIONS — paper/large-nodal-components-lower

| Version | `main.tex` | Remark |
|---|---|---|
| draft 1 | ddb3d7dc4558f168a6412a1c1a456213 | 14 pages, 27 references (22 December 2026, 08:46 PT); read completely by both paper auditors |
| **final** | 29a3f76e4dca09c7f153162045bb2346 | 15 pages, 35 references (22 December 2026, 09:29 PT) |

**Numbering.** Remark 1.1 of the draft is now Theorem 6. So Theorem 6 (plane) became Theorem 7, Proposition 7 became Proposition 8, and Remark 1.2 became Remark 1.1.

## Changes against draft 1

A1 = `AUDIT_paper_1.md` (MAJOR 1, 2; MINOR 1–7; optional), A2 = `AUDIT_paper_2.md` (M1; m1–m12). These are all changes. Theorems 1, 2, 4, 7, Corollary 3 and Propositions 5, 8 are unchanged.

| Place | Change | Source | Text used |
|---|---|---|---|
| Abstract | the condition on four arcs is not known for the random plane wave either; "most points" in place of "almost every point" | A1 MAJOR 1, MINOR 1 | A1 |
| **Theorem 6** (before: Remark 1.1), abstract, Section 9 (b), (c) | the remark is a theorem; (b) is stated for every η ≤ p_n(r, Kr) with nr ≥ C log²(2/η), and the old form of (b) is a special case; the abstract states the main result in this form | A2 m11, A1 optional | A1 |
| Section 1.1 | references for the length of the nodal set: [NS10, Theorem 5.3] and Gichev's sharp bound 2πn; the question for stationary fields is Sodin's Question 3 | A1 MINOR 4, MAJOR 2; A2 m2 | A1 |
| after Theorem 1 | circuits have probability bounded below if both signs have the same law; positive association and symmetry alone are not enough | A1 MINOR 2, A2 m4 | combined |
| after Theorem 2; after Theorem 7; end of Remark 1.1 | the hypotheses are not known for f_n or for the random plane wave | A1 MAJOR 1 | A1 |
| after Theorem 4 | upper bound for the number of arcs in the plane: [Iva26b, Theorem 8] | A1 MINOR 6 | A1 |
| after Theorem 6 | "up to a constant factor and a logarithm" | A1 MINOR 7 | A1 |
| Section 1.5 | the question of Nazarov and Sodin is about finite area; why this means bounded nodal domains in the plane | A1 MAJOR 2, A2 m2 | A1 |
| Section 1.6 | Kostlan ensemble: components slightly longer than the typical ones (Bayraktar–Kişisel) | A2 m1 | A2 |
| **Section 1.6** | boundedness of the nodal lines: Sodin's Question 5; Alexander's theorem for nonnegative covariances | A1 MAJOR 2, A2 M1 | combined |
| **Section 1.6, crossing estimates at the level 0** | no condition on the decay is needed for positively correlated fields; nodal lines (Muirhead 2024); additive fields (Muirhead 2022, Theorem 1.8) and lattice models without positive correlations; "corresponds to the hypothesis of Theorem 1" | A2 M1, A1 MINOR 2 | A2 |
| Section 1.6 | the known variance asymptotics concern particular observables; [Iva26c, Lemma 2.4] | A2 m6; A1 MINOR 6 | A2; A1 corrected |
| Section 1.6 | gluing by uniqueness does not need positive association; [MRV23] is no source for bounded nodal domains at the level 0 | both | A1 |
| Section 1.6, novelty; proof of Theorem 7(c) | the first statement of Theorem 7(c) is elementary; direct proof | A2 m3 | A2 |
| Section 1.7 | functionals with values in [−1, 1]; centres with d(x, y) < λr/2 | A2 m8, m12 | A2 |
| Section 1.8 | the bound e^{−CR} holds for large R; Alexander's treelike fields | A2 m9; A1 MINOR 5 | both |
| Section 9 | reference for the heat flow proof | A2 m7 | A2 |
| Bibliography | new: [Ale96], [BK26], [BG26], [BCCT08], [Gic09], [Iva26c], [Mui24], [Sod16]; labels [Iva26a], [Iva26b] in place of [N091], [NDB] | both | — |
| Section 1.5; end of the proof of Theorem 7 | wording only | reading of the merged text | — |

## Where an audit was not followed literally

1. **A1 MINOR 2**, "For *critical* models …": there are critical models with positive association for which circuits are rare (random-cluster models with a discontinuous transition and free boundary conditions). The text says "the same law for both signs" (A2 m4).
2. **A1 MINOR 6**: [Iva26c, Lemma 2.4] bounds only the parts of order at least three in the chaos expansion. The sentence says so.
3. **A1**, Alexander's theorem "without a number": the number 3.4 is the one in [Iva26b] and on the sheet N093.
4. **A1, optional diff** (Theorem 6(b) for general η): applied. The statement is Theorem 1⁺ in Section 10 of `targets/large-components-lower/blind_reconstruction_A.md`, it had been read by the recorder of N091, audit 1 proved it again, and the proof was checked line by line at the merge.

## Not applied

`code_audit2/optional.diff` (a disc of radius 1/n meets a nodal component of diameter at least R/n with probability at least 1/(CR)): it has one author and needs a second check. `code_audit2/optional_on_final.diff` is the same change for the final version (15 pages, no warnings).
Proposition 8 is not used in the paper, and the paper says so; both audits: it can stay.

## Other files changed at the merge

- Sheet N091: paragraph on the paper; crossing estimates at the level 0 (item "Other ensembles" and one sentence of the summary); three entries of the bibliography.
- Sheet N093: paragraph on the paper.

## 30 December 2026

Dated note on lower bounds without a hypothesis for alpha close to 1, `paper/nodal-four-arms-projective`; new reference FPP. No theorem, proof or number of a statement changed. md5 before: `main.tex` 29a3f76e4dca09c7f153162045bb2346; after: `main.tex` 842b79e0049a7667cb505644540b30a8, `main.pdf` 56d650a689a03b3ea06946d015e4516e.

## Correction of a quotation (31 December 2026, 08:25 PT)

1. Section 1.6, last sentence of the first paragraph.
   - Old: "If the covariance of a planar field is nonnegative and tends to $0$, all level lines are bounded by a theorem of Alexander \cite[Theorem~3.4]{Ale96}."
   - New: "If the covariance of a planar field is nonnegative and tends to $0$, and if its law is invariant under the reflections in two orthogonal axes, then all level lines are bounded by a theorem of Alexander \cite[Theorem~3.4]{Ale96}. (\emph{Corrected on 31 December 2026.} The condition on the reflections was missing here. It is also missing in the printed statement of the theorem, but the printed proof is complete only with it; see \cite[Section~1.1]{NDB}.)"

No theorem, proof or number changed. The new text was not read by the paper auditors. 15 pages. `main.tex` md5 `01f906ea3c55f291fbcf6a06cf213a27` (before: `842b79e0049a7667cb505644540b30a8`), `main.pdf` md5 `b0311c5fda18eca59a6710e012bcc882` (before: `56d650a689a03b3ea06946d015e4516e`).
