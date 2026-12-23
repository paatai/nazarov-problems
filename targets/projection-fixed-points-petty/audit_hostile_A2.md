Curated by Paata Ivanisvili

# Hostile audit A2 of `constructor_A2.md` (N108, d = 3: solutions near all prisms, parallelepipeds included)

22 December 2026. FINAL, 10:46 PT (work from 10:09 PT). Audited file: md5 a6840e797ab2e42f4f05b40ed6965c6c. No `blind_*` file was opened.

## Verdicts

| Claim | Verdict |
|---|---|
| Lemma 1 (8\|K\|h_K−h_{Π²K} and 8\|K\|²−\|ΠK\| = (64/9)W) | **VALID** |
| Lemma 2 (Ẇ = (9/32)θ\|K\|˙ at a solution that is not a prism) and (1.4) | **VALID** |
| Theorem A for bases that are not parallelograms (Section 3, new proof) | **VALID** |
| Theorem A for parallelepipeds (Sections 4–9) | **VALID** |
| Theorem B and the corollary (Section 10) | **VALID** |

I found no error. Required are only two changes of wording (Section 4).

*Independence.* I audited the first report (`audit_hostile_A.md`) and recorded it; the method here is different, and no step of that report is used.

## 1. Line by line

- **Lemma 1.** S_K is 4 times the image of N² under (v₅,v₆) ↦ v₅×v₆; ⅓·(16/3)·4 = 64/9. Consistent with N → (1+t)N and N → AN, and checked numerically.
- **Is the first variation legal?** Yes. K_t is a zonoid for small |t| of both signs, for every bounded Borel field ξ with ξ(λv) = λξ(v) and bounded even ρ; continuity of ξ is not needed. The three functionals |K_t|, V(K_t,K_t,K), |ΠK_t| are integrals of |polynomial in t| with a Lipschitz bound, so they are differentiable at t = 0 as soon as the determinants vanish only on null sets. This is where (Q2) enters: N = S_{ΠK}/(2c) vanishes on great circles, hence has no atoms, and the triple and the sixfold determinants are ≠ 0 almost everywhere. Without (Q2) only one-sided derivatives would exist and Lemma 2 would fail. (Q2) is part (b) of the verified theorem of the eighth pass, for every solution that is not a prism.
- **Lemma 2.** cV(K_t,K_t,K) = V(ΠK,ΠK,ΠK_t) ≥ |ΠK|^{2/3}|ΠK_t|^{1/3} with equality at t = 0; a minimum of a differentiable function; V̇ = ⅔|K|˙. Consistent with linear maps (Ẇ = 2tr(A)W) and with dilations.
- **(1.4).** One-sided derivative; m' ≥ 0 where m = 0, and the minimum over all minimal indices where m > 0. Used correctly: every minimal index is estimated.
- **Lemma 3, (2.1), change of variables.** Correct; (2.1) needs the solution property (constant θ in all directions x), and it is used only for solutions.
- **Section 3.** Lemma 4: the pair {a,b} exists because the directions of u₁', u₂', u₃' are separated. The degrees 0, 1, 1, 2 and the errors Σf(v_i)f(v_k) are right. The exceptional 6-tuples (degree 0+0) are estimated by another index with two independent small factors. The conclusion 3Zθ/16 ≤ Cθ²+o(θ) is a contradiction. So this is a second complete proof of Theorem 1 of `constructor_A.md`.
- **Lemma 5.** (a)–(f) derived again. In (b) the quadruple (e₁,v,e₂,v') and the two cases |b₃| ≥ 2|a₃b₁|, |b₃| < 2|a₃b₁|; in (c) the representation of v by e₁,e₂,v'; in (d) the four pairs off i and the pair of large vectors, where the constant may depend on ϑ; in (e) all nine products contain two adjacent pairs; in (f) the exponents (⅓+⅔ = 1) leave the factor N̂(E₃)^{1/3} = o(1).
- **Section 7.** All ten rows of the table recomputed. The three terms b₃Δa₂, c₁Δb₃, a₂Δc₁ that have the wrong degree are exactly the products of T_B; this is why one of the two cyclic orders can be chosen.
- **Section 8.** All 36 cases (type and region of the large vector, regions of the two small ones) recomputed by hand from the determinant and again by a program that selects the negligible monomials by the rule (n1), (n2). Also the cases with two and three large vectors.
- **Section 9.** The list of the triples of degree 0 is complete: (1,2,3), (1,1,2), (1,1,3), (1,3,3), (1,1,1). In (A) the weight ρ = 5 beats −4m. The main term is 2·(3/16)θ = (3/8)θ, the loss is (Cϑ+o(1))θ with C absolute, and |K|˙ = o(1) for fixed ϑ.
- **Section 10.** The space of zonoids modulo GL(3) is compact, the prisms form a closed set in it, limits of solutions are solutions.

## 2. The points named in the task

1. *A path on which |ΠK||K|⁻² changes to first order:* N_t scales b₁, b₃, c₁ and adds weight to the large vectors. Along it W has the derivative ≥ (¼−o(1))θ, although at a solution it must be (9/32)θ|K|˙ = o(θ). Correct.
2. *Uniformity near the cube.* The argument is by contradiction with an arbitrary sequence K_j → cube. All a priori estimates come from the equation itself (2.1), not from the shape of K_j; no rate of convergence and no relation between the sizes of the deviations is assumed.
3. *Solutions near prisms over a base close to a parallelogram* are included: they are sequences with large vectors in one class E_i, and Section 8 treats every combination of large vectors. So no gap arises between Section 3 (fixed base) and Sections 4–9, and Theorem B follows by compactness.
4. *Quoted facts.* (Q2): see above. (Q3), equality case: it is not needed as a quotation, because W(N) = 0 is impossible if N has full support (part (b) of the eighth pass), so θ > 0 for every solution that is not a prism. (Q4) only for the corollary.

## 3. Numerical tests (`code_audit_A2/`, own programs, evidence only)

| Test | Result |
|---|---|
| Lemma 1, second formula, 12 random zonotopes near the cube (`check_tables.py`) | agrees up to 7·10⁻¹⁶ |
| (1.4) with the field of Section 6 against difference quotients, 12 zonotopes | agrees up to 2·10⁻⁶ (step 10⁻⁷) |
| Table of Section 7, 9 types, 4·10⁵ triples each, scales down to 10⁻⁹, with coincidences | \|Ḋ−dD\| ≤ e(D) in all cases |
| Section 8, one large and two small vectors: 36 cases, 2.4·10⁵ samples each, half of them with M ≈ 0 forced (`check_section8.py`) | \|Ṁ\| ≤ 2\|M\|+errors in all cases |
| Section 8, two and three large vectors | the constants C are at most 4 |
| Section 9, random zonotopes near the cube with the structure that Lemma 5 forces, all 6-tuples summed (`check_variation.py`) | Ẇ ≥ ∫m over the regions (2,3) in all cases |
| 8−P(K), P = \|ΠK\|/\|K\|², for zonotopes with 15 generators near the cube, deviations 10⁻¹ to 10⁻⁵ (`check_growth.py`) | grows under Π by a factor 1.05 to 1.4 or more, median 1.3, independent of the scale; a solution would have the factor 1 |
| Search for bodies near the cube with Θ(x) = 8\|K\|−h_{Π²K}(x)/h_K(x) almost constant, at most 14 generators (`search_near_cube.py`) | with directions x near the coordinate planes the oscillation of Θ stays above 60 percent |
| The author's `euler_field.py`, run again | the printed values are reproduced |

Two remarks. (i) The bodies with the smallest factor (1.05) are near prisms over hexagons that are almost parallelograms; for them Θ is far from constant. (ii) On a coarse grid of directions the search finds an oscillation of only 12 percent near the cube. This is no hint against the theorem: to first order the equation in generic directions sees only mean values of the deviations; their distribution is visible only for x near the planes orthogonal to the axes. As few generators cannot imitate a diffuse measure there, this search is weak evidence.

## 4. Required changes (wording only)

- **F1 (title, corollary, Section 13).** "All prisms are isolated", "every prism … is isolated from all other solutions": prisms over neighbouring bases are solutions, too. Say: every solution close to a prism is a prism; or: the set of all prisms has a positive distance from the set of all other solutions. (Already noted by the author in `MAIN_READY_A2.txt`.)
- **F2 (credit, Section 1).** The four-fold formula and the reduction to four vectors: Saroglou, arXiv:1409.4347, (12), (15), Lemma 4.1. New is the exact remainder and its integral, the second formula of Lemma 1. (Also noted there.)
- *Recommended.* (Q3) can be replaced by one line, see Section 2, item 4. In Section 4 "off i" would better read "involves i".

## 5. Novelty and match with the question

The literature search of 22 December 2026 (`audit_hostile_A.md`, Section 5) found local results near the ball only. Theorems A and B, the corollary and Lemma 2 are new as far as we can tell. The question of the sheet (is every strictly convex solution in ℝ³ an ellipsoid?) stays open; N108 stays partial. Theorem A contains C1 of `AUDIT.md` and settles the case of parallelepipeds that was open there.

## 6. Wording accepted for the sheet

*Status line:* "Every solution in $\R^3$ close to a prism is a prism. So the solutions that are neither ellipsoids nor prisms, if there are any, are strictly convex and smooth and form a compact set modulo linear maps."

*Theorem:* "There are absolute constants $\varepsilon_0,\delta_0>0$ such that for every convex body $K\subset\R^3$ with $\Pi^2K=cK$ that is not a prism the Banach--Mazur distance to every prism is at least $1+\varepsilon_0$, and $c\le(8-\delta_0)|K|$. No regularity is assumed; the constants are not explicit."

*Idea:* "At a solution $|\Pi K|\,|K|^{-2}$ is stationary under all variations of the generating measure $\mu$. By the exact remainder, $8|K|^2-|\Pi K|$ is a sixfold integral $\frac{64}9W(\mu)$ with a nonnegative integrand, and at a solution $W(\mu)$ is a multiple of $\theta=8|K|-c$. If $\mu$ is close to the generating measure of a prism, but not equal to such a measure, one scales some of the small deviations. Each factor in the integrand is a determinant and almost homogeneous under this scaling; for a suitable choice the derivative of $W$ is at least a fixed multiple of $\theta$, while stationarity gives $o(\theta)$. For parallelepipeds, where three families of prisms meet, the equation itself first gives bounds for products of deviations, and the choice depends on which of two cyclic sums of such products is small."
