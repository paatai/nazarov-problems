Curated by Paata Ivanisvili

# Hostile audit A — target `neighbour-tail-lower` (problem N066)

First version 22 December 2026, 04:34 PT; final version 04:51 PT. Audited file: `constructor_A.md`, md5 70989434fde921c331ade4e5b2ed5fa3 (389 lines); statements: `blind_statements_A.md`, md5 2995fa9e8d9c4dd9f46fe11bcbbe12d8. Both files did not change during the audit. The blind reconstruction was not opened before this file was final.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1: P{N_z ≥ N} ≥ exp(−CN^{7/5}) for all N ≥ 1 and z ∈ ℂ | **VALID** |
| Theorem 2: stable deterministic tree with N = 2^n − 1 neighbours | **VALID** |
| Proposition 3: vertex model | **VALID** |

No mathematical fix is required. Section 5 has four remarks on wording. Status of the problem: stays **partial** (the order of decay is open).

## 2. The points of attack

**(1) Definition of neighbours.** The source (arXiv v3 of Nazarov–Sodin–Volberg, Section 12.3) says: "two basins are neighbours if they have a common gradient curve on the boundary". At a nondegenerate saddle s whose descending separatrices end at a and at b ≠ a, each ascending separatrix of s lies on the boundary of B(a) and of B(b): on its two sides, close to s, the curves go down along the one and along the other descending separatrix. So s gives a neighbour. This is the only direction that the proof needs. In Theorem 2(iii) the zeros b_1,…,b_N are different, so N_z counts N different basins. The source adds the sentence "Clearly, N_z equals the number of saddle points of U connected with the sink"; the saddles s_k are different as well, so the bound also holds for this count.

**(2) The deterministic construction.** The flow is that of U = log|F| − ½|z|² throughout. In the coordinate of an edge, ½Re ζ² − ½|ζ|² = −(Im ζ)², so the whole effect of |z|²/2 is the exact term −(Im ω)²/g_j² in (4.6); it is treated as a perturbation of size g^{−2} in the box and exactly in the corridors (y' = −2y). ΔU = −2 is used in (7.2), and it is this that makes the basin of a exponentially thin. I recomputed Lemma 5.1 (exponent −s²+(3g∓ih)s, constant gℓ+3g²±2igh), the recursion (5.4)–(5.7), Lemma 5.2 (distance μ_{m−1} = 2^{−3/10}μ_m in case (i), μ_{m−1}−3g_m in case (ii)), Lemma 5.3, and all five items of Lemma 5.4(a). In item (2) the minimum is 2.295g² > 2g², in item (4) the split at u = 1.6g_j leaves 2.08g_j² > 2g_j²; both are right.
*Size of the configuration:* L_j ≈ 2^{j/2} with free space μ_j ≈ 2^{3j/10}; f_j ≤ 5μ2^{j/2}, area O(2^n) = O(N).
*Exponent:* travel time T = Σℓ_j/g_j ≈ 2^{2n/5}, precision e^{−3E_1} with E_1 ≈ T on the whole square: N·E_1 ≈ 2^{7n/5}. Depth D_j ≈ 2^{3j/5}: 2^{n−j}L_jD_j^{3/2} ≈ 2^{n+2j/5}, largest for j = n: 2^{7n/5}. Norm: ‖F‖² ≤ C2^{1.03n}. So the cost is N^{7/5}, without a logarithm. (Numerical evaluation of the sum for n = 20, 40, 80, 160: cost/N^{7/5} = 98, 116, 117, 117 for G = μ = 1.)

**(3) Stability over long times.** This is the critical point, and it is done correctly. A direct Gronwall estimate would lose a factor for every passage near a saddle. The proof uses the label ϑ (the angle at a) as a coordinate: |∇ϑ| = |∇U_F|e^{2t} by (7.2), ∇ϑ·∇U_F = 0, so along a curve of f the label moves only by ∇ϑ·(∇U_f−∇U_F), at most e^{−3E} per unit of time, for a time ≤ 2E. The hypotheses are met: t ≤ E on Σ_v by Proposition 8.1(a); the curves stay away from the zeros, so the gradients of U_f and U_F differ at most by Cg_{n+1}e^{−1.4E_1}; the curve of f can leave Σ_v only through its end, because the label stays in the interior and U_f increases. In Proposition 8.1 the recursion for β_v closes because Σg_j^{−2} < ∞, and it is not circular (induction on the depth). The angles θ_v are separated by 1.8π2^{−n}, which costs only the summand n in E.

**(4) Probability.** Lemma 10.1: on a disc of radius ϱ the first K = ⌈8eϱ²⌉ coefficients at its centre are prescribed with accuracy ε'/(2√(K+1)), the others are ≤ 2^{k/2}; cost Cϱ² per coefficient, Cϱ⁴ per disc. The tail is right: ϱ^k/√k! ≤ 8^{−k/2} for k ≥ 8eϱ². Different discs use dependent coefficients; Šidák's inequality needs no independence and gives the product. The shift of the Gaussian measure costs exactly ‖F‖² (symmetry of ℬ and cosh ≥ 1). The number of coefficients prescribed with accuracy e^{−3E_1} is of order N. The law of N_z does not depend on z, and F is translated so that 0 lies in the basin of a.

**(5) All N ≥ 1, constants.** For 2^{n−1} ≤ N ≤ 2^n − 1 one uses 2^n − 1 ≤ 2N. The constants are chosen in the order λ_0, C_1; X_1, Y_1; X_2, η_0, C_4; G; μ, and none depends on n: C_2 of Lemma 5.4 and C_3 of (6.2) do not depend on X_1, Y_1, G. C is absolute, not explicit and very large (μ must exceed about 10⁵G).

**(6) Literature.** Section 4.

## 3. Line-by-line notes and numerical tests

*Section 4.* K, K′, (4.1), (4.2), (4.3), (4.4) recomputed: |Im(2rσq̄+6qc̄)| ≤ 34.8|q| sh ch, |q| < 0.0188, 4r−35|q| ≥ 2.94; Q ≥ (16−63·0.0188)sh² ≥ 14.8sh². In (4.3) the start of σ⁺ is right: α = b/(3ν) > 0. Lemma 4.1: λ_0 and C_1 depend only on (4.5) up to height infinity and on Steps 1 and 3; X_1, Y_1 enter only in η_0, X_2, C_4. This order is what Lemma 6.1 needs. The facts on hyperbolic critical points are standard, and the family is compact.

*Section 6.* (6.2): the third term is ≤ C/(g_jℓ_n). After the time ℓ_j/(3g_j) the height is ≤ λ_0/(20g_j). Lemma 6.2: ζ_e = Y_1/g_{j+1}+i(2g_{j+1}−x'/g_{j+1}) with 1.2 ≤ x' ≤ X_2−1. Lemma 6.3: |ω| ≤ π/2 where Re ω < 0; Re ω > −1; the equation in polar coordinates around the zero is smooth. G must be large compared with e^{4X_1}; this is allowed.

*Section 7.* Y_v is continuous on the cube because the exit point tends to that of the separatrix. Signs: λ_v = λ_0 strengthens the right arm, lowers ỹ_v (y'(0) < 0), so Y_v−ỹ_v > 0 there. Claim 2 is a correct double induction; it uses that y_{v_i} is increasing on the interval I_{v_i} and that θ_{v_i} ∈ I_{v_i}, which is the statement for smaller depth. So at λ* no path is modified.

*Section 9.* 3max(E_1,D_j) ≥ 2E_1+D_j; (9.2) follows from T ≥ ℓ_n/g_n ≥ 100g_{n+1}²+n. The norm: the coefficient of k_p is ≤ e^{λ_0n}, the linear measure of the segments in unit discs is bounded.

*Numerical tests* (`code_audit_A/`, own code, evidence only).
- `check_vertex.py`: Proposition 3, (4.2), (4.3) for four values of r; Lemma 4.1 for 40 random cases (perturbations, both sides, |y−ỹ| = 10^{−2}, 10^{−4}, 10^{−7}): no violation; the time grows like 0.0605·log(1/|y−ỹ|), as 1/V_yy = 0.0603 predicts (the proof uses 1/6).
- `check_tree.py`: Lemma 5.4 with random parameters for n ≤ 7: |h| ≤ 0.5(e^{−gx}+e^{−g(p−x)/2}) if (5.1) nearly holds, g_j²|η̂| ≤ 16 in the normalization of the program, both without growth in n; distant edges contribute e^{−0.33μ_j²} (the proof uses e^{−μ_j²/100}); Lemma 5.2 by brute force for n = 7.
- `flow_tree.cpp` (33 digits): the function (5.4) for n = 2, G = 3, μ = 22, with three free parameters and the non-symmetric angles 0.4, 1.9, −1.1. The parameters are found as in Section 7, by ascending curves only; the iteration converges to |Y_v−ỹ_v| < 2·10^{−28}. Then, as an independent test, all separatrices are followed *downwards*: the three lower ones end at the same zero a (distance < 10^{−31}, times 13.7, 20.3, 20.3; two of them pass the first saddle at a distance 1.5·10^{−7}), the three upper ones at three different zeros. *Stability with fixed parameters:* I added a random entire function H with |H| ≤ ε|F| on the crests. For ε = 9·10^{−24} all three connections persist. For ε = 9·10^{−15} the short one persists and the two long ones break; for ε = 9·10^{−9} all break. This agrees with the predicted accuracy e^{−2t}: 10^{−12} for t = 13.7 and 2·10^{−18} for t = 20.3. So the accuracy that the proof asks for is not an artefact.

## 4. Literature and novelty

Searches on 22 December 2026, 04:15–04:25 PT: arXiv, Crossref, zbMATH Open, HAL, DataCite (Zenodo), Hexagon, World Research State (index and list of answers), and the 71 works in OpenAlex that cite the source. No result on the tail of N_z. The preprint of December 2026 on the mean of N_z (Z. He, WRS-P004710, unrefereed) says that no "neighbour-count tail" is asserted.

Credit is given correctly: the single crest with a small slope and the balance between depth and contraction are in Section 9.2 of the source (F = z^n(n!)^{−1/2}exp(zR^{δ−1}−R^δ), δ = 2/5, n = R²), where they give the exponent 8/5 of Theorem 1.5.

**Novelty verdict:** new as far as I can tell: the bound, the branching tree of crests with a zero at each fork, the simultaneous choice of N parameters by the theorem of Poincaré–Miranda, and the stability by labels.

*A remark on an older heuristic.* The openness file mentions a possible lower bound exp(−CN(log N)^{3/2}) from one long basin with about R neighbours along its tentacle. This does not work: along a crest without forks the boundary of the tentacle consists of two gradient curves, so the basin has only two neighbours there; the other basins near the crest lie behind these two. N neighbours need N saddles, hence N forks.

## 5. Remarks on wording (optional)

1. Section 1: say that C is absolute but not explicit and very large, so the older explicit bound exp(−½N² log N − 4N²) keeps its interest for moderate N.
2. Section 9: it may help the reader to say that the bound (9.1) has to hold on the whole set 𝒩_e, also near its fork. A perturbation of size ε|F| at a point of an arm at the distance 4g/3 from the fork has the relative size of about εe^{(8/3)g²} on the stem (10^{13}ε for g = 3.4; a first version of my test failed for this reason). The proof respects this: near a fork the bounds for both edges hold, hence the smaller one.
3. Section 2 above, point (1): the bound also holds for the number of saddles joined to a.
4. Section 14: add the preprint on the mean by name when the sheet cites it.

## 6. Accepted wording for the sheet

The text proposed in Section 16 of `constructor_A.md` is correct. I would add after the display: "(The lower bound holds with an absolute constant C, which is not explicit and very large; for N ≥ 100 one also has the explicit bound exp(−½N² log N − 4N²).)" Head of the sheet: "partial: exp(−CN^{7/5}) ≤ P{N_z ≥ N} ≤ Ce^{−cN} for all N ≥ 1, with absolute constants; the order of decay is open."

## 7. How far Question 12.4 is answered

Partially. With the verified upper bound, −log P{N_z ≥ N} lies between cN−C and CN^{7/5}. Before, the power of N was only known to lie in [1,2]. Missing: a superlinear lower bound for −log P{N_z ≥ N}, or a cheaper construction.
