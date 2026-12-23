Curated by Paata Ivanisvili

# Hostile audit A of N067(b) and N066 (target `basin-counts-chains`)

Audited file: `constructor_A.md`, md5 ddfc799fa34a3dc466bced4eaace1ba7 (checked), read completely twice; in the second reading every step of Lemmas 1–7, of Section 5, of Section 6 and of Proposition 4 was recomputed. Also read: the sheets N066 and N067, `targets/gef-basins/AUDIT.md`, the lemmas of `paper/gef-basins` that are quoted (Propositions and Lemmas on endpoints, neighbours, sectors), Lemma 4.2 of `targets/maxima-basin-tails`, my own audits of `gradient-curve-tail-2` and `-3`, and [NSV] (arXiv v3), Lemma 3.1, Claim 5.3, Sections 6 and 9. Not read: `blind_*`. Audit of the evening of 21 December 2026, finished at 23:48 PT, before the blind reconstruction was opened. Script and its output: `code_audit_A/chains_check.py`, `chains_check.log` (run 23:44–23:47 PT). The statements of the quoted lemmas (Proposition "global", Lemmas "NS", "sectors", "sides") were compared again with their use here.

## 1. Verdict
| Claim | Verdict |
|---|---|
| Lemmas 1–3 (separated points; exponential moments of X_w and of the number of zeros) | VALID |
| Lemmas 4, 5 (slow cells) | VALID |
| **Theorem 3** (chains): P*(𝒦_N) ≤ Ce^{−cN} | **VALID** |
| **Theorem 1** (N066): P{N_z ≥ N} ≤ Ce^{−cN} | **VALID** |
| **Proposition 4**: M(p) ≥ |A(p)|/π | **VALID** |
| Lemmas 6, 7 (robust maximum on a crest; its probability) | VALID |
| **Theorem 2** (N067(b)): e^{−Cm log m} ≤ P⁰{M ≥ m} ≤ Ce^{−cm}, m ≥ 2 | **VALID** |
| Section 8 (heuristics) | not audited as claims; must not go on the sheets as facts |
| Novelty | NEW AS FAR AS I CAN TELL |

**Overall: VALID. No mathematical fix.** Both answers are partial.

## 2. Fixes (wording only)
- **W1 (credit, precise).** The function z^{R²}e^{z/R} is, up to a constant factor, the function of [NSV], Section 9.2, F(z) = (n!)^{−1/2}z^n exp(zR^{δ−1}−R^δ), n = R², with δ = 0 (there 0 < δ < 1; Section 9.1 uses (n!)^{−1/2}z^n(1+z/(10R))). Lemma 7 is the analogue of [NSV], Lemma 9.1, with a wider annulus and the same probability exp(−CR(log R)^{3/2}). Say so on the sheet.
- **W2.** The header says "this version 23:15 PT"; the file was written at 23:10 PT.
- **W3.** Section 8.2 suggests exp(−N^{3/2+o(1)}) for N066, an earlier note of the project suggests a power N² up to logarithms. Neither is supported by a proof. On the sheet write only that the order is open.

## 3. The attack points
**Chain theorem, Step 1.** K meets [0,1]² ⊂ S^R_0, so the set 𝒰 of visited R-cells contains 0; it is connected, since the closures of unions of non-adjacent cells are disjoint. n cells contain nR² unit cells, and Lemma 3 (exponential moment e^{C_1m} for any m distinct lattice points) with Chebyshev's inequality and the count 9e^{5n} exclude n ≤ ηN. Lemma 3: Jensen's formula on |ζ| = e; Hölder with the 100 classes mod 10 needs 200λ_1 ≤ 1; negative moment (2/π)∫_{|u|≤1}|u|^{−1} = 4, so the factor is 1+4 = 5 per point. Correct.

**Step 2 (each far cell is crossed).** For ‖o−Ru‖ > 2R (at most 25 exceptions): if ‖q−Ru‖ ≥ R, the arc β_1 from z crosses {R/2 ≤ ‖·−Ru‖ ≤ R}; otherwise β_2 from q to o crosses {R ≤ ‖·−Ru‖ ≤ 2R}. The case z = q (β_1 a point) falls under the second alternative. One coordinate varies by ≥ R/2, so ≥ ⌈R/2⌉ unit cells are met. By (F2), (F3) the integral of |f♯| = |∇e^U| over the arc is the variation of e^U, at most E_u; each point lies in ≤ 16 squares Q(w,3/2). With E_u ≤ log R and ε = 64(log R)/R fewer than R/4 of the ⌈R/2⌉ cells have I_w > ε. Correct. The use of e^U in place of U is what makes the estimate insensitive to zeros and to deep places; the source treats these separately (Theorem 4.3 there).

**Slow cells (Lemma 5).** From I_w ≤ ε: the radii with m_w(ϱ) ≤ 2ε have measure ≥ ½. For fixed radii the union bound over nets of ≤ 13/ε points and Lemma 1 give (13/ε)(3C_3Λε)² per cell, i.e. C(log(1/ε))²ε ≤ Cε^{1/2}; the cells with X_w > Λ² are few by Lemma 2(ii). Splitting according to the set J costs 2^n and halves the exponent: ε^{1/4}. The bound is integrated over the radii ϱ_j before the probability is taken, which is legitimate (Tonelli). Correct.

**Independence of far cells.** None is used. Lemma 1: at distances ≥ 10 the covariance matrix has off-diagonal row sums ≤ ½ (for f♯ the covariances are |1−t²|e^{−t²/2}, [NSV], Claim 5.3), so the joint density is ≤ (2/π)^n. Lemma 2(ii): the matrix of (3^{−k}ξ_k(w_j)) has absolute row sums ≤ S_0 because √5/3 < 1. Both correct; the largest eigenvalue for blocks of lattice points is 3.5 numerically.

**Step 3 (entropy against probability).** For fixed 𝒰: at least n−25 ≥ n/2 cells are slow or high; one class mod 5 and one type gives n_1 = ⌈n/100⌉ cells whose squares have distance ≥ R−2. High cells: (4R+3)²exp(1−λ_0e^{−4}log²R) per cell. Slow cells: e^{6R}(4R+1)² choices against (C_2ε^{1/4})^{R/1600}. As ε^{1/4} → 0, the exponent per unit R is ≤ 7+(log C_2−¼log(R/(64 log R)))/1600 → −∞. So a finite absolute R exists (of size about e^{40000}), and then η and c are positive absolute constants. The order of choice C_2, λ_0 → R → η is correct. With both brackets ≤ e^{−1000}, 2·2^ne^{−10n} beats 9e^{5n}. Correct.

**Large deviation bound e^{−cm}, Palm probability.** Theorem 2, upper bound: the m gradient curves from p to m distinct zeros (one per basin, by the sector lemma) form a set K as in Theorem 3 with o = p and one arc. P⁰{M ≥ m} = 3πE Y_m ≤ 3π(E X²)^{1/2}P(𝒦_m)^{1/2}; the second moment of the number of maxima is Gass–Stecconi, Theorem 1.1, with hypotheses checked earlier (Lemma 4.2, `maxima-basin-tails`). Theorem 1: K is the union of the arcs s_k → a, s_k → b_k and 0 → a; from a point of s_k → b_k two arcs lead to a via s_k. Neighbours are exactly the b joined to a through a saddle (Lemma "NS" of the paper). Correct.

**Proposition 4 (area argument).** Almost every point of A(p) lies in a basin B(a); its gradient curve starts at p and stays in B(a), so p ∈ closure of B(a). Hence A(p) is covered up to a null set by M(p) sets of area π. Correct, and the best idea of the paper: no zero has to be located.

**Lower bound exp(−Cm log m).** Lemma 6: with d = √log R the set S = {||z|−R| ≤ d, |arg z| ≤ π−1/10} is invariant under the ascending flow (radial component ≤ −d+2/R outside, ≥ 2d−2/R inside, angular component ∓sin(0.1)/R on the two radii); at a critical point r² > R², so |(f'/f)'| ≤ 1−0.9/R²+5R^{−3} < 1 and it is a maximum; disjoint open attraction sets in the connected set S leave exactly one. Cauchy's estimates use the margin D−d = 1. |S|/π = (2−1/(5π))·2Rd ≥ 3Rd. Lemma 7: q_k ≤ R^{72} near k = n, and Gaussian decay beyond 48DR; I recomputed the three ranges k < n, n < k ≤ 2n, k > 2n separately, and |a_j| ≤ 2. About 200R√log R coefficients are pinned at a cost of 160 log R each: exp(−CR(log R)^{3/2}). With m ≍ R√log R this is exp(−Cm log m). The Palm formula is applied to the shifted square v+[0,1)², which contains p because |p−R| < ½ strictly. Correct. Small m: P⁰{M ≥ m} is non-increasing in m and positive.

**Measurability.** The union bounds concern X_w, n_w, I_w; 𝒦_N is only contained in them (outer probability). For N_z and M the Borel versions are in the earlier paper.

**Special cases tried.** Many zeros in few cells (Step 1); o inside a visited cell; loops and double edges (only distinct zeros are counted); curves that end at the same saddle; very deep cells; K inside one R-cell (then n is small and Step 1 applies).

**Numerics (evidence only).** (F2) to 10^{−8}; covariance of f♯ by simulation; P{I_w ≤ ε} = 0.36, 0.043, 0.0005 for ε = 0.1, 0.05, 0.025, much smaller than Cε^{1/4}; the bounds for q_k for R = 20, 60, 200.

## 4. Match, status, what stays open
- *N067(b):* the source finds it "interesting to look at the decay of the tails of M"; the sheet asks for the order of decay. Settled: −log P⁰{M > m} = m^{1+o(1)}, between cm and Cm log m. Open: the factor log m. The new bounds replace both bounds of the sheet (e^{−Cm²} and exp(−c√m(log m)^{3/2})). **Status: stays partial.**
- *N066:* upper bound e^{−cN} in place of exp(−c√N(log N)^{3/2}); the lower bound exp(−½N²log N−4N²) is unchanged. Open: the order; even the exponent of N is unknown (between 1 and 2). **Status: stays partial.**

## 5. Novelty and credits
Searches of 21 December 2026 for this question: four web searches (vertex degree in Morse–Smale complexes of random fields; number of basins at a maximum and Question 12.4; connectivity of peaks of Gaussian fields; neighbours in the gravitational allocation to the zeros) and five queries of the DOI registry (titles and abstracts: basins of the Gaussian entire function, gravitational allocation, random zeros and gradient flow, degree in Morse–Smale complexes): no tail bound for N_z or M. For works citing [NSV] I rely on the screening recorded in the catalogue (6 December 2026); I did not repeat it. A preprint of December 2026 on the mean of N_z was removed from its repository and states no tail bound. *Credit:* [NSV], Section 6 (a long gradient curve makes the gradient small in many separated squares, which is unlikely), Section 9 (crest, pinning of coefficients), Theorem 1.2 (area π); Gass–Stecconi (second moment). *New as far as I can tell:* Theorem 3 with |∇e^U| and cells of constant size, applied to trees; Proposition 4 and its use.

## 6. Wording I accept
*N067:* "There are absolute constants C, c > 0 such that e^{−Cm log m} ≤ P⁰{M ≥ m} ≤ Ce^{−cm} for all m ≥ 2; so the exponent is m^{1+o(1)}. Open: the factor log m."
*N066:* "P{N_z ≥ N} ≤ Ce^{−cN} for all N ≥ 1. With the lower bound, cN−C ≤ −log P{N_z ≥ N} ≤ ½N²log N+4N² for N ≥ 100. Open: the order of decay."
The proof sketches in Section 13 of `constructor_A.md` are correct; add W1 to the credit.
