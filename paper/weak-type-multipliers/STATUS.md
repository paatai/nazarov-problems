Curated by Paata Ivanisvili

# STATUS: paper/weak-type-multipliers

**Status: draft 1, before the paper audits** (22 December 2026, 02:51 PT).

- Title: *Martingale transforms by signs and by multipliers in [−1,1]: the weighted weak-type constants coincide*. Problem N026.
- 14 pages, 13 references. Target: `targets/weak-type-multipliers/` (hostile audit and blind reconstruction VALID for both parts, see `AUDIT.md` there).

| file | md5 |
|---|---|
| `main.tex` | 3cad5455de7355e494a0af7f3a149263 |
| `main.pdf` | adee21ef1e1d89bbb57d007ffa63933d |

Build: pdfTeX, three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: 0 errors, 0 warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. The PDF contains a time stamp, so its md5 changes with every build.

## Sources (read only)

| file | md5 |
|---|---|
| `constructor_A.md` (C1) | 7d0c6c1434beebd9fcdaaf2a87546eda |
| `constructor_A_twosided.md` (C2) | 809f08ca80e6db96de37de15d40caa9f |
| `audit_hostile_A.md` (H) | 3b64904fe0d35669c9de625a293fd7f3 |
| `blind_reconstruction_A.md` (B1) | 765e3c3d9751ae61b447981a5cc74067 |
| `blind_reconstruction_A_twosided.md` (B2) | 02c14987801a5f2c396e5910b9fa5760 |

The writer is also hostile auditor A and the recorder of N026; so the writing is not an independent check.

## Map: statements of the paper and their sources

| paper | source | both checks? |
|---|---|---|
| Theorem 1, G = [1,∞) | C1 Theorem 1 | yes |
| Theorem 1, G = ℝ∖(−1,1) | C2 Theorem 5 | yes (statement); **the proof is a new combination, see below** |
| Theorem 2 | C1 Theorem 2, C2 Theorem 6 | yes |
| Theorem 3 | C1 Theorem 3, C2 Theorem 7, for general A_1 weights by fix F3 of H | yes for step weights; the reduction from general to step weights is in H and is written out in Section 6 |
| Lemmas 2.1, 2.2, Proposition 2.3 | C1 §§3.2, 3.4; C2 §3.2 | yes |
| Lemmas 3.1, 3.2 | C1 (P1)–(P6), Lemma 5 | yes |
| Lemma 4.1 | C2 Lemma 8; the bound g_J ≤ m_J on S by one step instead of k steps | C2: H only |
| Lemma 4.3 | B2 Lemma 4.1; Harvey–Lawson, Lemma 2.2 and Proposition 2.3 | in B2 |
| Lemma 4.4 | B2, inside Case 4 of Lemma 4.2, stated separately | in B2 |
| Proposition 4.5 | C2 Proposition 9 with the method of B2 Lemma 4.2 | **writer only in this form** |
| Proposition 4.6 | C2 Proposition 10 with the method of B2 Lemma 5.1, Step 2 | **writer only in this form** |
| Remark 4.7 (one-sided from two-sided) | new, complete proof | **writer only** |
| Proposition 7.1 (the weight has to be rearranged) | same phenomenon as B2 Proposition 9.1, with simpler numbers and a shorter proof | **writer only**; exact computation agrees |
| Remark 7.2 (two weights) | C1, remark in §1; only for step weights (fix F5 of H) | H only |

## Which proofs were used

* One-sided level sets: the decomposition into rescaled ±1 steps (C1), one page.
* Two-sided level sets: C2 works with a prescribed set T of leaves and uses the theorem on sums of Crandall, Ishii and Lions. B2 is elementary, but it needs a Lagrange multiplier with a separation argument and a long discussion of steps with an end point outside the square. The paper takes the functions V_J of C2 and replaces the theorem on sums by the maximum principle and the extremal choice of B2. Two things make it shorter than both: with prescribed T no separation argument is needed; and property (M) holds at all points except the two corners O and O′, which are not end points of an admissible step whose midpoint is in S, so no discussion of steps that leave the square is needed.

## Changes demanded by the audit
F1: both kinds of level sets are treated. F2: numbers of statements of arXiv:1612.03958 are marked as those of the arXiv version. F3: general A_1 weights in Theorem 3. F4: Burkholder 1984 (constants for w ≡ 1, zigzag martingales), Harvey–Lawson. F5: two weights only for step weights. F6: arXiv:1711.10578 is quoted for the multipliers −1, 0. The word "hence" in Theorem 1(a): the converse direction is stated and proved (Lemma 2.1(iii)).

## Points that a referee should check first
1. Section 4 in this combination: Proposition 4.5 (points of R other than O, O′; Case 1: the modified function still belongs to 𝒢_J; Case 2: uniqueness of the maximum points) and Proposition 4.6 (compactness of 𝒩, (4.6), the open and closed set M, the last step).
2. Lemma 4.1: V_J is attained in 𝒢_J, continuity, g_J ≤ −V_J.
3. Lemma 3.1(b): the count of the defect in the k-fold step. Lemma 3.2, Case 2.
4. Section 6: monotonicity in x_5 and the passage from w to E_n w.
5. Proposition 7.1: concavity of f, the bound √290 > 17.
6. Credits in Section 1.3; the papers that the writer did not see are listed at the end. The paper of Reznikov and Volberg (2019) was seen only in abstract. Burkholder 1984, Theorem 1.3 and Section 10, was read in an extract of the text, not in the complete paper.

## Numerical checks (not used in the paper)
`targets/weak-type-multipliers/code_audit_A/paper_checks/` (log `paper_checks.log`): the numbers of Proposition 7.1 in exact arithmetic, and the closed formula against a lattice computation (difference 2·10⁻¹⁵); Proposition 4.6 on lattices for 116 random weight trees with random sets T. For trees of depth 1 and 2 no violation beyond rounding. For depth 3 two of 16 trees show a violation of up to 4·10⁻³ on the lattice with 48 points; for the worst step it disappears when the lattice is refined, because the lattice value of V_J(P) is too small. So this is an effect of the discretization.

## Bibliography
Crossref: Burkholder 1966 and 1984, Bernstein–Doetsch, Harvey–Lawson, Lerner–Ombrosi–Pérez, Nazarov–Reznikov–Vasyunin–Volberg 2018, Osękowski 2014, 2017, Reznikov–Volberg, Stein–Weiss. OpenAlex: pages of Osękowski 2014 and 2021. Texts read: both papers of Nazarov–Reznikov–Vasyunin–Volberg, Ivanisvili–Volberg (Theorem 3.2 and (3.2)), Osękowski 2017 (Theorem 5.3), Harvey–Lawson (Section 2). Not seen by the writer: Osękowski 2021 (its Theorem 1.1 is quoted with all hypotheses in `catalog/openness/A2_weights.md`, block P099-Q1; volume and pages from the problem sheet), Lerner–Ombrosi–Pérez (quoted through arXiv:1612.03958, Theorem 1.2), Osękowski 2014 (abstract, and arXiv:1612.03958, Remark 2.5), Stein–Weiss (lemma quoted through arXiv:1612.03958, Lemma 2.6), Bernstein–Doetsch.
