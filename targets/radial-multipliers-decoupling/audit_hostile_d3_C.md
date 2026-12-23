Curated by Paata Ivanisvili

# Hostile audit C of Theorem D3 (dimension three, arbitrary coefficients; N160, N159(b), N219)

Tuesday 22 December 2026, Pacific time. Start 01:51, first version 02:46, final version: see the last line.
**Object:** `blind_reconstruction_d3_B.md` (final text of 01:47 PT), md5 7311dd90697d40ccb2e10da9361a91d1. Statements: `blind_statements_d3.md`, md5 64910e28f60fc068b04df9f66317703d.
**Black boxes compared:** [cA] = `constructor_A.md`, md5 64e3bca4ab34981274157ca206710435; [cB] = `constructor_B.md`, md5 851b966a31bcd945070a8ca50bdad3d6.
The auditor has not worked on this target before. Not opened: `blind_reconstruction_A.md`, `blind_reconstruction_d3_A.md`, all other `audit_*` files, `AUDIT.md`, `sph_d3_notes.md`, `blind_hints_d3.md`. Code and outputs: `code_audit_d3_C/`.
[La1] = X. Lai, *Radial Fourier multipliers in the plane*, preprint 2612.04146v2; [La2] = X. Lai, *Radial Fourier multipliers on a fixed annulus*, preprint 2612.04130v2; [HNS2] = Heo, Nazarov, Seeger, J. Geom. Anal. 21 (2011), arXiv:1001.2789.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| (a) Sph(p,3) for 1 ≤ p < 4/3, arbitrary h, order of vanishing 3 | **VALID** |
| (b) weak type endpoint for the cone multiplier in ℝ⁴, 1 < p < 4/3 | **VALID** (from (a) and [HNS2, Cor. 1.3]) |
| (c) endpoint local smoothing in ℝ³, 4 < q < ∞ | **VALID** |
| (d) the same for p < 3/2 and q > 3, if (LS)₃ and (RS)₃ hold | **VALID** (the implication; the two estimates were not examined here) |
| Discrete inequality (Theorem 7.2), both smoothings, gain for dense sets | **VALID** |
| Section 2: for d = 3 the L² estimate [cB, Prop. 7.1] is false for general sets | **VALID** |
| (a) fails for p ≥ 3/2 | **VALID** |

I found no gap. All estimates of Sections 2–8 were recomputed; the quoted parts of [cA], [cB] were read with d = 3 and without product structure.
There is **one required fix; it concerns credit only (F1, Section 2)**.

## 2. Fixes

* **F1 (required, credit).** The scheme of Sections 3, 5, 6 and 7 is that of [La1], Sections 9–11, adapted to d = 3. This goes further than "the ideas come from there" (disclosure (3) of the object). Common are: the isometry 𝓡 and the packets g_P[h]; the norms B_n, S_n; the change of variables 𝒱 and (5.3), (5.4); the multipliers 1−ζ_K∗1_Ω with K = H^κ and Lemma 5.1 (corresponds to [La1], Lemma 9.2);
  one block per cell and the factor 1+small in L² ([La1], (9.18)); groups, classes, ladder (6.6) and random grid ([La1], 10.1); the telescoping formula for the amplitudes ([La1], (10.7)); the lists with 20T and T^{1/16} ([La1], 10.3); the scalar products between groups ([La1], 10.5); and Proposition 6.1 as a whole ([La1], Prop. 10.1).
  *New in the object* are Lemma 4.2 (four contacts determine P; it replaces the matching estimate [La1], Prop. 7.1), Lemma 4.3 (it replaces [La1], Prop. 8.2), the deletion of *all* contested cells for *all* packets, and the fact that the scheme works with any exponent q. The object and every sheet must say this.
  For the validity this is good news: according to the sheet N160 the planar proof was checked twice, and I compared the object with Sections 9–11 of [La1]; it omits nothing that is needed there.
* *Optional.* (O1) 6.6: for j = 1 the inequality A₀ ≤ A₁/2 holds because X^{1/4} ≤ ½H₁^{(1−τ)/2}. (O2) 7(d): the masks are constructed separately for each L; only Proposition 6.1 treats all L together. (O3) Section 11: state that [La1] and [La2] claim nothing for d = 3 and general h (I checked both texts).

## 3. The black boxes; hidden use of d ≥ 4 or of the product structure

I read [cB, Sections 4, 5, 6, 8, 9, 11, 12] with d = 3, s = 1, for arbitrary finite separated sets.
* **Section 4.** Prop. 4.1: q₁ = 4, κ = 1/2; exponents (4.3)–(4.6) recomputed (for one cap d/q−s = −1/4; local smoothing exponent 1/q+1/4). Prop. 4.2: q = 3, s = d/q = 1. No structure of the set is used; (S_q) likewise.
* **Section 5.** s ≥ 1 is used once, in (5.9): Σ_H H^{1−s} is a sum of O(log T) ones, and T ≤ CU^Γ, so the loss is U^{δ/8}. This loss is allowed, because these cubes are fixed powers of U. Arbitrary sets.
* **Section 8.** Sets, density, (8.1)–(8.4), "Small λ", step (a), and Theorem 8.2 do not use a structure. The hypothesis "product if d = 3" enters only in step (e), as the object says.
* **Section 9.** The product form is only carried along. With 𝖻 = sup_W|h(·,r)| the blocks (Y∩W)×{r} have density ≥ c2^{2ℓ}.
* **Section 11, 12.** Section 12 needs Prop. 9.1(a) for h(y,ϱ) = 1_{[R/2,4R]}(ϱ)∫κ_r(ϱ)G(y,r)dr, which is not a product; now allowed. For d = 3 the kernel is 2ϱ⁻¹∫χ(ρ)ρe(rρ)sin(2πρϱ)dρ, which confirms the bounds used. Exponents: α = 1−3/q = 3(1/2−1/q)−1/2 = 3/p−2, and 2/p ≥ s.
* **[cA, (2.3), Lemma 2.4]** are quoted correctly (s = 1; the constant is linear in the size of g_l; Z = C_kZ_k covers the derivatives of 𝐛_k and the diameter of Q).
* **[HNS2, Cor. 1.3]**, read at the source: "Let d ≥ 2 and p₁ > 1, and suppose that Hypothesis Sph(p₁,d) holds …", 1 < p < p₁. It is deduced from Theorem 1.1 there, which needs p₁ < 2d/(d+1); the object respects this. Their ψ satisfies the hypothesis of (a). Bourgain–Demeter, Theorem 1.2: as quoted, n = 4, critical exponent 4.

## 4. The object, line by line

**Section 2.** Recomputed: E = |W_n−W_m|²/(2l) is exponential with mean 1, 𝐄 sin(2πρE) = 2πρ/(1+4π²ρ²); so 𝐄‖ΣF_{P_n}‖₂² ≥ cr₀²N log N. Density ≤ 2h+1 ≤ 3h. The hypotheses (7.1), (7.2) of [cB] hold with bounded constants. Correct; so step (e) of [cB, Prop. 8.1] cannot be saved without changing the summands.

**Lemma 3.1.** (1+|·|)^{−4} is integrable in ℝ³; ≤ Cr caps of size r^{−1/2}, ≤ Cr/A² in case (b); A ≤ √r is needed and holds in all applications. Correct.

**Lemma 3.2.** Phase (r′−r)|ξ|−⟨y−y′,ξ⟩; |∇Φ|² = (b−𝖽)²+b𝖽|ω−ω_*|²; in the chart the phase is exactly ρ(Δ+|α|²/2). For two packets of the same half-wave only the inner tangency Δ = 0 matters. (a), (b), (c) correct; the derivatives of the amplitudes are bounded because √r′ ≤ √(2𝖽).

**Lemma 4.1.** Area σ³/4 (circumradius ≤ 1), height ≥ σ²/4, |det| = 2·area·height ≥ σ⁵/8. Correct.

**Lemma 4.2.** Correct; this is the new main point. *Step 1:* |v^θ|²/|v| ≤ 3H^{6κ+4γ}, |ω(P,P′)−θ| ≤ H^{−1/2+0.001}; a partner P′ serves ≤ CH^{0.002} directions, so a point with H^{−0.01}A² contested directions has ≥ H^{0.987} *different* partners. *Step 2:* partners are removed through the injective map P′ ↦ θ(P′), so caps and circles contain ≤ Cσ A² ≪ n₀ of them.
*Step 3:* π_{ω_i}(z) = 𝗊(z)/(2t_i)+O(H^{0.0024}) for four spread directions gives z = ξz₁+ε with the *same* scalar ξ = 𝗊(z)/H; inserting this in 𝗊 leaves |z| ≤ 2H^{0.103} or ξ = H/𝗊(z₁)+O(H^{0.206}). Degenerate cases: ξ bounded, |𝗊(z₁)| small (excluded by |ξ| ≤ 4H), nearly concyclic or clustered directions (excluded by the spread, at the price σ^{−5} = H^{0.1}). *Step 4:* n₀⁴ ≤ CN³H^{0.33}, that is H^{3.948} ≤ H^{3.34}: contradiction with a large margin.
The point where this must be compared with known examples: common partners of *three* contacts may fill a curve (circle and hyperbola); with four in general position this is impossible.

**Lemma 4.3.** Correct. A null hyperplane occurs with ≤ C directions; poor ones are trivial; if there were ≥ A²H^{−0.001} rich directions, Hölder's inequality for fourfold intersections and Lemma 4.1(b) give #𝒳 ≤ CH^{0.21}. Nothing is assumed on the list, and the bound is linear in its length.

**Lemma 5.1.** (5.1)–(5.6) recomputed and tested numerically. (i): the error is controlled by ‖h‖_∞ and by the power μ = (N_*+4)/J of the high Sobolev norm; (ii): two factors e(±q), hence H^{2τJ}; (iii)–(v): tails K^{−2J}, 2κJ ≥ 2·10⁵. Correct.

**Lemma 5.2.** Correct. On an uncontested tile all points of all blocks but one are farther than K² away; on a contested tile 𝖼_θ is negligible. So the kept part is ≤ Σ_β‖𝒱G_β‖² = Σ_β‖G_β‖² with constant exactly 1, by the isometry; no almost orthogonality with a constant C is used. The remainder is ≤ H^{−50}(Σr²)^{1/2}.

**Lemma 5.3.** If u_{P,θ} is near a deleted tile, then 100𝔮 contains a point of a block different from that of P (even if the tile is contested by two other blocks). Correct.

**Proposition 6.1.** Correct; details in Section 5 below.

**Section 7.** The sets, U, E, k, the scales and L₀ are chosen in the right order; (6.1) is (8.1). Translation by x_* is an isometry of S×ℝ. (7.3): r_P/(2L) < 1 is put into the coefficient. (e), (f), (g) recomputed; the number of parts is k+2. Theorem 8.2 of [cB] uses only the level set bound and (8.3). Correct.

**Section 8.** 8.2: Σ_{k≤0}2^{3k−3k/p′} = Σ2^{3k/p} converges, so order 3 is enough; absolute convergence for p < 5/3; Fatou. 8.3, 8.4: see Section 3. Correct.

**Necessity.** k(r) = r^{−2}e(ρ₀r), 1 ≤ r ≤ R: the multiplier is ≥ c log R at |ξ| = ρ₀, the L^p norm is ≤ C(log R)^{2/3} for p = 3/2 and bounded for p > 3/2. Correct.

## 5. The points named in the task

1. *Deletion costs only 1+H^{−1}; tails.* See Lemma 5.2. The same operator 𝒟_Q acts on all packets of the cube, which is what makes the phase-space components comparable.
2. *Unbounded number of scales.* Three products occur. (i) L²: Π(1+H_j^{−1}) ≤ 2. (ii) High Sobolev norm: C′^jΠH_l^{2τJ} ≤ H_j^{0.05} by ΣlogH_l ≤ (2/γ)logH_j; it enters only with the power μ. (iii) Low derivatives: in h^{(j)} = hΠm_l+Σe_lΠm_{l′} at most |α| factors are differentiated, the others lie in [0,1], and ΣA_l ≤ 2A_j; so B_{N_*}(A_j,h^{(j)}) ≤ C uniformly. All three are right.
3. *Random grid.* All sides are powers of two that divide Λ₀, so the offset is uniform for each side; the union over i ≤ k and all levels is ≤ 16kX₁^{−γ}. x_* and the sets 𝒮_L′ are fixed before the masks and amplitudes. The levels j ≤ m−1 that are needed for the distances of the blocks at level j+1 are covered.
4. *L¹ cost of all deletions.* Level j: relative cost H_j^{−κ/2}+H_j^{−1/100}, summable. Top level: factor T^{2τ} for unequal radii. Lists: P′ lies in ≤ C(r′/T)² lists of a group, each costs T²T^{−1/2000}; the sum over the groups converges because the T are different powers of two. Total ≤ U^{−1}M, which is what (7.1) allows.
5. *Prop. 6.1 as substitute for [cB, Prop. 7.1].* The conclusion is weaker (an L¹ error and removed points), and Section 7 uses exactly this. (6.4) has the local sums at scale X_i for each L separately, as (5.2) of [cB] provides them.
6. *Parameters.* Checked independently in exact arithmetic (`exponents_C.py`, 38 inequalities). `params.py` and `geometry.py` of the object reproduce.
7. *Levels, densities, small λ.* For λ < (2u)^{1/p♯} only the covering by shells is used. For λ ≥ (2u)^{1/p♯} one has 2u ≤ U, as (6.1) and 6.4 need.
8. *Large spheres.* Only the amplitude of the smaller packet is removed; if |Δ| ≤ T^{1/20}, then P′ is in the list of the cube of P, and every direction that sees the contact zone |α| ≤ 2T is marked by this very pair. Outer tangency (Δ = −2r) and 𝖽 far from r′ are covered by Lemma 3.2(b), (a). Pairs in different classes: Cauchy–Schwarz with a constant number of classes.
9. *(d).* The exponent q enters only through (L_q), (S_q), ς and p♯. For q = 3: ς = 1, p♯ = 3/2, p♯′ = 3.

## 6. Attempts to refute; numerics (evidence only)

* Scaling tests: spheres through a point (needs p ≤ 5/3), parameters in a null hyperplane (p ≤ 5/3), box with a plane wave (p ≤ 3/2, attained when H ~ r₀), dense boxes against the gain u₀^{−ϰ}, focusing waves for (c). No conflict.
* `deletion_C.txt`: the phase-space operator in the plane (same algebra), random walk along a light ray, 208 packets in 4 blocks. Isometry correct to 10^{−8}; squared norm per packet 4.14 without deletion, 2.29 for the sum over blocks, 0.37 after deletion; the cross terms between the blocks are 80 percent of the block sum before the deletion and 9·10^{−6} after it.
* `counting_C.txt`: |det|/σ⁵ ≥ 0.50; 220 quadruples with 87725 common approximate contacts found by a search, all near the two predicted points (H = 4000, contact tolerance 3: distance ≤ 97 if |det| ≥ 1, ≤ 298 in all cases); share of contested directions for structured sets (H = 64, 256, 1024) decreasing about like H^{−1/2} or faster.
* `kernel_C.txt`: scalar product of a small and a very large sphere at tangency 0.5r; 6·10^{−4}r, 5·10^{−8}r, 6·10^{−12}r after removal of |α| ≤ 2, 4, 6.

## 7. Literature

Checked on 22 December 2026, 02:00–02:52 PT: arXiv (9 queries, entries since January 2025), works citing Heo–Nazarov–Seeger 2011 since 2024 (19), DataCite (8 queries, since June 2026), the server of [La1], [La2], three web searches; [La1] and [La2] were searched for statements on d = 3. (Refused: Zenodo's own search and the list of works citing [HNS2].) No text from this repository appeared.
Nothing for d = 3 and general h, for the weak type endpoint in ℝ⁴ or for the endpoint of local smoothing in ℝ³ was found. [La1] treats d = 2 with arbitrary coefficients, [La2] treats d ≥ 3 with product coefficients; neither says anything about D3. Gan–He–Li–Wu, arXiv:2502.05973, Remark 1.4, call the endpoint open for dimensions 2 and 3.
**Verdict: (a)–(c) new as far as I can tell; the method is that of [La1] with new counting lemmas (F1).**
*Independence.* The author of the object states that he had proved (a)–(c) before (`blind_reconstruction_A.md`, not read by me). So the object is not a blind discovery; its proof is complete and stands by itself.

## 8. Accepted wording for the sheets

**N160.** "Let d = 3 and let ψ be a radial Schwartz function on ℝ³ with ∂^γψ̂(0) = 0 for |γ| < 3. The inequality of Hypothesis Sph(p,3) holds for all measurable h if 1 ≤ p < 4/3; the only deep input is ℓ² decoupling for the cone. If the critical local smoothing estimate and the reverse square function estimate for the cone in ℝ³⁺¹ (exponent 3) hold, it is true for 1 ≤ p < 3/2, which is the whole range. So Sph(p,d) holds for every d ≥ 2 exactly for 1 ≤ p < 2d/(d+1): for d = 2 by [La1], for d ≥ 3 and p ≥ 2(d+1)/(d+3) on the basis of these two manuscripts."
*Idea:* "For d = 3 the L² estimate for distant parameters is false (logarithmic loss for a random walk along a light ray). As in Lai's work on the plane, one first removes from each packet the directions in which it meets packets of other cubes or a much larger sphere. On what is left the packets of different cubes are orthogonal up to a factor 1+H^{−1}, for infinitely many scales H. New is the proof that few directions are lost: if many packets lost a proportion H^{−1/100} of their directions, many quadruples of parameters would have nearly light-like differences to many common parameters; but four such differences in general position determine the parameter up to two small balls."
**N159(b).** "d = 3: true for 1 < p < 4/3 (decoupling and [HNS2, Cor. 1.3]); for 4/3 ≤ p < 3/2 on the basis of the two manuscripts."
**N219.** "d = 3: true for q > 4 (decoupling); for 3 < q ≤ 4 on the basis of the two manuscripts; also with Σ_k|P_ke^{it√(−Δ)}f| on the left."
*Not accepted:* "solved" without naming the two manuscripts for the upper part of the range; the method without credit to [La1].

## 9. Not checked

(LS)₃ and (RS)₃; the proofs in [HNS2] beyond the statements used; the parts of [cA], [cB] on N157 and N159(a); the numerical tables in Section 9 of the object.

**End.** Final version 03:02 PT, Tuesday 22 December 2026.
