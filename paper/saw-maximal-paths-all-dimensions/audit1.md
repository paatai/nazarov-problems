Curated by Paata Ivanisvili

# Paper audit 1: `paper/saw-maximal-paths-all-dimensions`

*The number of maximal self-avoiding paths in every dimension*, 30 pages.

- Audited file: `main.tex`, md5 `2afef38f39a6989bc49d7f5c14811037`. This is the version of 15:45 PT that `STATUS.md` names. The order for this audit named the md5 `09b3f98c11569dd0f782a112147edd6b`; that version was no longer in the folder when I began.
- First version of this report: 22 December 2026, 16:06 PT; final version: 16:13 PT. `main.tex` did not change in this time.
- Exact changes: `code_audit1/changes.md`; the same as a patch: `code_audit1/fixes.diff`.

## 1. Verdict

**ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 13.**

I found no error in a statement and no gap that needs a new idea. Every proof is complete and correct up to the 13 minor points in Section 5. Theorem 1.1, Corollary 1.2, Theorem 2.1 and Theorem 4.1 are proved as printed, if the two theorems of the companion paper [I] and the named theorems of the literature are accepted.

## 2. What was done, and the limits of this audit

- I read the whole paper line by line and derived every step again, with special care for the places in "new form".
- **Independence.** I wrote `constructor_A2.md`, which according to `STATUS.md` is the source of Lemmas 2.3, 3.2, 3.3, 5.1, 5.2 and of a part of Section 11, and I had read `constructor_A3.md`, the source of Sections 6-10, before. So I am not a reader without previous knowledge of these parts, and for the results from `constructor_A2.md` the other audit should count more than this one.
- The finite statements were also tested with a program of my own (Section 8). No proof depends on it.
- Not checked: the proofs in [I] and in the literature. Which sources I opened is said in Section 6.

## 3. The places in new form

For each of them: **proof complete and correct**, with the changes in the last column.

| Item | How I checked it | Changes |
|---|---|---|
| Lemma 2.2 | The set A_j lies in {\|x\|_1 <= n-2}, so each S_j = N(A_j) separates 0 from {\|x\|_1 = n}. The sets S_j are disjoint, because D(x) = j+1 on S_j, and consist of p'-closed sites. So the decreasing event "0 is not joined with {\|x\|_1 = n}" occurs m times disjointly, and the inequality of van den Berg and Kesten gives (1-θ(p'))^m. The path σ is a function of the p'-open set, so its additional closed sites are dominated by a binomial variable with mean at most βn/8. The case A_0 empty is treated correctly. | none |
| Lemma 5.2 | All values of φ on the room and on its neighbours computed again; the largest value on a neighbour other than y, y+a is φ(y)-1/2. B(y,9) lies in the region where φ(y) is minimal, because t >= 4C+10. The new room with 20 sites fits. | none |
| Lemma 6.2 | 2kF+B_k is the slab for F = Z^2; the translates by (2k+1)ie_3 are disjoint, so the events are independent. d >= 3 is used. | none |
| Lemma 6.3 | (i)-(iii) follow from Lemmas 6.1 and 6.2 with polynomially many pairs of sites; the margins L/100 against L/20 and 13L/10 against 3L/2-1 are proportional to L. (g1) and (g2) follow as printed. K_z is unique by (g1) and (g2); this is used silently in Section 10.4, Step 1. | none |
| Section 6.4, (6.5), Lemma 6.7 | A suitable cube W exists (checked by hand and by program). E\|U'\| <= ε_L n^d by (6.2) and Lemma 6.6(1); dependence only up to distance C(ln n)^2; Chebyshev. | F2, F3 |
| Lemma 6.8 | \|X_w\| by independence at distances larger than 6L; a trace is counted by X_w up to the boundary layer; K_L(w) contains X_w up to εm^d/2 sites. | none |
| Lemma 6.9 | The four types of good blocks are complete by (6.7). "At least half bad" and "more than half mixed" are complementary, because mixed blocks are good. The union of the sets f(Z_i) has at most κn^d/4 elements, so all other blocks have one type. | none |
| Lemma 6.10 | (1) \|A\| <= (2d^2 ln ℓ)^2 from (6.4), (6.6) and (6.9). (2) \|∂A\| >= (\|X\|/L^d)^{(d-1)/d} >= d ln ℓ, because 3(d-1)/d >= 2; every good block in ∂A gives a site x_2, each counted at most 3^d times. | none |
| Lemma 9.1 | Order of the limits: first j to infinity for a fixed generation i, then i to infinity. The bound for the number of pairs of cubes is uniform in i, so the perimeters are bounded. Martingale convergence, semicontinuity and De Giorgi's theorem are applied correctly. For i_0 = j very small cubes w[q] can be empty; this is harmless. The assertion remains true if i_0 is increased, as Section 10.1 uses. | none |
| Lemma 9.2 | The net of directions and the grid are fine enough: 2δ_3ηℓ <= 32dδ_3a < h/4. Both plates lie in w^-. | none |
| Section 10.1, Lemma 10.1 | The order of the choices has no circle. | F10 |
| Lemma 10.2 | (T1): greedy choice of j/n_0 disjoint cubes and (e3^d ε^{1/n_0})^j. (T2): w_{v_j} does not meet Q_ξ, so the pattern is independent of the regularity; local lemma, see F12. ℓ is chosen before M. | F11, F12 |
| Lemma 10.3 | The components of V_b\Γ lie in cubes with at most ln M + 1 positions on each side; the complement of such a cube in the box V_b is connected; Γ has a diameter of at least 3 ln M. B(y,ℓ/4) lies in w_{v(y)}, because ℓ_1 <= ℓ/300. | none |
| Section 10.4 | Steps 1-5 with all constants. Step 1: Γ(w_i) and Γ(w_{i+1}) each miss at most a quarter of their blocks, and the two cubes of blocks differ in at most a tenth; 1-1/4-1/4-1/10 > 0, so they have a common block. Step 4: the density of B' cannot fall below δ_2 in one step. Step 5: c_2(ℓ/6)^d >= 2δ_2ℓ^d by the choice of δ_2. | F13 |

## 4. The other statements

| Item | Result |
|---|---|
| Corollary 1.2, Section 1 | correct; F1 |
| Section 2.1, Theorem 2.1 | the notions are well defined; the property depends only on the open sites in b^* |
| Lemma 2.3 | complete and correct |
| Lemmas 3.1-3.3 | complete and correct; all three rooms have at least two longest passages (program: 6, 4, 6) |
| Theorem 4.1, Lemmas 4.2-4.4 | complete and correct; all cases of Lemmas 4.3 and 4.4, Steps 1-5 of Lemma 4.2, and the integration of the differential inequality along the segment were done again |
| Lemmas 5.1, 5.3 | complete and correct |
| Lemma 6.1 | complete and correct (wedges, diagonal moves, shells, conclusion) |
| Lemmas 6.4-6.6 | complete and correct |
| Lemmas 6.11, 6.12 | complete and correct for all normals ν; optional O1 |
| Lemmas 7.1-7.3 | complete and correct; F4-F8 |
| Lemma 8.1 | complete and correct; the count (8.3), (8.4) was done again with the terms (e1)-(e6); F9, optional O2 |
| Lemma 8.2 | complete and correct; the layer Λ_0 is replaced by the face of the pattern |
| Proposition 11.1, proof of Theorem 1.1 | complete and correct; all counts done again |
| Section 12 | the remarks claim nothing beyond the theorems |

## 5. The minor issues

The exact texts are in `code_audit1/changes.md`. No statement has to be changed, except that Lemma 10.1 gets the words "uniformly in v".

| No. | Place | Issue |
|---|---|---|
| F1 | Section 1.4 | The walk argument does not give the bound (e3^d)^v for *-connected sets. The bound is true and well known. |
| F2 | Section 6.4 | W_L(w) must be chosen by a fixed rule. |
| F3 | Section 6.4 | The law of what happens in w can depend on the position of w relative to the lattice of blocks. The limits are uniform; this has to be said, because Section 10 uses it. |
| F4 | Section 7.1 | Wording of the definition of u(D). |
| F5 | Lemma 7.2, proof | Both paths, not only one of them, can consist of one site. |
| F6 | Lemma 7.2, proof | The ends y_i, y_j can lie outside of b^*, so the new path lies in Q and not always in b^*. The exchange works in Q. |
| F7 | Lemma 7.3, proof | "All sites of λ_u belong to H" is false if y_u lies outside of b^*. The proof uses only the part of λ_u inside of the ball. |
| F8 | Lemma 7.3(2), proof | The letter Δ has two meanings; (7.3) is needed for the second one, which is at least as large. |
| F9 | Lemma 8.1, Step 3 | The neighbours of X lie in P also because of their levels. |
| F10 | Lemma 10.1 | Uniformity in the position v. |
| F11 | Lemma 10.2, proof | The probability can depend on the position; ε has to be a supremum. |
| F12 | Lemma 10.2, (T2) | The bound is true, but the cited lemma states only that the probability is positive. The bound follows by the induction in the proof of that lemma; the new text gives it in four lines. |
| F13 | Section 10.4, Step 2 | The last sentence needs the lower bound θ-2^{-i_0} for the same cluster. |

Remarks without a change: the letter C_1 has three meanings (proof of Lemma 3.3, (4.2), Section 5.3), and Λ is a number while Λ_0, Λ_1 are layers. Each time the meaning is clear.

## 6. Citations

Opened by me and compared with the use in the paper:

| Source | Result |
|---|---|
| [GM], journal version | Theorem A as in (6.1); the paper [GM] works with site percolation on Z^d, d >= 3. Lemma 6.1 is rightly called a variant of (5.1) there. |
| [EL], pp. 616-617 | The lemma states a positive probability; formula (5) in its proof bounds the conditional probabilities. See F12. `STATUS.md` lists this source as not opened. |
| [Ti], preprint | Lemma 2 contains Lemma 6.5(1) as a special case; the paper also gives a proof. |
| [DKNPS], preprint | The quotation in Section 1.1 is word for word; Theorems 1 and 2 are described correctly. |
| [Ha], preprint | Theorem 1.1 there fits the description in Section 1.2. |
| [I], `paper/saw-maximal-paths-plane/main.tex`, md5 `d475afc023d91ff6691195e13e8b6632` | Theorems 1.1, 1.2, 1.3 and Section 11 are quoted correctly. |
| [BBR], [Nak], [Zh], [Jac], [Lac], [GGM] | Only the abstracts; they agree with what the paper says about them. |

Not opened by me: [BL], [AFP], [Pe], [AB], [Me], [AV], [AG], [BK85], [BK93], [ES]. These are standard theorems, and I know no difference between them and their use here; the numbers [BL, Theorem 3] and [AFP, Proposition 3.38, Theorem 3.59] were compared according to `STATUS.md`. The proof does not need [Pe].

Bibliographic data: volume, issue and pages of the 16 journal articles other than [Me] agree with a public database, the arXiv numbers with the arXiv. [Me] was not checked.

Earlier work: nine searches in the arXiv, one of them a control query that finds [DKNPS], and the lists of the works that cite [DKNPS] in two databases (9 and 6 entries). Judged by the titles, none treats the non-directed case. So "as far as we know" in Section 1.2 is justified.

## 7. Form

- Title, author line and pdf author as prescribed; one unnumbered Acknowledgments subsection with exactly the prescribed sentence; no other mention of tools, companies or addresses.
- Three runs of pdflatex: no warning, no overfull or underfull box, no undefined reference; 30 pages, before and after the changes.
- The abstract and the introduction claim nothing beyond the theorems.

## 8. Own tests (evidence only)

`code_audit1/check_finite.py`, written from the text of the paper; output `check_finite.txt`; 17 seconds.

| Test | Result |
|---|---|
| Lemma 3.1: longest passages of the three rooms | 20 of 20 sites; 6, 4, 6 longest passages |
| Lemma 4.3, d = 2, 3, 4: 6971 random pairs | no failure |
| Lemma 4.4: all 8033 pairs of contacts of two boxes in d = 2; 1700 random pairs in d = 3; 273 in d = 4 | no failure |
| Lemma 5.2, d = 2, 3, 4: 516 steps | no failure |
| Section 6.4: choice of W for L = 4, 10 | no failure |
