Curated by Paata Ivanisvili

# N017, Part B8: for every non-degenerate kernel the LOCAL quadratic tests on indicators alone characterize boundedness (all n, all 1 < p < ∞)

Constructor A. Wednesday 30 December 2026. (The number of this part has nothing to do with "Theorem B8" of Part B3.) [A] = `constructor_A.md`, [B6] = `constructor_B6.md` (Step 1 of the proof of Theorem B15), [B7] = `constructor_B7_v2.md`. The sheet is not used. *Second version* with the corrections of the hostile audit (one clause in Lemma 1 (i), wording, credit).

## B8.0. Claim

k: {x ≠ y} → ℂ^m belongs to a class 𝒦(C₀,C₁,…) of [A] and is non-degenerate, |k(x,y)| ≥ c₀|x−y|^{−n}. σ, w are locally finite measures on ℝⁿ without common point masses, 1 < p < ∞, T_{a,b} as in [A]. *Local quadratic tests:* 𝒬 is the least constant such that for all finite families of cubes R_i, numbers c_i and 0 < a_i < b_i
  ‖(Σ_i|c_i|²1_{R_i}|T_{a_i,b_i}1_{R_i}|²)^{1/2}‖_{L^p(w)} ≤ 𝒬‖(Σ_i|c_i|²1_{R_i})^{1/2}‖_{L^p(σ)}, (0.1)
and the same for T*_{a_i,b_i}, (w,σ,p′). For p = 2 this means ‖1_RT_{a,b}1_R‖_{L²(w)} ≤ 𝒬σ(R)^{1/2}, ‖1_RT*_{a,b}1_R‖_{L²(σ)} ≤ 𝒬w(R)^{1/2} for all cubes R and all a, b.

> **Theorem B19.** sup_{0<a<b}‖T_{a,b}‖_{L^p(σ)→L^p(w)} and 𝒬 are comparable; the constants depend only on n, p, m, c₀, C₀, C₁, ….

So no A_p condition of any kind has to be assumed, and the output of T1_R has to be measured on R only. For p = 2 this is Corollary B17 (b) of [B7], with another proof of the A₂ condition. For p ≠ 2 it should be compared with Corollary B17 (a): there all terms of the test have the same a, b, and 𝒜 is needed; here 𝒜 is not needed, but different truncations are admitted.

*Necessity.* If M = sup‖T_{a,b}‖ < ∞, then by [B6], (1.1), for T_{a,b} and, with (w,σ,p′), for T*_{a,b}, these families are ℓ²-bounded with the constant CM; take f_i = c_i1_{R_i} and drop the output outside R_i. So 𝒬 ≤ CM.

*Idea of the converse.* In [A] and [B7] the constant 𝒜 is used only through a one-scale A₂ condition for the measures ν = vw, μ = u^{−1}σ (u, v the auxiliary weights). We derive this condition from the weighted local tests. The first step (Lemma 1: at a point near which σ is not concentrated the mass of σ is visible in finitely many tests) is a compactness argument; it was used for p = 2 and for scalar A_p conditions on the sheet N017 (Theorem `t:locA`). The proof is written out here.

Q(x₀,r) = {y : |y−x₀|_∞ ≤ r}, |·|_∞ the maximum norm; T_a = T_{a,∞}, that is T_{a,b} with b so large that χ(b/|x−y|) = 1 for all points in question.

## B8.1. One point

**Lemma 1.** *For every ε ∈ (0,1) there are K < ∞, η ∈ (0,ε) and finitely many pairs (a_j,R_j), a_j > 0, R_j ⊂ [−1,1]ⁿ a cube with Q(0,η) ⊂ R_j, such that for all locally finite σ, all x₀ ∈ ℝⁿ, r > 0 and all x ∈ Q(x₀,ηr)*
  σ(Q(x₀,r)∖Q(x₀,εr)) ≤ εσ(Q(x₀,r))+KrⁿΣ_j|T_{a_jr}1_{x₀+rR_j}(x)|. (1.1)
*The numbers K, η and the pairs depend only on ε, n, m, c₀, C₀, C₁. The same holds for T*_{a}, w.*

*Proof.* The class of kernels is invariant under k ↦ rⁿk(x₀+r·,x₀+r·); so let x₀ = 0, r = 1. Let (a_j,R_j), j = 1, 2, …, be an enumeration of the pairs with rational a_j > 0 and rational cubes R_j ⊂ [−1,1]ⁿ (closed) that contain 0 in the interior. Suppose that (1.1) is false for some ε and every finite choice. Then for every l there are a kernel k_l of the class, a measure σ_l on [−1,1]ⁿ with σ_l([−1,1]ⁿ) = 1, and x_l ∈ ⋂_{j≤l}int R_j, |x_l| ≤ 1/l, with
  σ_l([−1,1]ⁿ∖Q(0,ε)) > ε+lΣ_{j≤l}|T^l_{a_j}1_{R_j}(x_l)|. (1.2)
After passing to a subsequence σ_l → ν weakly, and k_l(x_l,·) → κ locally uniformly on [−1,1]ⁿ∖{0} (the functions are bounded and equicontinuous on compact subsets), |κ(y)| ≥ c₀|y|^{−n}. By (1.2) ν([−1,1]ⁿ∖{0}) ≥ ε, and T^l_{a_j}1_{R_j}(x_l) → 0 for every j.
*(i)* Let a > 0 and R ⊂ [−1,1]ⁿ a cube with 0 in the interior whose boundary relative to [−1,1]ⁿ is a null set of ν ("good cube"). Then
  ∫_Rχ(|y|/a)κ(y)dν(y) = 0. (1.3)
Indeed T^l_a1_R(x_l) tends to the left side, because the function 1_R(y)χ(|y|/a)κ(y) is continuous off a null set of ν; and it differs from T^l_{a_j}1_{R_j}(x_l) by at most C_a(σ_l(RΔR_j)+|a−a_j|), whose upper limit is as small as we like if (a_j,R_j) is close to (a,R) and R_j has the same faces on the boundary of [−1,1]ⁿ as R. (There are such rational cubes: let R = ∏[α_i,α_i+h]; take h′ rational near h, h′ = 2 if h = 2, and α′_i = 1−h′ if α_i+h = 1, α′_i = −1 if α_i = −1, α′_i rational near α_i otherwise.) For then the closure of RΔR_j shrinks to the boundary of R relative to [−1,1]ⁿ, a null set of ν.
*(ii)* Let ρ = κν, a vector measure on [−1,1]ⁿ∖{0}, R a good cube and m the image of 1_Rρ under y ↦ log|y|, a locally finite measure on (−∞,log√n]. By (1.3) ∫X(τ−α)dm(τ) = 0 for all α ∈ ℝ, X(τ) = χ(e^τ). Differentiate in α: the convolution of m with the reflection of X′ ≥ 0, X′ ≢ 0, a function with compact support, vanishes. By Titchmarsh's convolution theorem (the supports are bounded from above) m = 0. (If m ≠ 0, let τ₀ = sup supp m > −∞ and θ a cut-off function, θ = 1 near τ₀, θm with compact support; near the upper end of the support of the convolution m may be replaced by θm; so the theorem for compact supports is enough.) So
  ∫_Rg(|y|)dρ(y) = 0 for all continuous g with compact support in (0,∞) and all good cubes R. (1.4)
*(iii)* *ρ = 0.* We show by induction on the number z of zero coordinates that ρ vanishes near every v ∈ [−1,1]ⁿ∖{0} with z zero coordinates. By reflections let v_i ≥ 0; I₊ = {i : v_i > 0}, I₀ = {i : v_i = 0}, |I₀| = z ≤ n−1. Take a number h with max v_i < h < 1+min_{I₊}v_i, h < 2, numbers v_i^− < v_i^+ close to v_i with v_i^− < v_i < v_i^+ (v_i^+ = 1 if v_i = 1), v_i^+ < h ≤ 1+v_i^−, i ∈ I₊, and intervals [α_i,α_i+h] ⊂ [−1,1] with 0 in the interior, i ∈ I₀. The 2^{|I₊|} products of the intervals [v_i^±−h,v_i^±] (i ∈ I₊) and [α_i,α_i+h] (i ∈ I₀) are cubes of side h in [−1,1]ⁿ with 0 in the interior; for almost all choices of the parameters they are good. The alternating sum of their indicators is, up to null sets,
  ∏_{i∈I₊}(1_{(v_i^−,v_i^+]}−1_{[v_i^−−h,v_i^+−h)})·∏_{i∈I₀}1_{[α_i,α_i+h]}. (1.5)
Let g be supported near |v|, and let y with |y| ≈ |v| lie in the support of one of the terms of the expanded product (1.5): y_i ≈ v_i for i ∈ I₊∖J, y_i ≈ v_i−h for i ∈ J ⊂ I₊. If J = ∅, then |y| ≈ |v| gives y_i ≈ 0 for i ∈ I₀, so y ≈ v. Let J ≠ ∅. Then Σ_{I₊}y_i² ≈ |v|²+|J|h²−2hΣ_Jv_i, which is ≠ |v|² for almost all h. So Σ_{I₀}y_i² is bounded away from 0; for z = 0 there is no such y, and for z ≥ 1 y is near a point with less than z zero coordinates (v_i−h ≠ 0, v_i ≠ 0 for i ∈ I₊), and there ρ = 0 by the induction hypothesis (use compactness, and take v_i^± close to v_i and the support of g small). So by (1.4) ∫1_{∏_{I₊}(v_i^−,v_i^+]}((y_i)_{i∈I₊})g(|y|)dρ(y) = 0, integrated over a neighbourhood of v, for all these v_i^± and g. That is, the image of ρ, restricted to a neighbourhood of v, under y ↦ ((y_i)_{i∈I₊},|y|) vanishes. By the induction hypothesis ρ is supported there on {y_i = 0, i ∈ I₀}, where this map is injective. So ρ = 0 near v.
So κν = 0 on [−1,1]ⁿ∖{0}; since κ ≠ 0 there, ν([−1,1]ⁿ∖{0}) = 0, a contradiction. Finally η > 0 can be chosen so small that Q(0,η) ⊂ R_j for the finitely many j. For T* the kernel k(y,x) belongs to the same class. ∎

## B8.2. The scalar condition

**Lemma 2.** *w(G)^{1/p}σ(G)^{1/p′} ≤ C𝒬ℓ(G)ⁿ for all cubes G. Hence ‖T_{a,b}‖_{L^p(σ)→L^p(w)} < ∞ for all 0 < a < b < ∞.*

*Proof.* Fix ε = 1/300 and let K, η, (a_j,R_j) be as in Lemma 1. For a cube Q let r = 2ℓ(Q), and let 𝒳 ⊃ 𝒳′ be the sets of the points x₀ ∈ ηrℤⁿ with distance (in |·|_∞) ≤ r/8, respectively ≤ r/16, from Q; so Q ⊂ Q(x₀,r) for x₀ ∈ 𝒳, and the number of these points is ≤ C. Call x₀ *σ-exceptional* if σ(Q(x₀,r)∖Q(x₀,εr)) ≤ 2εσ(Q(x₀,r)); otherwise *σ-regular*. If x₀ is σ-regular, (1.1) gives εσ(Q(x₀,r)) ≤ KrⁿΣ_j|T_{a_jr}1_{x₀+rR_j}| on Q(x₀,ηr) ⊂ x₀+rR_j; take the p-th power, integrate with respect to w over Q(x₀,ηr) and use (0.1) for one cube:
  σ(Q(x₀,r))^{p−1}w(Q(x₀,ηr)) ≤ C𝒬^pr^{np}. (2.1)
In the same way, if x₀ is w-regular, w(Q(x₀,r))^{p′−1}σ(Q(x₀,ηr)) ≤ C𝒬^{p′}r^{np′}. (2.2)
*Two σ-exceptional points x₀, x₁ ∈ 𝒳 have |x₀−x₁|_∞ ≤ 2εr, if σ(Q) > 0.* Otherwise Q(x₀,εr), Q(x₁,εr) are disjoint, and since |x₀−x₁|_∞ ≤ ¾r, Q(x₁,εr) ⊂ Q(x₀,r)∖Q(x₀,εr); so σ(Q(x₁,r)) ≤ 2σ(Q(x₁,εr)) ≤ 4εσ(Q(x₀,r)), and the same with x₀, x₁ exchanged, so σ(Q(x₀,r)) ≤ 16ε²σ(Q(x₀,r)), a contradiction.
Let E, F ⊂ Q be disjoint Borel sets, w(Q), σ(Q) > 0. We estimate Π = w(E)^{1/p}σ(F)^{1/p′}. If 𝒳′ contains no σ-exceptional point, cover E by the Q(x₀,ηr), x₀ ∈ 𝒳′: Π ≤ C𝒬rⁿ by (2.1). If it contains no w-exceptional point, use (2.2). Otherwise let z ∈ 𝒳′ be σ-exceptional, z′ ∈ 𝒳′ w-exceptional, Q_σ = Q(z,3εr), Q_w = Q(z′,3εr). All Q(x₀,ηr), x₀ ∈ 𝒳′ σ-exceptional, lie in Q_σ. So w(E∖Q_σ)^{1/p}σ(F)^{1/p′} ≤ C𝒬rⁿ by (2.1), w(E)^{1/p}σ(F∖Q_w)^{1/p′} ≤ C𝒬rⁿ by (2.2).
*Case 1:* |z−z′|_∞ > 10εr. The points x₀ ∈ 𝒳 with Q(x₀,ηr)∩Q_w ≠ ∅ have distance ≤ 4εr from z′, so > 2εr from z, and are σ-regular; they cover Q_w. By (2.1) w(Q_w)^{1/p}σ(Q)^{1/p′} ≤ C𝒬rⁿ, and w(Q) ≤ w(Q(z′,r)) ≤ 2w(Q(z′,εr)) ≤ 2w(Q_w). So Π ≤ C𝒬rⁿ.
*Case 2:* |z−z′|_∞ ≤ 10εr. Then Q_σ∪Q_w lies in the cube Q¹ = Q(z,13εr) of side ≤ ½ℓ(Q), and Π ≤ C𝒬rⁿ+w(E∩Q¹)^{1/p}σ(F∩Q¹)^{1/p′}. Repeat the argument with Q¹, E∩Q¹, F∩Q¹, and so on. Either the procedure stops, or the diameters of the sets E∩Q¹∩…∩Q^i, F∩Q¹∩…∩Q^i tend to 0; their intersections contain at most one common point t of the closures, and since E∩F = ∅, one of w(E∩{t}), σ(F∩{t}) is 0. So Π ≤ C𝒬Σ_i(2^{−i}r)ⁿ ≤ C𝒬ℓ(Q)ⁿ.
Let G be a cube. If some point t carries more than half of σ(G), then w({t}) = 0; take F = {t}, E = G∖{t}. The same if t carries more than half of w(G). Otherwise G = E₁∪E₂, disjoint, w(E_i) ≥ ¼w(G) (Borel sets), and σ(E₁) or σ(E₂) is ≥ ½σ(G). This proves the first claim. For the second one divide ℝⁿ into cubes of side b; |k_{a,b}| ≤ Ca^{−n}, k_{a,b}(x,y) = 0 for |x−y| ≥ b, and Hölder's inequality gives ‖T_{a,b}‖ ≤ C(b/a)ⁿ𝒬. ∎

## B8.3. The weighted condition

By duality let p ≥ 2. Let L, K₀ = [−L/4,L/4)ⁿ, f, g, the grids 𝒟, 𝒟′ be as in [A], 3.1, and X = [−20L,20L]ⁿ; in this section σ, w are restricted to X. If p = 2, let u = v = 1; then μ = σ, ν = w, and Lemma 3 below is Lemma 2. Let p > 2, r₀ = p/(p−2) (called r in [A]).

**3.1. Weights.** Let 𝒮^α, α ∈ {0,1,2}ⁿ, be the 3ⁿ dyadic systems of the cubes 2^j(z+(−1)^jα/3+[0,1)ⁿ), z ∈ ℤⁿ, 2^j ≤ 10³L; every cube R with 6ℓ(R) ≤ 10³L is contained in a cube S of one of them with ℓ(S) ≤ 6ℓ(R). Choose v ≥ |g|^{2−p′}+ε₀ and u as in [A], 4.1, with three changes. (1) Lemma 2.2 of [A] is applied to the families 𝒮^α and 𝒟′ (for w), 𝒮^α and 𝒟 (for σ), instead of one or two families; its proof is the same for finitely many families. (2) In Lemma 2.3 of [A] the lists are ℱ = {(1_R|T_{α,β}1_R|,1_R)}, 𝒢 = {(1_R|T*_{α,β}1_R|,1_R)}, R ⊂ X a cube, 0 < α < β; by (0.1) the hypothesis holds with H = C𝒬. (3) u is the weight of Lemma 2.2 for u₀+σ(X)^{−1/r₀}, a function of norm ≤ 3 in L^{r₀}(σ). So with C = C(n,p,m,c₀,C_j)
  ‖u‖_{L^{r₀}(σ)}, ‖v‖_{L^{r₀}(w)} ≤ C, u ≥ σ(X)^{−1/r₀}, (3.1)
  ∫_R|T_{α,β}1_R|²v dw ≤ C𝒬²u(R), ∫_R|T*_{α,β}1_R|²u^{−1}dσ ≤ C𝒬²v^{−1}(R), R ⊂ X, 0 < α < β; (3.2)
(4.3) of [A] holds, and for all S in the families, with μ = u^{−1}σ, ν = vw, θ = 1−1/s > 0 (θ, c > 0 depend on n, p only)
  u ≥ cu(S)/σ(S) σ-a.e. on S, v ≥ cν(S)/w(S) w-a.e. on S, ν(E) ≤ C(w(E)/w(S))^θν(S) for E ⊂ S. (3.3)
Hence μ(E) ≤ Cσ(E)σ(S)/u(S) for E ⊂ S, and v^{−1}(S) ≤ Cw(S)²/ν(S). (3.4)

> **Lemma 3.** *ν(Q)μ(Q) ≤ C𝒬²ℓ(Q)^{2n} for all cubes Q ⊂ [−3L,3L]ⁿ.*

*Proof.* As in Lemma 2 let ε = 1/300, K, η, (a_j,R_j) from Lemma 1, r = 2ℓ(Q), and 𝒳 ⊃ 𝒳′ the points of ηrℤⁿ with distance ≤ r/8, respectively ≤ r/16, from Q. Let B′ = max((2n+1)/θ, np+1), r_k = 2^{4k}r. For x₀ ∈ 𝒳 let k₁ = k₁(x₀) ≥ 0 be the largest k with Q(x₀,r_k) ⊂ X (Q(x₀,r) ⊂ X, because r ≤ 12L); so r_{k₁} ≥ c_nL.
*(a) σ-good points.* Let k = k_σ(x₀) ≤ k₁ be the smallest k with σ(Q(x₀,16r_k)) ≤ 2^{4B′}σ(Q(x₀,r_k)), if there is one. Then σ(Q) ≤ σ(Q(x₀,r)) ≤ 2^{−4B′k}σ(Q(x₀,r_k)). Call x₀ *σ-bad* if k = 0 and σ(Q(x₀,r)∖Q(x₀,εr)) ≤ 2εσ(Q(x₀,r)), otherwise *σ-good*. *If x₀ is σ-good, then*
  ν(Q(x₀,ηr))μ(Q) ≤ C𝒬²r^{2n}. (3.5)
*Proof.* First let k = k_σ(x₀) exist. Then σ(Q(x₀,r_k)∖Q(x₀,εr_k)) > 2εσ(Q(x₀,r_k)): for k = 0 because x₀ is not bad; for k ≥ 1 because Q(x₀,εr_k) ⊂ Q(x₀,r_{k−1}) has at most the fraction 2^{−4B′} of σ(Q(x₀,r_k)). As in the proof of (2.1), now with p replaced by 2 and with (3.2),
  ε²σ(Q(x₀,r_k))²ν(Q(x₀,ηr_k)) ≤ Cr_k^{2n}Σ_j∫_{x₀+r_kR_j}|T_{a_jr_k}1_{x₀+r_kR_j}|²v dw ≤ C𝒬²r_k^{2n}u(Q(x₀,r_k)). (3.6)
Let S ⊃ Q(x₀,r_k) be a cube of one of the systems with ℓ(S) ≤ 12r_k; so S ⊂ Q(x₀,16r_k), σ(S) ≤ 2^{4B′}σ(Q(x₀,r_k)). By (3.4) μ(Q) ≤ Cσ(Q)σ(S)/u(S), and u(Q(x₀,r_k)) ≤ u(S); so
  ν(Q(x₀,ηr_k))μ(Q) ≤ C𝒬²r_k^{2n}σ(Q)σ(S)/σ(Q(x₀,r_k))² ≤ C𝒬²r_k^{2n}2^{−4B′k} ≤ C𝒬²r^{2n}, since r_k^{2n} = 2^{8nk}r^{2n}.
If there is no such k ≤ k₁, then σ(X) ≥ 2^{4B′(k₁+1)}σ(Q). By (3.1) and Hölder's inequality ν(Q) ≤ ν(X) ≤ Cw(X)^{1−1/r₀} = Cw(X)^{2/p}, μ(Q) ≤ σ(Q)σ(X)^{1/r₀}, and 1/r₀−2/p′ = −1; so by Lemma 2 for G = X
  ν(Q)μ(Q) ≤ C(w(X)^{1/p}σ(X)^{1/p′})²σ(Q)/σ(X) ≤ C𝒬²L^{2n}2^{−4B′k₁} ≤ C𝒬²r_{k₁}^{2n}2^{−4B′k₁} ≤ C𝒬²r^{2n}. ∎
*(b) w-good points.* Define k_w(x₀), w-bad and w-good in the same way with w. *If x₀ is w-good, then*
  μ(Q(x₀,ηr))ν(Q) ≤ C𝒬²r^{2n}. (3.7)
*Proof.* If k = k_w(x₀) exists, we get as before w(Q(x₀,r_k))²μ(Q(x₀,ηr_k)) ≤ C𝒬²r_k^{2n}v^{−1}(S) ≤ C𝒬²r_k^{2n}w(S)²/ν(S) by (3.4), and by (3.3) ν(Q) ≤ C(w(Q)/w(S))^θν(S). As w(S) ≤ 2^{4B′}w(Q(x₀,r_k)) and w(Q) ≤ 2^{−4B′k}w(Q(x₀,r_k)), the product is ≤ C𝒬²r_k^{2n}2^{−4B′θk} ≤ C𝒬²r^{2n}. If there is no such k ≤ k₁, then w(X) ≥ 2^{4B′(k₁+1)}w(Q); ν(Q) ≤ Cw(Q)^{2/p}, μ(Q) ≤ σ(X)^{1+1/r₀} = σ(X)^{2/p′}, so ν(Q)μ(Q) ≤ C𝒬²L^{2n}(w(Q)/w(X))^{2/p} ≤ C𝒬²r_{k₁}^{2n}2^{−8B′k₁/p} ≤ C𝒬²r^{2n}, since B′ ≥ np. ∎
*(c) Conclusion.* Two σ-bad points of 𝒳 have distance ≤ 2εr (if σ(Q) > 0), two w-bad points too; the proof is the one in Lemma 2. Let E, F ⊂ Q be disjoint. If 𝒳′ contains no σ-bad point, cover E by the Q(x₀,ηr), x₀ ∈ 𝒳′, and use (3.5): ν(E)μ(F) ≤ C𝒬²r^{2n}. If it contains no w-bad point, use (3.7). Otherwise let z, z′ ∈ 𝒳′ be σ-bad and w-bad, Q_σ = Q(z,3εr), Q_w = Q(z′,3εr); as in Lemma 2 ν(E∖Q_σ)μ(F) and ν(E)μ(F∖Q_w) are ≤ C𝒬²r^{2n}.
Case 1: |z−z′|_∞ > 10εr. The points x₀ ∈ 𝒳 with Q(x₀,ηr)∩Q_w ≠ ∅ are σ-good and cover Q_w; so ν(Q_w)μ(Q) ≤ C𝒬²r^{2n} by (3.5). Moreover ν(Q) ≤ Cν(Q_w): let S ⊃ Q(z′,r), S ⊂ Q(z′,16r) be a cube of one of the systems; since z′ is w-bad, k_w(z′) = 0 and w(Q(z′,εr)) ≥ (1−2ε)w(Q(z′,r)) ≥ ½2^{−4B′}w(S), so by (3.3) ν(Q_w) ≥ c(ν(S)/w(S))w(Q(z′,εr)) ≥ c′ν(S) ≥ c′ν(Q). Hence ν(E)μ(F) ≤ C𝒬²r^{2n}.
Case 2: |z−z′|_∞ ≤ 10εr. Then Q_σ∪Q_w ⊂ Q¹ = Q(z,13εr), ℓ(Q¹) ≤ ½ℓ(Q), and ν(E)μ(F) ≤ C𝒬²r^{2n}+ν(E∩Q¹)μ(F∩Q¹).
Repeat the argument with Q¹, E∩Q¹, F∩Q¹ and so on (the cubes stay in [−3L,3L]ⁿ after an obvious change: replace Q¹ by a cube of side ≤ ½ℓ(Q) that contains Q¹∩Q and lies in Q). As in Lemma 2 we get ν(E)μ(F) ≤ C𝒬²ℓ(Q)^{2n} for disjoint E, F ⊂ Q, and then ν(Q)μ(Q) ≤ C𝒬²ℓ(Q)^{2n}, because μ and ν have no common point masses. ∎

The constants were chosen in the order: θ, c in (3.3) (3ⁿ+1 families, n, p); B′; ε = 1/300; K, η (Lemma 1); C.

## B8.4. End of the proof of Theorem B19

We follow [B7], with Λ := 𝒬 (no 𝒜). By Lemma 2 N = ‖T‖ < ∞ for T = (a component of) T_{a,b}. The weights are those of 3.1; (3.2) is (1.1) of [B7] with Λ = 𝒬. The constant 𝒜 was used in [A], Sections 4-8, and in [B7] only through [A], Lemma 4.1 (a), (b), (P3) and (P4) (Lemma 4.1(c) and Lemma 4.3 are used only for common point masses). (The second and third integrals in (4.1), (4.2) of [A] are not available now. Without common point masses they occur in [A] only in the proofs of Lemma 4.1(a), (b) and of (P3) in case (F).) These follow from Lemma 3:
– *Lemma 4.1(a), (b):* μ, ν are now restricted to Q₀, Q₀′. The sets in question lie in Q₀∪Q₀′ ⊂ [−L,L]ⁿ and in a cube of side ≤ C_λℓ(I), respectively ℓ(R); if this cube is not contained in [−3L,3L]ⁿ, replace it by [−L,L]ⁿ. So (a) ν{x : |x−c_I| ≤ λℓ(I)}μ(I) ≤ C_λ𝒬²ℓ(I)^{2n}, (b) (ν×μ)(R×R) ≤ C𝒬²ℓ(R)^{2n}.
– *(P3) in case (F):* A_P²b(P) = σ(P)²ν(P)/(𝒬²ℓ(P)^{2n}) ≤ u(P)μ(P)ν(P)/(𝒬²ℓ(P)^{2n}) ≤ Cu(P) by the Cauchy-Schwarz inequality and (a). In case (B), and for (P4), the proofs in [A] use only (P3), (2.4) of [A] and Lemma 4.1(a).
So Proposition 7.1 of [A] and Proposition 1.1 of [B7] hold with Λ = 𝒬, and N ≤ C𝒬. ∎

*Remark (fewer tests; from the audit).* The proof uses in (0.1) only these truncations: one fixed pair (a,b), for which ‖T_{a,b}‖ is estimated, and a_i = ϑℓ(R_i), b_i = ∞ with ϑ from a finite set depending only on n, p, m, c₀, C_j (the numbers a_j/ℓ(R_j) of Lemma 1; not explicit).

## B8.5. Ledger, points to attack

| Claim | Status | Rests on |
|---|---|---|
| Lemma 1 (one point) | proved (Titchmarsh's convolution theorem quoted) | – |
| Lemma 2 (scalar A_p from local tests), Lemma 3 (weighted one-scale A₂) | proved | Lemma 1; [A], Lemmas 2.2, 2.3 |
| Theorem B19 | proved | [A] (proof of Theorem 1), [B7] (close pairs), [B6], Step 1 (necessity) |
| common point masses; one a, b in all terms of (0.1) | NOT claimed | – |

*Points to attack.* (1) Lemma 1 (iii): points with zero coordinates, only |y| can be localized. (2) Lemma 3 (a): for k ≥ 1 x₀ is automatically regular at the scale r_k; the gain 2^{−4B′k} against r_k^{2n}. (3) The top scale: Hölder's inequality with (3.1). (4) Case 1: ν(Q) ≤ Cν(Q_w) from the lower bound v ≥ cν(S)/w(S). (5) B8.4: that 𝒜 is not used anywhere else in [A] when there are no common point masses. (6) The order of the constants.
*Sources.* The equivalence with one pair a, b in all terms, also for common point masses, is known for n = 1 (sheet, Theorem `t:line`; for the Hilbert transform arXiv:2612.37913) and for the vector of Riesz transforms (arXiv:2612.37913, unrefereed, not used). New as far as we can tell: n ≥ 2 and other kernels. The compactness argument in Lemma 1 is the one of the sheet (Theorem `t:locA`), written out.
