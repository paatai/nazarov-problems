Curated by Paata Ivanisvili

# Paper audit 1: `paper/zygmund-dust-sets`

Object: `main.tex` md5 `94af66c5b6d07a62de2f2150691ac8c2` (draft 1, 13:16 PT, 11 pages; it builds without warnings). Audit on 22 December 2026, 13:37–14:00 PT. The files of the other auditor were not opened. Files of this audit: `audit1.md`, `code_audit1/`.

## Verdict: ACCEPT WITH FIXES

FATAL 0, MAJOR 0, MINOR 7. The fixes concern credit, wording and one missing half-sentence in a proof; no statement and no proof changes. `code_audit1/fixes.diff` (md5 `f8e6729dfd65b1104ffc38a48057eb68`) contains all seven. It applies with `patch -p1` in the paper folder, and the result compiles to 11 pages without warnings.

**Statements that were not checked twice before.** The paper claims more than the sheet N133, and `STATUS.md` says so and gives the reason. I checked every one of these proofs line by line:

| Statement | Proof complete | Correct | Remarks |
|---|---|---|---|
| Lemma 2.3 (one arc), new short proof | yes | **yes** | details below |
| Theorem 1 (a) without the factor \|I\|/\|E\|, all integer ratios ≥ 2 | yes | **yes** | Lemma 4.1 replaces \|I\|/d_j by counts in terms of what is left |
| Theorem 1 (b) without the term Σd_{j+1}/d_j | yes | **yes** | the tightest case: 5/8 and 5/12 are attained |
| Theorem 1 (c), holes up to half a cell, ratios ≥ 256 | yes | **yes** | the case \|I\| ≤ 2d_1 in Lemma 4.2 (iii) is needed and correct |
| the form (1.6) with Σρ_j/μ_j | yes | **yes** | |
| Corollary 2, every placement, without \|I\|/\|E\| | yes | **yes** | for n+1 < 1/c_0 it uses (1.2), i.e. the sheet N133 (see M6) |
| Corollary 3 | yes | **yes** | |
| Section 1.4 (dyadic sets, mean hole size) | yes | **yes** | the approximation of measurable sets works, because for a fixed f one may change E by a small set |

Lemmas 2.1, 2.2, 2.4, 3.1 and 3.2 were checked again as well: correct.

## Line-by-line notes

**Lemma 2.3.** On [0,ℓ], n = ⌊8R/ℓ⌋ ≥ 8, t = ℓ/(4n): x ∈ [0,¾ℓ] gives x+kt ∈ [0,ℓ], so |F'| ≥ ¾ℓ > 4R/(n+1), and Lemma 2.1 gives ‖g‖² ≤ (8/3)(n+1)/ℓ·∫_J|f|². The reflection z−z_i ↦ 1−\bar z_iz keeps |p| on the unit circle and the degree, and all roots of the new polynomial lie in the closed unit disc. The Fourier coefficients of g̃ are p̃(e^{2πiλt})·f̂(λ), so ‖g̃‖ = ‖g‖. As max_{|z|=1}|p| ≥ 1 and |z−z_i| ≤ 2max(1,|z_i|), 1 ≤ 2^m|γ̃|; hence ‖h‖ ≤ 2^m‖g‖. The generating functions satisfy V(z) = z^{−m}∏(1−w_iz)·U(z), so u_l = Σ_sb_sv_{l−m−s}; for l = 2n only s ≤ 2n occurs. v_l vanishes for l < −m, and for −m ≤ l < 0 it is a combination of u_0, …, u_{m−1} with coefficients ≤ 2^m. |b_s| ≤ C(s+m−1,s) ≤ 2^{s+m}. With x = y−2nt, y ∈ [ℓ, min(5ℓ/4,1)], the points x+kt lie in [ℓ/2,ℓ]. So the step costs C^n; the costs of the steps ℓ, (5/4)ℓ, … form a geometric series. No logarithm is lost. Correct.

**Section 4, (P1)–(P4).** Correct. (P2) is used for δ_b ≤ ηr_b; (P3) gives holes shorter than r_b/1000 in case (a) and in light blocks; (P4) gives ϑ_b ≤ 13/288 in cases (b), (c).

**Lemma 4.1.** (i) A cell of level j that contains a hole of level j which was not deleted either avoids all holes of the levels ≤ h (at most μ_h/d_j cells), or it contains an end point of one of them, because it is not contained in it (at most 2(N(h)−1) cells). Right; the cell is half-open and the holes are closed. (ii) The induction from the last block to the first is in the right order: (i) for the block b uses (ii) for the block b+1 only. The numbers for N(i)e_b/μ_h (2.0513, 1.9375 and 1.047 in heavy blocks of the cases (a), (b), (c), at most 2.1 in light blocks) and for μ_h/μ_i (≤ 64/31 in case (c)) are right.

**Lemma 4.2.** (i) Right. (ii) The parent of a cluster of the block b may lie in any later block; the induction hypothesis is stated for all of them, so this is covered. A child H' is not contained in Y, so it meets one of at most four adjacent intervals of length r_b. In heavy blocks of cases (b), (c) two holes that meet the same interval are joined, so there are at most four children; the factor 5/8 is attained for ratio 8. In light blocks (1+8m_b)/(Q·max(M²,Q^{m_b−1})) ≤ ½ for every m_b. (iii) In case (c) with |I| ≤ 2d_1 the open interval of length d_1/4 inside a cell avoids Y_0 and the holes of level 1, and it loses at most 2δ_B ≤ d_1/90. Right. (M5 adds the reason why H' ⊄ Y_0.)

**Lemma 5.1.** (i) At most N(i) sets Y, and N(i)ϑ_{b−1}e_b ≤ μ_i/5. (ii) Y with dist(Y,H_0) < r_b is in 𝒴, because H_0 is free. (iii) For one closed interval Y' the exceptional x lie in [p−δ_b−n_bt, q+δ_b) without Y', of measure 2δ_b+n_bt; Y_0 and the later blocks give at most μ_i/9, the holes of the block b at most 4μ_i/15 (0.2605 in case (b)); in light blocks n_b times the mass gives 5θ_0μ_i. The sum is less than 2μ_i/5 ≤ |E_b|/2.

**Lemma 5.2.** Light blocks: z_t is an integer, so C_1P_b ≤ C_1θ_0 < 1 gives z_t = 0. Heavy blocks: the chain stays in W by induction. In case (a), D_b∩W is covered by at most 21 intervals of length ≤ 3r_b/1000, and a chain with steps ≤ 10^{−4}r_b stays within the sum of these lengths and steps, 0.0651r_b. C_1 does not depend on θ_0, so there is no circle in the choice of θ_0.

**Section 5.2.** g_b, …, i_b lie in b, b+1, b+2 (via (5.7)); at most two blocks have g_b = 0. μ_j ≤ λ³μ_{i_b} for the levels of these blocks. So B ≤ 2+CRS. **Section 5.3.** 1/|E|−1/|I| ≤ 8S; the two cases for log X are right.

**Corollaries.** Corollary 2: Σρ_j ≤ Kn/(n+1) ≤ K, R/|E| ≤ Kn. Corollary 3: (6.1) by induction (31/64 and 2.17 ≤ 4 in case (c)); at least a quarter of the cells of each level is free of coarser holes; the hole of such a cell is not deleted, and it removes its full length; then the sum telescopes. In the example after Corollary 3, κ = 1.

**Meaning for Problem 8.4.** Corollary 2 answers it completely, for every placement: for Q ≥ 2 an integer and I a union of cells of length d_1 (as in [Iv, Definition 5.1]), with n = ⌊8R/|E|⌋ one has R ≤ n|E|, and the bound is CK²n log(2Kn) if there are at most Kn scales. The paper should state these two conventions (M4).

## Issues

**M1 (credit, line 66).** Lemma 2.3 with the linear dependence on R is the case K = 1 of (1.3) on the sheet. Add after "see also \cite[Remark~4.4]{Iv}.": "With this dependence on $R$ it is the case $K=1$ of \eqref{eq:arcs} \cite{N133}; Lemma~\ref{lem:arc} has a short proof."

**M2 (credit, line 96).** The sentence on the weaker form on the sheet is not precise; the sheet has two weaker forms. New text: "Weaker forms of Theorem~\ref{thm:main}, with additional factors $|I|/|E|$ in the hypotheses and in the bound, are contained in \cite{N133}: for $\rho_j\le\frac1{64}$, $d_1\le\frac14|E|$ and $d_j/d_{j+1}\ge16\,|I|/|E|$, with an additional term $\sum_{j<L}d_{j+1}/d_j$ in the bound, and for $\rho_j\le c\,|E|/|I|$ with an absolute constant $c>0$ and arbitrary integer ratios."

**M3 (house style, line 119).** "As far as we know, the results are new." → "As far as we can tell, the results are new."

**M4 (precision, line 105).** In the parenthesis after Corollary 2 add: "As in \cite[Definition~5.1]{Iv}, $Q\ge2$ is an integer and $I$ is a union of cells of length $d_1$."

**M5 (proof of Lemma 4.2 (ii), line 352).** The case Y = Y_0 has no reason. New text: "We have $H'\not\subset Y$: for $Y\ne Y_0$ because $H'$ has not been deleted, and for $Y=Y_0$ because $H'$ is an interval of positive length in the closure of $I$."

**M6 (source, line 492).** The proof of Corollary 2 depends on the unpublished bound (1.2) for n+1 < 1/c_0. Add: "(The published bound \cite[Lemma~1]{Ko} with a logarithm is also sufficient.)" Indeed (CR/|E|)²log(CR/|E|) ≤ C·K²n²·log(2Kn) ≤ C·K²n·log(2Kn), since n < 1/c_0.

**M7 (language, lines 137 and 371).** "There are two differences to Theorem" → "from"; "It remains the case that $B$ is heavy" → "It remains to consider the case that $B$ is heavy".

*Remarks without a fix.* (1) The constant λ of (4.1) and the frequencies λ ∈ Λ have the same letter, and N(i), N, S are used for several things; another choice would be easier to read. (2) For I = 𝕋 the division into cells is not unique; the proof does not use that the cells of different levels are nested, so any division works.

## Abstract, introduction, literature

- The abstract claims nothing beyond Theorem 1 and Corollary 2 and says that the bound for general sets is not improved. The sentence "This answers a question …" is right with M4.
- The numbers cited from [Iv] (version 1.4) were compared with its PDF: Corollaries 4.3, 5.9, Remarks 4.4, 5.10 (3) (with |I| ≤ 1/(6πe²)), Proposition 6.2, Problem 8.4. The quotation of Problem 8.4 is exact.
- [Na, Theorem 1.4] was compared with the original page earlier today; the constant 16e/π is right. [Na, Theorem 3.6, Sections 3.4 and 4.3], [Ko] and [Zy] were not reopened; `STATUS.md` says they were checked in the audits of [Iv].
- No earlier work on Zygmund spectra and sets with holes at many scales is known to me (searches of today for the target `zygmund-exponent-4`).
- Author line, pdfauthor, Acknowledgments: as required.

## Own tests (evidence only)

- `code_audit1/constants.py`: 130 numerical inequalities of Sections 4 to 6 in exact arithmetic; all hold. Attained in case (b): (1+ω)/(M−1) = 5/16, δ_{B+1}/d_1 = 5/12, 5/M = 5/8.
- `code_audit1/trees_exact.py`: exact integer test of Lemma 4.1, Lemma 4.2 (i)–(iii), Lemma 5.1 (i) and, for sampled free clusters, (ii), and (6.1), with the constants of the paper. 158 sets in cases (a), (b) and (c), I = 𝕋 and I ≠ 𝕋, heavy and light blocks, holes at end points of coarser holes, at distance exactly r_b, and in joined pairs, up to 61547 clusters: no violation; the measure in Lemma 4.2 (ii) reached at most 0.56 of its bound. Limits: in case (a) the holes are 10^{−7} of a cell, so the test says little there; Lemmas 5.1 (iii) and 5.2 were not tested by machine.
