Curated by Paata Ivanisvili

# Blind reconstruction C3 (level 2) of Theorem 10: centroid and circumcentre, every convex body, every d ≥ 3

| Claim | Verdict | Remark |
|---|---|---|
| Theorem 10, d ≥ 4, every convex body, uniformly in d | **VALID** | complete proof below; geometric part by hand, one inequality for a function of one variable in ball arithmetic (own code): each integer 3 ≤ d ≤ 1000 separately, and all real d ≥ 125 in one computation |
| Theorem 10, d = 3 | **VALID** | same proof and code |
| c_d cannot be replaced by a smaller constant | **VALID** | short proof in Section 7, independent of Theorem 3 |
| Hints 1–9 | correct | nothing in them had to be changed; hint 5 (null vector) is settled in Lemma 2, Case B |

**Level 2.** Trust in the computation means trust in the ball arithmetic library (Arb, through its Python interface). No gap is known to me.

## 0. Log and conditions
- Start 11:01 PT, 22 December 2026. Read: the rules, `blind_statements_A3.md`, `blind_statements_A.md`, `blind_statements_A2.md`, and `blind_hints_A3.md` completely (hints 1 to 9, at 11:02 PT). So this is a level 2 reconstruction. No other file of the folder was opened. I did list the folder once, at 11:01 PT, before I had read that the rules ask not to do this; so I saw the names, sizes and dates of the other files, and nothing of their contents.
- Taken from the hints: the elementary inequality (1), the idea to cut K into cones by an indefinite form (3, 4, 5), the type of the extremal sets (6, 7), the way to fix ρ (8), the variable tan ψ = r₀x (9). All proofs, the reduction in Section 4, the scaling in Section 5 and the code are my own.
- Theorems 1–4 and 7 of the earlier files are **not** used. The optimality of c_d is proved again in Section 7.

- First complete version 11:34 PT; re-read line by line, final runs with the final code, last change 11:44 PT.

## 1. Notation
d ≥ 3, n = d−1, γ = c_d, h = (d+1)γ/d ∈ (0,1), ε = d(1−h), a₀ = arccos h, r = tan a₀ = (1/h²−1)^{1/2}, and
 (1.1) 1+ρ = (1/n − hⁿ(1−√(1−h²))/d)/(1−h).
Let o(K) = 0, R(K) = 1. So K ⊂ B, the closed unit ball, and there is a finite set P ⊂ K∩∂B with 0 ∈ conv P. For a unit vector v write x_v = ⟨x,v⟩, x_h = x − x_v v, and
 𝔹(x,y) = ⟨x_h,y_h⟩ − ρx_vy_v = ⟨x,y⟩ − (1+ρ)x_vy_v.
The equation of c_d in the form that is used below: with cos a = t,
 (1.2) nd∫₀^{a₀} cos^{n−1}a (cos a − h) da = h^d.
(The region {y ≥ h, x ≥ 0} of the unit disc together with the triangle with the vertices (0,0), (0,h), (sin a₀,h) is the sector 0 ≤ a ≤ a₀, a measured from the y-axis. The integral of (y−γ)y^{n−1} over this triangle is tan a₀(h^{n+2}/(n+2) − γh^{n+1}/(n+1)) = 0, and over the sector it is (d+1)^{-1}∫₀^{a₀}cos^{n−1}a(cos a−h)da.)

**Side conditions**, verified for every d ≥ 3 in Section 6:
 (S1) r² < ρ; (S2) ε < h and (1+ρ)ε² < 1; (S3) s₊ < γ, where s₊ = r/(r²+ρ²)^{1/2}.

**Goal.** J(K) := ∫_K(x_v−γ)dx < 0 for every unit vector v. Then ⟨g(K),v⟩ < γ for all v, hence |g(K)| < γ = c_d.

## 2. An elementary inequality
**Lemma 1.** If y ∈ K, then (d+1)⟨g(K),v⟩ < d·max_{x∈K}x_v + y_v.
*Proof.* Let H = max_K x_v and use polar coordinates about y: K = {y+tu: |u| = 1, 0 ≤ t ≤ t(u)}. Then ∫_K(x_v−y_v)dx = ∫ t(u)^{d+1}u_v/(d+1) du ≤ (d/(d+1))(H−y_v)∫t(u)^d/d du = (d/(d+1))(H−y_v)|K|, because t(u)u_v ≤ H−y_v. Equality for almost all u is impossible, since K has interior points. ∎
So if K has a point y with y_v ≤ −ε, then ⟨g,v⟩ < (d−ε)/(d+1) = dh/(d+1) = γ. **From now on y_v > −ε for all y ∈ K.**

## 3. The pieces
Let 𝒦 = {y: y_v < 0, |y_h|² < ρy_v²}. If y ∈ closure(𝒦)∖{0} and u ∈ −𝒦, then 𝔹(y,u) > 0 (Cauchy–Schwarz). If |u| = 1 and u_v ≥ h, then |u_h|² ≤ 1−h² = r²h² < ρu_v² by (S1), so u ∈ −𝒦.

**Lemma 2.** There are distinct points p₁,…,p_m ∈ P and closed convex cones 𝒞₁,…,𝒞_m with apex 0 and ∪𝒞_j = ℝ^d such that 𝒞_i∩𝒞_j has measure zero for i ≠ j, and
(i) p_j ∈ 𝒞_j; (ii) if u ∈ 𝒞_j, |u| = 1 and u_v ≥ h, then 𝔹(p_j,u) ≥ 0.
*Proof.* **Single cone.** If some p ∈ P lies in closure(𝒦), take m = 1, p₁ = p, 𝒞₁ = ℝ^d; (ii) holds by the remark above. So let P∩closure(𝒦) = ∅.
**A common construction.** Suppose that we have distinct p₁,…,p_m ∈ P, m ≥ 2, λ_j > 0 with Σλ_j = 1, x = Σλ_jp_j ∈ closure(𝒦), and a linear subspace L with a_j := p_j−x ∈ L, 𝔹(x,·) = 0 on L, 𝔹 ≥ 0 on L, 𝔹(a_j,a_j) > 0. Put n_j = a_j/𝔹(a_j,a_j)^{1/2} and 𝒞_j = {u: 𝔹(n_j,u) ≥ 𝔹(n_i,u) for all i}. These cones cover ℝ^d. The n_j are distinct: |x| < 1, and two different points of the sphere do not lie on one ray from x. So 𝒞_i∩𝒞_j lies in a hyperplane.
(i) 𝔹(n_i,p_j) = 𝔹(n_i,a_j) ≤ 𝔹(a_j,a_j)^{1/2} = 𝔹(n_j,p_j) by the Cauchy–Schwarz inequality for the semidefinite form 𝔹 on L.
(ii) Σ_iλ_i𝔹(a_i,a_i)^{1/2}𝔹(n_i,u) = 𝔹(Σλ_ia_i,u) = 0, so max_i𝔹(n_i,u) ≥ 0. For u ∈ 𝒞_j this maximum is 𝔹(n_j,u); so 𝔹(a_j,u) ≥ 0. Also 𝔹(x,u) ≥ 0, since u ∈ −𝒦 and x ∈ closure(𝒦). Add.
**Case A: conv P∩𝒦 ≠ ∅.** Let x be a point of the compact set conv P∩closure(𝒦) at which −𝔹(x,x) is largest. Then −𝔹(x,x) > 0, so x ∈ 𝒦. For y ∈ conv P and small t > 0 the point x+t(y−x) is in conv P∩𝒦, so 𝔹(x,y−x) ≥ 0. Write x = Σλ_jp_j with distinct p_j ∈ P, λ_j > 0. Then Σλ_j𝔹(x,p_j−x) = 0 with non-negative terms, so 𝔹(x,a_j) = 0. Since P∩closure(𝒦) = ∅, m ≥ 2, |x| < 1 and a_j ≠ 0. Let L = {y: 𝔹(x,y) = 0}. As 𝔹(x,x) < 0 and 𝔹 has the signature (d−1,1), 𝔹 is positive definite on L.
**Case B: conv P∩𝒦 = ∅.** Separate the convex set conv P from the open convex cone 𝒦. Since 0 ∈ conv P and 0 ∈ closure(𝒦), there is w ≠ 0 with 𝔹(w,·) ≤ 0 on 𝒦 and 𝔹(w,·) ≥ 0 on conv P. Testing y = −v and y = −v+θe, e ⊥ v, |e| = 1, θ < √ρ, gives w_v ≤ 0 and |w_h| ≤ √ρ|w_v|, so w ∈ closure(𝒦)∖{0}. Write 0 = Σλ_jp_j with distinct p_j ∈ P, λ_j > 0. Then 𝔹(w,p_j) = 0 for all j. Let L = {y: 𝔹(w,y) = 0}. If 𝔹(w,w) < 0, then 𝔹 is positive definite on L, and the construction applies with x = 0. If 𝔹(w,w) = 0, then for y ∈ L: ρ|w_v||y_v| = |⟨w_h,y_h⟩| ≤ √ρ|w_v||y_h|, so 𝔹(y,y) ≥ 0, with equality only for y ∈ ℝw. The case p_j ∈ ℝ₊w is excluded (P∩closure(𝒦) = ∅). If no p_j is in ℝw, take x = 0. If p₁ = −w/|w|, drop p₁: the points p₂,…,p_m with the weights λ_j/(1−λ₁) have x = −λ₁p₁/(1−λ₁) ∈ ℝ₊w ⊂ closure(𝒦). Then 𝔹(x,·) = 0 on L, a_j = p_j−x ∈ L, and 𝔹(a_j,a_j) = 𝔹(p_j,p_j) > 0; so a_j ≠ 0 and at least two points remain. ∎

Put K_j = K∩𝒞_j. These are convex compact sets that contain 0 and p_j, and J(K) = Σ_jJ(K_j). **It is enough to prove J(K_j) ≤ 0, with J(K_j) < 0 if K_j has interior points.**

## 4. One piece: reduction to a function of one variable
Fix j, p = p_j, s = p_v. We have s > −ε (Section 2). If s ≥ h, then (i), (ii) with u = p give 𝔹(p,p) ≥ 0, but p ∈ −𝒦 gives 𝔹(p,p) < 0. So **−ε < s < h**, and |s| < h by (S2).
Write x = ξp+yθ with y ≥ 0, θ ∈ p^⊥, |θ| = 1, τ = ⟨θ,v⟩. Then |τ| ≤ τ₁ := (1−s²)^{1/2}, dx = y^{n−1}dξdydθ, x_v = ℓ(ξ,y) := sξ+τy. Let M = M_θ be the section of K_j. It is a convex compact subset of D⁺ = {ξ²+y² ≤ 1, y ≥ 0} with [0,1]×{0} ⊂ M, and J(K_j) = ∫J(M_θ)dθ, J(M) = ∫_M(ℓ−γ)y^{n−1}dξdy. Since 𝔹(p,u) = ⟨p,u⟩−(1+ρ)su_v, (ii) says
 (4.1) z = (ξ,y) ∈ M, ℓ(z) ≥ h|z| > 0 ⟹ ξ ≥ (1+ρ)sℓ(z).
In polar coordinates (ξ,y) = t(cos φ,sin φ), with ℓ(φ) = s cos φ+τ sin φ and the radial function t(φ) of M,
 (4.2) (d+1)J(M) = ∫₀^π sin^{n−1}φ·t(φ)^d(t(φ)ℓ(φ)−h)dφ.

**Proposition 3.** Assume (S1)–(S3) and let 𝔈(s) be the function (4.5), with 𝔈(s) ≤ 0 on (−ε,s₊) and equality only for s = 0. Then J(M) ≤ 0. If M has interior points and τ < τ₁, then J(M) < 0.

Consequence: {θ: τ = τ₁} is one point of the sphere S^{d−2}, a null set because d ≥ 3. So J(K_j) < 0 if K_j has interior points, and Theorem 10 follows.

*Proof.* **Step 1 (cutting).** Let Φ be the set of the directions φ ∈ (0,π) of points of M; it is an interval with the lower end 0 (or empty). If ℓ ≤ h on Φ, (4.2) gives J(M) ≤ 0, and < 0 if M has interior points. So let ℓ(φ) > h for some φ ∈ Φ. As |s| < h, this implies τ > 0. Since ℓ(0) = s < h and ℓ(π) = −s < h, {φ ∈ [0,π]: ℓ ≥ h} = [φ₋,φ₊] with 0 < φ₋ < φ₊ < π. Let β₁ = min(sup Φ,φ₊) and M₁ = {z ∈ M: z has a direction in [0,β₁]}∪{0}. This is convex, and J(M) ≤ J(M₁), because only directions with ℓ < h were removed. By (4.1) and continuity, cos φ ≥ (1+ρ)sℓ(φ) for φ ∈ [φ₋,β₁].
We have 1−(1+ρ)s² > 0: for s ≤ 0 by (S2). For s > 0 take φ ∈ Φ with ℓ(φ) > h; then cos φ > 0 and (1−(1+ρ)s²)cos φ ≥ (1+ρ)sτ sin φ > 0. Let k_s = (1+ρ)s/(1−(1+ρ)s²). The condition at φ = β₁ says that this ray lies in the half-plane {ξ ≥ k_sτy}, and so does the ray φ = 0. Hence M₁ ⊂ {ξ ≥ k_sτy}.
**Step 2 (τ = τ₁ is the worst case).** Let M₂ be the image of M₁ under (ξ,y) ↦ (ξ,(τ/τ₁)y). Then M₂ ⊂ D⁺ is convex, contains [0,1]×{0}, and M₂ ⊂ {ξ ≥ k_sτ₁y}. With ℓ₁(ξ,y) = sξ+τ₁y and J₁(·) = ∫(ℓ₁−γ)y^{n−1} we have J₁(M₂) = (τ/τ₁)ⁿJ(M₁). So we have to show J₁(M₂) ≤ 0. Let s = cos φ₀, φ₀ ∈ (0,π); then ℓ₁(φ) = cos(φ−φ₀). Let β_max ∈ (0,π) be given by cot β_max = k_sτ₁. With κ = s/τ₁ = cot φ₀ one finds
 (4.3) β_max = φ₀−δ, tan δ = ρκ, δ ∈ (−π/2,π/2),
because cot(φ₀−δ) = (1+ρ)κ/(1−ρκ²) = k_sτ₁.
**s < s₊.** Let ℓ(φ) > h, φ ∈ Φ, φ ≤ β₁. The point (cos φ,(τ/τ₁)sin φ) has modulus ≤ 1, lies in {ξ ≥ k_sτ₁y}, and ℓ₁ = ℓ(φ) > h there. So its direction φ′ satisfies φ′ ≤ β_max and cos(φ′−φ₀) > h, that is φ′ > φ₀−a₀. Hence δ < a₀, ρκ < r, s < s₊. By (S3) s < γ.
**Step 3 (comparison).** Let N = M₂∩{ℓ₁ ≥ γ}. If N has no interior points, then J₁(M₂) ≤ 0, and < 0 if M₂ has interior points. Let N have interior points, e = (1,0). As ℓ₁(0) = 0 < γ and ℓ₁(e) = s < γ, N does not meet [0,1]×{0} = M₂∩{y = 0}. Let β be the largest direction of a point of N, attained at z₁ ∈ N, and let ψ be the largest angle at e between the vectors −e and z−e, z ∈ N, attained at z₂. Here ψ < π/2, and β ≤ β_max by Step 2. Let M₃ be the set of all z ∈ D⁺ with direction ≤ β and angle at e at most ψ (with 0 and e included). It is convex and N ⊂ M₃. On the ray from 0 through z₁ the function ℓ₁ increases from 0 and reaches γ at a point z₁′ ∈ [0,z₁]; on the ray from e through z₂ it increases from s and reaches γ at z₂′ ∈ [e,z₂]. Therefore M₃∩{ℓ₁ ≤ γ} ⊂ conv{0,e,z₂′,z₁′} ⊂ M₂. (The set of all z with y ≥ 0, direction ≤ β, angle at e ≤ ψ and ℓ₁ ≤ γ is a convex polygon. It is bounded, since ℓ₁ increases along both rays. Its vertices are 0, e, z₂′, z₁′: the line ℓ₁ = γ does not meet [0,1]×{0}; and if the two rays meet in a point A, then z₁ ∈ [0,A], so ℓ₁(A) ≥ γ.) So M₃∖M₂ ⊂ {ℓ₁ > γ} and M₂∖M₃ ⊂ {ℓ₁ < γ}, and
 (4.4) J₁(M₂) ≤ J₁(M₃).
**Step 4 (the value of M₃).** For a triangle Δ with the vertices 0, e, A one has J₁(Δ) = A_yⁿ[nℓ₁(A)+s−dh]/(nd(d+1)), since the length of the section at the height y is 1−y/A_y and (d+1)γ = dh. The ray from e that belongs to ψ meets the unit circle in the direction χ = π−2ψ > 0. If χ < β, M₃ is the union of the triangle (0,e,(cos χ,sin χ)) and the sector [χ,β], so nd(d+1)J₁(M₃) = W(β,χ), where for χ ≤ β
 W(β,χ) = nd∫_χ^β sin^{n−1}φ(ℓ₁(φ)−h)dφ + sinⁿχ[nℓ₁(χ)+s−dh].
If χ ≥ β, M₃ is a triangle with the apex A = t(cos β,sin β), 0 < t ≤ 1; then nd(d+1)J₁(M₃) = A_yⁿ[ntℓ₁(β)+s−dh]. This is negative if W(β,β) < 0: for ℓ₁(β) ≤ 0 because s < h < dh, and for ℓ₁(β) > 0 because the bracket increases in t and is negative for t = 1.
Let β̄ = min(β_max,φ₀+a₀) and g(χ) = W(β̄,χ), 0 < χ ≤ β̄. Using sin χ ℓ₁′(χ) = cos χ ℓ₁(χ)−s one computes
 g′(χ) = nd sin^{n−1}χ(1−cos χ)[h−s/d−ℓ₁(χ)].
Here 0 < h−s/d < 1 (s < h, and −s < ε = d(1−h)). Let a_s = arccos(h−s/d) and χ_* = φ₀−a_s; χ_* > 0 since s < h−s/d ⟺ s < γ. So g increases on (0,χ_*), decreases on (χ_*,φ₀+a_s), and increases afterwards. If β̄ ≤ χ_* or β̄ > φ₀+a_s, the maximum can be at the right end, but then g(β̄) < 0: if β̄ ≤ χ_*, then ℓ₁(β̄) ≤ h−s/d and nℓ₁(β̄)+s−dh ≤ s/d−h < 0. If β̄ > φ₀+a_s, then a_s < a₀, so s < 0 and nℓ₁(β̄)+s−dh ≤ n+s−dh = s−1+ε < 0. So a non-negative value of g is possible only if χ_* < β̄, and then g ≤ max(g(χ_*),0) with, for φ = φ₀−ω,
 (4.5) g(χ_*) = 𝔈(s) := nd∫_{max(δ,−a₀)}^{a_s} sin^{n−1}(φ₀−ω)(cos ω−h)dω − sinⁿ(φ₀−a_s)cos a_s,
because nℓ₁(χ_*)+s−dh = s/d−h = −cos a_s. So **g ≤ 0 on (0,β̄]**, and g(χ) = 0 only if s = 0, χ = χ_*. (For s = 0 the maximum is attained only at χ_* = π/2−a₀, because β̄ ≤ φ₀+a_s.)
W(β,β) < 0 for all β ≤ β_max: if ℓ₁(β) ≤ h, then nℓ₁(β)+s−dh ≤ s−h < 0. If ℓ₁(β) > h, then β < β̄ or β = β̄, and W(β,β) ≤ W(β̄,β) = g(β) ≤ 0, since the integrand is non-negative between β and β̄. Equality would imply s = 0 and β = χ_*, but ℓ₁(χ_*) = h for s = 0.
W(β,χ) ≤ 0 for all χ ≤ β ≤ β_max: as a function of β ∈ [χ,β_max] the derivative nd sin^{n−1}β(ℓ₁(β)−h) is positive exactly for |β−φ₀| < a₀. So W(β,χ) ≤ max(W(χ,χ),W(β̄,χ)) if χ ≤ β̄, and W(β,χ) ≤ W(χ,χ) otherwise.
So J₁(M₃) ≤ 0 in all cases, and J₁(M₃) < 0 if M₃ is a triangle.
**Strictness.** Let M have interior points and τ < τ₁. Then M₁ and M₂ have interior points. If N has none, J₁(M₂) < 0. If M₃ is a triangle, J₁(M₂) ≤ J₁(M₃) < 0. Otherwise M₃ contains the arc between the directions χ and β; M₂ lies in the ellipse ξ²+(τ₁/τ)²y² ≤ 1 and does not reach this arc. So M₃∖M₂ has positive measure, and the inequality in (4.4) is strict. ∎

## 5. The function 𝔈
**Lemma 4.** 𝔈(0) = 0 and 𝔈′(0) = 0.
*Proof.* For s = 0: φ₀ = π/2, δ = 0, a_s = a₀, and 𝔈(0) = 0 is (1.2). Let σ(s,ω) = sin(φ₀−ω) = (1−s²)^{1/2}cos ω−s sin ω. Then ∂_sσ(0,ω) = −sin ω, δ′(0) = ρ, and the integrand vanishes at the upper limit for s = 0. So the derivative of the first term of (4.5) at 0 is nd[−ρ(1−h)−(n−1)∫_h^1c^{n−2}(c−h)dc] = −ndρ(1−h)−d(n−1−nh+hⁿ). The second term is −S(s), S = σ(s,a_s)ⁿ(h−s/d), and S′(0) = −hⁿ[1+n√(1−h²)]. The sum is d−nd(1+ρ)(1−h)−nhⁿ(1−√(1−h²)), which is 0 by (1.1). ∎

**Scaling.** Let κ = s/(1−s²)^{1/2}, E = dr²/2, b = ndr³, ρ̂ = ρE/r, q = κ/E, and tan ω = rx. Then 𝔈(s) = (1−s²)^{(n−1)/2}F(q) with
 (5.1) F(q) = b∫_{max(ρ̂q,−1)}^{x₁}(1−κrx)^{n−1}(1+r²x²)^{−(n+1)/2}D(x)dx − (1+κ²)^{−1/2}(h−s/d)^d(1−κrx₁)ⁿ,
 D(x) = ((1+r²x²)^{−1/2}−h)/r², x₁ = r^{−1}((h−s/d)^{−2}−1)^{1/2}.
The interval −ε < s < s₊ becomes q₋ < q < q₊, q₋ = −ε/(E(1−ε²)^{1/2}), q₊ = 1/ρ̂. By Lemma 4 F(0) = F′(0) = 0. The hypothesis of Proposition 3 is
 **(F)** F(q) < 0 for q₋ ≤ q ≤ q₊, q ≠ 0.
It follows from F″ < 0 on [−0.16,0.16] and F < 0 on [q₋,−0.16]∪[0.16,q₊], because F is smooth on [−0.16,0.16] (x₁ > 0 and ρ̂|q| < 1 there) and F(q) = ∫₀^q(q−q′)F″(q′)dq′.
(S4) ρ̂|q₋| < 1 holds for all d ≥ 4; so the maximum in (5.1) is ρ̂q. For d = 3 it does not hold, and the lower limit is −1 for q < −1/ρ̂.

**Uniform form.** Let μ = d^{−1/3} and E = eμ. Then 1/d = μ³, r = √(2e)μ², r² = 2eμ⁴, b = (1−μ³)(2e)^{3/2}. Put H = (1+r²)^{1/2} = 1/h, η = H(H+1)/2, L₁(y) = −log(1−y)/y, L₂(y) = log(1+y)/y. Then
- D(x) = (1−x²)/(W^{1/2}H(W^{1/2}+H)), W = 1+r²x²; (1+r²x²)^{−(n+1)/2} = exp(−Ex²L₂(r²x²)); (1−κrx)^{n−1} = exp(−((1−2μ³)/(1−μ³))(b/2)q x L₁(κrx)); (1−κrx₁)ⁿ = exp(−(b/2)q x₁L₁(κrx₁));
- (h−s/d)^d = exp(−E L₂(r²)−sH L₁(sHμ³)); x₁² = 1+(1+r²)H(s/E)(1−y/2)/(1−y)², y = sHμ³, s/E = q(1+κ²)^{−1/2};
- ε = E/η, q₋ = −1/(η(1−ε²)^{1/2});
- ρ̂ = η h^d + E r g₃ − (r/2)ηL₂(r²) − η(1−μ³)L₂(r²)²(b/4)φ₂(Y) + 2ηE/b, where Y = (1−μ³)E L₂(r²), φ₂(Y) = (e^{−Y}−1+Y)/Y², g₃ = (ηL₂(r²)−1)/r².
All these expressions are analytic at μ = 0; there e = 3^{2/3}/2, b = 3, ρ̂ = 5/8, q₋ = −1, q₊ = 8/5, and
 F(q) = (3/2)∫_{5q/8}^{√(1+q)}e^{−3qx/2}(1−x²)dx − e^{−3q√(1+q)/2}.
The formula for ρ̂ follows from (1.1): E/(1−h) = dη, √(1−h²) = rh, so ρE = η(1+1/n−hⁿ(1−rh))−E; now hⁿ = e^{−Y} = 1−Y+Y²φ₂(Y), E² = r(1+1/n)b/4, 1/(nr) = 2E/b, E/(dr) = r/2.
**Lemma 5.** With θ = H−1: (1/2−θ/6)/(H+1) ≤ g₃ ≤ 1/(2(H+1)). *Proof.* g₃ = (H log H−H+1)/(θ²(H+1)) and H log H−H+1 = ∫₁^H log t dt, where (t−1)−(t−1)²/2 ≤ log t ≤ t−1. ∎
The number e = e(μ) is determined by F(0) = 0, that is Φ(e,μ) := b∫₀¹exp(−Ex²L₂(r²x²))D dx − exp(−E L₂(r²)) = 0. For each d there is exactly one solution (this is the uniqueness of c_d). So if Φ(e₁,μ) < 0 < Φ(e₂,μ) for all μ in an interval, then e₁ < e(μ) < e₂ there.

## 6. The computation
Code in `code_blind_C3/`: `ballfun.py` (enclosures of F, F′, F″), `verify.py` (the verification). All numbers are balls that contain the exact values. The integrals are computed by the rigorous integration routine of the library, which bounds the error through values on complex neighbourhoods; the integrand returns "not finite" on every ball on which a logarithm, a root or a quotient is not known to be analytic, and the routine then bisects. The three values F, F′, F″/2 come from truncated power series in the increment of q with ball coefficients, so they are valid for all q of a ball.

**6.1. One integer d.** The root h of (1.2) is enclosed by a sign change (the left side of (1.2) minus h^d decreases in h) in an interval of length about 10^{-12}. Then (S1), (S2), (S3), and (S4) for d ≥ 4, are checked. F″ < 0 is checked on a cover of [−0.16,0.16]. On a cover of [q₋,−0.16]∪[0.16,q₊] F < 0 is checked by F(q) ∈ F(m)+F′(m)(q−m)+½F″(ball)(q−m)², m the midpoint, or, near q₋, where x₁ → 0, by direct evaluation; a ball for which the sign is not decided is bisected. For d = 3 the part q < −1/ρ̂ is treated with the lower limit −1.
*Result: all conditions hold for every integer 3 ≤ d ≤ 1000.* (`output_fixed_3_1000.txt`. The upper bounds printed there belong to the coarsest balls on which the sign was decided, since the bisection stops at the first success. So they can be close to 0, and "-0.0000" is a negative number that was rounded for printing. The function itself is not that close to 0: F″(0) ≈ −1, and |F| is about 0.01 or larger for |q| ≥ 0.16.)

**6.2. All d ≥ 125.** The interval 0 ≤ μ ≤ 1/5 is divided into boxes of the length about 0.002. In each box e(μ) is enclosed by the sign change of Φ, for all μ of the box at once. Then the same conditions are checked with the formulas of the uniform form in Section 5, in the scaled form in which they make sense for μ → 0: ρ/μ > 2eμ³ for (S1), (eμ/ρ̂)² < h²/(1+μ³)² for (S3), since s₊ ≤ r/ρ = eμ/ρ̂. L₁ and L₂ are Taylor polynomials of degree 23 with a bound of the remainder and of its first two derivatives, for arguments of modulus < 1/2; φ₂ is enclosed by its alternating series, g₃ by Lemma 5.
*Result: all conditions hold for every real d ≥ 125.* (101 boxes; `output_boxes_125.txt`. A run with d ≥ 25 also succeeded, 171 boxes, `output_boxes_25.txt`; so 25 ≤ d ≤ 1000 is covered twice.)

So (S1)–(S3) and (F) hold for every d ≥ 3. With Lemma 4 this gives the hypothesis of Proposition 3, and **Theorem 10 is proved for every d ≥ 3**.

**6.3. Tests (not part of the proof).**
- `test_formula.py`: 𝔈(s) from (4.5) with 30-digit quadrature and an own root finder, no scaling; 168 values for 11 dimensions between 3 and 10⁶, all inside the balls of the two evaluations.
- `test_derivative.py`: F′ and F″ by numerical differentiation of the unscaled formula, 50 values for d = 3, 4, 10, 40, 1000, all inside the balls.
- `second_run.py`: 128 bits, smaller tolerance, split point 0.11 instead of 0.16; d = 3,…,20, 50, 124, 125, 999.
- `test_planar.py`: the set M₃(β̄,χ_*) reproduces 𝔈(s) up to 4·10^{-5} (planar quadrature), 5400 random admissible sets M for d = 3, 4, 7, 20 give no positive value, and Lemma 2 (i), (ii) holds in 180 random configurations with conv P∩𝒦 ≠ ∅ (about 5·10⁵ directions).
- `test_caseB.py`: Lemma 2, Case B for d = 3, 4, 6, with w timelike, w null, and w null with −w/|w| ∈ P: 360 configurations, about 5.8·10⁵ directions, no violation of (i) or (ii).

Sample values (floating point): d = 4: h = 0.862052, ρ = 0.843797, ε = 0.55179, s₊ = 0.57168, F″(0) = −1.0741. d = 1000: ρ = 0.090470, ε = 0.09872, s₊ = 0.15348, F″(0) = −1.0194. The margin in (S3) is smallest for d = 3: s₊ = 0.58891, γ = 0.59708.

## 7. The constant is optimal
Let p ⊥ v be unit vectors, M* the set in the (ξ,y)-half-plane bounded by [−1,1]×{0}, the chords from (±1,0) to (±sin a₀,cos a₀) and the arc between them, and for small ϑ > 0
 K_ϑ = {ξp+z: z ⊥ p, ⟨z,v⟩ ≥ |z|cos ϑ, (ξ,|z|) ∈ M*}.
K_ϑ is convex, because z ↦ |z| is convex and (ξ,y) ∈ M*, 0 ≤ y′ ≤ y imply (ξ,y′) ∈ M*. It lies in B and contains ±p, so o(K_ϑ) = 0, R = 1. By (1.2) and the triangle formula in Step 4, ∫_{M*}(y−γ)y^{n−1}dξdy = 2𝔈(0)/(nd(d+1)) = 0. Hence ⟨g(K_ϑ),v⟩ is γ times the mean of ⟨θ,v⟩ over the spherical cap {⟨θ,v⟩ ≥ cos ϑ}, at least γ cos ϑ. Let ϑ → 0. ∎

## 8. Remarks
1. *Where d ≥ 3 is used.* Only for the strict inequality: the half-planes with τ = τ₁ form a null set.
2. *Where the constant ρ is used.* It must satisfy 𝔈′(0) = 0, because 𝔈(0) = 0 and s can have both signs. The freedom in the choice of the form 𝔹 is thus used up.
3. *Steps that an auditor should check first:* Lemma 2, Case B with 𝔹(w,w) = 0; Step 2 of Proposition 3 (the condition must hold for all of M₁ before the map is applied); s < γ in Step 3, which needs (S3); the list of the monotone parts of g in Step 4.
4. *Literature (searched 11:28–11:33 PT, after the proofs were written down).* The planar case is due to Dutkevich (Mat. Zametki 19 (1976), 161–164) and Scott (Quart. J. Math. 40 (1989), 111–117); Eggleston (Compositio Math. 21 (1969), 125–136) treats the planar distance relative to the diameter. Three searches found no result on the distance of centroid and circumcentre for general convex bodies in dimension d ≥ 3. Verdict: NEW AS FAR AS I CAN TELL, for d ≥ 3. No text from a copy of this repository appeared in the searches.
5. *Files.* `code_blind_C3/`: `ballfun.py`, `verify.py`, `test_formula.py`, `test_derivative.py`, `test_planar.py`, `test_caseB.py`, `second_run.py` and the outputs. Run `python3 verify.py fixed 3 1000` (about 4 minutes) and `python3 verify.py boxes 125` (about 3 minutes); both stop with an error if one condition cannot be decided.
