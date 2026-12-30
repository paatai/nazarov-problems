Curated by Paata Ivanisvili

# The Steiner point and the centroid of the boundary, compared with the mean width: d = 3 and d ≥ 6

30 December 2026, 01:46 PT, version 3 (Section 3, the computer part of Part A, is now included; Sections 0–2 are unchanged except for the sentences on the state of the computation). This text proves the sharp bound for the distance |s(K)−c(∂K)| by the mean width of a convex body K ⊂ ℝ^d for d = 3 (Part A, computer assisted) and for all d ≥ 6 (Part B, by hand). **It does not settle d = 4 and d = 5.** As far as we know these two cases are open; Section 0.3 says where the proof of Part B fails there. The plane, d = 2, is a different problem and is not treated.

**Status.** Own result of this search, not from the literature. *Part B:* a shorter version was derived again by two readers. *Part A:* the theory of a shorter version was derived again by one reader, who has written this text; the program was read by another reader, who found a gap in it (an argument outside of a table did not lead to the rejection of a box). He corrected the program, wrote Section 3, and repeated the run over the whole range: all 17 parts ended with "PROVED", the last one on 30 December 2026 at 01:36 PT. **So Part A is proved, under the usual assumptions on computer arithmetic that are listed in Section 3.7.** Part B does not depend on any computation. **Sections 0–2 were derived again step by step from this text by a reader who had not worked on it, and by one more reader. Section 3 and the function `LBI` of the program were compared line by line with (2.15) by another reader (29 December 2026); his corrections are worked in. After that only the search for parameters and the main loop were changed (3.9), not `LBI`; this change was read by one more person. Not audited.**

**How to read it.** Section 0: statements, conventions, quoted results. Section 1: Part B. Section 2: Part A without the computer part; Section 2.7 says exactly what is taken from the program. Section 3: the program and the results of its run. Section 4: the other programs. Section 5: places where an error would be most likely. Parts A and B are independent of each other; both use Section 0.

---

## 0. Statements, conventions, quoted results

### 0.1. Conventions

A *convex body* is a compact convex set K ⊂ ℝ^d with interior points. (Sets without interior points: Section 0.6.) h_K(θ) = max_{x∈K}⟨x,θ⟩ for θ ∈ ℝ^d. σ is the rotation invariant probability measure on S^{d−1}, ω_k the volume of the unit ball of ℝ^k, |A| the Lebesgue measure or the surface area of A in the dimension that is clear from the context, dS the surface measure on ∂K, and ν the outer unit normal of K. It exists at almost every point of ∂K. We write
- s(K) = d∫h_K(θ)θ dσ(θ), the *Steiner point*;
- w̄(K) = 2∫h_K dσ, the *mean width*;
- c(∂K) = |∂K|^{−1}∫_{∂K}x dS, the *centroid of the boundary*;
- γ_d = ∫|⟨θ,e⟩|dσ(θ), |e| = 1. This is the mean width of a segment of length 1, because the support function of [−e/2,e/2] is ½|⟨θ,e⟩|. γ₃ = ½.

The same formulas define h, s and w̄ for compact convex sets without interior points. In a linear subspace L the numbers s(A), w̄(A) of A ⊂ L are formed in L, if nothing else is said.

**The direction u.** Fix a unit vector u. For x ∈ ℝ^d let x_u = ⟨x,u⟩ and x′ = x−x_uu ∈ u^⊥. We identify u^⊥ with ℝ^{d−1}. The *normalization* is:

(N) 0 ≤ x_u ≤ 1 for all x ∈ K, and both values are attained.

Under (N) let, for 0 ≤ y ≤ 1,
- K_y = {x′ : x ∈ K, x_u = y} ⊂ u^⊥ (section), K^y = {x ∈ K : x_u ≥ y} (upper part);
- v(y) = |K_y| (dimension d−1), p(y) = |∂K_y| (dimension d−2; perimeter for d = 3);
- S = |∂K|, c = c(∂K)_u.

For 0 < y < 1 the section K_y has interior points in u^⊥ and K^y has interior points in ℝ^d, because K contains an interior point and points of the heights 0 and 1.

### 0.2. Theorems

> **Theorem A (d = 3).** For every convex body K ⊂ ℝ³: |s(K)−c(∂K)| < w̄(K)/3. The constant 1/3 is best possible. *(The upper bound uses the computation of Section 3.)*
>
> **Theorem B (d ≥ 6).** For every convex body K ⊂ ℝ^d, d ≥ 6: |s(K)−c(∂K)| < ((d−2)/(2dγ_d))·w̄(K). The constant is best possible.

For d = 3 the constant of Theorem B is 1/(6γ₃) = 1/3. So both theorems have the same constant λ_d := (d−2)/(2dγ_d), that is λ_dγ_d = ½−1/d.

**Sharpness and equality.** Equality never occurs (strict inequality). The constant is best possible for every d ≥ 3 because of thin cones: let |u| = 1, 0 < ε < 1, and let K_ε be the convex hull of the point u and of the (d−1)-dimensional ball {x : x_u = 0, |x′| ≤ ε}. For ε → 0 the bodies K_ε tend to the segment [0,u] in the Hausdorff metric. s and w̄ are continuous in this metric (they are integrals of h_K), so s(K_ε) → u/2 and w̄(K_ε) → γ_d. The lateral surface of K_ε has the area ω_{d−1}ε^{d−2}√(1+ε²); on it the height x_u has the density (d−1)(1−y)^{d−2} on [0,1], whose mean is 1/d. The base has the area ω_{d−1}ε^{d−1} and the height 0. So c(∂K_ε)_u = (1/d)·√(1+ε²)/(√(1+ε²)+ε) → 1/d, and c(∂K_ε)′ = 0 by symmetry. Hence |s(K_ε)−c(∂K_ε)|/w̄(K_ε) → (½−1/d)/γ_d = λ_d. ∎

### 0.3. The cases d = 4, 5 are open; where the proof fails

Thin cones show that the best constant is at least λ_d for d = 4, 5, too. We know no body with a larger quotient, but we have no proof of the upper bound. The proof of Part B breaks down at two places.
1. *Step 1.1.* The contribution of the directions with ⟨θ,u⟩ > 0 is nonnegative because κ := √(2π)(½−1/d) ≥ √(2/π), that is d ≥ 2π/(π−2) = 5.503…. For d = 5 κ = 0.752, for d = 4 κ = 0.627, while √(2/π) = 0.798.
2. *Step 1.6.* Even if the first point could be repaired, the constants are too weak: the bracket n−Y(1+(n−1)/ϑ), n = d−1, which has to be larger than d/n, is (with A < 2d/(d−2) from 1.6) 2.73 for d = 6, but −7.2 for d = 5; for d = 4 ϑ = 1.07 is so close to 1 that the estimate gives nothing (−602).

The proof of Part A does not work for d = 4, 5 either: from the definition of φ in 2.0 on, Section 2 uses that the surface area (perimeter) of the section K_y is a linear functional of its support function. This is Cauchy's formula in the plane; for sections of dimension ≥ 3 it is false.

### 0.4. Facts that are used in both parts

**(F1) Gaussian form.** Let G be a standard Gaussian vector in ℝ^d. |G| and G/|G| are independent, G/|G| has the law σ, and E|G|² = d. So E f(G) = E|G|·∫f dσ for continuous f that are positively homogeneous of degree 1, and E f(G) = d∫f dσ for degree 2. Hence
 (0.1) s(K) = E[h_K(G)G], w̄(K) = 2E h_K(G)/E|G|, γ_d = E|⟨G,u⟩|/E|G| = √(2/π)/E|G|.

**(F2) The Steiner point lies in the set.** Let A be compact and convex. h_A is Lipschitz, so it has a gradient at almost every point; there ∇h_A(θ) is the only point x ∈ A with ⟨x,θ⟩ = h_A(θ). Gaussian integration by parts in (0.1) gives s(A) = E∇h_A(G). So s(A) is a mean of points of A, and s(A) ∈ A. If K satisfies (N), then s(K)_u < 1: always ∇h_K(θ)_u ≤ 1, and equality is impossible in the open set of all θ with h_K(θ) > max{⟨x,θ⟩ : x ∈ K, x_u = 1}. This set contains −u, because h_K(−u) = 0 > −1.

**(F3) Reduction to one direction.** s and c(∂·) commute with translations and dilations; w̄ is invariant under translations and homogeneous of degree 1, and w̄(K) > 0. If s(K) = c(∂K), there is nothing to prove, since w̄(K) > 0. If s(K) ≠ c(∂K), let u be the direction of s(K)−c(∂K); then |s(K)−c(∂K)| = s(K)_u−c(∂K)_u, and after a translation and a dilation (N) holds. So Theorems A and B follow, if we show for every u and every K with (N):
 (0.2) s(K)_u−λ_dw̄(K) < c.
In both parts we suppose c ≤ s(K)_u−λ_dw̄(K) and derive a contradiction.

**(F4) Sections and surface.** Let K satisfy (N).
(a) Let 0 < y < 1. A point x ∈ K of the height y lies in ∂K if and only if x′ lies in the boundary ∂K_y of K_y in u^⊥. Indeed, if x′ is an interior point of K_y, then x is an interior point of the convex hull of a small (d−1)-dimensional ball in K_y+yu around x and of two points of K with the heights 0 and 1; the converse is obvious. So ∂K∩{x_u = y} = ∂K_y+yu. At a boundary point x with 0 < x_u < 1 a normal ν is never ±u, because ν = u would mean x_u = max_K x_u = 1, and ν = −u would mean x_u = 0. ∂K is a Lipschitz surface, and the tangential gradient of the function x_u on ∂K has the length √(1−ν_u²) = |ν′|. So by the co-area formula (Q5), with g·|ν′|^{−1} in the place of g, we have for Borel functions g ≥ 0, and then also for integrable g, and for 0 ≤ y₁ < y₂ ≤ 1 (|ν′|^{−1} := 1 on the null set where ν does not exist)
 (0.3) ∫_{∂K∩{y₁<x_u<y₂}}g dS = ∫_{y₁}^{y₂}∫_{∂K_y}g·|ν′|^{−1}dℋ^{d−2}dy.
Applied to the null set where ν does not exist, this shows: for almost every y the normal ν exists at ℋ^{d−2}-almost every point of ∂K_y. At such points put ω = ν′/|ν′| and τ = −ν_u/|ν′|. Then |ν′|^{−1} = √(1+τ²), and ω is the outer unit normal of K_y in u^⊥, because ⟨x̃′−x′,ν′⟩ = ⟨x̃−x,ν⟩ ≤ 0 for all x̃ ∈ K of the same height.
(b) The divergence theorem in K_y gives ∫_{∂K_y}ω = 0 and ∫_{∂K_y}⟨x′−q,ω⟩ = (d−1)v(y) for every q ∈ u^⊥. The divergence theorem for the constant field u in K∩{y₁ < x_u < y₂} gives v(y₂)−v(y₁) = −∫_{∂K∩{y₁<x_u<y₂}}ν_u dS. By (0.3)
 (0.4) v is locally absolutely continuous on (0,1), and v′(y) = ∫_{∂K_y}τ dℋ^{d−2} for almost every y.
v is continuous on [0,1]: v^{1/(d−1)} is concave by the Brunn–Minkowski inequality, so v(0) ≤ lim_{y→0}v(y); K is closed, so v(0) ≥ limsup_{y→0}v(y); at y = 1 in the same way.
(c) *Supporting planes.* Let p₀, p₁ ∈ K have the heights 0 and 1, let a = p₁′−p₀′ and q_y = p₀′+ya. Since (1−y)p₀+yp₁ ∈ K, we have q_y ∈ K_y. At a point x ∈ ∂K of height y ∈ (0,1) with the normal ν put r = ⟨x′−q_y,ω⟩. Then r ≥ 0, since ω is an outer normal of K_y at x′, and
 (0.5) τ ≥ ⟨a,ω⟩−r/(1−y).
Indeed p₁ ∈ K gives 0 ≥ ⟨p₁−x,ν⟩/|ν′| = ⟨p₁′−x′,ω⟩−(1−y)τ, and p₁′−x′ = (1−y)a−(x′−q_y).
(d) *The surface above a height.* For 0 < y < 1 the boundary of K^y consists of ∂K∩{x_u > y} and of the lid {x ∈ K : x_u = y}, up to a null set, with the normal −u on the lid. So |∂K^y| = |∂K∩{x_u > y}|+v(y). Since 0 ≤ x_u ≤ 1, ∫_{∂K}x_u dS = ∫₀¹|∂K∩{x_u > y}|dy, that is,
 (0.6) S·c = ∫₀¹|∂K^y|dy−|K|.
(e) *Inclusions.* By convexity (1−s)K_y+sK_z ⊂ K_{(1−s)y+sz} and (1−s)K^y+sK^z ⊂ K^{(1−s)y+sz} for 0 ≤ s ≤ 1. So y ↦ h_{K_y}(ω) is concave on [0,1] for every ω. It is also continuous on [0,1]: concavity gives h_{K_0}(ω) ≤ lim_{y→0}h_{K_y}(ω), and the opposite inequality holds because K is closed; at y = 1 in the same way.

### 0.5. Quoted results

- **(Q1) Mixed volumes.** For a convex body K and a compact convex set C in ℝ^d let V(K[d−1],C) = (1/d)∫_{∂K}h_C(ν)dS. This number does not change if K is translated; it is homogeneous of degree d−1 in K; and V(K[d−1],C) ≤ V(L[d−1],C) if K ⊂ L. For the unit ball C it is |∂K|/d; so the surface area is monotone.
- **(Q2) Brunn–Minkowski inequality for the surface area.** For convex bodies A, B ⊂ ℝ^k, k ≥ 2, and 0 ≤ s ≤ 1: |∂((1−s)A+sB)|^{1/(k−1)} ≥ (1−s)|∂A|^{1/(k−1)}+s|∂B|^{1/(k−1)}. For the volume: |(1−s)A+sB|^{1/k} ≥ (1−s)|A|^{1/k}+s|B|^{1/k}, also for compact convex sets without interior points.
- **(Q3) Isoperimetric inequality.** |∂A| ≥ kω_k^{1/k}|A|^{(k−1)/k} for convex bodies A ⊂ ℝ^k.
- **(Q4) Surface area and mean width.** |∂A| ≤ kω_k(w̄(A)/2)^{k−1} for convex bodies A ⊂ ℝ^k (a case of the Alexandrov–Fenchel inequalities). For k = 2 there is equality: Cauchy's formula says that the perimeter of A ⊂ ℝ² is 2π·E_ωh_A(ω), where ω is uniformly distributed on S¹. (It holds for all compact convex A ⊂ ℝ², if the perimeter of a segment is twice its length and that of a point is 0.)
- **(Q5) Co-area formula and divergence theorem.** Let M ⊂ ℝ^d be a (d−1)-dimensional Lipschitz surface of finite area, f: M → ℝ a Lipschitz function, ∇_Mf its tangential gradient (it exists almost everywhere), and g ≥ 0 a Borel function on M. Then ∫_Mg|∇_Mf|dS = ∫_ℝ∫_{M∩{f=y}}g dℋ^{d−2}dy. Let Ω be a bounded domain with Lipschitz boundary and outer unit normal ν, and X a vector field of class C¹ in a neighbourhood of the closure of Ω. Then ∫_{∂Ω}⟨X,ν⟩dS = ∫_Ωdiv X dx.

Sources. R. Schneider, *Convex Bodies: The Brunn–Minkowski Theory*, 2nd ed., Cambridge University Press 2014: mixed volumes and their monotonicity (Q1); the general Brunn–Minkowski theorem for mixed volumes, applied to the surface area, and the Brunn–Minkowski theorem (Q2); the isoperimetric inequality (Q3); the inequalities between the quermassintegrals, a consequence of the Alexandrov–Fenchel inequality, and Cauchy's formula for the perimeter (Q4). H. Federer, *Geometric Measure Theory*, Springer 1969, and L. C. Evans, R. F. Gariepy, *Measure Theory and Fine Properties of Functions*, CRC Press 1992: the co-area formula and the Gauss–Green theorem (Q5). (We give the usual names and no section numbers, because we have not compared the numbers with the books.) Nothing else is quoted.

### 0.6. Bodies without interior points; corners and flat pieces

Compact convex sets without interior points are excluded: for them ∂K = K, and c(∂K) is not defined by the formula in 0.1. If dim K = d−1, one may define c(∂K) as the centroid of K. This is the limit of c(∂(K+εB)) for ε → 0, B the unit ball, because the surface measure of K+εB tends weakly to twice the Lebesgue measure of K. As s and w̄ are continuous, Theorems A and B then give the inequality with ≤ for such K. We do not claim the strict inequality there.

Corners, edges and flat pieces of ∂K are allowed. Only the existence of ν almost everywhere is used. The end sections K_0 and K_1 may be points, segments or sets with interior points; no step uses their interior.

### 0.7. Order of the choices

*Part B.* d is given; the numbers n, κ, c₁, ϑ, ξ(·) depend on d only. Then K and u are given. M and T are defined by K. The height h at which K is cut is chosen after K: h = M.

*Part A.* K and u are given; they determine four numbers (m,a,T,z). The numbers λ, σ, θ, κ₀, κ₁, ξ and the function q in Section 2.6 are chosen afterwards. They depend only on a box in ℝ⁴ that contains (m,a,T,z), not on K itself; so finitely many choices suffice. For m ≤ 10^{−5} no choice depends on more than m and T.

**Letters.** Parts A and B use their letters independently of each other. (So Q is |K|/S in Part B and a box in Part A; h is a height in Part B and a support function in 2.2.) From Section 2.6 on σ is a positive number, the multiplier of formula (2.1); the measure σ of 0.1 does not occur there. s(y,ω) in 2.6 is a function, not a Steiner point. In Part A T is one chosen maximum point of φ; everything holds for each choice.

---

## 1. Part B: proof of Theorem B (d ≥ 6)

Let d ≥ 6, n = d−1 ≥ 5, λ = λ_d = (d−2)/(2dγ_d). Let g_n = E|G′|, G′ a standard Gaussian vector in ℝⁿ, and
 κ = √(2π)(½−1/d), c₁ = (κ/2+1/√(2π))·g_n, ϑ = (d/n)(c₁−1/n), ξ(x) = (1/n+(n/d)x)/c₁ for 0 ≤ x ≤ 1.
These numbers depend on d only. Let K satisfy (N). We suppose
 (1.0) c ≤ s(K)_u−λw̄(K)
and derive a contradiction; by (F3) this proves Theorem B.

### 1.1. A formula for s(K)_u−λw̄(K)

Write G = tu+G′ with t standard normal, G′ standard Gaussian in u^⊥, independent. By (0.1) and 2λ/E|G| = 2λγ_d/√(2/π) = κ,
 s(K)_u−λw̄(K) = E[(t−κ)h_K(G)].
*Symmetrization.* Let K* = {x_uu−x′ : x ∈ K} and K̃ = ½(K+K*). Then h_{K*}(tu+G′) = h_K(tu−G′), and G′ and −G′ have the same law; so h_K may be replaced by h_{K̃} in the last formula. (K̃ is used only here, for s and w̄, not for c(∂K).) If p₀ ∈ K has the height 0, then ½(p₀+p₀*) = 0; so 0 ∈ K̃, and in the same way u ∈ K̃. On K̃ we have 0 ≤ x_u ≤ 1.

For fixed G′ let ψ(t) = h_{K̃}(tu+G′)−t⁺. As 0, u ∈ K̃, h_{K̃}(tu+G′) ≥ max(⟨0,G′⟩,t) = t⁺ for all t, that is ψ ≥ 0. The function t ↦ h_{K̃}(tu+G′) is a maximum of affine functions with slopes x_u ∈ [0,1]. So ψ does not decrease on (−∞,0] and does not increase on [0,∞). Since E[(t−κ)t⁺] = ½−κ/√(2π) = 1/d,
 (1.1) s(K)_u−λw̄(K) = 1/d−𝓛, 𝓛 := E[(κ−t)ψ(t)].
*The part t > 0.* Here (κ−t)(ψ(t)−ψ(κ)) ≥ 0 for every t > 0. So for each G′ the integral over t > 0 against the normal law is at least ψ(κ)·E[(κ−t)1_{t>0}] = ψ(κ)(κ/2−1/√(2π)). This is ≥ 0, because κ ≥ √(2/π) for d ≥ 6 (0.8355 > 0.7979 for d = 6, and κ increases with d).
*The part t < 0.* Here κ−t > 0. Let 0 ≤ y ≤ 1. If x₁, x₂ ∈ K have the height y, then ½(x₁+x₂*) ∈ K̃ has the height y and the horizontal part ½(x₁′−x₂′). So for t < 0
 ψ(t) = h_{K̃}(tu+G′) ≥ ty+½(h_{K_y}(G′)+h_{K_y}(−G′)).
The mean of the last term over G′ is E h_{K_y}(G′) = g_n·b̄(y), b̄(y) := ½w̄(K_y), with w̄ formed in u^⊥ (by (0.1) in ℝⁿ). Now E[(κ−t)1_{t<0}] = κ/2+1/√(2π) and E[(κ−t)t1_{t<0}] = −κ/√(2π)−½ = −(1−1/d) = −n/d. With the part t > 0 this gives
 (1.2) 𝓛 ≥ 0, and 𝓛 ≥ c₁b̄(y)−(n/d)y for every y ∈ [0,1].

### 1.2. A lower bound for c

Let Q = |K|/S and F(y) = (|∂K^y|/S)^{1/n} for 0 ≤ y < 1; so F(0) = 1. By (F4)(e), the monotonicity of the surface area (Q1) and (Q2) with k = d, F is concave on [0,1); moreover 0 ≤ F ≤ 1. Fix h ∈ (0,1) and put f = F(h) ≤ 1. For h < y₁ < 1 concavity and F(y₁) ≥ 0 give f ≥ 1−h/y₁; so f ≥ 1−h. In the same way (y₁ → 1) F(y) ≥ f(1−y)/(1−h) on [h,1), and F(y) ≥ 1−(1−f)y/h on [0,h]. The integral of the n-th power of the last function over [0,h] is (h/(n+1))(1+f+…+fⁿ). So by (0.6), with n+1 = d,
 c+Q = ∫₀¹Fⁿdy ≥ (1/d)[h(1+f+…+fⁿ)+(1−h)fⁿ] = (1/d)[h(1+f+…+f^{n−1})+fⁿ], that is
 (1.3) c ≥ 1/d−Q+D(h), D(h) := (1/d)[h(1+f+…+f^{n−1})−(1−fⁿ)] ≥ 0.
D(h) ≥ 0, because 1−fⁿ = (1−f)(1+f+…+f^{n−1}) and 1−f ≤ h.

### 1.3. The surface below the height h

Fix points p₀, p₁ ∈ K of the heights 0 and 1, a = p₁′−p₀′ and q_z as in (F4)(c), and A = √(1+|a|²) = |p₁−p₀|. *For 0 < h < 1*
 (1.4) S−|∂K^h| ≤ ∫₀^h[A·p(z)+2n·v(z)/(1−z)]dz.
*Proof.* The set ∂K∩{x_u ≤ h} consists of the bottom K_0, of area v(0), of the part 0 < x_u < h, and of a null set. By (F4)(d), (0.3), and (0.4) with the continuity of v at 0,
 S−|∂K^h| = |∂K∩{x_u ≤ h}|−v(h) = v(0)−v(h)+∫₀^h∫_{∂K_z}√(1+τ²) = ∫₀^h∫_{∂K_z}(√(1+τ²)−τ).
The function j(x) = √(1+x²)−x satisfies −2 < j′ < 0. By (0.5) τ ≥ ⟨a,ω⟩−r/(1−z) with r ≥ 0; so j(τ) ≤ j(⟨a,ω⟩)+2r/(1−z) ≤ A−⟨a,ω⟩+2r/(1−z). Integrate over ∂K_z: by (F4)(b) ∫⟨a,ω⟩ = 0 and ∫r = n·v(z). ∎

### 1.4. The radius of the sections

For 0 < z < 1 let ϱ(z) = (p(z)/(nω_n))^{1/(n−1)}; this is the radius of a ball in ℝⁿ with the surface area p(z). By (F4)(e), monotonicity and (Q2) with k = n, ϱ is concave on (0,1). It is bounded and positive, so it extends to a continuous concave function on [0,1]. Let M = max ϱ = ϱ(T) > 0.
- By (Q3) in ℝⁿ v(z) ≤ ω_nϱ(z)ⁿ, that is (1.5) n·v(z) ≤ p(z)ϱ(z).
- By (Q4) in ℝⁿ ϱ(z) ≤ b̄(z) for 0 < z < 1. b̄ is continuous on [0,1] by (F4)(e), so ϱ ≤ b̄ on [0,1], also at T if T = 0 or 1.
- (0.3) with g = 1 and |ν′| ≤ 1 gives S ≥ ∫₀¹p dz. So |K| = ∫₀¹v ≤ (M/n)∫₀¹p ≤ (M/n)S, that is (1.6) Q ≤ M/n.

### 1.5. The cut at the height M

By (1.0), (1.1) and (1.3), for every h ∈ (0,1),
 (1.7) 0 ≤ 𝓛 ≤ 1/d−c ≤ Q−D(h) ≤ M/n.
So (1.2) gives b̄(y) ≤ (M/n+(n/d)y)/c₁ for all y ∈ [0,1]. For y = T this says M ≤ b̄(T) ≤ (M/n+(n/d)T)/c₁, that is **M ≤ T/ϑ**. In 1.6 we shall see that ϑ > 1. So 0 < M < T ≤ 1, and we may take **h = M**.

*Sections below h.* For z = Mx, 0 ≤ x ≤ 1: ϱ(z) ≤ b̄(z) ≤ Mξ(x). Since M ≤ 1/ϑ, also ϱ(z)/(1−z) ≤ Mξ(1)/(1−M) ≤ ξ(1)/(ϑ−1). Let p_T = nω_nM^{n−1}; so p(z) = p_T(ϱ(z)/M)^{n−1} ≤ p_Tξ(x)^{n−1}. By (1.4) and (1.5)
 S−|∂K^h| ≤ ∫₀^Mp(z)[A+2ϱ(z)/(1−z)]dz ≤ p_TM·(A+2ξ(1)/(ϑ−1))·∫₀¹ξ^{n−1}dx.
*Surface above h.* By (0.3) |∂K^h| ≥ ∫_h¹p dz. As ϱ is concave and ≥ 0, ϱ(z) ≥ Mz/T on [0,T] and ϱ(z) ≥ M(1−z)/(1−T) on [T,1] (if T < 1). So
 |∂K^h| ≥ p_T[∫_h^T(z/T)^{n−1}dz+∫_T¹((1−z)/(1−T))^{n−1}dz] = (p_T/n)[1−T(h/T)ⁿ] ≥ (p_T/n)(1−ϑ^{−n}),
because h/T = M/T ≤ 1/ϑ and T ≤ 1.
*Together.* 1−fⁿ = (S−|∂K^h|)/S ≤ (S−|∂K^h|)/|∂K^h| ≤ MY with
 Y := n(A+2ξ(1)/(ϑ−1))·∫₀¹ξ^{n−1}dx/(1−ϑ^{−n}).
As 0 ≤ f ≤ 1, all powers f^j with 0 < j < n are ≥ fⁿ; so 1+f+…+f^{n−1} ≥ 1+(n−1)fⁿ ≥ n−(n−1)MY. Hence
 (1.8) D(M) ≥ (1/d)[M(n−(n−1)MY)−MY] ≥ (M/d)[n−Y(1+(n−1)/ϑ)].

### 1.6. The numbers

*Bound for A.* K contains the segment [p₀,p₁] of length A, so w̄(K) ≥ γ_dA. By (1.0) and s(K)_u ≤ 1 we get 0 < c ≤ 1−λγ_dA = 1−(½−1/d)A. (c > 0, because x_u > 0 on a part of ∂K of positive area.) So A < 2d/(d−2) ≤ 3 for d ≥ 6.

*The integral.* ξ is linear with the slope n/(dc₁), and c₁ξ(1) = 1/n+n/d. So
 n∫₀¹ξ^{n−1}dx = (dc₁/n)(ξ(1)ⁿ−ξ(0)ⁿ) ≤ (dc₁/n)ξ(1)ⁿ = (1+d/n²)ξ(1)^{n−1}.

*d = 6, n = 5.* g₅ = 8√2/(3√π), hence c₁ = 8/9+8/(3π) = 1.73771…. So ϑ = 1.84525…, ξ(1) = (31/30)/c₁ = 0.59465…. Therefore
 Y ≤ (3+2·0.5947/0.8452)·1.24·0.5947⁴/(1−1.8452^{−5}) < 0.7172,
 n−Y(1+(n−1)/ϑ) ≥ 5−0.7172·(1+4/1.8452) > 2.7 > 6/5 = d/n.

*d ≥ 7, n ≥ 6.* κ increases with d, and g_n increases with n. So c₁ is at least its value for d = 7, which is (15/16)(5π/14+1) = 1.98937… (g₆ = 15√(2π)/16). Next, ϑ = (1+1/n)(c₁−1/n) = c₁+(c₁−1)/n−1/n² ≥ c₁ > 1.989, because c₁−1 > 1/n. Further ξ(1) = (1+1/(nd))/c₁ ≤ (43/42)/1.989 < 0.5148. Since d/n² = 1/n+1/n² decreases with n and ξ(1) < 1,
 Y ≤ (3+2·0.5148/0.989)·(43/36)·0.5148⁵/(1−1.989^{−6}) < 0.18,
 n−Y(1+(n−1)/ϑ) ≥ n−0.18(1+(n−1)/1.989) > 0.9n−0.1 ≥ 5.3 > 7/6 ≥ d/n.

So in all cases ϑ > 1, and the bracket in (1.8) is larger than d/n. Hence D(M) > M/n ≥ Q by (1.6), and (1.7) with h = M gives 0 ≤ 𝓛 ≤ Q−D(M) < 0. This is a contradiction, and Theorem B is proved. The constant is best possible by 0.2. ∎

*Where d ≥ 6 is used:* in 1.1 (κ ≥ √(2/π)) and in 1.6. The numbers in 1.6 can be checked with a pocket calculator; they are also in `code/higher1_constants.py` (interval arithmetic).

---

## 2. Part A: proof of Theorem A (d = 3), without the computer part

### 2.0. Notation and plan

Let d = 3 and let K satisfy (N). Put
 z := s(K)_u−w̄(K)/3.
By (F3) and λ₃ = 1/3 we have to show z < c. **We suppose**
 (2.0) c ≤ z
and derive a contradiction. (Where (2.0) is used, we say so.)

ω denotes a point of the unit circle S¹ ⊂ u^⊥, E_ω the mean over S¹. For 0 ≤ y ≤ 1 let
 b_ω(y) = h_{K_y}(ω), φ(y) = E_ωb_ω(y) = p(y)/(2π) (Cauchy's formula, (Q4)).
By (F4)(e) b_ω is concave and continuous on [0,1]. So b_ω′ exists except for countably many y, does not increase, and is integrable. φ is concave, continuous and ≥ 0. (b_ω(y) is Lipschitz in ω and continuous in y, so it is continuous in (ω,y); all functions of (ω,y) below are measurable.)

*Plan.* 2.1: an exact formula for z in terms of the slopes b_ω′. 2.2 and 2.3: a lower bound for S(c−z) that contains only φ, z, a parameter λ and one further number a ("shear"); with (2.0) it gives the inequality (I). 2.4: K enters through four numbers (m,a,T,z) of a bounded range. 2.5 and 2.6: for all K whose four numbers lie in a small box, (I) contradicts the formula of 2.1, if a certain explicit number is positive. 2.7: what the program has to find, for boxes that cover the range with m ≥ 10^{−6}. 2.8 and 2.9: the range m ≤ 10^{−5} by hand. 2.10: conclusion.

**The function e.** For real β let
 e(β) = β/(2√(1+β²))−πβ/12−(β/6)·arctan β.
Then
 e′(β) = ½(1+β²)^{−3/2}−π/12−(1/6)arctan β−(1/6)β/(1+β²),
 e″(β) = −(1+β²)^{−2}·[(3/2)β/√(1+β²)+1/3].
(e1) e″ has exactly one zero, β_* = −2/√77 = −0.22792… (where β/√(1+β²) = −2/9). e″ > 0 for β < β_*, and e″ < 0 for β > β_*. In particular e is concave on [−0.2279,∞).
(e2) e(0) = 0, e′(0) = E₀ := ½−π/12 = 0.23820…, e′ → 0 for β → −∞, e′ → −π/6 for β → ∞. By (e1) e′ > 0 on (−∞,0], so **e increases on (−∞,0]**; and −π/6 < e′ ≤ e′(β_*) < 0.2751, so |e′| < π/6 and |e(β)| ≤ (π/6)|β|.
(e3) max e < 0.055841. On (−∞,0] e ≤ 0. On [0,∞) e is concave; e(0.4265) = 0.0558404…, 0 < e′(0.4265) < 10^{−7}, e′(0.43) < 0. So e < 0.055841 on [0,0.43] by the tangent at 0.4265, and e decreases on [0.43,∞).
(e4) e(β)+(π/6)β = β/(2√(1+β²))+(β/6)(π/2−arctan β) → ½+1/6 = 2/3 for β → ∞. For real q and s let
 𝖤(q,s) := sup{e(β)+qβ : β ≥ −s}.
It is finite for q ≤ π/6 and +∞ for q > π/6, and it does not decrease if s increases.

### 2.1. The formula for z

 (2.1) z = 1/3+E_ω∫₀¹e(b_ω′(y))dy−(π/6)φ(0).

*Proof.* By definition z = ∫h_K(v)(3v_u−2/3)dσ(v). Write v = sin χ·u+cos χ·ω, |χ| ≤ π/2; then dσ = ½cos χ dχ × (uniform measure in ω). Every x ∈ K has the form yu+x′ with x′ ∈ K_y; so with t = tan χ
 h_K(v) = max_{0≤y≤1}(y sin χ+b_ω(y)cos χ) = cos χ·G_ω(t), G_ω(t) = max_{0≤y≤1}(b_ω(y)+ty).
Since y ↦ b_ω(y)+ty is concave with the non-increasing derivative b_ω′+t, its maximum is
 G_ω(t) = b_ω(0)+∫₀¹(t+b_ω′(y))⁺dy.
From dχ = dt/(1+t²), cos²χ = (1+t²)^{−1}, sin χ = t(1+t²)^{−1/2} we get z = E_ω∫_{−∞}^∞G_ω(t)k(t)dt with
 k(t) = (3/2)t(1+t²)^{−5/2}−(1/3)(1+t²)^{−2}.
As |k(t)| ≤ C(1+|t|)^{−4} and |G_ω(t)| ≤ C(1+|t|) with a constant C (independent of ω), everything converges absolutely, and Fubini's theorem gives
 z = E_ωb_ω(0)·∫k dt+E_ω∫₀¹Ẽ(b_ω′(y))dy, Ẽ(β) := ∫_{−β}^∞(t+β)k(t)dt.
Here ∫k dt = −(1/3)·(π/2) = −π/6. To compute Ẽ note that Ẽ(0) = ∫₀^∞tk(t)dt = (3/2)·(1/3)−(1/3)·(1/2) = 1/3 and
 Ẽ′(β) = ∫_{−β}^∞k(t)dt = ½(1+β²)^{−3/2}−(1/6)[π/2+arctan β+β/(1+β²)] = e′(β),
because ∫_x^∞(3/2)t(1+t²)^{−5/2}dt = ½(1+x²)^{−3/2} and ∫_x^∞(1+t²)^{−2}dt = ½[π/2−arctan x−x/(1+x²)]. So Ẽ = 1/3+e. ∎

### 2.2. A lower bound for S(c−z)

Let 0 < λ ≤ 1 and ε₀ = 1−√(1−λ²). For x ∈ ℝ³ let
 h(x) = |x|−λ|x′| if |x′| ≥ λ|x|, h(x) = √(1−λ²)·|x_u| if |x′| < λ|x|.
**h is the support function of a compact convex set C_λ, and h ≥ 0; C_1 = {0}.** (Geometrically: let e ⟂ u, |e| = 1. C_λ is the spindle that arises if the intersection of the two unit discs with the centres ±λe in the plane of e and u is rotated about the axis ℝu. The first formula for h belongs to the arcs, the second one to the vertices ±√(1−λ²)u.) *Proof.* h is positively homogeneous of degree 1 and h ≥ 0. For λ = 1 the first case means x_u = 0, so h = 0. Let λ < 1. If |x′| = λ|x|, then |x_u| = √(1−λ²)|x| and both formulas give (1−λ²)|x|; so h is continuous. Its gradient is continuous outside 0: at such a point the gradient of |x|−λ|x′| has the horizontal part x′(1/|x|−λ/|x′|) = 0 and the vertical part x_u/|x| = ±√(1−λ²), as the gradient of √(1−λ²)|x_u|. (In the second region x_u ≠ 0; near x_u = 0, x ≠ 0, the first formula holds.) In the first region the Hessian of |x|−λ|x′| vanishes on x, and on x^⊥ it has the eigenvalues 1/|x| (in the plane of u and x′) and 1/|x|−λ/|x′| ≥ 0 (orthogonal to that plane). In the second region h is linear on each half. A line that does not contain 0 meets the cone |x′| = λ|x| in at most two points; so along it h is C¹ and its derivative does not decrease. On a line through 0 h is |x| times a constant ≥ 0 on each half, thus convex. So h is convex and homogeneous, that is, a support function. ∎

For unit vectors ν this means
 (2.2) 1 = λ|ν′|+h_{C_λ}(ν)+ε(ν), ε(ν) := 1−λ|ν′|−√(1−λ²)|ν_u| if |ν′| < λ, ε(ν) := 0 otherwise.
By the Cauchy–Schwarz inequality ε ≥ 0; and ε(±u) = ε₀.

For a compact convex set C let F_C(y) = ∫_{∂K^y}h_C(ν)dS = 3V(K^y[2],C), 0 ≤ y < 1. Let p₁ ∈ K have the height 1. Then K^y ⊃ (1−y)K+yp₁; so by (Q1)
 (2.3) F_C(y) ≥ (1−y)²F_C(0), hence ∫₀¹F_C dy−zF_C(0) ≥ (1/3−z)F_C(0).

By (0.6) S(c−z) = ∫₀¹|∂K^y|dy−z|∂K^0|−|K|. Insert (2.2) under the integral |∂K^y| = ∫_{∂K^y}1 dS. There are three contributions.
1. *λ|ν′|.* On the lid of K^y and on the faces in the heights 0 and 1 ν′ = 0. So (0.3) gives ∫_{∂K^y}|ν′|dS = ∫_y¹p(t)dt, and the contribution is λ[∫₀¹∫_y¹p dt dy−z∫₀¹p dt] = λ∫₀¹(y−z)p(y)dy.
2. *h_{C_λ}.* By (2.3) the contribution is ≥ (1/3−z)F_{C_λ}(0). This is ≥ 0 if z ≤ 1/3, because h_{C_λ} ≥ 0; and it is 0 if λ = 1.
3. *ε.* On the lid ε = ε₀. So ∫_{∂K^y}ε dS = ∫_{∂K∩{x_u>y}}ε dS+ε₀v(y), and the contribution is ∫_{∂K}(x_u−z)ε(ν)dS+ε₀|K| ≥ ε₀|K|−J with
 J := ∫_{∂K∩{x_u<z}}(z−x_u)ε(ν)dS.
Altogether, **if z ≤ 1/3 or λ = 1**,
 (2.4) S(c−z) ≥ λ∫₀¹(y−z)p(y)dy−(1−ε₀)|K|−J.
This is the only place where z ≤ 1/3 is needed for λ < 1.

### 2.3. The estimate of J, and the inequality (I)

Let 0 < z < 1. (Under (2.0) this holds by formula (2.9) below, whose proof uses only 2.1 and 2.2.) Let p₀′ = s(K_0) and p₁′ = s(K_1) be the Steiner points of the end sections, formed in u^⊥. By (F2) p₀′ ∈ K_0 and p₁′ ∈ K_1. Let 𝐚 = p₁′−p₀′, a = |𝐚|, q_y = p₀′+y𝐚 ∈ K_y, and
 t_ω = ⟨𝐚,ω⟩ = a·c_ω, c_ω = ⟨ω,𝐚/a⟩ (if a = 0, take any fixed unit vector of u^⊥ in the place of 𝐚/a).
We use (F4)(a)–(c) with these points. At boundary points of height y ∈ (0,1) with a normal ν let τ = −ν_u/|ν′|, ω = ν′/|ν′|, r = ⟨x′−q_y,ω⟩ ≥ 0 and τ° = τ−t_ω. By (0.5) τ° ≥ −r/(1−y). By (F4)(b) with d−1 = 2, for almost every y ∫_{∂K_y}t_ω = 0, ∫_{∂K_y}r = 2v(y), ∫_{∂K_y}τ = v′(y). So
 (2.5) ∫_{∂K_y}|τ°|dℋ¹ = ∫_{∂K_y}τ°+2∫_{∂K_y}max(−τ°,0) ≤ v′(y)+4v(y)/(1−y).

*The function ε̃.* For real τ let ε̃(τ) = ε̃_λ(τ) = √(1+τ²)−λ−√(1−λ²)|τ| if |τ| > √(1−λ²)/λ, and ε̃(τ) = 0 otherwise. As |ν′| = (1+τ²)^{−1/2} and |ν_u| = |τ||ν′|, the condition |ν′| < λ means |τ| > √(1−λ²)/λ, and ε(ν)/|ν′| = ε̃(τ). ε̃ is even and ≥ 0. For τ > 0 beyond the threshold ε̃′(τ) = τ/√(1+τ²)−√(1−λ²); at the threshold this is 0, it increases, and its limit is ε₀. So 0 ≤ ε̃′ ≤ ε₀ on (0,∞). Since |t_ω| ≤ a,
 ε̃(τ) ≤ ε̃(|t_ω|)+ε₀·| |τ|−|t_ω| | ≤ ε̃(a)+ε₀|τ°|.

*J.* The bottom K_0 lies in the height 0, there ε(ν) = ε₀; it contributes zε₀v(0). For the rest use (0.3) with g = (z−x_u)ε(ν) and then (2.5):
 J ≤ zε₀v(0)+∫₀^z(z−y)[ε̃(a)p(y)+ε₀v′(y)+4ε₀v(y)/(1−y)]dy.
By (0.4) and the continuity of v at 0, ∫₀^z(z−y)v′(y)dy = −zv(0)+∫₀^zv dy. The term with v(0) cancels:
 (2.6) J ≤ ε₀∫₀^zv(y)[1+4(z−y)/(1−y)]dy+ε̃(a)∫₀^z(z−y)p(y)dy.

*Conclusion.* Insert (2.6) in (2.4), p = 2πφ, and the isoperimetric inequality (Q3) in the plane, v ≤ p²/(4π) = πφ². Let
 (2.7) ρ_{λ,z}(y) = 1−ε₀+ε₀[1+4(z−y)/(1−y)]·1_{y<z} ≥ 0,
 (2.8) 𝒜_λ := λ∫₀¹(y−z)φ dy−½∫₀¹ρ_{λ,z}φ²dy−ε̃_λ(a)∫₀^z(z−y)φ dy.
Then S(c−z) ≥ 2π𝒜_λ, if z ≤ 1/3 or λ = 1. (This does not use (2.0).) So (2.0) implies

 **(I) 𝒜_λ ≤ 0 for every λ ∈ (0,1], if z ≤ 1/3; and 𝒜_1 ≤ 0 also if z > 1/3.**

### 2.4. The four numbers and their ranges

Let m = max φ and let T ∈ [0,1] be a point with φ(T) = m. m > 0, because K has interior points. From now on K enters only through b_ω, φ and the four numbers (m,a,T,z).

 (2.9) *Under (2.0):* 1/6 < z < 1/3+0.055841, m < (6/π)(1−z), √(1+a²) < 6(1−z). *So m < 1.6 and a < 4.9.*

*Proof.* (i) c > 1/6. Let L(y) = |∂K∩{x_u > y}|, 0 < y < 1. Then ∫_{∂K^y}ν dS = 0 and ν = −u on the lid; so v(y) = ∫_{∂K∩{x_u>y}}ν_u dS < L(y), because ν_u < 1 at all points with 0 < x_u < 1. By (F4)(d) and (2.3) for the unit ball (F = surface area) L(y)+v(y) = |∂K^y| ≥ (1−y)²S. Hence L(y) > ½(1−y)²S, and Sc = ∫₀¹L dy > S/6. With (2.0) z > 1/6.
(ii) By (2.1), φ(0) ≥ 0 and (e3): z ≤ 1/3+max e < 1/3+0.055841.
(iii) For v = sin χ·u+cos χ·ω we have h_K(v) ≥ T sin χ+b_ω(T)cos χ. So w̄(K) = 2∫h_K dσ ≥ E_ω∫_{−π/2}^{π/2}(T sin χ+b_ω(T)cos χ)cos χ dχ = (π/2)φ(T) = (π/2)m. K contains the segment from p₀′ to p₁′+u, of length √(1+a²), so w̄(K) ≥ γ₃√(1+a²) = ½√(1+a²). Finally w̄(K)/3 = s(K)_u−z < 1−z by (F2). This gives the two bounds. With z > 1/6: m < 5/π < 1.6, √(1+a²) < 5, a < √24 < 4.9. ∎

*The support function without the shear.* Let
 (2.10) b°_ω(y) = b_ω(y)−⟨q_y,ω⟩.
As ⟨q_y,ω⟩ = ⟨p₀′,ω⟩+yt_ω, b°_ω is concave and continuous on [0,1], and b_ω′ = t_ω+b°_ω′. Since q_y ∈ K_y, 0 ≤ b°_ω(y) ≤ b_ω(y)+b_{−ω}(y), the width of K_y in the direction ω. The perimeter of a plane convex set is at least twice each of its widths. So
 (2.11) 0 ≤ b°_ω(y) ≤ p(y)/2 = πφ(y) ≤ πm, and E_ωb°_ω(y) = φ(y),
the latter because E_ωω = 0. For a concave function the slope b°_ω′(y) is at least the slope of the chord from y to 1; as b°_ω(1) ≥ 0,
 (2.12) b°_ω′(y) ≥ −b°_ω(y)/(1−y) ≥ −πφ(y)/(1−y) for 0 < y < 1.
Moreover s(A) = 2E_ω[h_A(ω)ω] for compact convex A ⊂ u^⊥ (0.1, d = 2). Apply this to K_1 and K_0 and take the component along 𝐚/a:
 (2.13) E_ω[c_ω∫₀¹b_ω′(y)dy] = E_ω[c_ω(b_ω(1)−b_ω(0))] = ½⟨p₁′−p₀′,𝐚/a⟩ = a/2.

### 2.5. Three lemmas on concave functions

**Lemma 1 (partial summation).** *Let φ be continuous, concave and non-decreasing on [0,T₀], and let g be a bounded measurable function on [0,T₀] with ∫₀^yg ≥ 0 for all y ∈ [0,T₀]. Then ∫₀^{T₀}φ′g dy ≥ 0.*
*Proof.* φ′ ≥ 0 does not increase and is integrable; so φ′g is integrable. For 0 < δ < T₀ let φ_δ = min(φ′,φ′(δ+)), a bounded non-increasing function ≥ 0. It is a uniform limit of finite sums Σc_i1_{[0,y_i)} with c_i ≥ 0 (up to countably many points), and ∫Σc_i1_{[0,y_i)}g = Σc_i∫₀^{y_i}g ≥ 0. So ∫φ_δg ≥ 0. Let δ → 0 (dominated convergence). ∎

In Lemmas 2 and 3 let 0 ≤ T̂ < 1 and V = 1−T̂. x⁺ = max(x,0), and 0·∞ = 0.

**Lemma 2 (hat functions).** *Let η be continuous and concave on [T̂,1], η(T̂) = 0, η(1) ≥ 0. Let w ≥ 0 be bounded and non-increasing on [T̂,1], λ > 0, ζ ∈ ℝ, k ≥ 0, and*
 α = −(λV/2)((1+2T̂)/3−ζ)+∫_{T̂}¹w(y)·(1−y)/V dy+k.
*Then* ∫_{T̂}¹[λ(y−ζ)−w(y)]η(y)dy−k·max η ≥ −(3(α⁺)²/(2λV))·η′(T̂+), *where η′(T̂+) ∈ [0,∞] is the right derivative.*
*Proof. Step 1.* For T̂ < P ≤ 1 let H_P be the function with H_P(T̂) = 0, H_P(P) = 1, H_P(1) = 0 (if P < 1) that is linear between these points; H_1(y) = (y−T̂)/V. *There is a measure ϖ ≥ 0 on (T̂,1] with η(y) = ∫H_P(y)dϖ(P) for T̂ < y < 1.* Let η₀ = η−η(1)H_1; it is concave and vanishes at T̂ and at 1; let μ = −dη₀′, a measure ≥ 0 on (T̂,1). For T̂ < y < 1 integration by parts gives
 ∫_{(T̂,y]}(P−T̂)dμ(P) = η₀(y)−(y−T̂)η₀′(y+), ∫_{(y,1)}(1−P)dμ(P) = η₀(y)+(1−y)η₀′(y+);
the boundary terms at T̂ and 1 vanish, because 0 ≤ (P−T̂)η₀′(P) ≤ η₀(P) → 0 for P → T̂ and 0 ≤ −(1−P)η₀′(P) ≤ η₀(P) → 0 for P → 1. Multiply the first equation by (1−y)/V, the second by (y−T̂)/V, and add: the terms with η₀′ cancel, and
 η₀(y) = ∫_{(T̂,1)}((P−T̂)(1−P)/V)·H_P(y)dμ(P),
since H_P(y) = (1−y)/(1−P) for P ≤ y and = (y−T̂)/(P−T̂) for P > y. So dϖ = ((P−T̂)(1−P)/V)dμ+η(1)δ_1; its mass is finite, because both integrals above are finite.
*Step 2.* ∫H_P = V/2, and the triangle under H_P has its centroid at (T̂+P+1)/3. So λ∫(y−ζ)H_P = (λV/2)((T̂+P+1)/3−ζ) = (λV/2)((1+2T̂)/3−ζ)+(λV/6)(P−T̂). Next, ∫wH_P ≤ ∫w(y)(1−y)/V dy: the function H_P−(1−y)/V has the integral 0; it increases on [T̂,P] from −1 to a value ≥ 0, and it is ≥ 0 on [P,1]. So it is ≤ 0 before some point y₀ and ≥ 0 after it; as w does not increase, ∫w(H_P−(1−y)/V) ≤ w(y₀)·0 = 0. Finally max η ≤ ∫dϖ, because H_P ≤ 1. Hence the left side of the claim is at least ∫[−α+(λV/6)(P−T̂)]dϖ(P).

*Step 3.* For x > 0: −α+(λV/6)x ≥ −(1/x)·x(α⁺−λVx/6)⁺ ≥ −(1/x)·3(α⁺)²/(2λV), because the function x(α⁺−λVx/6) has its maximum at x = 3α⁺/(λV), with the value 3(α⁺)²/(2λV). Put x = P−T̂ and integrate against ϖ. It remains to see that ∫dϖ(P)/(P−T̂) = η′(T̂+): for y ↓ T̂ the quotient H_P(y)/(y−T̂) increases to 1/(P−T̂), because H_P is concave and vanishes at T̂; so by monotone convergence η(y)/(y−T̂) = ∫H_P(y)/(y−T̂)dϖ(P) → ∫dϖ(P)/(P−T̂). ∎

**Lemma 3 (steep slopes).** *Let f be continuous, concave and ≥ 0 on [T̂,1], let s₂ ≥ f(T̂)/V and s₂ ≥ 0, and put η(y) = f(y)−f(T̂)(1−y)/V and X = max(−s₂−f′,0). Then η is concave, η(T̂) = 0, η(1) = f(1) ≥ 0, and*
(a) ∫_{T̂}¹X dy+f(1) ≤ max η;
(b) *for all real t, q₁ and all k₁ ≥ |q₁|, wherever f′ exists:* e(t+f′)+q₁·(t+f′) ≤ 𝖤(q₁,(s₂−t)⁺)+k₁X.

*Proof.* (a) f′ does not increase. So there is y₁ ∈ [T̂,1] with X = 0 on (T̂,y₁) and X = −s₂−f′ on (y₁,1). Hence ∫X+f(1) = −s₂(1−y₁)−(f(1)−f(y₁))+f(1) = f(y₁)−s₂(1−y₁) ≤ f(y₁)−f(T̂)(1−y₁)/V = η(y₁).
(b) Let β = t+f′. *If X = 0,* then β ≥ t−s₂ ≥ −(s₂−t)⁺, so β is admissible in the supremum 𝖤(q₁,(s₂−t)⁺). *If X > 0 and s₂ ≥ t,* then β = β₀−X with β₀ = t−s₂ ≤ 0. By (e2) e(β) ≤ e(β₀); and q₁β = q₁β₀−q₁X ≤ q₁β₀+k₁X. The point β₀ = −(s₂−t)⁺ is admissible. *If X > 0 and s₂ < t,* then (s₂−t)⁺ = 0 and 𝖤(q₁,0) ≥ e(0) = 0. If β ≥ 0, β is admissible. If β < 0, then e(β) < 0 by (e2), and q₁β ≤ k₁|β| = k₁(X−(t−s₂)) ≤ k₁X. ∎

### 2.6. The lower bound on a box

A *box* is a set Q = [m₁,m₂]×[a₁,a₂]×[T₁,T₂]×[z₁,z₂] with 0 < m₁ ≤ m₂, 0 ≤ a₁ ≤ a₂, 0 ≤ T₁ < T₂ ≤ 1, 0 < z₁ ≤ z₂ < 1, and T₁ > 0 if T₂ = 1. *K belongs to Q* means (m,a,T,z) ∈ Q for the four numbers of K (T some maximum point of φ).

**Base point.** *Case A, T₂ < 1:* T̂ = T₂, Δ = (T₂−T₁)/(1−T₁), μ₁ = m₁(1−Δ), D = 1. *Case B, T₂ = 1:* T̂ = T₁, Δ = 0, μ₁ = m₁T₁, D = 1/T₁. In both cases 0 < T̂ < 1. Let V = 1−T̂.

**Parameters for the box:** λ and σ with (H1), (H2) below. Let ε₀ = 1−√(1−λ²), ρ̂ = ρ_{λ,z₂} (2.7), ε̂ = ε̃_λ(a₂), and
 r₂ = ½∫_{T̂}¹ρ̂(y)((1−y)/V)²dy, r₁ = ∫_{T̂}¹ρ̂(y)(1+(1−y)/V)·(1−y)/V dy, r₀ = ∫_{T̂}¹(z₂−y)⁺(1−y)/V dy,
 s(y,ω) = (πm₂/(1−y)−a_ωc_ω)⁺ with a_ω = a₂ if c_ω < 0, and a_ω = a₁ if c_ω ≥ 0 (0 ≤ y ≤ T̂).

**Parameters for each end** ζ ∈ {z₁,z₂}: numbers θ, κ₀, κ₁, ξ and a function q on [0,T̂]; they may be different for the two ends. *Meaning:* σ is the multiplier of the identity (2.1), σξ that of (2.13), σκ₀ belongs to φ(1) ≥ 0, σ(π/6−θ) to φ(0) ≥ 0, and q to the fact that φ′ ≥ 0 does not increase on [0,T]. λ and σ have to be the same for both ends, because Ψ in Step 1 of the proof is affine in ζ only for fixed λ and σ. Let Λ(y) = ∫₀^y[λ(x−ζ)−½m₂ρ̂(x)−ε̂(z₂−x)⁺]dx.

**All hypotheses on the parameters:**
- (H1) 0 < λ ≤ 1, and λ = 1 if z₂ > 1/3;
- (H2) σ > 0;
- (H3) κ₀ ≥ 0, κ₁ ≥ 0, ξ ≥ 0, θ+ξ ≤ π/6 (so θ ≤ π/6; only this is used, and θ+ξ ≤ π/6 also follows from (H4) for y → 0), and −κ₀+ξ ≤ π/6;
- (H4) q is bounded and measurable, −κ₁ ≤ q(y) and q(y)+ξ ≤ π/6 for all y ∈ [0,T̂], and
 (2.14) σ∫₀^yq dx ≥ ∫₀^y(σθ+Λ)dx for all y ∈ [0,T̂].

(For example σq₁ = the derivative of the least concave majorant of y ↦ ∫₀^y(σθ+Λ), and q = max(q₁,−κ₁). κ₁ only serves to describe such a q.) The conditions q(y)+ξ ≤ π/6 and −κ₀+ξ ≤ π/6 are needed: they say that all values of 𝖤 in (2.15) are finite, because |c_ω| ≤ 1 and 𝖤(q,s) = +∞ for q > π/6, see (e4). Let
 L₀ = (λV/2)((1+2T̂)/3−ζ), α = −L₀+½m₂r₁+ε̂r₀+σ(κ₀+ξ),
and for real μ

 (2.15) 𝓗(ζ,μ) = μ(σθ+Λ(T̂)) − σ∫₀^{T̂}E_ω𝖤(q(y)+ξc_ω, s(y,ω))dy − m₂Δ·sup_{[T₁,T₂]}(σq−σθ−Λ)⁺
  + μ(L₀−ε̂r₀) − μ²r₂ + σκ₀μ − σV·E_ω𝖤(−κ₀+ξc_ω, s(T̂,ω)) − D·3m₂(α⁺)²/(2λV²)
  + ½σξa₁ + σ(ζ−1/3).

(In case B the third term is 0. c_ω may be replaced by cos ω, since only its distribution enters.)

> **Proposition 4.** *Let K satisfy (N) and belong to the box Q. Then for all parameters with (H1)–(H4)*
> 𝒜_λ ≥ min{𝓗(ζ,μ) : ζ ∈ {z₁,z₂}, μ ∈ {μ₁,m₂}}.

(2.0) is not used here. What is used is the definition of z through the formula (2.1). The idea: (2.1) says that a certain mean over the slopes b_ω′ has the value z; we subtract σ times this identity (a Lagrange multiplier) and then minimise over all possible slopes separately at each height.

*Proof of Proposition 4. Step 1 (worst values of z and a).* For z ≤ z₂ we have ρ_{λ,z} ≤ ρ̂ on [0,1]: for y < z because (z−y) ≤ (z₂−y); for z ≤ y < z₂ because ρ_{λ,z} = 1−ε₀; for y ≥ z₂ both are equal. Also (z−y)⁺ ≤ (z₂−y)⁺ and ε̃_λ(a) ≤ ε̂. As φ ≥ 0, 𝒜_λ ≥ Ψ(z), where for real ζ
 Ψ(ζ) := λ∫₀¹(y−ζ)φ dy−½∫₀¹ρ̂φ²dy−ε̂∫₀¹(z₂−y)⁺φ dy+σ(ζ−z).
Ψ is affine in ζ. So Ψ(z) ≥ min(Ψ(z₁),Ψ(z₂)). It remains to show for ζ ∈ {z₁,z₂} and μ := φ(T̂)
 (2.16) Ψ(ζ) ≥ 𝓗(ζ,μ), and μ₁ ≤ μ ≤ m₂.
This suffices, because 𝓗(ζ,·) is concave (a quadratic polynomial with the leading coefficient −r₂ ≤ 0), so its minimum over [μ₁,m₂] is attained at an end.

*The range of μ.* μ ≤ m ≤ m₂. In case A T ≤ T̂ < 1, and φ is concave with φ(1) ≥ 0; so μ ≥ m(1−T̂)/(1−T) ≥ m(1−T₂)/(1−T₁) = m(1−Δ) ≥ μ₁. In case B 0 < T̂ ≤ T and φ(0) ≥ 0; so μ ≥ (T̂/T)m ≥ T₁m ≥ μ₁.

*Step 2 (the multiplier).* By (2.1) and (2.13), E_ω∫₀¹[e(b_ω′)+ξc_ωb_ω′]dy−(π/6)φ(0) = z−1/3+ξa/2. So
 Ψ(ζ) = P₁+P₂+½σξa+σ(ζ−1/3), where
 P₁ = ∫₀^{T̂}[λ(y−ζ)φ−½ρ̂φ²−ε̂(z₂−y)⁺φ]dy−σE_ω∫₀^{T̂}[e(b_ω′)+ξc_ωb_ω′]dy+σ(π/6)φ(0),
 P₂ = ∫_{T̂}¹[λ(y−ζ)φ−½ρ̂φ²−ε̂(z₂−y)⁺φ]dy−σE_ω∫_{T̂}¹[e(b_ω′)+ξc_ωb_ω′]dy.
And ½σξa ≥ ½σξa₁.

*Step 3 (the part [0,T̂]).* As 0 ≤ φ ≤ m₂, ρ̂φ² ≤ m₂ρ̂φ. As θ ≤ π/6 and φ(0) ≥ 0, (π/6)φ(0) ≥ θφ(0). With φ(y) = μ−∫_y^{T̂}φ′ and Fubini's theorem
 ∫₀^{T̂}[λ(y−ζ)−½m₂ρ̂−ε̂(z₂−y)⁺]φ dy+σθφ(0) = μ(Λ(T̂)+σθ)−∫₀^{T̂}φ′·(σθ+Λ)dy.
Put g = σq−σθ−Λ. By (2.14) ∫₀^yg ≥ 0 for all y ∈ [0,T̂]. *Claim:* ∫₀^{T̂}φ′g dy ≥ −m₂Δ·sup_{[T₁,T₂]}g⁺. In case B φ does not decrease on [0,T̂] ⊂ [0,T], and Lemma 1 gives ≥ 0. In case A Lemma 1 on [0,T] gives ∫₀^Tφ′g ≥ 0; and on (T,T̂] ⊂ [T₁,T₂] φ′ ≤ 0 and ∫_T^{T̂}|φ′| = m−μ ≤ mΔ ≤ m₂Δ. This proves the claim. Since φ′ = E_ωb_ω′,
 P₁ ≥ μ(σθ+Λ(T̂))−m₂Δ·sup_{[T₁,T₂]}g⁺−σ∫₀^{T̂}E_ω[e(b_ω′)+(q+ξc_ω)b_ω′]dy.
By (2.12) b_ω′ = ac_ω+b°_ω′ ≥ ac_ω−πm₂/(1−y) ≥ −s(y,ω), because ac_ω ≥ a_ωc_ω. So the last bracket is ≤ 𝖤(q+ξc_ω,s(y,ω)), which is finite by (H4), and P₁ is at least the first line of (2.15).

*Step 4 (the part [T̂,1]).* Let φ_lin(y) = μ(1−y)/V and η̄ = φ−φ_lin. η̄ is concave, η̄(T̂) = 0, η̄(1) = φ(1) ≥ 0; so η̄ ≥ 0 on [T̂,1]. As φ ≤ m₂ and φ_lin ≤ m₂(1−y)/V,
 φ² = φ_lin²+(φ+φ_lin)η̄ ≤ φ_lin²+m₂(1+(1−y)/V)η̄.
With w(y) = ½m₂ρ̂(y)(1+(1−y)/V)+ε̂(z₂−y)⁺ the first integral in P₂ is therefore at least
 λμ∫_{T̂}¹(y−ζ)(1−y)/V dy−μ²r₂−ε̂μr₀+∫_{T̂}¹[λ(y−ζ)−w]η̄ dy = μ(L₀−ε̂r₀)−μ²r₂+∫_{T̂}¹[λ(y−ζ)−w]η̄ dy,
because the weight (1−y)/V on [T̂,1] has the integral V/2 and the centroid (1+2T̂)/3.

*Slopes.* Write e(b_ω′)+ξc_ωb_ω′ = e(b_ω′)+(−κ₀+ξc_ω)b_ω′+κ₀b_ω′; here E_ω∫_{T̂}¹κ₀b_ω′ = κ₀(φ(1)−μ). Apply Lemma 3 to f = b°_ω, s₂ = πm₂/V, t = ac_ω, q₁ = −κ₀+ξc_ω, k₁ = κ₀+ξ. The condition holds: b°_ω(T̂) ≤ πφ(T̂) ≤ πm₂ by (2.11). Let η_ω = b°_ω−b°_ω(T̂)(1−y)/V and X_ω = max(−s₂−b°_ω′,0). As (s₂−ac_ω)⁺ ≤ s(T̂,ω), (b) gives
 e(b_ω′)+(−κ₀+ξc_ω)b_ω′ ≤ N_ω+(κ₀+ξ)X_ω, N_ω := 𝖤(−κ₀+ξc_ω,s(T̂,ω)).
Moreover φ(1) = E_ωb°_ω(1) ≥ 0. So by (a)
 −σE_ω∫_{T̂}¹[e(b_ω′)+ξc_ωb_ω′]dy ≥ −σV·E_ωN_ω−σ(κ₀+ξ)E_ω∫X_ω dy+σκ₀μ−σκ₀E_ωb°_ω(1)
  ≥ −σV·E_ωN_ω+σκ₀μ−σ(κ₀+ξ)E_ω[max η_ω].

*Hat functions.* E_ωη_ω = η̄, because E_ωb°_ω = φ. So all terms that contain η_ω or η̄ are together
 E_ω{∫_{T̂}¹[λ(y−ζ)−w]η_ω dy−σ(κ₀+ξ)max η_ω}.
w ≥ 0 does not increase in y: (z₂−y)/(1−y) = 1−(1−z₂)/(1−y) decreases, ρ̂ jumps down at y = z₂, and the other factors decrease. Lemma 2 with k = σ(κ₀+ξ) has exactly the number α of (2.15), since ∫w(1−y)/V dy = ½m₂r₁+ε̂r₀. So {…} ≥ −(3(α⁺)²/(2λV))·η_ω′(T̂+) for every ω. The quotients η_ω(y)/(y−T̂) increase for y ↓ T̂; so by monotone convergence E_ωη_ω′(T̂+) = η̄′(T̂+).

*The slope of η̄ at T̂.* η̄′(T̂+) = φ′(T̂+)+μ/V. In case A T ≤ T̂, so φ does not increase on [T̂,1], φ′(T̂+) ≤ 0 and η̄′(T̂+) ≤ μ/V ≤ m₂/V. In case B φ(0) ≥ 0 and concavity give φ′(T̂+) ≤ φ(T̂)/T̂ = μ/T̂; so η̄′(T̂+) ≤ μ/T̂+μ/V = μ/(T̂V) ≤ m₂/(T₁V). In both cases η̄′(T̂+) ≤ Dm₂/V.

Altogether P₂ is at least the second line of (2.15). With Steps 2 and 3 this is (2.16). ∎

### 2.7. What is taken from the program

This is the only place where a computer is used in the proof. (Some constants in 2.8 and 2.9 are also recomputed by `code/higher1_constants.py`, but they can be checked by hand.) Let
 𝒟 = {(m,a,T,z) : 10^{−6} ≤ m ≤ 1.6, 0 ≤ a ≤ 4.9, 0 ≤ T ≤ 1, 1/6 ≤ z ≤ 1/3+0.055841}.

**Every K with (2.0) and m ≥ 10^{−6} has (m,a,T,z) ∈ 𝒟.** All reasons are in formula (2.9): z > 1/6, because c > 1/6 and (2.0); z < 1/3+0.055841, because φ(0) ≥ 0 and max e < 0.055841 (e3); m < (6/π)(1−z) < (6/π)(5/6) = 5/π < 1.6; √(1+a²) < 6(1−z) < 5, so a < √24 < 4.9. And 0 ≤ T ≤ 1 by definition. The case m < 10^{−6} does not occur in 𝒟; it is treated by hand in Section 2.9, together with all m ≤ 10^{−5}.

> **Statement (C).** *There is a finite list of boxes Q = [m₁,m₂]×[a₁,a₂]×[T₁,T₂]×[z₁,z₂] whose union contains 𝒟, such that for every box of the list at least one of the following holds:*
> (E1) m₁ ≥ (6/π)(1−z₁), *or* √(1+a₁²) ≥ 6(1−z₁);
> (E2) m₂ ≤ 1.000001·10^{−3}, *and:* a₁ ≥ 15√m₂ *or* z₂ ≤ 1/3−21.7m₂ *or* z₁ ≥ 1/3+3.3m₂ *or* T₁ ≥ ½;
> (P) *there are parameters λ, σ, and for both ends ζ ∈ {z₁,z₂} parameters θ, κ₀, κ₁, ξ, q, with all the hypotheses (H1)–(H4) of Section 2.6, such that the four numbers 𝓗(ζ,μ) of (2.15), ζ ∈ {z₁,z₂}, μ ∈ {μ₁,m₂}, are positive.*

Statement (C) is what the program `code/cert_N121_d3_sb_iv.cpp` verifies. It forms a list of boxes that covers 𝒟 (a start grid, and repeated halving; the grid in z ends at 1/3+0.05585 up to rounding, so it contains the interval of 𝒟 with room). For every box that satisfies neither (E1) nor (E2) it checks (H1)–(H4) for explicit parameters, and computes with interval arithmetic a positive lower bound for the four numbers 𝓗(ζ,μ). How the parameters were found plays no role. (In both conditions of (E1) the program has an extra factor 1+10^{−12} on the right side; so it leaves out slightly fewer boxes than (E1) allows.) **The method and the results of this computation are described in Section 3. Everything else in Part A is independent of it.**

**The boxes (E1) and (E2) are excluded by hand; the program does not compute anything for them.**
- *No K with (2.0) belongs to a box with (E1).* This is formula (2.9): m₁ ≤ m < (6/π)(1−z) ≤ (6/π)(1−z₁), √(1+a₁²) ≤ √(1+a²) < 6(1−z) ≤ 6(1−z₁).
- *No K with (2.0) belongs to a box with (E2).* This is formula (2.17) in the next section: let K belong to Q and m₂ ≤ 1.000001·10^{−3}; then m ≤ m₂, so a₁² ≤ a² < 203m < 225m₂, z₂ ≥ z > 1/3−20m > 1/3−21.7m₂, z₁ ≤ z < 1/3+3.29m < 1/3+3.3m₂, and T₁ ≤ T < ½.

### 2.8. Small m: restrictions for a, z and T (all m ≤ 1.1·10^{−3})

Here λ = 1, so ε₀ = 1, ρ = ρ_{1,z}(y) = [1+4(z−y)/(1−y)]·1_{y<z}, and ε̃_1(a) = ψ := √(1+a²)−1.

> (2.17) *If (2.0) holds and m ≤ 1.1·10^{−3}, then a² < 203m, 1/3−20m < z < 1/3+3.29m, and T < ½. More precisely ψ < 96m.*

**(i) The formula for z again.** Let γ = E_ω[(t_ω/6)·arctan t_ω]. *Then γ = ψ/6.* For a = 0 both sides are 0. For a > 0 let g(a) = E_ω[c_ω·arctan(ac_ω)]; then g(0) = 0 and g′(a) = E_ω[c_ω²/(1+a²c_ω²)] = a^{−2}(1−E_ω[(1+a²c_ω²)^{−1}]) = a^{−2}(1−(1+a²)^{−1/2}). The function (√(1+a²)−1)/a has the same derivative and also tends to 0 for a → 0. So g(a) = ψ/a and γ = (a/6)g(a) = ψ/6.
 The function β/(2√(1+β²))−πβ/12 is odd, and t_ω and −t_ω have the same distribution. So E_ωe(t_ω) = −γ, and (2.1) with b_ω′ = t_ω+b°_ω′ becomes
 (2.18) z = 1/3−ψ/6+Φ₀, Φ₀ := E_ω∫₀¹[e(t_ω+b°_ω′)−e(t_ω)]dy−(π/6)φ(0).
b°_ω is concave and lies between 0 and πm; so ∫₀¹|b°_ω′|dy ≤ 2·max b°_ω ≤ 2πm. With |e′| ≤ π/6 and 0 ≤ φ(0) ≤ m,
 (2.19) −3.82m < −(π²/3+π/6)m ≤ Φ₀ ≤ (π²/3)m < 3.29m.
In particular z < 1/3+3.29m. (Up to here m is arbitrary and (2.0) is not used.)

**(ii) The bound for a.** Let m ≤ 1.1·10^{−3}. Then z < 1/3+0.0037 < ½. By (I) 𝒜_1 ≤ 0. Let f = φ(z). As φ is concave and ≥ 0, f ≥ m·min(z,1−z) = zm. Let g₁(y) = f(1−y)/(1−z). Since φ(z) = g₁(z) and φ(1) ≥ 0 = g₁(1), concavity gives φ ≥ g₁ on [z,1] and φ ≤ g₁ on [0,z]. So
 ∫₀¹(y−z)φ ≥ ∫₀¹(y−z)g₁ = (f/(1−z))(1/6−z/2) = (f/(1−z))·½(1/3−z),
 ∫₀^z(z−y)φ ≤ (f/(1−z))·J₀(z), J₀(z) = ∫₀^z(z−y)(1−y)dy = z²/2−z³/6,
 ½∫ρφ² ≤ ½m²R(z), R(z) = ∫₀^zρ dy = 5z+4(1−z)ln(1−z).
J₀ and R increase with z (R′ = 1−4ln(1−z) > 0). At z = 1/3+3.3·1.1·10^{−3} we have J₀ < 0.0504 and R < 0.595. Therefore 𝒜_1 ≤ 0 gives
 ½(1/3−z)−0.0504ψ ≤ 0.2975m²(1−z)/f ≤ 0.2975m(1−z)/z < 1.49m,
since z > 1/6 by formula (2.9). Insert 1/3−z = ψ/6−Φ₀ ≥ ψ/6−3.29m: ψ(1/12−0.0504) < (1.49+1.645)m, so ψ < 96m. Then a² = 2ψ+ψ² < 192m+9216m² < 203m; and 1/3−z = ψ/6−Φ₀ < 16m+3.82m < 20m.

**(iii) T < ½.** Suppose T ≥ ½. Then z < T, and φ does not decrease on [0,T]; so φ ≤ f on [0,z] and φ ≥ f on [z,T]. On [T,1] (if T < 1) φ(y) ≥ m(1−y)/(1−T) ≥ f(1−y)/(1−T). Hence
 ∫₀¹(y−z)φ ≥ f·[∫₀^T(y−z)dy+∫_T¹(y−z)(1−y)/(1−T)dy] = f·[½(1/3−z)(1+T)+T²/6] ≥ f·(1/24−3.3m).
Further ψ∫₀^z(z−y)φ ≤ 96m·f·z²/2 ≤ 5.5m·f (z²/2 < 0.0568), and ½∫ρφ² ≤ ½·m·f·R(z) ≤ 0.3m·f. So 𝒜_1 ≥ f·(1/24−9.1m) ≥ 0.031f > 0. This contradicts (I). ∎

### 2.9. m ≤ 10^{−5}: a contradiction by hand

Let (2.0) hold and let m ≤ 10^{−5}; λ = 1 and the notation of 2.8. By (2.17) a² < 203m ≤ 0.00203. So |t_ω| ≤ a < 0.0451, γ = ψ/6 < 16m, T < ½, V := 1−T > ½, z < 1/3+3.3m. We show 𝒜_1 ≥ (0.0514−240m)m² > 0; this contradicts (I).

**Step 1 (z is replaced by 1/3).** Let X = ∫₀¹(y−1/3)φ dy and ρ* = ρ_{1,1/3}. *Then*
 (2.20) 𝒜_1 ≥ X−(m/2)Φ₀−3.3m·(∫₀¹φ−m/2)−½∫₀^{1/3}ρ*φ²dy−4.5m³.
By (2.18) ∫₀¹(y−z)φ = X+(1/3−z)∫φ = X+(γ−Φ₀)∫φ. Since φ is concave, ≥ 0 and has the maximum m, ∫φ ≥ m/2. Further ∫₀^z(z−y)φ ≤ mz²/2 < m/12; so γ∫φ ≥ (ψ/6)(m/2) ≥ ψ∫₀^z(z−y)φ, and the two terms with ψ have a sum ≥ 0. By (2.19) −Φ₀∫φ ≥ −(m/2)Φ₀−3.3m(∫φ−m/2). It remains to compare ρ = ρ_{1,z} with ρ*. If z ≤ 1/3, then ρ ≤ ρ*. If z = 1/3+δ, 0 < δ < 3.3m, then
 ∫₀¹max(ρ−ρ*,0)dy ≤ ∫₀^{1/3}4δ/(1−y)dy+∫_{1/3}^zρ dy ≤ 4δ·ln(3/2)+1.001δ < 2.63δ < 8.7m,
because ρ ≤ 1+4δ/(1−z) < 1.001 on (1/3,z). With φ² ≤ m² this gives (2.20).

**Step 2 (formula for X).** Let φ_lin = m(1−y)/V and η̄ = φ−φ_lin on [T,1]; η̄ is concave and ≥ 0, and η̄(T) = 0. *Then*
 (2.21) X = mT²/6+∫₀^Tφ′(y)·(y/3−y²/2)dy+∫_T¹(y−1/3)η̄ dy.
Indeed φ = m−∫_y^Tφ′ on [0,T] gives ∫₀^T(y−1/3)φ = m(T²/2−T/3)+∫₀^Tφ′(y)(y/3−y²/2)dy; and ∫_T¹(y−1/3)φ_lin = (mV/2)((1+2T)/3−1/3) = mT(1−T)/3.

**Step 3 (the slopes on [0,T]).** Let E⁺(q) = 𝖤(q,0.2279) = sup{e(β)+qβ : β ≥ −0.2279}, q₀(y) = π/6−(2/m)(y/3−y²/2) and q = max(q₀,−E₀). We collect the second term of (2.21) and those parts of −(m/2)Φ₀ that belong to [0,T] and to φ(0):
 R₁ := ∫₀^Tφ′(y)(y/3−y²/2)dy+(π/12)mφ(0)−(m/2)E_ω∫₀^T[e(t_ω+b°_ω′)−e(t_ω)]dy.
Insert φ(0) = m−∫₀^Tφ′: the terms with φ′ are −(m/2)∫₀^Tφ′q₀dy ≥ −(m/2)∫₀^Tφ′q dy, because φ′ ≥ 0 on (0,T). Let β_ω = t_ω+b°_ω′. As E_ωt_ω = 0, φ′ = E_ωβ_ω; and E_ωe(t_ω) = −γ. So
 R₁ ≥ (π/12)m²−(m/2)∫₀^TE_ω[e(β_ω)+qβ_ω]dy−(m/2)γT.
By (2.12) β_ω ≥ −a−πm/(1−y) ≥ −0.0451−2π·10^{−5} > −0.2279 for y < T < ½. So the bracket is ≤ E⁺(q(y)), and
 (2.22) R₁ ≥ (π/12)m²−(m/2)∫₀^TE⁺(q(y))dy−8m²T.

*The integral of E⁺.* By (e1) e is concave on [−0.2279,∞). For −E₀ ≤ q < π/6 the derivative e′(β)+q vanishes at one point β ≥ 0, since e′ decreases on [0,∞) from E₀ to −π/6; there the supremum is attained. So E⁺(−E₀) = 0, E⁺ does not decrease on [−E₀,π/6], and E⁺(π/6) = 2/3 by (e4). Now q₀(y) > −E₀ means y/3−y²/2 < (m/2)(π/6+E₀) = 0.38090…·m. The left side is concave in y; it is > 0.383m at y = 1.15m and it is 1/24 at y = ½. So for 1.15m ≤ y ≤ ½ q(y) = −E₀ and E⁺(q(y)) = 0. For y ≤ 1.15m q₀ decreases with the slope −(2/(3m))(1−3y), and (1−3y)^{−1} ≤ (1−3.45m)^{−1} ≤ 1+4m. Hence
 ∫₀^TE⁺(q(y))dy ≤ (3m/2)(1+4m)·I₂, I₂ := ∫_{−E₀}^{π/6}E⁺(q)dq.
*I₂ = 1/18+31π/1152 = 0.140094….* Substitute q = −e′(β), 0 ≤ β < ∞; then E⁺(q) = e(β)−βe′(β). With k(β) = e′(β)+π/6, k′ = e″ < 0, two integrations by parts give
 I₂ = −∫₀^∞(e−βe′)k′dβ = −∫₀^∞βkk′dβ = ½∫₀^∞k²dβ.
The boundary terms vanish: e−βe′ is 0 at β = 0 and tends to 2/3 for β → ∞, and k = O(β^{−3}) for β → ∞. Put β = cot χ, 0 < χ < π/2. Then k = ½sin³χ+(χ−sin χ cos χ)/6 and dβ = −dχ/sin²χ, so
 I₂ = ½[¼∫sin⁴χ dχ+(1/6)∫(χ−sin χ cos χ)sin χ dχ+(1/36)∫(χ−sin χ cos χ)²sin^{−2}χ dχ], integrals over (0,π/2).
The first integral is 3π/16, the second 1−1/3 = 2/3. The third is ∫(χ²/sin²χ−2χ cot χ+cos²χ)dχ = π/4, because ∫χ²/sin²χ dχ = [−χ²cot χ]+2∫χ cot χ dχ and the bracket vanishes at both ends. The sum is ½[3π/64+1/9+π/144] = 1/18+31π/1152.
Since (m/2)(3m/2)·4m·I₂ < 0.43m³, (2.22) becomes
 (2.23) R₁ ≥ [π/12−(3/4)I₂]m²−8m²T−0.43m³.

**Step 4 (the slopes on [T,1]).** Let R₂ := −(m/2)E_ω∫_T¹[e(t_ω+b°_ω′)−e(t_ω)]dy. *For |t| ≤ 0.0451, real β and x = max(−0.17−β,0) we have e(t+β)−e(t) ≤ e′(t)(β+x).* If β ≥ −0.17, then t and t+β are > −0.2279, where e is concave, and x = 0. If β < −0.17, then t−0.17 < 0; so e(t+β) ≤ e(t−0.17) by (e2), and by the first case this is ≤ e(t)−0.17e′(t) = e(t)+e′(t)(β+x). By (e1) e′ decreases on [−0.0451,0.0451]; so 0.2216 < e′(t_ω) < 0.2520. Apply Lemma 3(a) with T̂ = T, f = b°_ω, s₂ = 0.17; the condition holds, because b°_ω(T) ≤ πm < 0.17V. With η_ω = b°_ω−b°_ω(T)(1−y)/V
 ∫_T¹(b°_ω′+X_ω)dy = b°_ω(1)−b°_ω(T)+∫_T¹X_ω dy ≤ max η_ω−b°_ω(T).
As b°_ω(T) ≥ 0 and E_ωb°_ω(T) = φ(T) = m,
 (2.24) R₂ ≥ (m/2)(0.2216m−0.2520·E_ω max η_ω) = 0.1108m²−0.126m·E_ω max η_ω.

**Step 5 (the quadratic term).** On [0,T] φ ≤ m ≤ m(1−y)/V; on [T,1] φ² = φ_lin²+(φ+φ_lin)η̄ ≤ φ_lin²+2mη̄. Further ρ* ≤ ρ*(0) = 7/3, and
 ∫₀^{1/3}ρ*(1−y)²dy = ∫₀^{1/3}(1−y)²dy+4J₀(1/3) = 19/81+16/81 = 35/81.
V^{−2} = (1−T)^{−2} is convex in T and equals 1+6T at T = 0 and at T = ½; so V^{−2} ≤ 1+6T. Hence
 (2.25) ½∫₀^{1/3}ρ*φ²dy ≤ (35/162)m²(1+6T)+(7/3)m∫_T¹η̄ dy.
Also ∫₀¹φ−m/2 ≤ mT+mV/2+∫_T¹η̄−m/2 = mT/2+∫_T¹η̄ dy.

**Step 6 (sum).** By (2.18) and (2.21), X−(m/2)Φ₀ = mT²/6+∫_T¹(y−1/3)η̄ dy+R₁+R₂. Insert (2.23)–(2.25) in (2.20):
 𝒜_1 ≥ [π/12−(3/4)I₂+0.1108−35/162]m²+[mT²/6−(8+1.65+35/27)m²T]+Y₁−4.93m³,
 Y₁ := ∫_T¹(y−1/3)η̄ dy−(7/3+3.3)m∫_T¹η̄ dy−0.126m·E_ω max η_ω.
- The first bracket is 0.05147… > 0.0514.
- 8+1.65+35/27 < 10.95; and mT²/6−Cm²T ≥ −(3/2)C²m³ for all T. So the second bracket is ≥ −180m³.
- Since E_ωη_ω = η̄, Y₁ = E_ω{∫_T¹[(y−1/3)−w]η_ω dy−k max η_ω} with the constants w = (7/3+3.3)m and k = 0.126m. Lemma 2 with T̂ = T, λ = 1, ζ = 1/3 has α = −VT/3+wV/2+k ≤ 2.817m+0.126m = 2.943m. As in the proof of Proposition 4, E_ωη_ω′(T+) = η̄′(T+) = φ′(T+)+m/V ≤ m/V. So Y₁ ≥ −(3α²/(2V))·(m/V) ≥ −6·(2.943)²m³ > −52m³, because V > ½.

Together 𝒜_1 ≥ 0.0514m²−(180+52+4.93)m³ > (0.0514−240m)m² ≥ 0.049m² > 0. This contradicts (I). So (2.0) is impossible for m ≤ 10^{−5}. ∎

### 2.10. End of the proof of Theorem A

Let K satisfy (N) and suppose (2.0). By Section 2.9 m > 10^{−5}; so (m,a,T,z) ∈ 𝒟 by Section 2.7. By Statement (C) K belongs to a box Q of the list. Q does not satisfy (E1) or (E2), as shown in 2.7. So (P) holds: with the parameters of this box Proposition 4 gives 𝒜_λ ≥ min 𝓗(ζ,μ) > 0. If λ < 1, then z ≤ z₂ ≤ 1/3 by (H1). So (I) applies in all cases, and 𝒜_λ ≤ 0, a contradiction. Therefore z < c for every K with (N). By (F3) this proves Theorem A, together with Statement (C), which is verified in Section 3. The constant is best possible by 0.2. ∎

*Remark.* Statement (C) is about m ≥ 10^{−6}, the argument by hand about m ≤ 10^{−5}. So the range 10^{−6} ≤ m ≤ 10^{−5} is covered twice. For m → 0 the first bracket in Step 6 can be replaced by π/12−(3/4)I₂+½E₀−35/162 = 0.0597…, and this is the limit of 𝒜_1/m² for thin cones with a rounded bottom (Section 4, item 4). So the constant 0.0514 is close to the best one for this method. S(c−z)/(2πm²) itself tends to 0.2142… for thin circular cones and to 0.2145… for these bodies.

---

## 3. The computer part of Part A: verification of Statement (C)

This section proves Statement (C) of Section 2.7 with the program `code/cert_N121_d3_sb_iv.cpp` (one file in C++, only the standard library). Sections 3.1–3.5 reduce the four numbers 𝓗(ζ,μ) of (2.15) to finitely many arithmetic operations; every step is an estimate in the safe direction. 3.6: the list of boxes. 3.7: the interval arithmetic, and what is assumed about the computer. 3.8: where each step stands in the source. 3.9: how to run the program, its output, run times.

**Notation.** One box Q = [m₁,m₂]×[a₁,a₂]×[T₁,T₂]×[z₁,z₂] is considered at a time. T̂, V = 1−T̂, Δ, μ₁, D, ε₀, ρ̂, ε̂, r₀, r₁, r₂, s(y,ω), Λ, L₀, α are as in 2.6; β_*, E₀, e, 𝖤 as in 2.0. We write ℓ(y) = λ(y−ζ)−½m₂ρ̂(y)−ε̂(z₂−y)⁺, so Λ(y) = ∫₀^yℓ.

**Order of the choices.** (1) The box Q. (2) λ ∈ (0,1], with λ = 1 if z₂ > 1/3, and σ > 0; they are the same for both ends of [z₁,z₂]. (3) For each end ζ ∈ {z₁,z₂}: θ, κ₀, κ₁, ξ. (4) For each end a point y_s ∈ [0,T̂] and a number L_s; they define the function q (3.1). These numbers are arbitrary, as long as (H1)–(H4) of 2.6 hold; the program checks this for every box (3.5). The program finds them by a random search in ordinary floating point arithmetic; the search proves nothing and need not be checked. Afterwards the function `LBI` computes, with intervals and for these fixed numbers, a lower bound of the four numbers 𝓗(ζ,μ).

**State.** The run of all 17 parts ended on 30 December 2026 at 01:36 PT without an open box (table in 3.9). So Statement (C) is proved, under the assumptions of 3.7.

### 3.1. The function q

**Lemma 5.** *Let y_s ∈ [0,T̂] and κ₁ ≥ 0. Let L_s ≥ Λ(y_s) and, if y_s < T̂, also L_s ≥ (T̂−y_s)^{−1}∫_{y_s}^{T̂}Λ dy. Put f = max{Λ,L_s} on [0,y_s), f = L_s on [y_s,T̂], and*
 (3.1) q = max{θ+f/σ, −κ₁}.
*Then (2.14) holds, and q is continuous, convex and non-increasing on [0,T̂].*

*Proof.* ℓ does not decrease, because λ(y−ζ) increases, and ρ̂ and (z₂−y)⁺ do not increase (ρ̂ = 1+4ε₀(z₂−y)/(1−y) decreases for y < z₂ and jumps down to 1−ε₀ at z₂). So Λ is convex, and Λ(0) = 0.
 *Shape of q.* Λ−L_s is convex and ≤ 0 at y_s. If it is positive at a point y < y_s, then it decreases on [0,y]. So there is y₀ ∈ [0,y_s] such that f = Λ on [0,y₀), where Λ decreases, and f = L_s on [y₀,T̂], and f is continuous at y₀. Hence f is continuous, convex and non-increasing. The maximum with a constant keeps these three properties.
 *(2.14).* σq−σθ ≥ f, so it is enough to show D(y) := ∫₀^y(f−Λ) ≥ 0. On [0,y_s) f ≥ Λ, so D ≥ 0 on [0,y_s]. For y > y_s D(y) ≥ ∫_{y_s}^y(L_s−Λ). The convex function Λ−L_s is ≤ 0 at y_s; so on [y_s,T̂] it is ≤ 0 up to some point, and positive after it. Hence the last integral, as a function of y, first does not decrease, starting from 0, and then decreases; at y = T̂ it is ≥ 0 by the choice of L_s. So it is ≥ 0 on [y_s,T̂]. ∎

*Every* y_s is allowed. (For the best y_s, σq is the derivative of the least concave majorant in 2.6, cut off at −σκ₁. The program looks for it by bisection in ordinary arithmetic, and then takes for L_s the larger one of the upper ends of the intervals for the two required numbers.)

### 3.2. Upper bounds for 𝖤

Let β₁ be the floating point number −0.2279 of the program (its distance to the decimal number is below 10⁻¹⁶); β_* < β₁ and β₁−β_* < 2.12·10⁻⁵. For q ≤ π/6 let **E⁺(q) = 𝖤(q,−β₁) = sup{e(β)+qβ : β ≥ β₁}** (as in 2.9). On [β₁,∞) e is concave.

**Lemma 6.** *(a) E⁺ is convex; it does not decrease on [−E₀,π/6]. (b) If s ≤ −β₁, then 𝖤(q,s) ≤ E⁺(q). (c) If s > −β₁, then 𝖤(q,s) ≤ max{E⁺(q),e(−s)−qs}, except if q lies in the interval W = (−e′(β_*),−e′(β₁)); for q ∈ W 𝖤(q,s) ≤ max{E⁺(q)+6·10⁻¹⁵,e(−s)−qs}.*

W has the length 2.8·10⁻¹⁰ and lies at −0.2750844704…, so to the left of −E₀ = −0.238….

*Proof.* Let h(β) = e(β)+qβ. (a) E⁺ is a supremum of affine functions of q. h is concave on [β₁,∞), and h′(0) = E₀+q. For q ≥ −E₀ the supremum may be taken over β ≥ 0; there qβ does not decrease with q. (b) is clear, since −s ≥ β₁. (c) *Case q ≤ −e′(β_*).* By (e1) and (e2) e′ has its largest value at β_*. So h′ ≤ 0 on ℝ, and the supremum over β ≥ −s is h(−s). *Case q ≥ −e′(β₁).* On [β_*,β₁] h′ ≥ h′(β₁) ≥ 0, so h ≤ h(β₁) there. If −s < β_*, then h is convex on [−s,β_*], so h ≤ max{h(−s),h(β_*)} there. Together h ≤ max{h(−s),E⁺(q)} on [−s,∞). *Case q ∈ W.* h′ decreases on [β_*,β₁] and vanishes at a point β̂ inside; so h ≤ h(β̂) on [β_*,β₁]. There |e″| ≤ 2.66·10⁻⁵, hence h(β̂)−h(β₁) = ∫_{β̂}^{β₁}(−h′) ≤ ½·2.66·10⁻⁵·(2.12·10⁻⁵)² < 6·10⁻¹⁵. On [−s,β_*] h is convex as before. ∎

**The table of E⁺.** Let N = 40000. The nodes n₀ < … < n_N are floating point numbers: n_i is the value of −3+(π/6+3)i/N computed in floating point arithmetic for i < N, and n_N is the lower end of an interval that contains π/6 (so n_N ≤ π/6). With h(β) = e(β)+n_iβ the program computes numbers u_i ≥ E⁺(n_i):
- *If e′(β₁)+n_i ≤ 0 is verified in interval arithmetic:* the concave function h does not increase on [β₁,∞), so E⁺(n_i) = h(β₁); u_i is the upper end of an interval for h(β₁).
- *Otherwise, for i < N:* a bisection in ordinary arithmetic gives an approximate zero of h′. Let c₁ < c₂ be floating point numbers a little to the left and to the right of it, c₁ ≥ β₁. The program **verifies in interval arithmetic that h′(c₂) ≤ 0, and that h′(c₁) ≥ 0 or c₁ = β₁.** So the concave function h takes its supremum over [β₁,∞) in [c₁,c₂], and the tangent at c₁ gives
 E⁺(n_i) ≤ h(c₁)+max{h′(c₁),0}·(c₂−c₁); u_i is the upper end of an interval for the right side.
- *i = N:* n_N ≤ π/6, so by (e4) h(β) < 2/3 for β ≥ 0, and h(β) ≤ 0 for β ≤ 0; u_N is the upper end of an interval for 2/3.

If a verification fails or the nodes do not increase strictly, the program stops with the message "table not certified".
 Let Ē be the function on [n₀,n_N] that is linear between the nodes, with Ē(n_i) = u_i. E⁺ is convex, so **E⁺ ≤ Ē on [n₀,n_N]**. If an argument q is known only as an interval, the larger one of the values of Ē at its two ends is taken; this is an upper bound for E⁺ on the whole interval, because E⁺ is convex. In (3.2) and in Lemma 7 the values Ē(·) are replaced by these upper bounds. (3.2) is then used for the lower end of the interval of q_lo and the upper end of the interval of q_hi; the other values in the maximum do no harm. **If an argument lies outside of [n₀,n_N], the box is rejected** (for q > π/6 the supremum is +∞).
 *Lower bound.* E⁺(q) ≥ e(c)+qc for every c ≥ β₁. The program takes for c the approximate zeros that belong to the two nodes next to q.

**An interval of values q.** *Let n₀ ≤ q_lo ≤ q_hi ≤ n_N and s ≥ 0. Then for all q ∈ [q_lo,q_hi]*
 (3.2) 𝖤(q,s) ≤ max{Ē(q_lo),Ē(q_hi)} *if* s ≤ −β₁; 𝖤(q,s) ≤ max{Ē(q_lo),Ē(q_hi),e(−s)−q_lo s,e(−s)−q_hi s} *if* s > −β₁.
*Proof.* E⁺ is convex, so E⁺(q) ≤ max{E⁺(q_lo),E⁺(q_hi)}; and e(−s)−qs is affine in q. With Lemma 6 this is the claim, except for s > −β₁ and q ∈ W, where 6·10⁻¹⁵ has to be gained. For q ≤ −e′(β₁) we have E⁺(q) = e(β₁)+qβ₁, because h(β) = e(β)+qβ is concave on [β₁,∞) and h′(β₁) ≤ 0. So E⁺(q_lo) = E⁺(q)−β₁(q−q_lo) ≥ E⁺(q)+0.22(q−q_lo). If q−q_lo ≥ 10⁻¹³, this is enough. Let q−q_lo < 10⁻¹³. Then q_lo is at most 10⁻¹³ away from W. W lies inside of one cell of the table, n_i < W < n_{i+1} with i = 30933, n_i = −0.27511298…, n_{i+1} = −0.27502489…, at the relative position t = 0.3236…. For β = −0.2182 one finds e(β)+n_{i+1}β > e(β₁)+n_{i+1}β₁+3.8·10⁻⁷; so E⁺(n_{i+1}) exceeds the affine function e(β₁)+qβ₁ at n_{i+1} by more than 3.8·10⁻⁷. Hence at q_lo the chord of E⁺ over the cell, and all the more Ē, exceeds e(β₁)+q_loβ₁ = E⁺(q_lo) by more than 0.32·3.8·10⁻⁷ > 10⁻⁷. So Ē(q_lo) ≥ E⁺(q_lo)+10⁻⁷ ≥ E⁺(q)+10⁻⁷. ∎

### 3.3. The two integrals in (2.15)

Let I = ∫₀^{T̂}E_ω𝖤(q(y)+ξc_ω,s(y,ω))dy and J = E_ω𝖤(−κ₀+ξc_ω,s(T̂,ω)).

**Cells.** c_ω has the distribution of cos χ, χ uniform in [0,π]. Let χ_j = πj/8, 0 ≤ j ≤ 8, and 0 = y₀ ≤ y₁ ≤ … ≤ y₂₄ = T̂. The nodes y_k are floating point numbers; every choice is allowed. (The program takes Y₀ = min{T̂,3m₂} and, up to rounding, y_k = Y₀(k/14)^{1.3} for k ≤ 14, y_k = Y₀+(T̂−Y₀)((k−14)/10)² for k > 14; if Y₀ = T̂, it takes y_k = T̂(k/24)^{1.3}.) For the cell [y_k,y_{k+1}]×[χ_j,χ_{j+1}] let c′ = cos χ_{j+1} < c″ = cos χ_j, let c̄ = (8/π)(sin χ_{j+1}−sin χ_j) be the mean of cos χ over [χ_j,χ_{j+1}], w = (c̄−c′)/(c″−c′) ∈ [0,1], and
 s_{kj} = max{0, πm₂/(1−y_{k+1})−a₁c′, πm₂/(1−y_{k+1})−a₂c′}.
Then s(y,ω) ≤ s_{kj} in the cell: 1/(1−y) increases, and −a_ωc_ω = max{−a₁c_ω,−a₂c_ω} ≤ max{−a₁c′,−a₂c′}. As 𝖤(q,·) does not decrease, s(y,ω) may be replaced by s_{kj}.

**Lemma 7.** *Let q be as in Lemma 5, q⁻ = q(y_k) ≥ q⁺ = q(y_{k+1}), q_lo = q⁺+ξc′, q_hi = q⁻+ξc″, n₀ ≤ q_lo, q_hi ≤ n_N, s = s_{kj}.*
 *(a) The mean of 𝖤(q(y)+ξcos χ,s) over the cell is at most the right side of (3.2).*
 *(b) If q_lo ≥ −E₀, and if s ≤ −β₁ or e(−s)−q_lo s ≤ E⁺(q_lo), then this mean is at most*
 ½{(1−w)[Ē(q⁻+ξc′)+Ē(q⁺+ξc′)]+w[Ē(q⁻+ξc″)+Ē(q⁺+ξc″)]}.

*Proof.* (a) q does not increase and ξ ≥ 0, so q_lo ≤ q(y)+ξcos χ ≤ q_hi in the cell. (b) *First, 𝖤(q̃,s) ≤ E⁺(q̃) for q_lo ≤ q̃ ≤ π/6.* For s ≤ −β₁ this is Lemma 6(b). Let s > −β₁. Since q̃ ≥ −E₀, q̃ does not lie in W; and e(−s)−q̃s ≤ e(−s)−q_lo s ≤ E⁺(q_lo) ≤ E⁺(q̃), because s ≥ 0 and E⁺ does not decrease on [−E₀,π/6]. Now Lemma 6(c) gives the claim. So it is enough to estimate the mean of E⁺(q(y)+ξcos χ).
 *In χ.* For fixed y the function c ↦ E⁺(q(y)+ξc) is convex. So for c = cos χ ∈ [c′,c″] it is at most the linear interpolation between its values at c′ and c″. The weight (cos χ−c′)/(c″−c′) of the value at c″ has the mean w. So the mean over χ is at most (1−w)E⁺(q(y)+ξc′)+wE⁺(q(y)+ξc″).
 *In y.* q is convex; E⁺ is convex and does not decrease on [−E₀,π/6], and all arguments lie there, since they are ≥ q_lo. So y ↦ E⁺(q(y)+ξc′) and y ↦ E⁺(q(y)+ξc″) are convex on [y_k,y_{k+1}]. The mean of a convex function over an interval is at most half the sum of its values at the ends. **This is the trapezoidal rule; here it is not an approximation but an upper bound.** Finally E⁺ ≤ Ē. ∎

Let R_{kj} be the bound of (b), if the program has verified the two conditions of (b), and the bound of (a) otherwise. In the second condition it uses the lower bound of E⁺(q_lo) from 3.2, so the condition is verified in the safe direction. Then
 (3.3) I ≤ Σ_{0≤k<24}(y_{k+1}−y_k)·⅛Σ_{0≤j<8}R_{kj}, J ≤ ⅛Σ_{0≤j<8}R′_j.
Here R′_j is the same bound for the constant function −κ₀ in the place of q, with s′_j = max{0,πm₂/V−a₁c′,πm₂/V−a₂c′}.

### 3.4. Closed forms, and the third term of (2.15)

**On [0,T̂].** Let c = min{y,z₂} and r = 1−z₂. Since (z₂−x)/(1−x) = 1−r/(1−x) and ∫₀^cln(1−x)dx = −(1−c)ln(1−c)−c,
 Z(y) := ∫₀^y(z₂−x)⁺dx = z₂c−c²/2, ∫₀^yZ = z₂c²/2−c³/6+(y−c)z₂²/2,
 R(y) := ∫₀^yρ̂dx = (1−ε₀)y+ε₀[c+4(c+r ln(1−c))],
 ∫₀^yR = (1−ε₀)y²/2+ε₀[c²/2+4(c²/2−r((1−c)ln(1−c)+c))]+ε₀(y−c)[z₂+4(z₂+r ln r)],
 Λ(y) = λ(y²/2−ζy)−½m₂R(y)−ε̂Z(y), ∫₀^yΛ = λ(y³/6−ζy²/2)−½m₂∫₀^yR−ε̂∫₀^yZ.

**On [T̂,1].** Let g = (z₂−T̂)⁺ and b = V−g. Over [T̂,T̂+g] the integrals of 1−y, (1−y)², z₂−y, (z₂−y)(1−y) are (V²−b²)/2, (V³−b³)/3, g²/2, bg²/2+g³/3; and for y < z₂ ρ̂(1−y) = (1−ε₀)(1−y)+ε₀[(1−y)+4(z₂−y)]. So
 r₀ = V^{−1}(bg²/2+g³/3), 2r₂ = V^{−2}{(1−ε₀)V³/3+ε₀[(V³−b³)/3+4(bg²/2+g³/3)]},
 r₁ = 2r₂+V^{−1}{(1−ε₀)V²/2+ε₀[(V²−b²)/2+2g²]}.

**The third term.** On [0,1] |ℓ| ≤ 𝓁 := λ+½m₂(1+4z₂)+ε̂z₂, because |y−ζ| ≤ 1, 0 ≤ ρ̂ ≤ 1+4z₂ and (z₂−y)⁺ ≤ z₂. q does not increase, and Λ(y) ≥ Λ(T₂)−𝓁(T₂−T₁) on [T₁,T₂]. So in case A
 (3.4) m₂Δ·sup_{[T₁,T₂]}(σq−σθ−Λ)⁺ ≤ m₂Δ·(σq(T₁)−σθ−Λ(T₂)+𝓁(T₂−T₁))⁺.

### 3.5. What the function LBI computes and checks

By (2.15) 𝓗(ζ,μ) = C₀+C₁μ−r₂μ² with
 C₁ = σθ+Λ(T̂)+L₀−ε̂r₀+σκ₀, C₀ = ½σξa₁+σ(ζ−1/3)−σI−X₃−σVJ−D·3m₂(α⁺)²/(2λV²),
where X₃ is the third term of (2.15) without its sign. `LBI` computes intervals for these numbers from the formulas in 3.4, with the upper bounds (3.3) for I and J and (3.4) for X₃ (X₃ = 0 in case B), and for each of the two ends ζ the lower end of an interval for C₀+C₁μ−r₂μ² at μ = μ₁⁻ and μ = m₂. Here μ₁⁻ ≤ μ₁ is the lower end of an interval for μ₁; if 𝓗(ζ,·) is positive at μ₁⁻ and m₂, then also at μ₁, because it is concave. The result is the smallest one of the four lower ends.

> **Proposition 8.** *Suppose that the assumptions of 3.7 hold. If LBI returns a positive number for a box Q and for given parameters, then the hypotheses (H1)–(H4) hold, and the four numbers 𝓗(ζ,μ), ζ ∈ {z₁,z₂}, μ ∈ {μ₁,m₂}, are positive. So (P) of Statement (C) holds for Q.*

*Proof.* The estimates are 3.1–3.4. Their hypotheses are proved or checked according to the following table. ∎

**Special values and hypotheses.** "Checked" means: checked by `LBI` itself, for every box and for the final parameters; if a check fails, `LBI` returns −10⁹, and the box does not count.

| Hypothesis | Proved or checked |
|---|---|
| 0 < m₁ ≤ m₂, 0 ≤ a₁ ≤ a₂, 0 ≤ T₁ < T₂ ≤ 1, T₁ > 0 if T₂ = 1, 0 < z₁ ≤ z₂ < 1 (so V > 0, Δ < 1, 1−z₂ > 0) | checked |
| (H1), (H2); in (H3) κ₀, κ₁, ξ ≥ 0 and θ+ξ ≤ π/6 | checked |
| λ and σ are the same for both ends ζ = z₁, z₂ (this is used in Step 1 of the proof of Proposition 4) | by construction: the type `Par` contains only one number `l` and one number `sg`, and `LBI` reads them before the loop over the two ends; θ, κ₀, κ₁, ξ are pairs |
| (H3) −κ₀+ξ ≤ π/6 | checked: for J the table is asked at −κ₀+ξc″ with c″ = cos 0 = 1; a value above n_N rejects the box |
| (H4) q(y)+ξ ≤ π/6 | checked in the same way at q(0)+ξ (cell k = j = 0); q does not increase |
| (H4) (2.14), −κ₁ ≤ q, q bounded | proved, Lemma 5, for every y_s ∈ [0,T̂]; y_s ∈ [0,T̂] is checked |
| 0 = y₀ ≤ y₁ ≤ … ≤ y₂₄ = T̂ | checked |
| q convex and non-increasing; E⁺ convex; 𝖤(q,s) does not decrease in s | proved (Lemmas 5 and 6, (e4)) |
| Trapezoidal rule: all arguments ≥ −E₀, and 𝖤 ≤ E⁺ there | checked in every cell; if it is not verified, the maximum (3.2) is taken |
| Table of E⁺: signs of h′ at c₁, c₂, order of the nodes | checked once at the start |

| Special value | Where it enters | Why it does no harm |
|---|---|---|
| 10⁹ for Ē outside of [n₀,n_N] | sums that are multiplied by σ, w or 1−w; a small factor could hide it | the variable `bad` is set, and the box is rejected |
| ±10²⁰⁰ (`WIDE`), if an operation has no finite result or a divisor contains 0 | any later operation; a larger summand could hide it | `bad` is set, and the box is rejected |
| NaN or ∞ as a parameter | — | a comparison with NaN is false, and all checks are written so that "false" rejects; ∞ violates a check or sets `bad` (only κ₁ = ∞ is allowed: q is not cut off, and q−ξ ≥ n₀ is checked by the table) |
| −10⁹ as a lower bound of E⁺ outside of (n₀,n_N) | only the comparison in Lemma 7(b) | true, because E⁺ ≥ e(0) = 0; the comparison fails, and (3.2) is taken |
| 10⁹ as start value of the minimum | the minimum of the four lower ends | the minimum is taken over four finite numbers in every case |
| w cut to [0,1], cosines to [−1,1], (·)⁺ | intervals | the exact values lie in these ranges |
| a₂ inside the interval for the threshold √(1−λ²)/λ (then `b.a2>ta.a`, but possibly ε̂ = 0) | ε̂ | the program uses (F(a₂))⁺ with F(τ) = √(1+τ²)−λ−√(1−λ²)τ. F and F′ vanish at the threshold, F″ ≤ 1, and the interval for the threshold is shorter than 4·10⁻⁸ (as a₂ ≤ 4.9); so 0 ≤ F(a₂) < 10⁻¹⁵. The interval for F(a₂) reaches more than 1.5·10⁻¹⁵ below F(a₂), because the root, which is ≥ 1, is moved outwards by the relative amount 2·10⁻¹⁵. So after (·)⁺ it contains 0, too |

### 3.6. The list of boxes

**The start grid** (function `main`). The range 10⁻⁶ ≤ m ≤ 1.6 is divided into parts (3.9), and the program is run for each part. Neighbouring values in the following lists are the ends of the start boxes; all combinations are taken.
- m: the first value is the lower end of the part; every value is 1.04 times the one before; the last value is exactly the upper end of the part (the last quotient may be smaller than 1.04).
- a: 0, 0.15, 0.3, 0.5, 0.75, 1, 1.3, 1.7, 2.2, 3, 4.9.
- z: 1/6, 0.2, 0.24, 0.28, 0.31, 1/3, 0.355, 1/3+0.05585.
- T: t₀ = 0, t_{i+1} = 1−0.92(1−t_i) up to the first value ≥ 0.97, and 1 (44 intervals; the last one is [0.97227…,1]).
- If m₁ < 10⁻³, for this m₁ also a = 2^k√m₁ < 0.15, T = 1.5·1.7^k·m₁ < 0.08 and z = 1/3±2·4^k·m₁ with 2·4^km₁ < 0.02, k = 0, 1, 2, …; then the lists are sorted.

*The start boxes cover 𝒟.* The first and the last value of each list are floating point numbers. 10⁻⁶ and 1/6 are rounded down, 1.6 and 4.9 are rounded up, 0 and 1 are exact; the upper end of one part and the lower end of the next one are the same number. The last value for z is smaller than 1/3+0.05585 by 8·10⁻¹⁸, but larger than 1/3+0.055841, the upper end for z in 𝒟.

**Division** (function `solve`). For a box Q the program does the following.
1. *(E1), (E2).* If one of the conditions holds, the box is left out. The conditions are tested in floating point arithmetic. In both conditions of (E1) the right side has the additional factor 1+10⁻¹², which is larger than all rounding errors; so (E1) holds exactly for a box that is left out. (The same line of the source contains the condition z₁ ≥ 1/3+0.05585. It never occurs, because z₁ < z₂ ≤ the last value of the list.) In (E2) the rounding changes the numbers 15, 21.7 and 3.3 by less than 10⁻⁹ (as m₂ ≥ 10⁻⁶); (2.17) allows for much more, since it holds with √203 < 14.3, 20 and 3.29.
2. *(P).* The search looks for parameters. (It tries a list of start values and then random changes. The list contains values with κ₀ = 0 and σξ = 0.95·(V/2)((1+2T̂)/3−z₂), ξ ≤ 0.15; they are needed if a is large and T̂ is close to 1, because there the term with α⁺ in (2.15) allows only σ(κ₀+ξ) of about the size of L₀.) If the search is successful in ordinary arithmetic, `LBI` is computed. If `LBI` > 0, the box is counted as proved. If not, the search is repeated, at most twice, from standard start values and with a larger requirement.
3. *Otherwise* the box is divided into two halves, at the geometric mean for m, at the arithmetic mean for a, T, z; both halves contain the dividing side, whose computed position lies between the two ends. Each half is treated in the same way. After 40 divisions a box is not divided any more; it is counted as open (the first ten are printed). *Emergency exit:* if one start box needs more than 20000 calls of `solve`, it is given up and counted as open, too. Both rules can only lead to "NOT PROVED", never to a false proof.

So the start boxes and the divisions give a finite list of boxes that covers 𝒟. **If the program reports "open boxes 0" for all 17 parts, every box of the list satisfies (E1) or (E2) or (P), and Statement (C) is proved.**

### 3.7. The interval arithmetic, and what is assumed about the computer

An interval (type `V`) is a pair of floating point numbers a ≤ b and stands for all real numbers in [a,b]. All steps of `initV`, `preV` and `LBI` that belong to the bound use this type; the numbers of the box, the nodes and the parameters are floating point numbers and enter as [x,x].

- *Sum, difference, product, quotient* (operators, function `out`). The two ends are computed in ordinary arithmetic from the ends of the operands (for product and quotient: smallest and largest of the four combinations). Then the lower end a is replaced by a−(2.3·10⁻¹⁶|a|+10⁻³⁰⁰), the upper end b by b+(2.3·10⁻¹⁶|b|+10⁻³⁰⁰). *This is sufficient:* let v be the exact value, a its rounded value and u = 2⁻⁵³ = 1.1102…·10⁻¹⁶. Then |v−a| ≤ u|a|, or |v−a| < 10⁻³²³ in the range of underflow. The computed new end differs from a−(2.3·10⁻¹⁶|a|+10⁻³⁰⁰) by at most (1+10⁻¹⁵)u|a|+10⁻³¹⁵. As 2u = 2.2204…·10⁻¹⁶ < 2.29·10⁻¹⁶, the new end is ≤ a−u|a|−10⁻³²³ ≤ v. The upper end is treated in the same way.
- *Square root, arctan, ln, sin, cos* (function `wide`). The functions √, arctan, ln are monotone, and they are evaluated at the two ends (for √ a negative lower end is replaced by 0; the exact arguments are ≥ 0); then the ends are moved outwards by the relative amount 2·10⁻¹⁵, which is 9 units of 2⁻⁵², and by 10⁻³⁰⁰. sin and cos are needed only at the angles χ_j; there cos is monotone on [0,π], and both are moved outwards by a further 10⁻¹⁵ (this also covers χ₄ = π/2, where sin has its maximum).
- *π* is the interval [3.141592653589793, 3.1415926535897936]; the two ends are neighbouring floating point numbers, and π = 3.14159265358979323846… lies between them.
- *Exceptions:* see the table in 3.5.
- *Comparisons* use the end that makes the statement safe: "e′(c₂)+n_i ≤ 0 is verified" means that the upper end of the interval is ≤ 0, and so on.

**Assumptions.** (1) The processor and the compiler use IEEE 754 double precision with rounding to the nearest number for +, −, ·, / and √; no operations are contracted (option `-ffp-contract=off`) or reordered (no option of the kind "fast-math"), and there are no registers with excess precision (true for the usual 64-bit processors). (2) The functions atan, log, sin, cos of the C library have a relative error below 2·10⁻¹⁵, 9 units in the last place. The usual C libraries document errors of 1 or 2 units for these functions. (3) The compiler translates the program correctly, and the computer works without errors.
 The function pow, whose accuracy is not needed, occurs in the nodes y_k, for which only y₀ = 0, y₂₄ = T̂ and y_k ≤ y_{k+1} matter; this is checked. The random numbers, the threads and all functions that work in ordinary arithmetic influence only the choice of the parameters and of the divisions.

### 3.8. Where the steps stand in the source

| Name in the source | Content | Section |
|---|---|---|
| `V`, `out`, `wide`, operators, `vmax`, `vmin`, `vsqrt`, `vatan`, `vlog`, `VPI`, `VE0`, `V13`, `V6` | interval arithmetic; π, E₀, 1/3, π/6 as intervals | 3.7 |
| `bad`, `WIDE`, `exc` | exceptions | 3.5 |
| `ve`, `ve1`; `BC`, `NQ`, `qa` | e and e′; β₁, N = 40000, n₀ = −3 | 3.2 |
| `initV`; `nd`, `up`, `cc`, `ecl` | table: n_i, u_i, the points c and lower bounds for e(c) | 3.2 |
| `EpU1`, `EpU`, `EpL` | Ē at a number, upper bound on an interval, lower bound of E⁺ | 3.2 |
| `Box`, `Par` | m₁, …, z₂; σ (`sg`), λ (`l`), and for both ends θ, κ₀, κ₁, ξ | 2.6 |
| `pre` (only `y`, `last`, `Th`) | the nodes y_k, case B, the base point T̂ | 3.3 |
| `preV`; `cl`, `ch`, `w`, `S`, `eS` | c′, c″, w, s_{kj}, e(−s_{kj}) | 3.3 |
| `cellV` | the bound R_{kj} of Lemma 7: `ok` = the two conditions of (b) are verified | 3.3 |
| `LBI` | Proposition 8 | 3.5 |
| in `LBI`: `sq`, `e0`, `ea`, `T`, `v`, `Dp`, `mu` | √(1−λ²), ε₀, ε̂, T̂, V, Δ, μ₁ | 2.6 |
| in `LBI`: `ta`; `a2`, `M`, `zz`, `w`; `g`, `c3`, `c3z`, `zq`, `c2z`, `rho1` | √(1−λ²)/λ; a₂, m₂, z₂, 1−z₂ (in `preV` and `cellV` `w` is the weight of Lemma 7); (z₂−T̂)⁺, V³/3, (V³−b³)/3, bg²/2+g³/3, (V²−b²)/2, ∫_{T̂}¹ρ̂(1−y)dy | 2.6, 3.4 |
| in `LBI`: `Z`, `R0`, `IR`, `IZ`, `La`, `IH` | Z, R, ∫₀^yR, ∫₀^yZ, Λ, ∫₀^yΛ | 3.4 |
| in `LBI`: `rf2`, `zf`, `GT`, `lin`, `al`, `LG` | 2r₂, r₀, r₁, L₀, α⁺, the term with (α⁺)² | 3.4, 2.6 |
| in `LBI`: `ys`, `Ls`, `qf`, `q`, `I`, `J`, `lossT` | y_s, L_s, q, q(y_k), the bounds (3.3), (3.4) | 3.1–3.4 |
| in `LBI`: `c0`, `c1`, `c2` | C₀, C₁, −r₂ | 3.5 |
| `solve`, `main` | (E1), (E2), division; start grid, threads, output | 3.6 |

*Nothing need be checked in* `e`, `e1`, `Ep`, `init`, `cell`, `LB`, `search`: these functions work in ordinary arithmetic and only look for parameters, start values and the direction of a division. `LBI` replaces κ₀ and κ₁ by E₀−10⁻¹² if they are within 10⁻⁹ of E₀, and lowers θ by 2·10⁻¹² if θ+ξ is within 10⁻¹² of π/6. This only makes the conditions of 3.3 verifiable; every admissible value of the parameters is allowed.
 (An older version of the program worked in double precision without intervals; it is not a proof and is not used here.)

### 3.9. How to run the program, and its output

    g++ -O2 -pthread -ffp-contract=off cert_N121_d3_sb_iv.cpp -o cert_sb_iv
    ./cert_sb_iv 1 1e-6 3e-6 margins.txt

The second line treats the range 10⁻⁶ ≤ m ≤ 3·10⁻⁶. The whole range was divided into the 17 parts of the table below; neighbouring parts have the same floating point number as common end, so there is no gap between them.

The arguments are: the number of threads, the two ends of the range of m, and (optional) a file for the boxes with the smallest values of `LBI`. For each part the last three lines have to be
 "boxes …, open boxes 0, rejections by LBI after a successful search: …",
 "smallest lower end of LBI: … in units of 1e-3*m2^2" with a positive number,
 "PROVED (interval arithmetic)".
If a box is open, the last line is "NOT PROVED". "boxes" is the number of boxes for which (P) was verified; boxes with (E1) or (E2) are not counted.

**Results** (30 December 2026). All 17 parts were run with the source with the md5 409aefb51e5de90b919705446b1ee068, compiled once with g++ 13.3.0 (C library glibc 2.39, 64-bit system). The command was `./cert_sb_iv 1 <lower end> <upper end> <file>` for each part. "Start–end" are the times on the clock; two parts ran at a time, with the lowest priority on a machine that was shared with other computations.

| m | start boxes | boxes with (P) | open | rejections | smallest `LBI`/(10⁻³m₂²) | start–end (PT) | computing time |
|---|---|---|---|---|---|---|---|
| 10⁻⁶ … 3·10⁻⁶ | 661626 | 27729 | 0 | 0 | 1.050699 | 00:51–01:01 | 113 s |
| 3·10⁻⁶ … 10⁻⁵ | 601730 | 26919 | 0 | 0 | 1.010105 | 00:58–01:05 | 102 s |
| 10⁻⁵ … 3·10⁻⁵ | 462536 | 22696 | 0 | 0 | 1.024423 | 01:01–01:05 | 79 s |
| 3·10⁻⁵ … 10⁻⁴ | 410655 | 21561 | 0 | 0 | 1.001055 | 01:05–01:09 | 72 s |
| 10⁻⁴ … 3·10⁻⁴ | 310562 | 20504 | 0 | 0 | 1.021223 | 01:05–01:09 | 60 s |
| 3·10⁻⁴ … 10⁻³ | 265499 | 18882 | 0 | 0 | 1.023558 | 01:09–01:14 | 58 s |
| 10⁻³ … 2·10⁻³ | 55440 | 56254 | 0 | 0 | 1.015146 | 01:09–01:16 | 84 s |
| 2·10⁻³ … 4·10⁻³ | 55440 | 56139 | 0 | 0 | 1.119499 | 01:14–01:20 | 68 s |
| 4·10⁻³ … 7·10⁻³ | 46200 | 46681 | 0 | 0 | 1.103806 | 01:16–01:22 | 61 s |
| 7·10⁻³ … 0.012 | 43120 | 43457 | 0 | 0 | 1.050120 | 01:21–01:26 | 54 s |
| 0.012 … 0.02 | 43120 | 43426 | 0 | 0 | 1.063630 | 01:22–01:27 | 70 s |
| 0.02 … 0.035 | 46200 | 46589 | 0 | 0 | 1.021801 | 01:26–01:31 | 53 s |
| 0.035 … 0.06 | 43120 | 43737 | 0 | 0 | 1.000693 | 01:27–01:33 | 69 s |
| 0.06 … 0.1 | 43120 | 44132 | 0 | 0 | 1.001709 | 01:31–01:36 | 59 s |
| 0.1 … 0.2 | 55440 | 60351 | 0 | 0 | 1.002046 | 00:31–00:42 | 147 s |
| 0.2 … 0.4 | 55440 | 63862 | 0 | 0 | 1.000283 | 00:31–00:51 | 259 s |
| 0.4 … 1.6 | 110880 | 101026 | 0 | 0 | 1.001656 | 00:42–00:58 | 181 s |
| **sum** | 3310128 | **743945** | **0** | 0 | | | 27 min |

Every part ended with "PROVED (interval arithmetic)". *An earlier version of the search, with the same `LBI`, had ended with "PROVED", too, for the 14 parts up to m = 0.1.* There the parts 0.1 … 0.2 and 0.2 … 0.4 were stopped, because the search divided one start box with a ≥ 3 and T₂ = 1 again and again, in the part 0.1 … 0.2 down to the limit of 40 divisions, so that this part would have ended with "NOT PROVED". (The start values with σξ ≈ 0.95·L₀ in 3.6 were missing.) The part 0.4 … 1.6 was stopped when the new version was ready.

With one thread the program is deterministic: the same compiler and library give the same output again. With several threads, or with another library, the number of boxes and the smallest value can differ a little, because the search starts with parameters of neighbouring boxes that are already finished; the proof does not depend on it. Here every part was run with one thread. The smallest value is close to 1 because the search stops as soon as the bound in ordinary arithmetic is larger than 10⁻³m₂²; it does not say how sharp the inequality is.
 The complete output is in `code/cert_N121_d3_sb_iv_output.txt`.

*A second evaluation.* This is not a part of the proof. (1) The smallest one of the four numbers 𝓗(ζ,μ) was computed directly from the definition (2.15) with another program in another language: all integrals by numerical quadrature, 𝖤 from its definition by solving e′(β)+q = 0, without error bounds. This was done for 96 boxes from eight ranges of m between 10⁻⁶ and 1.456, with the parameters found by the program. In all 96 boxes the value of `LBI` was smaller; the differences lay between 1.6·10⁻⁹·m₂² and 3.9·10³·m₂² (they are large for boxes that are far from the critical ones). (2) `LBI` was called with boxes, nodes and parameters that violate one hypothesis at a time or contain NaN or ∞ (36 cases); all were rejected. (3) *Seven test points.* By Proposition 4 a value certified for a box is at most 𝒜_λ(K) for every K in the box; for seven thin bodies of revolution with a = 0 and m = 0.001, 0.01, 0.03, 0.1, 0.5, 0.8, 1.1 another reader computed the resulting upper bounds 0.0648, 0.0697, 0.0818, 0.1450, 0.2647, 0.1903, 0.1798 for min 𝓗/m² (for all admissible λ). In small boxes around the seven points (m,0,T,z) the largest values of `LBI`/m² that the search found were 0.0643, 0.0678, 0.0764, 0.1243, 0.2131, 0.1508, 0.1582; so the bounds were not exceeded (and also not by the nine accepted boxes of the earlier run that contain one of the points), and in the critical region (the first three points, T ≈ 1.14m, z ≈ 1/3−0.34m) they were almost reached.

### 3.10. For the auditor: where an error in Section 3 would be most likely

1. *Lemma 7(b) and `cellV`.* The trapezoidal rule is an upper bound only if all arguments are ≥ −E₀ and 𝖤 = E⁺ there. Compare the conditions with the variable `ok`.
2. *Lemma 6(c), the interval W, and (3.2).* β₁ is not exactly β_*; the difference has to be absorbed by the table.
3. *Special values* (table in 3.5): does an exception or a violated hypothesis always lead to a rejection? Earlier versions of the program did not check q(y)+ξ ≤ π/6 and −κ₀+ξ ≤ π/6; this was found while this section was written.
4. *Lemma 5 for a y_s that is not optimal*, together with the choice of L_s in `LBI` (upper ends of two intervals).
5. *The boxes that are left out:* the two lines with (E1) and (E2) at the beginning of `solve`, and the last interval in T (case B: `last`, `LG/T`, `mu`).

---

## 4. The other programs in `code/`

**`higher1_constants.py`** (library python-flint; ball arithmetic with 120 bits). It certifies 48 inequalities between explicit real numbers: the numbers of Section 1.6, the facts (e1)–(e3) of Section 2.0, and the constants of Sections 2.8 and 2.9, among them the closed form of I₂ up to 10^{−7} by rigorous integration. Every line of the output shows both sides of one inequality. Run: `python3 higher1_constants.py`. Expected last line: `all 48 inequalities are certified`. Measured time: 0.2 s. The proof does not depend on this program; every one of these inequalities can be checked with a pocket calculator.

**`higher1_tests.py`** (libraries numpy and scipy; floating point numbers, random samples). **It is not a part of the proof.** Run: `python3 higher1_tests.py 1 20` (seed; seconds for each of the five tests). Measured time: 95 s on a loaded machine. All "smallest differences" must be ≥ 0 up to the grid error. Results of the run of 29 December 2026, 23:11 PT, with seed 1 (a second run with seed 2 gave similar numbers, no violation):
1. Formula (2.1) against s(K) from the normal cones and w̄(K) from the dihedral angles, 1494 polytopes: largest difference 1.2·10^{−3}, the error of the grid with 800 steps.
2. (2.4), (2.5), (2.6) and S(c−z) ≥ 2π𝒜_λ, for arbitrary z ∈ (0,1), with exact sums over the facets; differences divided by 2πm² (for (2.5) by p): smallest values 1·10^{−9}, −4·10^{−11} (rounding), 1·10^{−8}, 8·10^{−4}. For the true z the smallest value of (c−z)/w̄(K) was 0.0009 > 0.
3. Proposition 4 with random boxes around the four numbers of a polytope and random parameters, 224 boxes in case A and 36 in case B: smallest value of (𝒜_λ−min 𝓗)/m²: 0.16 (seed 2: 657 and 98 boxes, 0.11).
4. Section 2.9: 1744 families b°_ω (48 directions ω on the whole circle, concave in y, 0 ≤ b°_ω ≤ πφ) with 10^{−6} < m < 10^{−5}, a² < 203m, T < ½, z from (2.18): 𝒜_1/m² was never below 0.0514−240m; the smallest surplus was 0.11. Random families do not come near the smallest value. Take the body of revolution with φ(0) = 0, φ′ = min(β(q₀(y)),C) on [0,T], φ linear on [T,1], φ(1) = 0. Here q₀ is the function of Section 2.9, e′(β(q)) = −q, T ≈ 1.143m is the point with q₀(T) = −E₀, and C is chosen so that φ(T) = m. This is a thin cone with a rounded bottom. For it 𝒜_1/m² is 0.0604 for m = 10^{−3} and 0.0598 for m = 10^{−5}; the limit is π/12−(3/4)I₂+½E₀−35/162 = 0.0597…. (For thin circular cones the limit is 0.1648….) The program prints these values, too. *Whoever writes an own test should take ω from the whole circle:* γ = ψ/6 in 2.8(i) is false for the mean over a few directions, and then the inequality fails.
5. Part B with bodies of revolution, 6 ≤ d ≤ 12, 2714 bodies: the theorem, (1.2), (1.3) for a random h, (1.4) and 𝓛 ≥ 0: no violation (smallest differences 6·10^{−3}, 7·10^{−6}, −6·10^{−17}, −3·10^{−16}, 9·10^{−5}; the two negative numbers are rounding errors).

---

## 5. For the auditor: where an error would be most likely

1. **Section 2.2, from (2.2) to (2.4).** The number 1 is split as λ|ν′|+h_{C_λ}(ν)+ε(ν). Check that h_{C_λ} is convex across the cone |x′| = λ|x|, that the lids K_y are counted with the normal −u (ε = ε₀, ν′ = 0), and that λ < 1 is used only together with z ≤ 1/3.
2. **Section 2.3, (2.5) and (2.6).** The one-sided bound τ° ≥ −r/(1−y) is turned into a bound for ∫|τ°|. The term −zv(0) from the partial integration has to cancel exactly the contribution zε₀v(0) of the bottom.
3. **Lemma 3 and Step 4 in the proof of Proposition 4.** Near the top the slopes b_ω′ may tend to −∞. Check the three cases in Lemma 3(b), in particular s₂ < t, and the bookkeeping: the term −σκ₀φ(1) is absorbed together with ∫X_ω by Lemma 3(a).
4. **Proposition 4 as a statement on boxes.** The base point T̂ is not the maximum point T; so φ′ may be negative on (T,T̂] (loss term with Δ), and in case B the slope of η̄ at T̂ is larger (factor D). Check that z₂, a₂, m₂ are the worst values in every term, and that the formula (2.15) is the one that the program evaluates (Section 3; the list of the critical places there is 3.10).
5. **Section 2.9.** The main terms are 0.2617…−0.1050…+0.1108−0.2160…; so the margin is 0.0514m², about one fifth of the largest term. Check the signs in Step 3 (replacement of q₀ by q, where φ′ ≥ 0 is used) and the constant 7/3+3.3 in Step 6.

In Part B the delicate points are the use of κ ≥ √(2/π) in 1.1 and the choice h = M in 1.5, which needs ϑ > 1.
