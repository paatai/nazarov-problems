Curated by Paata Ivanisvili

# REVISIONS — paper/cantor-sums

| Version | `main.tex` | Remark |
|---|---|---|
| draft 1 | c015bbebf2055ccc022d49762b960eaf | 696 lines, 15 pages; read completely by both paper auditors |
| **final** | 65c7ae9fff4eb31066e93f429989d08d | 714 lines, 16 pages; this version (22 December 2026, 06:38 PT) |

## Changes against draft 1

A1 = `AUDIT_paper_1.md` (M1–M6, `code_audit1/fixes.diff`), A2 = `AUDIT_paper_2.md` (findings 1–6, `code_audit2/fixes.diff`). These are all changes. No theorem, proof, number or constant changed.

| Place | Change | Source | Text used |
|---|---|---|---|
| Abstract | Nazarov, Peres and Shmerkin "left open whether"; before: "asked whether". For independent integers the statement on stable intersection holds "by a theorem of Branch" | A1-M6 | A1 |
| Section 1.2, before Corollary 3 | stable intersection: closeness in the C^{1+ε} topology, definitions in [MY]. In the C¹ topology no pair has stable intersection (Moreira, arXiv:0901.3131) | A2-5 | A2 |
| Section 1.2, after Corollary 5; Section 1.3, "Thickness" | how the first alternative of Theorem 1(b) below the thickness line follows from Pourbarat's theorem: stability gives a neighbourhood U of his pair and an open set V of scalings, and Corollary 2 gives all λ for pairs in U with an irrational quotient of the logarithms | A1-M5 | A1; the set V has a name |
| Section 1.3, "The zero–one law" | for homogeneous Cantor sets Pourbarat refers to his earlier paper [Po6] | A2-2 | A2 |
| Section 1.3, "Null scalings for integers" | Branch's theorem answers a question of Hochman [Ho, Problem 4.10] in the negative, as [An] notes; the question in words; (Q2) for two integers is a part of it that stays open. Problem 4.10 was compared with the author's version of the survey by both auditors | A1-M1, A2-1 | merged |
| the same paragraph | Miwa [Mi]: a related obstruction modulo 1, with the same condition on the digits, for radial projections | A2-1 | A2 |
| Remark 2.5, end | the set of null scalings is invariant under multiplication by a^m b^n, m, n ∈ ℤ, for every pair | A1-M3, A2-3 | A2 |
| Remark 3.6 | hint for other digits: translate K_i so that min D_i = 0; the condition on η contains max K_2 | A1-M4 | A1 |
| Section 4.1, before Lemma 4.1 | the first statement of the lemma is part of a description of K−sK′ that is due to Pourbarat | A2-2 | A2 |
| Section 7.1, first paragraph | return sets with interior points are excluded by Lemma 4.1, for log b/log a ∉ ℚ; before: "Corollary 3 excludes" | A1-M2 | A1 |
| Section 7.1, after Proposition 7.1 | digits of the integer parts of the numbers | A2-6 | A2 |
| Section 7.2, item (1) | (Q2) is open only for those pairs in E×E for which no interval in C_a+C_b is known | A2-4 | A2 |
| Section 7.2, item (1) | λ = 2/3 as a question on sums of digits; the scalings (2/3)·4^m·3^k for all k, m ∈ ℤ, by Remark 2.5; the web article only as "see also" | A1-M3, A2-3 | A2 |
| Section 7.2, item (4) | for p = q = 3 scalings in closed form are known: Jiang and Xi [JX, Theorem 1.2] | A2-1 | A2 |
| Bibliography | new entries [Ho], [JX], [Mi], [Po6] | A1-M1, A2-1, A2-2 | A2; in [Ho] the remark on the numbering is from A1 |

Not applied: `code_audit1/optional.diff` (Λ*(N) = 1/(N−1) for integers N ≥ 2). It is optional, and its proof has been checked by the second auditor (correct).

## Other files changed at the merge

- Sheet N190: Hochman's question with the credit to Branch; the pairs of Remark 4.3 in part B, in the head and in "What remains open"; reference to Pourbarat 2025; link to the paper.
- Sheet N189: Hochman's question with the credit to Branch; "digits of the integer parts" in part C; link to the paper.
