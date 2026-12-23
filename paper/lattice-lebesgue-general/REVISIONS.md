Curated by Paata Ivanisvili

# REVISIONS — paper/lattice-lebesgue-general

| Version | `main.tex` | Remark |
|---|---|---|
| draft 1 | 63446a9d789bf26a578b7b6128eb3eff | 872 lines, 20 pages; read completely by both paper auditors |
| **final** | 19f967828884f3aaf164d3aa3b5939a8 | 935 lines, 22 pages; this version (22 December 2026) |

All 69 labels of draft 1 have the same numbers as before. New are Section 7.1, Theorem 7.2, Corollary 7.3 and formula (7.5).

## Changes against draft 1

A1 = `AUDIT_paper_1.md` (nos. 1–10, `code_audit1/fixes.diff`), A2 = `AUDIT_paper_2.md` (I1–I8, `code_audit2/fixes.diff`), B = `targets/lattice-lebesgue-general-2/paper_addition_B.diff` with the corrections B1–B5 of `PAPER_FIXES_B.md` in the same folder, N = at the merge. The table was made from the comparison of the two files. These are all changes.

| Place | Change | Source |
|---|---|---|
| Abstract | an interior cone about one of the two normal directions and an exterior cone about the other | A1-4, A2-I2 |
| Abstract | "grow at least like a power of N" | A1-3, A2-I1 |
| Abstract | sentence on sets whose boundary has upper Minkowski dimension less than 2 | B |
| (N) | `equation*` in place of `equation`: the links to (1.1) led to (N) | A2-I8 (A1-2) |
| Section 1.2, first paragraph after Theorem 1.2 | without wrong points both theorems are contained in [I, Theorem 1.4] | A2-I7 |
| Section 1.2, "In other words" | as in the abstract | A1-4, A2-I2 |
| Section 1.3, example | near which points there are infinitely many cusps | A1-6 |
| Theorem 1.4(2) | every c < ½C₀²γ in place of c < ⅛C₀²γ | second blind reconstruction (Section 3), see below |
| Section 1.4, last paragraph (new) | all translates, if the boundary has dimension less than 2; what was known | B, B1 |
| Section 1.5 | credit: triangles with an irrational slope (Podkorytov; Nazarov and Podkorytov) | A1-9 |
| Section 1.6 | pointer to the condition at every supporting line at the end of Section 7.1; "for all W" | N |
| Section 1.8, first paragraph | (4.3) and Proposition 4.2 for quadrants are in version 3 of [I]; pointer to [I, Section 1.6] | A2-I5 |
| Section 1.8, first paragraph | credit: Brandolini | A2-I6 |
| Section 1.8, first paragraph | Burgin and Mao; in B the sentence stood in the second paragraph (N) | B |
| Section 1.8, last paragraph | Theorem 7.2 in the list of new results | B |
| Section 1.9 | description of the next case without the word "halo" | A1-10 |
| Section 1.9 | what a positive answer for typical translates would give | B; "bounded" added (N) |
| Conventions | the disc B(p,r) and the band B(x,h) | A1-8 |
| Lemma 2.1(2), proof | m′ may be assumed to be an integer | A1-1, A2-I4 |
| After the proof of Corollary 5.3 | in (1) the number κ may depend on p | A1-4 |
| Corollary 5.4, proof | which discs are finitely many | A2-I3 |
| Proposition 5.5, proof | ε, s, L are introduced; s ≤ r₀ | A1-7 |
| Proposition 6.2(1) | closed neighbourhood | A1-5 |
| Theorem 1.4(2), proof | new count with levels N^{i/m}, 1 ≤ i < m, in place of the single level N^{1/2} | see below |
| Section 7.1 (new) | Theorem 7.2, Corollary 7.3 with proofs, last paragraph | B with B2–B5; details below |
| Bibliography | [Br] | A2-I6 |
| Bibliography | [NP] | A1-9 |
| Bibliography | [BM] | B |

The steps that these changes add to proofs were checked line by line at the merge.

**Theorem 1.4(2).** The second blind reconstruction of the target (`blind_reconstruction_A2.md`, Section 3) proves the constant ½C₀²γ. That proof was checked line by line at the merge; it is correct. Two harmless slips in it: the definition of β_j needs min(1, ϱ(s_j)) on the left side, and G ≤ 1 holds on the whole range only for large N. The paper has a shorter form of the same count: finitely many levels and no rearrangement. For every level i/m all but N^{1−γ(1−i/m)} ln N of the nonempty columns have at least N^{i/m} points, and the mean of γ(1−i/m) over the levels tends to γ/2. Control of the count: `code_merge/check_constant.py`.

**Section 7.1.** Differences from `paper_addition_B.diff` with B1–B5:
1. "thin boundary" in place of "regular boundary", because the title of the paper speaks of an irregular boundary. The definition is the same.
2. One sentence says that W is then measurable.
3. In the proof of Corollary 7.3(3) the use of (2) is named.
4. Last paragraph, credit for lattice directions (B5): "the sections of W at all small distances t from the supporting line contain segments of length ct^A" in place of "the example in (4)". In (4) segments up to null sets are allowed. For these the result of version 3 does not apply, and without a condition on the boundary it would be false.

## Not used

- `code_audit2/optional_cones.diff`: Corollary 5.3(1) for cones with arbitrary axes. One complete proof, read by nobody else; audit 1 has a sketch of a similar statement with two more assumptions (its Section 7). `code_audit2/optional_cones_final.diff` is the same addition for the final version (22 pages, no warnings). It can be used after a second check.
- `PAPER_FIXES_B.md`, "Optional": Theorem 7.2 without "nondecreasing"; slower decay in Corollary 7.3(3). Both are checked, but optional.
- `audit_hostile_B.md`, Section 5: Theorems E and L, one reader so far.
