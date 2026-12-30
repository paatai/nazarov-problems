Curated by Paata Ivanisvili

# N162, Theorem 12 (negative answer for uniformly perfect plane sets): hostile audit 1

Target: `n162_U_audit_version.md`, md5 17bed3ac62c782bebee8254feac3065b. Started: Wednesday 30 December 2026, 08:57 PT. No blind report and no other audit of this text was opened.

STATUS: FINAL, 09:23 PT, 30 December 2026. **Theorem 12: VALID.** No fatal error, nothing that must be repaired; six cosmetic changes (Section 9).

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Lemmas 1 to 4 (layers with a corridor) | VALID |
| Lemmas 5 to 7 (sites, levels, polynomial w, potential of the leaves) | VALID |
| Section 4 (the greedy process, Proposition 8) | VALID |
| Lemma 9, Proposition 10 (harmonic measure, degree n, finite version) | VALID |
| Lemmas 11, 13 and Section 7 (limit set; **Theorem 12**) | VALID |

## 2. Lemmas 1 to 4 (point 4 of the task)

| Step | What I checked | Result |
|---|---|---|
| Lemma 1 | discs disjoint; h = V−log\|z−c_1\| harmonic in B(c_1,3d/4), no other disc meets it; H(z_1) = log 3, H(c_1) ≥ log(3a/4)−V_0; Harnack at one third of the radius: factor (1+1/3)/(1−1/3) = 2 | correct, a/12 |
| Lemma 2 | \|(1+τ)c−c'\|² = τ²+(1+τ)\|c−c'\|²; so \|v((1+τ)c)\| ≥ τa/d; two cases D ≤ 2t, D > 2t; all discs of the chains lie in {\|z\| ≥ 1+d/4}, where U ≥ 0 | correct; c_3 does not depend on R, d, p |
| Lemma 3 | (a), (b) by T_p; g increasing on (0,π/2), g/sin decreasing, quotient of neighbours ≤ sin(3π/2p)/sin(π/2p) ≤ 3; far pairs with π−Δ ≥ π/p | correct |
| Lemma 4, (1.1) | P'(c_1) = u_S(c_1)v_S'(c_1), so max_R\|u_S\| ≥ b^{p−1}/a, and \|v_S(Xω)\| ≥ (a/12)P_0^{c_3}: **a cancels**, this is the reason why the bound holds for every S; b^p ≥ 1−pα²/8 ≥ 1/2 | correct, uniform in p and S |
| (1.2) | \|v_S(c)\| ≥ a/12 for c ∈ S, because \|c−c'\| ≥ d_{c'} | correct |
| Corridor | cos(t_r/2) < b, so all nodes have \|arg\| > α; the only loss is the factor b^{p−1}, so α = 2p^{−1/2} is the widest corridor (up to constants) that costs O(1) | correct |

*Own test* (`check_lemma4.py`): (b), (c) exact for p = 8 to 1024. Smallest value of log(max_R\|u_S\|·min_ω\|v_S(Xω)\|) over many sets S with a local search, for P_0 = 2, 4, 8, 16, 32: 0.20, 0.89, 1.59, 2.28, 2.97 for p = 64 and the same for p = 128. The worst set found is "all but one point in the middle", with the value log P_0 + (p−1)log b ≈ log P_0 − 1/2. So P_0(g) ≈ 2e^g is realistic, and there is no dependence on p.

Small points: P_0 ≤ p is needed in (1.1) (true, P_0/p ≤ 1/8 later); R ≠ ∅ since S ≠ Λ.

## 3. Lemmas 5 to 7: levels, the polynomial w, the potential of the leaves (points 3 and 5)

| Step | What I checked | Result |
|---|---|---|
| Lemma 5(a), later layers | β_{I_c}−Π(c)−y = −2k+log\|v_S(c)\|+max log\|u_S\|+Σ_{λ<λ''<λ'}log\|P_{λ''}(c)\| ≥ (g−2)k by (1.1), also for the partly visited layer λ | correct; (g−3)k ≥ g/2−1 for g ≥ 10 |
| (a), visited main clusters | lower bound 2(λ−μ)−C(p) from (1.2) and \|P_{λ''}(c)\| ≤ (1+X^{μ−λ''})^p; the second node gives log(\|c\|/3s_I) ≥ G; so G ≥ C(p)+g is enough | correct; C(p) does not contain G or M |
| (a), all others | by the definition of β_I as a maximum over **all** states; centre: Π(0) = 0 | correct |
| (b), (c) | increments of M_q per layer: ≥ g−2 below λ(I), −2 above; Σ_{i≤k}p(i log X ± log 2); third claim: \|P(q')\|/\|P(q)\| ≤ ((X^{i+e}+1)/(X^i−1))^p | correct, constants without M |
| (3.1), Lemma 6 | Fourier coefficients of a non-negative function; moments of μ_I on the circle of radius s_I/2; one node per arc of equal mass, variation of log\|z−ξ\| there ≤ 2 log 5 < 4π | correct; error CM·CM = CM² |
| prescribed values | on \|ζ\| = Λ_1/32, Λ_1/16: \|Q\| ≥ e^{M⁴/2}, \|h_I\| ≤ e^{CM²}; so 𝒦 ≤ e^{−M³}, and w = (1+𝒦)Q−h_I inside Γ_I. A change of β_I by CM² only moves the circle \|Ξ_I\| = 1 by a relative amount CM²/D_I ≤ CM^{−2} | correct; **this is why M⁴ zeros per cluster are enough** |
| (3.4), number of zeros | log(Ξ_I/ζ) is single-valued with derivative ≤ C_aε_1; no zeros for \|ζ\| ≤ 3/4 (there \|Q\| ≤ e^{−M⁴/5} < \|h_I\|) and outside; so exactly D_I per cluster, ΣD_I = N = deg w | correct |
| (3.5) | layers < min(λ,λ(I)) cancel; the rest term by term; centre by C_1(p) | correct |
| Lemma 7, same cluster | radial shift: derivative (r−Re v)/\|r−v\|² = O(1+D_I/\|l−l_i\|²), times θ/D_I, summed: O(θ) | correct; no factor log D_I, because the leaves are **radial** |
| other clusters | differences ≤ C_aθs_{I'}s_I/\|c_I−c_{I'}\|²; tree Σ2^i64^{−i}; other trees C(p)4^{−G}, geometric in the layers | correct, for all choices of x_i' ∈ E_i and y_c |
| τ_I | contributions of layers outside both clusters differ by C(p)4^{−G}X^{−(…)}; layers between: C(p)4^{−G} each; so \|τ_I−τ_{I'}\| ≤ C_a+\|λ(I)−λ(I')\|/4. τ_I itself may be of size M, only differences are used | correct |
| (2.0) for outer clusters | used in Lemma 7 only (sum of f_{I'}(c_I) and of the differences); with G' large it holds in Lemma 13: ≤ C_aε_0+C(Z,p)4^{−G'} | correct |

## 4. Own simulation of the whole construction (`wave.cpp`)

I built K as in Section 3 (without trees; level κ = 1 per layer instead of 2; Q = K_0∏(z−c_J)^{D_J}, leaves from Q = h_I) and ran the **true** Leja process on all leaves (5 points per leaf), with p = 8, P_0 = 6 or 8.
- M = 4, P_0 = 8, N = 18425 leaves, x_0 in the centre, in the outermost layer, in layer 1, or random: in all four runs every leaf of the layers ≤ λ+1 has its node before the second visits in layer λ; the 32 second visits come exactly one per main cluster, layer after layer; none in the centre.
- log(max\|w_n\|/\|w_n'(x_k)\|) for the nodes of the centre: −5.26 to −4.84, prediction of the text's formula −4.96. Without the trivial term log(s_0/D_0): 4.02, 4.99, 7.06 for M = 2, 3, 5 (P_0 = 6): **exactly +1 per layer**, as planned.
- When D_I is small, some leaves of the outer layers are still free at the first second visit (2, 26, 88 in the layers 2, 3, 4 for M = 5); this is the picture of Step 5.

- *Stress cases:* p = 16, P_0 = 10, M = 4, κ = 1.4 (48774 leaves, 64 second visits) and p = 32, P_0 = 12, M = 3, κ = 1.5 (33877 leaves, 96 second visits), D_I ≥ 50 only: again exactly the planned order; found −2.65 to −2.22 and −2.01 to −1.60, predicted −2.20 and −1.60.
- *Negative control:* p = 8, P_0 = 6, where Lemma 4 gives g ≈ 1.3. With κ = 1.3 the order holds, with κ = 2.5 it breaks at the 6th second visit, with κ = 4 at the 2nd. So the condition "gain larger than the fall of the level" is what decides, as in the text.
- `check_lemma5.py` (trees, centre, two outer points, hostile and random S; κ = 2): margin in Lemma 5(a) ≥ 0 with g = log P_0−1/2; max Υ/(1+|k|)² = 20.16 for M = 4, 8, 16 (p = 16) and 29.59 (p = 32): no dependence on M.

The simulation is outside the range of the constants of the proof (small g, no trees), so it is evidence for the mechanism, not a proof.

## 5. Section 4 of the text: the greedy process (points 1 and 2)

| Step | What I checked | Result |
|---|---|---|
| set-up | −log\|w_t\| = F−u+const with x_i' = x_i for free leaves; v = u+y_t superharmonic, poles exactly at the free x_i; (4.1) from the induction hypothesis (nothing is assumed for λ = 0, S = ∅) | correct |
| (4.2), (4.3), (4.4) | (4.2) and (4.3) need the two-sided (a): used only for I ≠ I_c, c ∈ 𝒱 (such clusters have no free leaves by (4.1)); (4.4) needs only the lower bound, so (b) is enough for I* = I_c. C_a does not contain θ | correct |
| Step 1 | V−log\|z−x_{i_1}\| is harmonic in B(x_{i_1},2.5δ_I), value log 2.5 at z_1, ≥ log 2.5−C_a−V_0 at the centre; Harnack (radius ratio 1/2.5) | correct; then log(1/θ) > C_a+C_a' gives (4.6), also for I* = I_c |
| Step 2 | visited leaf: h ≥ c_aA by Harnack; free leaf: h−log\|z−x_i\|+log 2.5δ_I ≥ 0; hitting probability of the curve \|Ξ_I\| = 1 depends on ε_0 only; stopped process stays in 𝒢 | correct |
| Step 3 | maximum of v on ∂B(x_i,δ_I) (i free) or on \|z\| = ϱ_μ; chain from one tree cluster of layer μ+1 to \|z\| = ϱ_μ; for μ = M−1 a cluster of layer M−1 and H = a_M; a_M ≤ b_M starts the recursion | correct, see 5.1 |
| Step 4 | circular means of the **sub**harmonic h increase with the radius, so no chain over k* layers is needed; quadratic (Υ ≥ ck²) against linear (4.9) | correct; k_0 = k_0(p,G,𝓘_out) |
| Step 5 | a free leaf in I_1 pulls the mean of v on \|z−x_i\| = R_{I_1}/2 down to y+τ_*+C(k_1)−log D_{I_1}; H−v(z_b) ≤ C(k_1) | correct, see 5.2; M_1 does not depend on λ, S, t or the sequence |
| Step 6 | gradient estimate; C(3+k_1)²X^{−(k_1−k_0)} ≤ 1, where C is the constant of (4.8) and does not contain k_1; log(1/θ) cancels in (4.10) | correct |

**5.1. Constants in the growth estimate (own derivation).** Let q ∈ (0,1) be the Harnack constant for one layer. It belongs to a finite configuration (two layers with their trees, and the central or the outer clusters at the ends), which is the same for all λ after scaling by X^λ; so q = q(p,G,𝓘_out). Steps 1 to 3 give a_M ≤ b_M and a_μ ≤ max(b_μ, (1−q)a_{μ+1}+q b_{μ+1}+1). Unrolled:
 a_μ ≤ 1/q + max_{J≥0} { Σ_{j<J} q(1−q)^j b_{μ+1+j} + (1−q)^J b_{μ+J} }.
The weights have sum 1 and decay geometrically, while b_{μ+j} ≤ y+τ_*+C(2+μ+j−λ)². So a_μ ≤ y+τ_*+C'(2+μ−λ)² with C' = C'(q,C), for **every** M; the top level enters with weight (1−q)^{M−μ}CM². This is the point where a hidden M could have come in; it does not.

**5.2. The first phase (point 2).** Steps 1 to 5 never use that the number of free leaves is small, nor the order of the first visits, nor x_0. If at any time t a node falls into a leaf that already has one, (4.6) gives v ≥ y+τ_*−C at a point at distance R/2 from I*. If a leaf of a layer ≤ λ+k_1 were still free, then log D ≥ 4 log M would push v down by c(k_1)·4 log M at the same point. This includes: x_0 anywhere, the central cluster (λ(I) = −1, chain through |z| = ϱ_{−1}), tree clusters (they are treated like all I ≠ I_c), and the outer clusters (λ = M; free leaves there are allowed until λ+k_1 ≥ M). So an early second visit is excluded.

**5.3. Order of the constants.** ε_0 (Section 3 and all C_a) → θ (log(1/θ) > 2C_a) → g (> C_a(θ), (4.10)) → P_0(g) → p (√p ≥ 4AC_aP_0) → G (≥ C(p)+g, C(p)4^{−G} ≤ 1/8) → η_1 = 1/(100p), G', 𝓘_out → q, C → k_0 → k_1 → M. I found no backward dependence: G is not influenced by 𝓘_out, because the outer clusters enter (3.5) and Lemma 7 only through s_I ≤ 1/(100p) and (2.0).

## 6. Sections 5 to 7 of the text (points 6 and 7)

| Step | What I checked | Result |
|---|---|---|
| Lemma 9 | the sector \|arg z\| < α/2 is free of 𝒟: main sites have \|arg\| > α, trees move them by ≤ 1/(70p) ≪ p^{−1/2}; strip of width α in log z, length M log X+C; one Harnack chain per layer from the corridor to every cluster | correct: −log min ω_I ≤ (π/2)P_0M/√p + C(p,G,𝓘_out). Small fix: use the sector up to \|z\| < 1.95 (F1) |
| own test | `check_lemma9.py`, discs of radius 0.02d(c), P_0 = 4: cost per layer 0.66, 0.50, 0.35 for p = 16, 64, 256 (bound 1.57, 0.79, 0.39); for full rings 0.91, 0.95, 0.96 | the corridor does what is claimed |
| Proposition 10 | n = N+pM−1 for **every** Leja sequence; u = 0 at the end; D_{I_0} ≤ 2N ≤ e^{M/4}, s_{I_0} ≥ e^{−M/8−C}, τ-difference ≤ M/4+C_a: 2M−M/4−3M/8−C ≥ M | correct; exponent M/log n ≥ √p/(2C_aP_0) for large M |
| Lemma 11 | quotients of successive distances: 7/(0.9θ), 1/ε_0, 8, about 1300 (tree to neighbours), 6π along the layer, X ≤ 2 between layers | correct, κ_a depends on ε_0, θ only, **not** on p, G, M |
| Lemma 13, hypotheses | \|c_I\| ≥ 2.5−, s_I ≤ 1/(100p), (2.1), (2.0) for G' ≥ G'(Z,p); 𝓘_out is fixed before M → ∞; all constants of Section 4 may depend on it | correct |
| (ii) | scaling changes \|w_n'\|/‖w_n‖ by ϱ^{−1} only, absorbed by M | correct, for every Leja sequence and one n |
| (iii) | r ≥ η: distances 4ϱ, r−8ϱ, 4ϱ; 16ϱ ≤ ηκ'r; r ≤ η: chain through the hole {ϱ < \|z\| < 2.5ϱ} (quotient ≤ 3), then along an arc of K' in steps ≤ 3η_1 | correct; the constant below the scale η is κ_a, whatever κ' is |
| (7.1) | compactness: x_{t,ν} → x_t for t ≤ n_j, maxima over K̃_ν converge; so the limit is a beginning of a Leja sequence of K^{(j)}; strict gain of the factor 2 | correct; covers every Leja sequence of every set near K^{(j)}, so also of K |
| limit | d_H(K,K^{(j)}) ≤ (4/3)η_{j+1} ≤ 2η_{j+1}; κ ≥ min(κ_a,κ^{(0)})∏(1−η_i); limit of the points z_j' | correct |
| Λ_n | \|w_n(x_n)\| = ‖w_n‖ and \|x_n−x_k\| ≤ diam K | correct |

## 7. Consistency with the proved positive results (point 8)

1. *Line, C^{1,α} arcs, segments.* The exponent of K_{p,M} is ≥ c√p; the positive theorems have constants that depend on the set of arcs, here M layers with p clusters each. No conflict; K itself lies on no finite union of arcs.
2. *Uniformly perfect and uniformly disconnected sets.* The layers are chains of p sites with steps ~1/p, the clusters are chains of D_I → ∞ leaves. So the constant of uniform disconnectedness of K_{p,M} tends to 0, and K is not uniformly disconnected. If this constant is fixed, p stays bounded and so does the exponent c√p. This fits together.
3. *exp(C log⁴n).* Here log(‖w_n‖/|w_n'(x_k)|) ≈ c√p·log n along a sparse sequence; no conflict.
4. *The norm theorem of the sheet*, 0 ≤ log‖w_t‖−t log cap K ≤ C log²t with C depending only on the Hölder data and the capacity (so C is absolute for the K_{p,M}). **This looks like a contradiction:** the left side is ∫h_t dμ, h_t = log‖w_t‖−log|w_t|, and when all leaves are filled once it is about ∫β dμ ≈ P_0M²/2, while log²t ≈ (C_aP_0M)²/p is much smaller for large p. *Solution:* this state never occurs. The greedy process leaves m_I ≈ D_I e^{v−β_I} leaves of the outer clusters free, as long as the inner layers get their second nodes, and these free leaves lower ∫h_t dμ to ∫log(D_I/m_I)dμ+O(1) = O(log t). The text allows this (free leaves for λ(I) > λ+k_1). In the simulation the mean of β is 10.7, 23.5, 31.9 for M = 3, 4, 5, but the largest value of ∫h_t dμ over all t is 10.2, 11.2, 11.7, about log t. No contradiction.
5. *Arbitrary fields* (hostile audit of B5, Theorem 3): loss at most exp(Cm^{1/2} log m) for m nodes; here the loss 2M belongs to m = pM second nodes. No conflict.

## 8. The points that decide the validity (own derivation)

**8.1. Gain against cost of one layer.** Normalise |c| = 1 on a layer. At the centre ∏|0−c| = 1: the layer changes nothing there. Take the worst state, S = Λ∖{c}: all nodes but one are placed. The free site c has the factor |u_S(c)| = |P'(c)| = b^{p−1}/d_c. The next layer has, compared with its value after the whole layer, still to gain the factor |Xω−c| ≥ P_0/p. The product is ≥ (b^{p−1}/d_c)(P_0/p) ≥ b^{p−1}P_0, since d_c ≤ 1/p. So even then the next layer lies log P_0−O(1) above the current level, and the level may fall by 2 per layer. The only loss is b^{p−1}; the requirement b^p ≥ 1/2 allows α = 2p^{−1/2}. The cost in log(1/ω) is π·log X/α ≤ (π/2)P_0p^{−1/2} per layer. So gain/cost ≥ c√p/P_0 with an absolute P_0: this is the whole theorem. Both sides are confirmed numerically (Sections 2, 4, 6).

**8.2. Why the levels can be prescribed for free.** The cluster I has D_I ≥ M⁴ leaves on a circle. Changing its level β_I by CM² means changing the radius by the factor 1+O(M²/D_I). This changes neither the harmonic measure nor the potential elsewhere (the charge D_I stays). So a compact set can carry an arbitrary "external field" of size CM² for the price N ≥ M⁴/min ω_I. This is the new idea; the known limit "arbitrary field ⇒ loss" (B5, Theorem 2) becomes a statement about Leja sequences.

**8.3. Growth estimate and first phase:** see 5.1 and 5.2.

## 9. Issues

**Fatal:** none. **To be fixed:** none. **Cosmetic** (complete texts):
- **F1 (Lemma 9).** Replace "{|arg z| < α/2, r_{−1}/2 < |z| < 2} contains no point of 𝒟" by "{|arg z| < α/2, r_{−1}/2 < |z| < 1.95} contains no point of 𝒟 (outer clusters lie in |z| ≥ 2−1/(100p))".
- **F2 (headline of Section 4).** The bound N ≤ e^{M/4} is not used in the proof of Proposition 8, only in Proposition 10. Replace the headline by "[PROVED]".
- **F3 (Harnack chains, beginning of Section 4).** Add: "C_j depends only on p, G, ε_0, 𝓘_out and j: after scaling by X^{−μ} there is one configuration for all μ far from both ends, and for each j finitely many near the centre and near the outer clusters."
- **F4 (Step 3).** Add: "𝒢 is closed, and v → −∞ at ∞ because σ ≠ ∅, so the supremum is attained."
- **F5 (Lemma 4).** Add the hypothesis p ≥ P_0.
- **F6 (Construction in Section 7).** Add: "and so small that points of different arcs of K^{(j)} have a distance > 5η_{j+1}. Then K is totally disconnected." (True, since the arcs of K^{(j)} have diameters → 0; it says for which sets the question remains open.)

## 10. The question of the sheet; novelty; not checked

(1) **Does it answer the question?** The source (Andrievskii–Nazarov, after Theorem 1) only says that the extension to complex sets is unclear and that a substitute for the Key Lemma is not known. The sheet states this as two problems. *First part* (regular K ⊂ ℂ: subexponential growth for Leja and τ-Leja sequences): yes, Totik's theorem (positive capacity, all τ ∈ (0,1]). *Second part* (uniformly perfect K ⊂ ℂ: polynomial growth, e.g. Λ_n ≤ Cn[diam K·e^{nG(δ)}/δ]^C): **no**, by Theorem 12, for Leja sequences and therefore also for the class of τ-Leja sequences for every τ; with δ = n^{−1/β} the proposed inequality would give polynomial growth, so it is false for every C = C(K). A Key Lemma with a power of D/Δ cannot hold for the Leja points of all uniformly perfect plane sets. So the question as it is restated in the sheet is answered: first part positive, second part negative.
**What stays open:** (a) the true maximal growth for uniformly perfect plane sets, between "faster than every power along a sequence n_j" and exp(C log⁴n); the text gives no rate, and the order of the constants suggests only an extremely slow gain over powers; (b) polynomial growth for natural classes: connected K, Jordan curves, quasicircles, closed Jordan domains beyond the piecewise smooth case (K of Theorem 12 is totally disconnected); (c) a geometric condition that is equivalent to polynomial growth; (d) growth for *all* n instead of infinitely many n. The positive results of the sheet are not touched.

(2) **Novelty.** Search of 30 December 2026: Taylor–Totik (2010) and Totik (J. Approx. Theory 287 (2023), 105863): subexponential, no rate; Andrievskii–Nazarov (arXiv 2111.04607) and Pouchol (arXiv 2607.01836, July 2026): polynomial bounds on the line, and Pouchol says that complex sets need new ideas. Goncharov has a sequence of Chebyshev points with non-polynomial Lebesgue constants, but it is not a Leja sequence. I found no example of a Leja sequence with superpolynomial Lebesgue constants. Theorem 12 seems to be new.

(3) **Not checked:** the working file and its programs (not opened), the numerical test of the constructor, the positive results of the sheet themselves (only used for comparison), Totik's proof (only the statement).
