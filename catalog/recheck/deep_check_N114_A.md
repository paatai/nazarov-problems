Curated by Paata Ivanisvili

# Deep check A: N114, constant surface areas of central sections (arXiv:2612.37613v1)

**Verdict: VALID.** The preprint of D. Ryabogin, K. Tatarko, V. Yaskin and A. Zvavitch, *A characterization of the Euclidean ball by the surface areas of its central sections*, arXiv:2612.37613v1, contains a complete, correct proof, without computer, of the statement that the sheet N114 asks for, and of much more. Theorem 1: if K ⊂ ℝⁿ, n ≥ 3, is an origin-symmetric convex body and all its sections by hyperplanes through 0 have the same surface area, then K is a ball. Corollary 2: the same for sections of any fixed dimension k, 2 ≤ k ≤ n − 1. For n = 3, k = 2 this is Problem 3 of the survey of Alfonseca, Nazarov, Ryabogin and Yaskin (2023), that is, the case of Gardner's Problem 7.6 in which one of the two bodies is a ball. I re-derived every step. No gap, no repair needed.

Written on 28 December 2026 by the coordinator of this project (an automated reader). The second reader worked separately, without knowledge of this file: `deep_check_N113_N114_B.md`.

## 1. Provenance and dates

- One version, submitted on 22 December 2026, 18:06 UTC (10:06 PT). arXiv number in the listing of 23 December, which became public in the evening of 22 December (PT), after 17:00 PT.
- Not refereed. Automated assistance is disclosed by the authors in a declaration at the end of the paper.
- Our own proof for ℝ³ (Main Theorem of the sheet, computer-assisted) was recorded on 22 December 2026, 13:57 PT (commit 0876cc7ae, 14:13 PT); our results near the ball at 07:16 PT (n = 3) and 08:22 PT (all n). Neither side knew of the other: the preprint became public after our record, and it was submitted four hours before it.

## 2. Match with the question

The question: is there an origin-symmetric convex body K ⊂ ℝ³, not a ball, whose central sections all have the same perimeter? Theorem 1 with n = 3 says no. The perimeter of a planar convex body is its "surface area" (one-dimensional Hausdorff measure of the relative boundary); the normalization in the theorem, |∂_H(K ∩ H)| = |S^{n−2}| r^{n−2}, only names the constant. No smoothness, no closeness to a ball. So **nothing of the question stays open**. Conjecture 2 in the thesis of A. Rusu (2008), the same for all k and n, is proved as well.

## 3. The proof, re-derived

Notation: all spheres carry their invariant probability measures; h_{K∩E} and ρ_{K∩E} are the support function and the radial function of the planar section K ∩ E; V is the set of ordered orthonormal pairs (u,v) in ℝⁿ with the invariant probability measure μ; ν is the invariant probability measure on the pairs (E,u), E a 2-plane through 0 and u a unit vector in E. The common surface area is normalized to |S^{n−2}|; the claim is K = B.

**Step 1 (first moment; Lemma 3 and (2.10), (2.11)).** For a convex body C ⊂ ℝ^d with 0 in its interior and orthogonal unit vectors u, v one has ρ_{P_{v^⊥}C}(u) = h_{C∩span(u,v)}(u), since tu ∈ P_{v^⊥}C means tu + λv ∈ C for some λ. Cauchy's surface area formula, in the form |∂C|/|S^{d−1}| = mean over v of |P_{v^⊥}C|/|B^{d−1}|, and polar coordinates give |∂C|/|S^{d−1}| = mean of h_{C∩E}(u)^{d−1} over (E,u). With C = K ∩ H and d = n − 1: for X(E,u) = h_{K∩E}(u)^{n−2} the mean over all pairs with E ⊂ H is 1 for every hyperplane H, so ∫X dν = 1. For n = 3 this is the elementary formula "perimeter = integral of the support function". Correct.

**Step 2 (a planar formula, (2.3)–(2.5)).** Let A be a planar convex body with 0 in its interior and a ≥ 1. For a direction φ the function q(θ) = ρ_A(θ)cos(θ−φ) on (φ−π/2, φ+π/2) takes every value z with 0 < z < h_A(φ) exactly twice, because a line that meets the interior of A meets ∂A in two points; so ∫ a q^{a−1}|q'| dθ = 2h_A(φ)^a. Integration over φ (Tonelli) gives

mean of h_A^a = mean over θ of ρ_A(θ)^a b_a(ρ_A'(θ)/ρ_A(θ)), b_a(t) = (a/2)∫_ℝ |t−y|(1+y²)^{−a/2−1} dy.

The substitution is y = tan(θ−φ). b_a is even, smooth, and b_a(0) = 1. This is the only place where the convexity of K is used. For star bodies q can take a value more than twice, and the formula becomes an inequality; this agrees with the known star bodies that are not balls. Correct.

**Step 3 (transfer to pairs, (2.8), (2.9)).** For almost every u put F_a(u,v) = ρ_K(u)^a b_a(⟨∇ρ_K(u)/ρ_K(u), v⟩). By Step 2, for almost every plane E the mean of F_a over the orthonormal pairs in E is the mean of h_{K∩E}^a. The exceptional planes and hyperplanes form null sets, by the uniqueness of invariant measures. So the mean of F_{n−2} over the pairs in H is 1 for almost every hyperplane H, and ∫F_{2a} dμ = ∫h_{K∩E}(u)^{2a} dν. Correct.

**Step 4 (second moment, (3.1)–(3.4)).** From b_a'(t) = a∫_0^t(1+y²)^{−a/2−1}dy one gets b_a − t b_a' = (1+t²)^{−a/2}: both sides are 1 at t = 0 and have the derivative −at(1+t²)^{−a/2−1}. Squaring the right side means replacing a by 2a. So for D = b_a² − b_{2a} we have D − tD' = (b_a − tb_a')² − t²b_a'² − (b_{2a} − tb_{2a}') = −t²b_a'², hence (D/t)' = b_a'², and since D(0) = D'(0) = 0, D = tQ with Q(t) = ∫_0^t b_a'². On the sphere S(u^⊥) of dimension n − 2 the function t(v) = ⟨∇ρ_K(u)/ρ_K(u), v⟩ is a spherical harmonic of degree 1, Δ_v t = −(n−2)t; integration by parts gives ∫|∇_v b_a(t)|² = ∫⟨∇_vQ(t), ∇_vt⟩ = (n−2)∫tQ(t). Multiplication by ρ_K(u)^{2a} and integration over u give

∫X² dν = J(F_{n−2}), J(f) = ∫_V ( f² − |∇_v f|²/(n−2) ) dμ.

For n = 3 the sphere S(u^⊥) is a circle, and everything holds with n − 2 = 1. All functions are bounded, because K contains and is contained in a ball around 0 and ρ_K is Lipschitz. Correct.

**Step 5 (the inequality, Lemma 4).** Claim: if the mean of f over the orthonormal pairs in almost every hyperplane is 0 and f(−u,−v) = f(u,v), then J(f) ≤ 0.

- (a) Af(u) denotes the mean of f(u,·) over S(u^⊥). The first eigenvalue of −Δ on S^{n−2} is n − 2, so J(ψ) ≤ ‖Aψ‖² for every ψ.
- (b) For a smooth function g on S^{n−1} put φ_g(u,v) = c_n^{−1} · mean over ξ ∈ S(u^⊥) of |⟨ξ,v⟩|g(ξ), where c_n is the mean of |z_1| on S^{n−2}. The classical identity for the cosine transform on the sphere S(u^⊥), (Δ + n − 2)C = const·R, says that φ_g + Δ_vφ_g/(n−2) is, at (u,v), the mean of g over S(u^⊥∩v^⊥) (two points if n = 3). I checked the constant with g = 1, and for n = 3 directly: (1 + d²/dθ²)|cos θ| = 2(δ_{π/2} + δ_{−π/2}) on the circle. Hence for the bilinear form B of J: B(f,φ_g) = ∫g(ξ)·(mean of f over the pairs in ξ^⊥)dσ(ξ), by the uniqueness of the invariant measure on orthonormal triples. Also Aφ_g(u) = mean of g over S(u^⊥) = Rg(u).
- (c) The mean of φ_g over the pairs in η^⊥ is ∫g dσ for every η: with ξ = η cos θ + ω sin θ the measure on S(u^⊥) is proportional to sin^{n−3}θ dθ dσ(ω), and ⟨ξ,v⟩ = sin θ⟨ω,v⟩ for v ⊥ η gives one more factor sin θ; this is the measure of S^{n−1} in polar coordinates around η. The constant is found with g = 1. So J(φ_g) = B(φ_g,φ_g) = (∫g dσ)² ≥ 0.
- (d) By the assumption B(f,φ_g) = 0, so J(f) ≤ J(f) + J(φ_g) = J(f − φ_g) ≤ ‖Af − Rg‖². The function Af is even and in L², and the functions Rg, g smooth, are dense among the even functions in L² (the image of R contains all even smooth functions). So J(f) ≤ 0.

Correct. The regularity that is needed (f(u,·) is C¹ for almost every u, f and ∇_vf in L²) is satisfied by F_a.

**Step 6 (conclusion).** Let f = F_{n−2} − 1. Its mean over the pairs in almost every hyperplane is 0 (Step 3), and f(−u,−v) = f(u,v), since ρ_K is even and its gradient is odd. This is the only place where the origin symmetry is used. By Steps 1, 4 and 5, 0 ≥ J(f) = J(F_{n−2}) − 2∫F_{n−2} + 1 = ∫X² dν − 1 = ∫(X − 1)² dν. So h_{K∩E} = 1 for almost every E and, by continuity, for all E; K = B. Correct.

**Corollary 2.** Every section of K by a (k+1)-dimensional subspace is a ball by Theorem 1, with a radius that depends only on the common surface area. Correct.

## 4. Comparison with this project

- *Contained in the preprint:* our Main Theorem (ℝ³) and its corollary (two-dimensional sections in ℝⁿ), Theorem 1 of our sheet (bodies close to a ball, all n and all dimensions of the sections) and Theorem 3 (bodies in ℝ³ whose polar body is a zonoid); the convex case of our item (ii). The methods are different: our proof for ℝ³ uses an identity with free multipliers and two finite computations; theirs has no computation and covers all dimensions.
- *Not in the preprint:* Theorem 2 of our sheet (two bodies near the ball, with a two-sided stability estimate) and item (i) (two bodies that are C²-close to a ball, explicit constants).
- *Announced in the preprint,* for every n ≥ 3: (i) two non-congruent origin-symmetric convex bodies whose central hyperplane sections have equal surface areas; (ii) a nonconvex origin-symmetric star body of revolution with the same surface areas as the ball; (iii) a convex body of revolution that is not symmetric about 0, with the same surface areas as the ball. The proofs are in a second manuscript, see Section 5. For n = 3 the statements (i) and (ii) are also results of this project: N115 (22 December 2026, 06:34 PT) and `paper/central-section-perimeters`, Theorem C (9 December 2026).

## 5. The second manuscript of the same authors

D. Ryabogin, K. Tatarko, V. Yaskin, A. Zvavitch, *Counterexamples to uniqueness from the surface areas of central sections*, Hexagon preprint 2612.06353v1 (23 December 2026, 26 pages, https://hexagonmath.org/2612.06353; unrefereed; automated assistance disclosed by the authors). The second reader found it.

- **Theorem 1 (checked line by line: correct).** For n ≥ 3 and 2 ≤ k ≤ n − 1 there is a strictly convex body of revolution in ℝⁿ with real-analytic boundary, without a centre of symmetry, with 0 in its interior and arbitrarily close to the unit ball in C², all of whose sections by k-dimensional subspaces have the surface area of those of the ball. So the symmetry cannot be dropped in N114. For ℝ³ this answers Problem 8 in the introduction of the thesis of A. Rusu (2008).
- **Theorem 2 (checked line by line: correct).** For the same n and k there is a nonconvex origin-symmetric star body of revolution K ⊂ B with the same property, with a Lipschitz radial function arbitrarily close to 1 in W^{1,∞}. For n = 3 compare Theorem C of `paper/central-section-perimeters`.
- *The proof of both.* For ρ_K(u) = r(λu_n), r(0) = 1, p = r'/r, the surface area of K ∩ E divided by that of the ball is 1 + (k−1) times the mean of g(λu_n) over the unit sphere of E, where g(s) = (r(s)^{k−1} − 1)/(k−1) + s∫_0^s r(t)^{k−1}W(s²−t², p(t))dt and W(y,p) = (2p²/π)∫_0^{π/2} cos²θ (1 + yp² sin²θ)^{−(k+1)/2}dθ. I re-derived the kernel identity behind this formula. So it is enough that g is odd. Differentiation gives p + (s/2)p² = G_p(s) with an integral operator G_p, and a contraction on a small complex disc gives r. The choice g(s) = s³ near 0 gives r(s) = 1 + s³ + O(s⁴) and Theorem 1. The choice g = 0 with r = 1 on [−1,1] and the second root p(1+) = −2 of p + p²/2 = 0 gives Theorem 2. For small λ the squared gauge function has a Hessian close to 2I, so the first body is strictly convex. At ±e_1 it has the normals ±e_1, so a centre of symmetry would be 0, against r(s) ≠ r(−s).
- **Theorem 3 (read, not checked line by line).** For every n ≥ 3 there are two non-congruent origin-symmetric convex bodies in ℝⁿ, neither of them a ball, whose central hyperplane sections have equal surface areas. This is a negative answer to N115 in all dimensions, one day later than ours for n = 3. The plan is similar to the one of our first proof: a long cylinder with a bent side and circular caps, variations with the factor cos 4φ, two moment conditions on the caps, a determinant that changes its sign, and a degree argument.

## 6. What I did not check

The references to the literature in the introductions, except those that the sheets N114 and N115 also cite, and the proof of Theorem 3 of the second manuscript.
