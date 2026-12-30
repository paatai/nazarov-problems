Curated by Paata Ivanisvili

# N027 (b), exact function: blind reconstruction no. 2 (Claims 9, 2, 7, 8)

Started 29 December 2026, 19:47 PT. All proofs were found at level 1 (only the statements file, the sheet, and for Claim 8 the file named there were read); the file with the level 2 hints was opened only after the upper bounds had been written, see 2.10. Claims 1, 3, 4, 5, 6 are not used; whatever is needed from them is proved here.

## Status table (updated after every step)

| claim | status | where |
|---|---|---|
| 9 (a), (b), (c) | **PROVED** (level 1), all d ≥ 1, all Q > 1, |ε_J| ≤ 1 and ±1; one remark on the wording of the parenthesis in (c) | §1 |
| 2 (a) | **PROVED** (level 1) | §2, Lemma 7 |
| 2 (b), (c) lower bounds, all d, signs ±1 | **PROVED** (level 1) | §2, Lemmas 8, 9 |
| 2 (b), (c) upper bounds, all d, \|ε_J\| ≤ 1 | **PROVED** (own construction, before the hints were opened: level 1) | §2.4–2.9 |
| 7 (all statements) | **PROVED** (level 1) | §3, §2.9(iii) |
| 8 | **PROVED** (level 1; uses the general lemmas of the file named in the statement) | §4 |

## 0. Conventions and general facts

**0.1 Splittings.** A state is X = (z,w,m), z = (a,b) ∈ ℝ², 0 < m ≤ w ≤ Qm. With a = −(y+x), b = x−y we have x = (b−a)/2, y = −(a+b)/2, |x| = |a−b|/2, and y ≥ 0 iff a+b ≤ 0. If the children of a node have the φ-means x_j and the values y_j = y+ε(x_j−x), then a_j−a = −(1+ε)(x_j−x), b_j−b = (1−ε)(x_j−x). So all z_j lie on one line through z with a direction (A,B), AB ≤ 0; for ε = ±1 it is AB = 0. A *splitting* of X consists of finitely many states X_j and weights p_j > 0, Σp_j = 1, with Σp_jz_j = z, Σp_jw_j = w, min_jm_j = m and all z_j on such a line. In class d (dyadic cubes) every p_j is a multiple of 2^{−d} (equal children are put together); in the class \* (arbitrary finite trees) the p_j are arbitrary. "Multipliers ±1": AB = 0 only.

**0.2 Supersolution principle.** V satisfies V(X) ≥ Σp_jV(X_j) for all splittings, and V(z,m,m) ≥ m(1_{a+b≤0}−|a−b|/2). If a function F on the set of states has both properties, then V ≤ F.
*Proof.* First part: put near-optimal data on the children; the ratio ⟨ω⟩/min ω at the root is w/m ≤ Q. Second part: induction on the depth of the tree; at depth 0 φ and ω are constant, ω = w = m. ∎

**0.3 Values and concavity.** (For every class and already for multipliers ±1.)
(i) V(z,w,m) = w−m|a−b|/2 if min(a,b) ≤ 0. (ii) For fixed m, V is concave on every segment in the variables (z,w) whose z-direction has AB = 0 (AB ≤ 0 if |ε| ≤ 1 is allowed). (iii) V(2,2,1,1) ≥ 0. (iv) V ≥ −m|x|.
*Proof.* (i) "≤": E[|φ|ω] ≥ m|x|. "≥": y+|x| = −min(a,b) ≥ 0. Let E be a small subcube, |E| = η|I| (for trees: a chain of nodes), ω = m on E, ω = const = c_η off E with mean w, φ = x/η on E, φ = 0 off E, all ε_J = 1 if x < 0 and all ε_J = −1 if x ≥ 0. A cube J ⊋ E has ⟨ω⟩_J ≤ w ≤ Qm, so [ω] ≤ Q; E|φ|ω = m|x|; off E we have ψ = y+|x| ≥ 0. So V ≥ w−ηm−m|x|, η → 0. (iv) The same φ, ω. (ii) Splitting into two halves with the same m gives midpoint concavity, and V is bounded on the segment. (iii) φ = 0. ∎

**0.4 The function L^c, c ≥ 1.** Put L^c = |a−b|/2 if min(a,b) ≤ 0; L^c = (a+b)/2−ab/(4c) if 0 ≤ a,b ≤ 2c; L^c = c·min(a,b)/max(a,b)+|a−b|/2 if a,b ≥ 0, max(a,b) ≥ 2c. L := L¹. L_I^c := (a+b)/2−ab/(4c), L_I := L_I^1.
(L1) L^c is continuous, and convex on every line with AB ≤ 0. (L2) L^c ≤ c·1_{a+b>0}+|a−b|/2. (L3) L ≥ min{1, ½max(a,b)}. (L4) Let c = 1+κα/2, α ≥ 0. Then 0 ≤ L^c−L ≤ (κα/8)ab for 0 ≤ a ≤ 2, b ≥ 0; L^c−L ≤ (κα/2)a/b for 0 ≤ a ≤ b, b ≥ 2; L^c−L ≤ (κα/4)min(a,b) for a,b ≥ 0. (L5) L^c ≥ L_I^c for 0 ≤ a ≤ 2, b ≥ 0; with equality for b ≤ 2c.
*Proof.* (L1) In the open regions R₁ = (0,2c)², R₂ = {b > max(a,2c), a > 0} and its mirror image R₃ the second derivatives (aa, bb, ab) are (0, 0, −1/(4c)), (0, 2ca/b³, −c/b²), (2cb/a³, 0, −c/a²); so A²∂_aa+2AB∂_ab+B²∂_bb ≥ 0 for AB ≤ 0. L^c is C¹ across b = 2c (a ≤ 2c) and across a = 2c, with gradient 0 at (2c,2c). Near a point a = b > 2c, L^c = max(f₁,f₂), f₁ = ca/b+(b−a)/2, f₂ = cb/a+(a−b)/2, because f₁−f₂ = (b−a)(1−c/a−c/b). Across a = 0, b > 0, only the a-derivative jumps, from −½ to ½−b/(4c) or c/b−½, i.e. upwards; the same for b = 0. A line with AB ≤ 0 through (0,0) stays in {min(a,b) ≤ 0}, where |a−b|/2 is convex. So on every such line L^c is piecewise smooth with nondecreasing slope.
(L2) For 0 < a ≤ b: a−ab/(4c) ≤ a−a²/(4c) ≤ c, and ca/b ≤ c. (L3) If min(a,b) ≤ 0, L ≥ ½max(a,b). On [0,2]² L = a/2+(b/2)(1−a/2) ≥ a/2, and symmetrically. If b ≥ 2, 0 ≤ a ≤ b, L is affine in a with the values b/2 ≥ 1 at a = 0 and 1 at a = b.
(L5) For b ≥ 2c, a ≤ b: f₁−L_I^c = a(b−2c)²/(4bc) ≥ 0. (L4) Let a ≤ b first or a ≤ 2. For b ≤ 2: L^c−L = (ab/4)(1−1/c) ≤ (κα/8)ab. For b ≥ 2c: L^c−L = (c−1)a/b. For 2 ≤ b ≤ 2c: L^c−L = a(1−b/(4c)−1/b) ≤ (c−1)a/b, since b/(4c)+c/b ≥ 1. For b ≥ 2, 1/b ≤ b/4 and 1/b ≤ ½. This gives all statements (the last one by symmetry). ∎

**0.5 The deficiency.** Write V = m[s−L(z)−D(z,s)], s = w/m ∈ [1,Q], i.e. D = s−L−U, and u = 1−s/Q ∈ [0,κ]. 
(D1) If D̲ is a function of (z,s) with **(T)** L(z)+D̲(z,1) ≤ 1_{a+b>0}+|a−b|/2 and **(S)** D̲(z,w) ≤ Σp_j[m_jD̲(z_j,w_j/m_j)+(m_j−1)L(z_j)+L(z_j)]−L(z) for all splittings of all states (z,w,1), then D ≥ D̲. (This is 0.2 for F = w−mL−mD̲; F is homogeneous in (w,m).) In particular D ≥ 0, by (L1), (L2), L ≥ 0, m_j ≥ 1.
(D2) D(z,s) = 0 if min(a,b) ≤ 0 (all s); D(2,2,1) = 0.
(D3) D is convex on segments in (z,s) with AB = 0 on which L is affine; e.g. a = const ∈ [0,2], b ∈ [0,2], or b = const, with 0 ≤ a ≤ 2 if 0 ≤ b ≤ 2 and 0 ≤ a ≤ b if b ≥ 2.
D for |ε| ≤ 1 is ≤ D for ±1, and D\* ≤ D^{(d)}. So upper bounds for D will be proved for ±1 and lower bounds for |ε| ≤ 1.

## 1. Claim 9

ρ := 1−2^{−d}; b_n = 2ρ^n; κ = 1−1/Q ∈ (0,1). In terms of D the claim (a) says: D^{(d)}(a,b,Q)/a² → κq_d(b) for 0 < b ≤ b₁ and → ∞ for b₁ < b ≤ 2 (as L = (a+b)/2−ab/4 there).

**Idea.** Raising the minimum m by dm at z costs L(z)dm; for small a the cheap place is b ≈ 0, with cost a/2. In class d at least the mass 2^{−d} has to be sent there at once, so b becomes ≥ b/ρ on the rest. So from b_n one can do this only n times before b = 2 is reached; the optimal distribution over n steps gives the factor 1+1/n.

### Lemma 1 (upper bounds for D; multipliers ±1)
(a) *For n ≥ 1 there is C_n = C_n(d,Q) with D^{(d)}(a,b,Q) ≤ κq_d(b)a²+C_na³ for b_{n+1} ≤ b ≤ b_n, 0 < a ≤ 1.*
(b) *limsup_{a→0+}a^{−2}D\*(a,b,Q) ≤ κb/16 for 0 < b ≤ 2.*

*Proof.* (a) Four facts, for class d:
(1) D(2,b,Q(1−κb/2)) = 0 for 0 ≤ b ≤ 2: by (D3) on the segment from (2,0,Q) to (2,2,1), (D2) and D ≥ 0.
(2) For 0 ≤ b ≤ 2, 0 < a ≤ 1, 0 ≤ t ≤ 1: D(a,b,Q(1−κtab/4)) ≤ D(a′,b,Q), a′ = a(1−t)/(1−ta/2). Indeed with λ = ta/2 the point is (1−λ)(a′,b,Q)+λ(2,b,Q(1−κb/2)); use (D3) and (1).
(3) For 0 ≤ b ≤ b₁, 0 < a ≤ 2, 0 ≤ u ≤ κ: D(a,b,Q) ≤ ρ[D(a,b/ρ,Q(1−u))+ua/2]. Indeed split (a,b,Q,1) into (a,0,Qm₁,m₁), m₁ = 1+(2^d−1)u, with weight 2^{−d}, and (a,b/ρ,Q(1−u),1) with weight ρ. The means are right: 2^{−d}m₁+ρ(1−u) = 1. By 0.3(i) V(a,0,Qm₁,m₁) = Qm₁−m₁a/2. As L(a,·) is affine on [0,2], L(a,b) = 2^{−d}a/2+ρL(a,b/ρ), and V(X) ≥ Σp_jV(X_j) becomes D(a,b,Q) ≤ 2^{−d}(m₁−1)a/2+ρD(a,b/ρ,Q(1−u)).
(4) By (D3) b ↦ D(a,b,Q) is convex on [0,2].
*n = 1:* (3) with b/ρ = 2, u = κa/2 and (2) with b = 2, t = 1 (a′ = 0): D(a,b₁,Q) ≤ ρκa²/4 = (κ/16)b₁·2a². *n ≥ 2:* let g_k = 1+1/k; (3) with u = κtab_{n−1}/4 and (2) give D(a,b_n,Q) ≤ ρ[D(a′,b_{n−1},Q)+κta²b_{n−1}/8]. Take t = 1/n = 1−1/g_{n−1}. As a′ ≤ a(1−t)(1+a), induction gives D(a,b_n,Q) ≤ (κ/16)b_na²[g_{n−1}(1−t)²+2t]+C_na³, and g_{n−1}(1−t)²+2t = 2−1/g_{n−1} = g_n. So D(a,b_n,Q) ≤ κq_d(b_n)a²+C_na³ for all n ≥ 1; by (4) and since q_d is affine on [b_{n+1},b_n], (a) follows.
(b) *b < 2.* Fix N ≥ 1 and π ∈ (0,1) with b(1−π)^{−N} = 2. For arbitrary trees (3) holds with 1−π instead of ρ (weight π for the child (a,0,Qm₁,m₁), m₁ = 1+(1−π)u/π). The same induction along b(1−π)^{−k} gives D\*(a,b,Q) ≤ (κ/16)b(1+1/N)a²+O(a³). Let N → ∞.
*b = 2.* Fix N, let a₀ → 0, π = a₀^{3/4}, B_k = 2(1−π)^{−(N−k)}, k = 0,…,N; so 2 ≤ B_k ≤ 2+C_Nπ. Changes: in (3) the function L(a,·) is not affine; by (L5) L(a,B_k) ≥ L_I(a,B_k), and L(a,B) = L_I(a,B)+a(B−2)²/(4B) for B ≥ 2, so there is an additional cost ≤ aC_N²π² ≤ C_N²a₀^{5/2} (a ≤ a₀). In (2) use for B ≥ 2 the point (2,B,1) instead of (2,b,Q(1−κb/2)); D(2,B,1) = 0 because D(0,B,1) = 0, D(B,B,1) = −U(B,B,1) ≤ 0 (φ = 0) and L is affine on [0,B]×{B}; so (2) holds for B ≥ 2 with u = κta/2 ≤ κtaB/4. The induction gives D\*(a₀,2,Q) ≤ (κ/8)(1+1/N)a₀²+O_N(a₀^{5/2}). Let a₀ → 0, then N → ∞. ∎

### Lemma 2 (auxiliary functions)
Let 0 < η ≤ 1, 0 < δ ≤ 2^{−d}, g_n = 1+1/(n+η), B_n = (2+δ)ρ^n (n ≥ 0). So **g_{n+1} = 2−1/g_n**, g_n ≤ 2 for n ≥ 1, and B₁ = (2+δ)ρ < 2 < B₀. For x ≥ 0 let

y_n(x) = g_nx²−2x (0 ≤ x ≤ 1/g_n), y_n(x) = −1/g_n (x ≥ 1/g_n).

Let Y(x,b) (0 ≤ b ≤ B₀) be affine in b on every [B_{n+1},B_n], Y(x,B_n) = B_ny_n(x), Y(x,0) = 0. In the same way define G and j on [0,B₀] by G(B_n) = g_nB_n, j(B_n) = B_n/g_n, G(0) = j(0) = 0.

(Y1) y_n is C¹, convex, nonincreasing, −2x ≤ y_n(x) ≤ 0, |y_n′| ≤ 2. For every x ≥ 0 the function Y(x,·) is convex on [0,B₀]. Y(x,b) = −j(b) for x ≥ 1. So j is concave, and λ ↦ λj(v/λ) is nondecreasing.
(Y2) 2xb+Y(x,b) ≤ x²G(b); equality holds if b ≤ B₁, x ≤ ½, and if B₁ ≤ b ≤ B₀, x ≤ 1/g₀.
(Y3) 2v−ρj(v/ρ) = G(v) for 0 ≤ v ≤ B₁. G is nondecreasing, G(b) ≤ g₀b, and G has the Lipschitz constant 2^{d+1} on [0,B₁].
(Y4) The b-slopes of Y, S_n(x) = (y_n(x)−ρy_{n+1}(x))/(1−ρ) on [B_{n+1},B_n], satisfy S₀(x) ≤ 2^{d+1}x and |S_n′(x)| ≤ 2^{d+2}.

*Proof.* (Y1) The first statement is clear (y_n′ = −2(1−g_nx)₊). *Convexity in b:* S_{n−1}−S_n = (y_n−y_{n+1})+(y_{n−1}−2y_n+y_{n+1})/(1−ρ). So it is enough that for fixed x the function ν ↦ y(x;ν), ν = n+η > 0, g = 1+1/ν, is nonincreasing and convex. If x ≥ 1, then y = −1/g = −1+1/(ν+1) for all ν. If x < 1, then y = x²−2x+x²/ν for ν ≥ ν_x := x/(1−x) (this is x ≤ 1/g) and y = −1+1/(ν+1) for ν ≤ ν_x. Both branches are decreasing and convex; at ν_x they have the same value and the same derivative, −x²/ν_x² = −(1−x)² = −1/(ν_x+1)². ∎(convexity) As Y(1,·) = −j, j is concave; with j(0) = 0 this gives the last statement.
(Y2) At b = B_n: 2x+y_n(x) = g_nx² for x ≤ 1/g_n, and 2x−1/g_n = g_nx²−g_n(x−1/g_n)² ≤ g_nx² for x ≥ 1/g_n. Interpolate linearly in b. For n ≥ 1 we have 1/g_n ≥ ½, and 1/g₁ > 1/g₀.
(Y3) At v = B_n, n ≥ 1: 2B_n−ρB_{n−1}/g_{n−1} = B_n(2−1/g_{n−1}) = B_ng_n; both sides are affine between these points. The slope of G on [B_{n+1},B_n] is (g_n−ρg_{n+1})/(1−ρ) ∈ (0,2^dg_n], and g_n ≤ 2 for n ≥ 1.
(Y4) S₀ ≤ −ρy₁/(1−ρ) ≤ 2x·2^d, because y₀ ≤ 0; |S_n′| ≤ 2^d·2(1+ρ) ≤ 2^{d+2}. ∎

### Lemma 3 (the family Λ_α)
**Gluing.** (0.6) *Let g ≥ h be continuous on an interval, h convex, and g convex near every point of the open set {g > h}. Then g is convex.* Proof: let ℓ be affine, ℓ = g at t₀ < t₂, and let μ = max_{[t₀,t₂]}(g−ℓ) > 0 be attained at t\*. If g(t\*) = h(t\*), then h−ℓ ≤ μ with equality at the interior point t\*, so the convex function h−ℓ is constant = μ on [t₀,t₂], but h(t₀) ≤ ℓ(t₀). If g(t\*) > h(t\*), then g−ℓ is locally convex on the component of {g > h}∩(t₀,t₂) containing t\*, so it is = μ there; at an end point of the component either g = h (first case) or g = ℓ, a contradiction. ∎

**Constants.** Given d, η, δ as in Lemma 2 and 0 < β ≤ 1/8; C₁ := 2^{d+1}, δ₁ := β/(2C₁), e(t) := t−t²/(4δ₁) for 0 ≤ t ≤ 2δ₁, e := δ₁ for t ≥ 2δ₁ (so 0 ≤ e ≤ δ₁, 0 ≤ e′ ≤ 1 = e′(0), e″ ≥ −1/(2δ₁)). α₀ > 0 is small, depending on d, η, δ, β; the conditions are collected in (A) in Lemma 4. For 0 < α ≤ α₀ let c = 1+κα/2 and

F₁(a,b) = L^c(a,b)−(κ/8)αβa+(κ/16)α²Y(a/α,b) for 0 ≤ a ≤ 1, 0 ≤ b ≤ B₀,
F₁(a,b) = L^c(a,b)−(κ/8)αβa+(κ/16)α²B₀y₀(a/α)+(κ/16)αC₁a·e(b−B₀) for 0 ≤ a ≤ 1, b ≥ B₀,
F₂ = L^c−(κ/16)αβ on ℝ²,

Λ_α = max{L,F₂,F₁} on [0,1]×[0,∞), Λ_α = max{L,F₂} elsewhere; Λ₀ = L; N_α = Λ_α−L ≥ 0.

(Λ1) F₁ ≤ L for 0 ≤ b ≤ β and for a = 0; F₁ < F₂ for 2/3 < a ≤ 1; F₂ ≤ L if min(a,b) ≤ β/4. Hence Λ_α is continuous, and N_α(a,b) = 0 if a ≤ 0 or b ≤ β/4.
(Λ2) F₁, F₂ ≤ L^c ≤ c1_{a+b>0}+|a−b|/2.
(Λ3) Λ_α is convex on every line with AB ≤ 0.
(Λ4) If 0 < a ≤ α, 0 ≤ b ≤ B₀, then F₁−L ≤ (κa²/16)(G(b)−2β) ≤ g₀a². If b ≥ B₀, 0 ≤ a ≤ 1, then F₁−L ≤ αa/(2b).

*Proof.* (Λ1) By (L4) and Y ≤ 0, F₁−L ≤ (κα/8)a(b−β) for b ≤ B₀. L^c(0,b) = b/2 = L(0,b), y_n(0) = 0. F₁−F₂ = (κα/16)[β−2βa+αY] ≤ (κα/16)β(1−2a) for b ≤ B₀; for b ≥ B₀ use C₁ae ≤ aβ/2: F₁−F₂ ≤ (κα/16)β(1−3a/2). By (L4) F₂−L ≤ (κα/4)min(a,b)−(κα/16)β if min(a,b) ≥ 0; L^c = L if min(a,b) ≤ 0.
(Λ2) Y ≤ 0, y₀ ≤ 0, C₁ae ≤ aβ/2; and (L2).
(Λ3) L and F₂ are convex on these lines by (L1). By (Λ1) Λ_α > max(L,F₂) only in R = (0,1)×(β,∞), and there Λ_α = F₁. By (0.6) it suffices that F₁ is convex on segments in R. In R the function F₁ is C¹ in a, and piecewise C² with finitely many break lines. *aa:* L^c, y_n are convex in a, the other terms are affine in a (Y is a convex combination of the B_ny_n). *bb:* for b < B₀ only L^c contributes, ≥ 0. For B₀ < b < B₀+2δ₁ (≤ 4) we have b > 2c, a < b (as κα₀ < δ), so L^c_bb = 2ca/b³ ≥ a/32, and the e-term is ≥ −(κ/16)αC₁a/(2δ₁) ≥ −a/32 if α₀C₁ ≤ δ₁. For larger b it is ≥ 0. *ab:* for b ≤ 4, L^c_ab ≤ −1/16 (it is −1/(4c) or −c/b²), and the other terms are ≤ (κ/16)α·2^{d+2} by (Y4), e′ ≤ 1; so the sum is ≤ 0 if α₀2^{d+2} ≤ 1. For b > B₀+2δ₁ only L^c_ab < 0 remains. *Breaks in b:* at B_n < B₀ the slope jumps up by (Y1); at B₀ it changes from (κ/16)α²S₀(a/α) ≤ (κ/16)α²C₁a/α to (κ/16)αC₁a, i.e. upwards, by (Y4). So the second derivative in a direction with AB ≤ 0 is ≥ 0, including the breaks.
(Λ4) With x = a/α ≤ 1, (L4) and (Y2): F₁−L ≤ (κ/16)α²[2xb+Y(x,b)−2xβ] ≤ (κ/16)[a²G(b)−2aαβ], and α ≥ a; G ≤ g₀B₀ ≤ 3g₀. For b ≥ B₀: F₁−L ≤ (κα/2)a/b+(κα/16)(aβ/2)−(κ/8)αβa. ∎

### Lemma 4 (main inequality, class d, |ε_J| ≤ 1)
Let D̲(z,s) = sup_{0≤α≤α₀}[N_α(z)−(α/2)(1−s/Q)]. *If* **(A)** α₀ ≤ min{δ/4, 2^{−2d−3}β, 4^{−d}/(24g₀), β/(8g₀), c₁/g₀}, c₁ := (β/2)(½−1/(2+δ/2))², *then D^{(d)} ≥ D̲ (for |ε_J| ≤ 1, hence also for ±1).*

*Proof.* We check (T) and (S) of (D1); D̲ ≥ 0 (α = 0). **(T):** by (Λ2) L+D̲(z,1) = sup_α[Λ_α(z)−κα/2] ≤ 1_{a+b>0}+|a−b|/2; if a+b ≤ 0 then min(a,b) ≤ 0 and Λ_α = L.
**(S):** Let (z,w,1), u = 1−w/Q, be split into (z_j,w_j,m_j). Let RHS be the right side of (S). For all α′ ∈ [0,α₀] and all j
m_jD̲(z_j,w_j/m_j)+(m_j−1)L(z_j) ≥ N_{α′}(z_j)+(α′/2)(w_j/Q−1)+(m_j−1)(Λ_{α′}(z_j)−α′/2). (1)
Let α ∈ (0,α₀] with N_α(z)−(α/2)u > 0 (if there is none, D̲(z,w) = 0 ≤ RHS). By (Λ1) a > 0, b > β/4.
*Step 1.* If L(z_j) ≥ α/2 for all j, use (1) with α′ = α, Λ_α ≥ L and (Λ3): RHS ≥ −(α/2)u+Σp_jΛ_α(z_j)−L(z) ≥ N_α(z)−(α/2)u.
*Step 2.* Otherwise J₁ := {j: L(z_j) < α/2} ≠ ∅. For j ∈ J₁, by (L3), max(a_j,b_j) < α < β/4 < b; since (a_j−a)(b_j−b) ≤ 0, a_j ≥ a. So a < α. Moreover L(z_j) ≥ a/2 for *every* j: if b_j < b, then a_j ≥ a; if b_j = b, then z_j = z (the direction has B ≠ 0); if b_j > b, then b_j > a; use (L3). Now (1) with α′ = a gives RHS ≥ −(a/2)u+Σp_jΛ_a(z_j)−L(z). As a < α, u ≥ 0, it is enough to prove
**(★)** Σp_jΛ_a(z_j) ≥ Λ_α(z).
Let π = Σ_{J₁}p_j. In class d, **π ≥ 2^{−d}**, and π < 1. Let z̄₁ = (ā₁,b̄₁), z̄₂ = (ā₂,b̄₂) be the means of z_j over J₁ and over its complement: a ≤ ā₁ < α, b̄₁ < α, ā₂ ≤ a, b̄₂ > b, (1−π)b̄₂ = b−πb̄₁, (1−π)(b̄₂−b̄₁) = b−b̄₁, π(ā₁−ā₂) = a−ā₂. By (Λ3) the left side of (★) is ≥ πL(z̄₁)+(1−π)Λ_a(z̄₂). As a < β/4, F₂(z) ≤ L(z); so Λ_α(z) = F₁(z) (for the parameter α) and b > β.
*Step 3 (gap of L).* Let θ = max(b,2), L_θ(a′,b′) = (b′−a′)/2+2a′/θ−a′b′/θ². Then L_θ(z) = L(z); L(z̄₁) ≥ L_θ(z̄₁) [for 0 ≤ b̄₁ < 1 the difference is ā₁(1−2/θ)(1−(b̄₁/4)(1+2/θ)); for b̄₁ < 0 it is ā₁(1−2/θ)+|b̄₁|(1−ā₁/θ²)]; and L(z̄₂)−L_θ(z̄₂) = ā₂(b̄₂−θ)₊²/(θ²b̄₂) if ā₂ ≥ 0, = |ā₂|(2θ−b̄₂)/θ² if ā₂ < 0. Finally πL_θ(z̄₁)+(1−π)L_θ(z̄₂)−L_θ(z) = (1−π)(a−ā₂)(b̄₂−b̄₁)/θ². Since b̄₂−b̄₁ ≥ (b̄₂−θ)₊ ≥ (b̄₂−θ)₊²/b̄₂ and b̄₁ < 2θ, the sum in both cases is
πL(z̄₁)+(1−π)L(z̄₂)−L(z) ≥ (1−π)a(b̄₂−θ)₊²/(θ²b̄₂) = a·(1−π)b̄₂(1/θ−1/b̄₂)₊². (2)
*Step 4: b̄₂ ≥ 2+δ/2.* Here (1−π)b̄₂ ≥ b−α ≥ b/2. If b ≤ 2, (2) is ≥ c₁a ≥ g₀α₀a ≥ g₀a² ≥ N_α(z) by (Λ4). If b ≥ 2, then 1/b−1/b̄₂ ≥ 1/b−(1−π)/(b−πα) ≥ π(1−α/b)/b ≥ π/(2b), so (2) is ≥ π²a/(8b) ≥ 4^{−d}a/(8b) ≥ N_α(z), since by (Λ4) N_α(z) ≤ g₀α₀a ≤ 3g₀α₀a/b for b ≤ B₀ and N_α(z) ≤ α₀a/(2b) for b ≥ B₀. With Λ_a ≥ L this is (★).
*Step 5: b̄₂ < 2+δ/2.* Then b < ρ(2+δ/2)+α ≤ B₁ < 2 by (A), θ = 2, L(z) = L_I(z). Put v = b−πb̄₁ = (1−π)b̄₂; so v ≥ b−α, v ≤ ρb̄₂ ≤ B₁. By (Λ4) N_α(z) ≤ (κa²/16)(G(b)−2β) ≤ g₀a². Let ξ = ā₂/a ≤ 1. Note (1−π)(b̄₂−b̄₁) = b−b̄₁ ≥ β/2.
(5a) ξ ≤ 0. By Step 3 with θ = 2 (b̄₂ < 4) L(z̄_i) ≥ L₂(z̄_i), and the gap of L₂ is (1−π)(a−ā₂)(b̄₂−b̄₁)/4 ≥ aβ/8 ≥ g₀α₀a ≥ N_α(z). This gives (★).
(5b) 0 < ξ ≤ 1. We use Λ_a(z̄₂) ≥ F₁(z̄₂) with the parameter a: with c = 1+κa/2, (L5) and 1−1/c ≥ (κa/2)(1−a/2),
Λ_a(z̄₂) ≥ L_I(z̄₂)+(κa²/16)Ξ(ξ), Ξ(ξ) := 2ξb̄₂(1−a/2)−2βξ+Y(ξ,b̄₂).
With the gap of L_I = L₂ the left side of (★) minus L(z) is ≥ (1−π)¼a(1−ξ)(b̄₂−b̄₁)+(1−π)(κa²/16)Ξ(ξ). As |Ξ′| ≤ 4b̄₂+2β ≤ 16, Ξ(ξ) ≥ Ξ(1)−16(1−ξ); and (1−π)¼a(1−ξ)(b̄₂−b̄₁) ≥ (1−ξ)aβ/8 ≥ (1−ξ)κa². So the expression is ≥ (1−π)(κa²/16)Ξ(1). Since Y(1,·) = −j, and by (Y1), (Y3) with λ = 1−π ≤ ρ,
(1−π)Ξ(1) = 2v−λj(v/λ)−va−2β(1−π) ≥ 2v−ρj(v/ρ)−2a−2β+2πβ = G(v)−2β+(2πβ−2a) ≥ G(b)−2β+(2^{1−d}β−2^{d+1}α₀−2α₀) ≥ G(b)−2β,
by the Lipschitz constant of G, v ≥ b−α, v ≤ 2 and (A). So the left side of (★) is ≥ L(z)+(κa²/16)(G(b)−2β) ≥ Λ_α(z). ∎

**Remark (where the dyadic structure enters).** Only through π ≥ 1−ρ in Step 5: the inequality needed is ρ[2(b/ρ)−j(b/ρ)] ≥ G(b), and (Y3) says that it holds with equality. This is the recursion g_{n+1} = 2−1/g_n.

### Lemma 5 (Claim 9(a) for U^{(d)})
*For |ε_J| ≤ 1 and for ±1: lim_{a→0+}a^{−2}D^{(d)}(a,b,Q) = κq_d(b) for 0 < b ≤ b₁, and = ∞ for b₁ < b ≤ 2.*
*Proof.* limsup ≤ κq_d(b) for b ≤ b₁ is Lemma 1. *Lower bound, b ≤ b₁.* Fix η, δ, β, α₀ as in Lemma 4 and let a ≤ α₀/2, α = 2a. As b ≤ B₁ < 2, (L5) and (Y2) with x = ½ give
D ≥ F₁−L ≥ (κ/8)αab(1−α/2)−(κ/8)αβa+(κ/16)α²Y(½,b) = (κ/16)α²[b+Y(½,b)]−(κ/8)αa(β+αb/2) = (κa²/16)[G(b)−4β−4ab].
So liminf a^{−2}D ≥ (κ/16)(G(b)−4β) for all admissible η, δ, β, where G = G_{η,δ}. For η, δ → 0, B_n → b_n and g_n → 1+1/n (n ≥ 1), so G_{η,δ}(b) → 16q_d(b). Let β → 0, then η, δ → 0.
*Lower bound, b₁ < b ≤ 2.* Let δ be so small that B₁ < b, and λ = (b−B₁)/(B₀−B₁); λ ≥ λ₀ > 0 for small δ, with λ₀ = λ₀(b) independent of η. Let α = g₀a, x = 1/g₀. By (Y2) 2xb+Y(x,b) = x²G(b) ≥ x²λg₀B₀ ≥ 2λ₀g₀x². As above D ≥ (κa²/16)[2λ₀g₀−2βg₀−g₀²ab]. With β ≤ λ₀/2 we get liminf a^{−2}D ≥ κλ₀g₀/16, and g₀ = 1+1/η is arbitrarily large. ∎

### Lemma 6 (the limits for U\* and U^{loc})
*For 0 < b ≤ 2: a^{−2}D\*(a,b,Q) → κb/16 and a^{−2}[Q−(a+b)/2+ab/4−U^{loc}(a,b,Q)] → ∞ (a → 0+).*
*Proof. U\*.* limsup: Lemma 1(b). *liminf:* let 0 < β ≤ 1/8, α₀ = β/8, and take the family of Lemma 3 with F₁(a,b) = L^c(a,b)−(κ/8)αβa+(κ/16)α²b·y(a/α) for 0 ≤ a ≤ 1 and *all* b ≥ 0, y(x) = x²−2x for x ≤ 1, y = −1 for x ≥ 1; F₂, Λ_α, D̲ as before. (Λ1), (Λ2) hold with the same proof (F₁−F₂ ≤ (κα/16)β(1−2a) for all b). (Λ3): the term b·y(a/α) is convex in a, linear in b, and its mixed derivative is ≤ 0. (T) and Steps 1, 2 in the proof of Lemma 4 do not use the class (Step 2 needs α₀ < β/4), so for arbitrary trees only (★) must be shown, with 0 < a < α, and as there Λ_α(z) = F₁^{(α)}(z). For fixed (a,b), a ≤ α, the α-derivative of F₁^{(α)}(a,b) is (κ/2)∂_cL^c−(κ/8)βa−(κ/8)ab, where ∂_cL^c = ab/(4c²) for b ≤ 2c and = a/b ≤ ab/4 for b ≥ 2c. So it is < 0, and
Λ_α(z) = F₁^{(α)}(z) ≤ F₁^{(a)}(z) ≤ Λ_a(z) ≤ Σp_jΛ_a(z_j). This is (★). Hence D\* ≥ D̲, and for b ≤ 2, a ≤ α₀: D\*(a,b,Q) ≥ F₁^{(a)}−L ≥ (κ/8)a²b(1−a/2)−(κ/8)a²β−(κ/16)a²b. So liminf a^{−2}D\* ≥ κ(b−2β)/16 for all β.
*U^{loc}.* The infimum of all functions with (i)–(iii) of Claim 7 has these properties (they are bounded below by a common function: by (iii) and (ii), U(z,s) ≥ −s|x|), so U^{loc} ≤ F for every F with (i)–(iii). Let 0 < β < 1/8, α₀ = β/4, F^{(α)} = L^c−(κ/8)αβmin(a,1) for a ≥ 0, Λ_α = max(L,F^{(α)}) for a ≥ 0, Λ_α = L for a ≤ 0. By (L4), for a ≥ 0 and b ≤ β/2 we have F^{(α)} ≤ L [b ≤ 0 is clear; for 0 ≤ a ≤ 1: F^{(α)}−L ≤ (κα/8)a(b−β); for a ≥ 1: ≤ (κα/4)b−(κα/8)β]. So Λ_α = L for a ≤ 0 or b ≤ β/2, and by (L1), (0.6) Λ_α is convex on lines with AB ≤ 0. Let F(z,s) = inf_{0≤α≤α₀}[s−Λ_α(z)+(α/2)(1−s/Q)]. (i) holds: an infimum of concave functions. (iii) holds as (T). (ii): if Λ_α(z) ≥ α/2 for all α ≤ α₀, then F/s = inf_α[1−α/(2Q)−(Λ_α(z)−α/2)/s] is nondecreasing. If L(z) ≤ Λ_α(z) < α/2 for some α, then max(a,b) < α₀ by (L3), so Λ_{α′}(z) = L(z) for all α′ and F/s = 1−L(z)/s. So U^{loc} ≤ F, and for b ≤ 2, a ≤ 1, with β ≤ b/4, α = α₀: Q−L−U^{loc}(a,b,Q) ≥ F^{(α₀)}−L ≥ (κα₀/8)a(b(1−α₀/2)−β) ≥ (κα₀/16)ab. Divide by a². ∎

### 1.7 Claim 9(b)
Let 0 < f < ρ, x = (1,−1−a,1+(1−f)a,Q,1), x₃ := 1+(1−f)a > 1 = |x₁|x₅.
*Step 1 (duality).* Put β(t) = 𝐁(1,−1−a,t,Q,1), t ≥ 1, and Ψ(λ) = λx₃+sup_{t≥1}(β(t)−λt), λ > 0. Scaling φ → λφ does not change {ψ ≥ 0}, so sup_t(β(t)−λt) = V(λ·(1,−1−a),Q,1) (first argument in (x,y)-coordinates). β is concave (split into two halves with the same ⟨φ⟩, ψ, ⟨ω⟩, min ω) and 0 ≤ β ≤ Q; so it has at the interior point x₃ a supporting line with a slope λ₀ ≥ 0. Clearly β(x₃) ≤ Ψ(λ) for all λ > 0; if λ₀ > 0 then Ψ(λ₀) = β(x₃); if λ₀ = 0 then β(x₃) = max β and Ψ(λ) ≤ λ(x₃−1)+max β. So 𝐁(x) = inf_{λ>0}Ψ(λ). Ψ is convex.
*Step 2.* The point λ(1,−1−a) has (a′,b′) = (λa,λ(2+a)). If b′ ≤ 2, then λx₃−L(a′,b′) = −λfa+λ²a(2+a)/4, so with λ\* = 2f/(2+a)
Ψ(λ) = Q−f²a/(2+a)+(a(2+a)/4)(λ−λ\*)²−D(λa,λ(2+a),Q). (3)
*Upper bound.* 𝐁(x) ≤ Ψ(λ\*) = Q−f²a/(2+a)−D(λ\*a,2f,Q), and D(λ\*a,2f,Q) = κq_d(2f)f²a²+o(a²) by Lemma 5 (2f < b₁, λ\* → f).
*Lower bound.* Let ε > 0 be small, so that for small a and |λ−λ\*| ≤ ε the numbers λ(2+a) stay in a compact part of (0,b₁). By Lemma 1(a) D(λa,λ(2+a),Q) ≤ κq_d(λ(2+a))λ²a²+C_εa³ ≤ [κf²q_d(2f)+ω(ε)]a²+C_εa³, ω(ε) → 0 as ε → 0 (a small depending on ε). So Ψ(λ) ≥ Q−f²a/(2+a)−[κf²q_d(2f)+ω(ε)]a²−C_εa³ for |λ−λ\*| ≤ ε. At λ = λ\*±ε we have Ψ ≥ Q−f²a/(2+a)+aε²/2−C_ε′a² > Q−f²a/(2+a) ≥ Ψ(λ\*) for small a; as Ψ is convex, Ψ > Ψ(λ\*) for |λ−λ\*| > ε. So the lower bound holds for inf Ψ = 𝐁(x). Let a → 0, then ε → 0. ∎

### 1.8 Claim 9(c)
Suppose that 𝐁 = 𝐁_Q^{(d)} is definable (with parameters) in an o-minimal expansion of the real field. For 0 < f < ρ, 0 < a < 1 the function R(f,a) = a^{−2}[Q−f²a/(2+a)−𝐁(1,−1−a,1+(1−f)a,Q,1)] is definable, and so is its limit κf²q_d(2f) = lim_{a→0+}R(f,a) (the limit is described by a first-order formula). So q_d is definable on (0,b₁), and so is the set of points in (0,b₁) where q_d is not differentiable (again a first-order formula). The slope of q_d on [b_{n+1},b_n] is (1/16)[1+(1/n−ρ/(n+1))/(1−ρ)], and 1/n−ρ/(n+1) = 1/(n(n+1))+(1−ρ)/(n+1) is strictly decreasing in n. So this set is {b_n: n ≥ 2}, an infinite set without interior. But in an o-minimal structure every definable subset of ℝ is a finite union of points and intervals. Contradiction.
*Different functions.* Let ℓ_•(b) be the limit in (a). For d < d′ choose b between b₁(d) and b₁(d′): ℓ_{(d)}(b) = ∞ > ℓ_{(d′)}(b). At b = 2, ℓ_\*(2) = κ/8 < ∞ = ℓ_{(d)}(2). At b = 1 ≤ b₁(d) all ℓ_{(d)}(1), ℓ_\*(1) are finite, but ℓ_{loc}(1) = ∞. ∎ (Everything was proved for |ε_J| ≤ 1 and for ±1; Lemma 1 gives strategies with signs ±1, Lemmas 4, 6 supersolutions for |ε_J| ≤ 1.)

**Remark on the text in parentheses in (c).** What is used from logic: ℝ_{an,exp} is o-minimal (A. Wilkie, J. Amer. Math. Soc. 9 (1996), 1051–1094; L. van den Dries, C. Miller, Israel J. Math. 85 (1994), 19–56), and every o-minimal expansion of the real field has an o-minimal Pfaffian closure (P. Speissegger, J. reine angew. Math. 508 (1999), 189–211), in which the solutions y(t) of y′ = g(t,y) with definable C¹ right side g, in particular antiderivatives of definable functions of *one* variable, are definable. For integrals ∫f(t,p)dt that depend on *parameters* p definability in an o-minimal structure does not follow from this theorem. So the parenthesis should say "integrals of such functions of one variable" (fixed numbers in place of p), or be omitted; the statement on o-minimal structures itself is proved.

## 2. Claim 2 (Q → 1)

**2.0 Working notes: the mechanism and the limit problem (heuristic; proofs follow below).** Near the corner (2Q,2Q) write a = 2Q(1−u), b = 2Q(1−v), L^Q = QL(·/Q). By constant weights Q on the level set and weight 1 where φ lives, U(z,Q) ≥ Q−L^Q(z) = Quv for u,v ≥ 0. *Chain:* for b < 2Q the value U(2Q,b,s) is ≥ 0 not only for s = Q but for all s ≥ Q(1−κ(1−v)) (mix (2Q,0,Q) and (2Q,2Q,1)). So from (u,v) one can go to u = 0 with reduced weight without loss, while the other child has 2^d·u and the factor 1+(2^d−1)κ(1−v) in m. Repeating this from u ≈ κ to u ≈ 1 gives the factor 1+δ(1−v), δ = K_dκlog(1/κ); the same for v. For v = −δν, ν < 0, u of order 1 this gives U/Q ≥ −δuν(1+δ(1−u)).
*Limit problem* for U/Q = −δuν+δ²F(u,ν): F is the least function on [0,1]×ℝ that is concave in u and in ν, F(1,·) = 0, F ≥ −(1−u)ν² for ν ≥ 0 (this is L^Q), with slope −u(1−u) for ν → −∞. Solution: F\* of the claim: for 2ν ≤ u² it is A(u)−u(1−u)ν with A″ = −u² (affine in ν); for u ≤ s = (2ν)^{1/2} it is affine in u; C¹ across u = s.

**2.1 C(Q) and U.** For every class: symmetry U(a,b,s) = U(b,a,s) (change the signs of φ and of all ε_J).
(C1) *If U(c,c,Q) > 0, then the constant C of the class is > c.* Indeed (a,b) = (c,c) is x₁ = 0, x₂ = −c; so there is a triple with 𝐁(x) ≥ ω{ψ ≥ 0} > E|φ|ω = x₃, and x₃ > 0, because φ = 0 would give ψ = −c < 0. (C2) *If U(c−x,c+x,s) ≤ 0 for all x ∈ ℝ, s ∈ [1,Q], then C ≤ c.* Indeed by scaling of φ it is enough to consider x₂ = −c, and 𝐁(x)−x₃ ≤ V ≤ 0 there.

### Lemma 7 = Claim 2(a) (d = 1, signs ±1)
*Let n ≥ 1, E = (1+κ/2)^n−1 (κ/2 = (Q−1)/(2Q)). Then C(Q) ≥ 2Q(1+ζ₀), ζ₀ = E²/(4(1+E)(1+2^{n−1}E)). In particular C(Q) > 2Q.*
*Proof.* Let g(z) = U(z,Q). *Step 1.* For 0 < v ≤ ½: g(Q,2Q(1−v)) ≥ ½(1+κ/2)g(Q,2Q(1−2v)). Split (Q,2Q(1−v)), w = Q, m = 1, into the halves (Q,2Q) with w = (Q+1)/2, m = 1 and (Q,2Q(1−2v)) with w = Qm₊, m₊ = 1+κ/2. The means are right, since (Q+1)/(2Q) = 1−κ/2. The first half has the value U(Q,2Q,(Q+1)/2) ≥ ½U(0,2Q,Q)+½U(2Q,2Q,1) ≥ ½(Q−Q)+0 = 0, by 0.3 (φ = 0 at (2Q,2Q)). As g(Q,0) = Q−Q/2 = Q/2, n steps from v₀ := 2^{−n} give g(Q,2Q(1−v₀)) ≥ ½Qv₀(1+E).
*Step 2.* For b ≥ Q, concavity in a between (0,b) and (b,b) gives g(Q,b) ≥ (1−Q/b)(Q−b/2); for b = 2Q(1+ζ′), ζ′ > 0, with p = ζ′/(1+ζ′) ∈ (0,1), this is −½Qζ′(1+p).
*Step 3.* g(Q,·) is concave. So on b = 2Q(1+ζ), −v₀ ≤ ζ ≤ ζ′, it is at least the affine function (Q/(2(ζ′+v₀)))[v₀(1+E)(ζ′−ζ)−(ζ+v₀)ζ′(1+p)]. With ζ′ = p/(1−p) this is ≥ 0 iff
ζ ≤ ζ_p := v₀p(E−p)/[v₀(1+E)(1−p)+p(1+p)].
If E < 2 take p = E/2: the denominator is ≤ v₀(1+E)+(E/2)(1+E) = v₀(1+E)(1+2^{n−1}E), so ζ_p ≥ ζ₀. If E ≥ 2, then n ≥ 3 (as 1+E < (3/2)^n), ζ₀ ≤ 2^{−n−1} = v₀/2; take p = ½: v₀(1+E) ≤ (3/4)³ < ½, so ζ_p ≥ v₀·½·(3/2)/(¼+¾) = ¾v₀ > ζ₀.
*Step 4.* Let 2Q < c < 2Q(1+ζ₀) and c < c′ < 2Q(1+ζ₀). By Step 3 g(Q,c) > 0, g(Q,c′) > 0. On the line b = c′ between a = Q and a = c′, where g(c′,c′) ≥ 0, concavity gives g(c,c′) > 0; by symmetry g(c′,c) > 0. On the line b = c between a = Q and a = c′ this gives g(c,c) > 0. By (C1) C(Q) > c. ∎

### Lemma 8 (comparison for the limit problem)
F\*(u,ν), 0 ≤ u ≤ 1, is the function of Claim 2(c). *Let F: [0,1]×ℝ → ℝ be concave in u for fixed ν and concave in ν for fixed u, F(1,ν) ≥ 0, F(u,ν) ≥ −(1−u)ν² for ν ≥ 0, F(u,ν) ≥ u(1−u)|ν| for ν ≤ 0. Then F ≥ F\*.*
*Proof.* *Properties of F\*.* Let s = (2ν)^{1/2}. For ν ≤ u²/2, F\* is affine in ν with slope −u(1−u), and ∂_uuF\* = 2ν−u². For u ≤ s ≤ 1, F\* is affine in u, F\*(0,ν) = −ν². At u = s both formulas give s/12−s³/2+5s⁴/12, and the u-derivatives agree (both are 1/12−s³/3−(1−2s)s²/2 = (1−s)³(1+3s)/12+s⁴/4). For s ≥ 1, F\* = −(1−u)ν² ≤ F. Let D = F\*−F, and M(s) = D(s,s²/2), 0 ≤ s ≤ 1, μ = sup_{[0,1]}M. For fixed u, D is convex in ν on (−∞,u²/2] and bounded above as ν → −∞ (D ≤ (u−u⁴)/12), so it is nondecreasing there: D(u,ν) ≤ M(u) for ν ≤ u²/2. For fixed ν = s²/2, s ≤ 1, D is convex in u on [0,s] and D(0,ν) ≤ 0, so D(u,ν) ≤ (u/s)M(s) if M(s) ≥ 0. So it suffices to show μ ≤ 0. Suppose μ > 0; all M(s) ≤ μ and M(1) ≤ 0. Let M(s) > μ/2, h = min(h₀,s,1−s). On the line ν = s²/2 the concavity of F gives D(s,ν) ≤ ½D(s−h,ν)+½D(s+h,ν)+[F\*(s,ν)−½F\*(s−h,ν)−½F\*(s+h,ν)]. The bracket is ½∫₀^h(h−τ)((s+τ)²−s²)dτ ≤ h³. Further D(s−h,ν) ≤ (1−h/s)M(s) and D(s+h,ν) ≤ M(s+h) ≤ μ. If h = 1−s, then D(s+h,ν) = −F(1,ν) ≤ 0, so M(s) ≤ ½M(s)+h³, M(s) ≤ 2h₀³ < μ/2 for small h₀, a contradiction; so 1−s ≥ h₀ and h = min(h₀,s), h/s ≥ h₀. Then M(s) ≤ ½(1−h₀)M(s)+½μ+h₀³. Let M(s) → μ along a sequence: h₀μ/2 ≤ h₀³, which is false for small h₀. ∎

### Lemma 9 (lower bounds in Claim 2(b), (c); every d, signs ±1)
*As Q → 1+: (i) for fixed u ∈ [0,1], ν ∈ ℝ, liminf δ^{−2}[U^{(d)}(a,b,Q)/Q+δuν] ≥ F\*(u,ν), a = 2Q(1−u), b = 2Q(1+δν). (ii) C^{(d)}(Q) ≥ 2Q(1+(1/12−o(1))δ²).*
*Proof.* Let F_Q(u,ν) be the expression in (i), F₋ = liminf_{Q→1+}F_Q. *Obstacle:* by concavity in a between (0,b) and (b,b) (value ≥ 0), and for a,b ≤ 2Q by concavity in a and then in b between the values 0 at (2Q,·), U(a,b,Q) ≥ Q−QL(a/Q,b/Q); this is Q(−δuν) for ν ≤ 0 and Q(−δuν−δ²(1−u)ν²/(1+δν)) for ν ≥ 0. So F₋(u,ν) ≥ −(1−u)ν² for ν ≥ 0, F₋ ≥ 0 for ν ≤ 0, F₋(1,ν) = 0 (a = 0: U = Q−b/2). *Chain:* let 0 < u < 1, 0 < v ≤ 2^{−d}. Split (2Q(1−u),2Q(1−v)), w = Q, into (2Q(1−u),2Q(1−2^dv),Qm₊,m₊) with weight 2^{−d}, m₊ = 1+(2^d−1)κ(1−u), and (2Q(1−u),2Q,Q(1−κ(1−u)),1) with weight ρ. The second state lies on the segment from (0,2Q,Q) (value 0) to (2Q,2Q,1) (value ≥ 0), so U ≥ 0 there. Hence U(·,1−v) ≥ 2^{−d}m₊U(·,1−2^dv), and after n = ⌊log(1/v)/(d log 2)⌋ steps U(2Q(1−u),2Q(1−v),Q) ≥ Quv(1+n(2^d−1)κ(1−u)). For v = δ|ν|, n(2^d−1)κ = (1+o(1))δ, because log(1/δ) ~ log(1/κ). So F₋(u,ν) ≥ u(1−u)|ν| for ν < 0. F_Q is concave in u and in ν, hence so is F₋ (liminf). Lemma 8 gives (i).
(ii) Let ε > 0 and c′ = 2Q(1+ζ), 0 ≤ ζ ≤ (1/12−ε)δ². Fix u ∈ (0,1) with u³ < 6ε. By concavity in ν (with F_Q(u,1) ≥ −1) liminf F_Q(u,ζ/δ) ≥ F\*(u,0) = (u−u⁴)/12, uniformly in these ζ. So U(2Q(1−u),c′,Q)/(Qδ²) ≥ −u(1/12−ε)+(u−u⁴)/12−o(1) > 0 for Q close to 1. Now Step 4 of Lemma 7 (with a = 2Q(1−u) instead of a = Q) gives C^{(d)}(Q) ≥ 2Q(1+(1/12−ε)δ²). ∎

(Record: a "level 2 request" for the upper bound in 2(b), (c) was sent to the coordinator at 23:20 PT, 29 December; it was granted at 23:43. The construction in 2.4–2.8 is my own; it was designed, tested and written before I opened the file with the hints. The hints are commented on in 2.10.)

### 2.4 Upper bound in 2(b), (c): the family of supersolutions
**Constants.** d ≥ 1; 0 < ε ≤ 1/10, K′ = (1+ε)K_d; 0 < ϵ ≤ 1/20; θ = ϵ/128; y₁ = ϵ/8; c₃ ∈ (0,1/50] and M ≥ 1 depend on d, ε, ϵ (Lemma 14). Then κ → 0: "small" means: small after all these constants. L₀ = log(1/κ), κ_p = κp/(1−κp),
Δ = (1+ϵ)K′κ(M+L₀+log(4/c₃)), so **Δ/δ → (1+ϵ)(1+ε) and κ/Δ → 0**; u₀ = Δ^{1/4}.
B₀(u) = ½u²(5/2+log(1/u)) (B₀″ = 1+log(1/u), B₀(0) = B₀′(0) = 0), B₁(u) = u⁴/12+ϵB₀(u), **ζ = Δ²B₁(1) = Δ²(1/12+5ϵ/4), λ = 1+ζ**.
h(u) = log(1/(c₃κu²)); Π_p(u) = ((√κ·u−√p)₊)²; H_p(u,v) = M+min{log(1/p),h(u),h(v)}.
X(u) = 2K′κu(1−u)(log(1/(2u)))₊, T(u) = 2Δu²; Ξ(u,y) = Xy for y ≤ T, = Xy−θ(y−T)²/2 for T ≤ y ≤ T+X/θ, = XT+X²/(2θ) for y ≥ T+X/θ.
q(y) = ϵ((y−Δ)₊)²; c(y) = 8((y−Δ/5)₊)³ for y ≤ 2Δ, c″ = −c′(2Δ)/Δ on (2Δ,3Δ), c const for y ≥ 3Δ (so c ∈ C¹, 0 ≤ c ≤ 90Δ³, |c″| ≤ 90Δ); χ = y²−c−q.
**Coordinates** (after the dilation by λ): a = 2Qλ(1−u), b = 2Qλ(1−v); y = −v if v < 0. Lines with AB ≤ 0 are the lines with du·dv ≤ 0; |x|/Q = λ|u−v|; y ≥ 0 (i.e. ψ ≥ 0) iff u+v ≥ 2.
P := e^{−c₅/κ} with a small c₅ = c₅(d,ε) > 0. **Definition of W_p**, P ≤ p ≤ ½; W_p(u,v) = W_p(v,u), and for v ≤ u:
(I) 0 ≤ v ≤ u ≤ 1: W_p = uv+(1−u)(1−v)[κ_p+κΠ_p(u)+κΠ_p(v)]+K′κuv(1−u)(1−v)H_p−Δ²[B₁(u)(1−v)+B₁(v)(1−u)].
(II) v = −y, 0 ≤ y ≤ y₁, 0 ≤ u ≤ 1: W_p = −uy+(1−u)(1+y)[κ_p+κΠ_p(u)]+Δ²[F\*(u,y/Δ)−u/12−ϵB₀(u)]−Δ²B₁(u)y−Ξ(u,y)+(1−u)q(y)+c(y)((1−u/u₀)₊)².
(III) v = −y, 0 < y ≤ y₁, −y ≤ u ≤ 0: W_p = −(χ(y)/y)(u+y)+κ_p(1−u)(1+y).
(IV) v = −y, y ≥ y₁: for 0 ≤ u ≤ 1, W_p = 1−λ(u+y)−g_p(u)/(1+y) with g_p(u) := (1+y₁)[1−λ(u+y₁)−W_p(u,−y₁)]; for −y ≤ u ≤ 0, W_p is affine in u between the value at u = 0 and the value κ_p(1+y₁)² at u = −y.
(V) max(u,v) ≥ 1: W_p = 1−λ|u−v|.
W_p is continuous: at v = 0, F\*(u,0)−u/12−ϵB₀ = −B₁; at u = 0, (II) gives −χ(y)+κ_p(1+y); at u = 1, (I), (II) give v−ζ(1−v) = 1−λ(1−v), hence g_p(1) = 0.
**Supersolution:** V_p(z,w,m) = m(W_p−p)+pw/Q, and 𝓕 = min{(w−mL)/Q, min_{P≤p≤½}V_p}. Goal: 𝓥 := V/Q ≤ 𝓕. For w = Q, m = 1 this is U(z,Q)/Q ≤ G := inf_pW_p.

### 2.5 Lemma 13 (concavity)
*For small κ and P ≤ p ≤ ½ (also with κ_p replaced by any number in [0,2κ]): (a) W_p is concave on every line with du·dv ≤ 0. (b) W_p(u₂,v₂)−W_p(u₁,v₂) ≥ W_p(u₂,v₁)−W_p(u₁,v₁) for u₁ ≤ u₂, v₁ ≤ v₂. (c) ∂_uuW_p ≤ −(ϵ/2)Δ²(1−v) for 0 < u < 1, −y₁ < v < 1 (as a distribution), and symmetrically.*
*Proof.* By symmetry let v ≤ u. We check in each region W_uu, W_vv ≤ 0 ≤ W_uv; since W_u is continuous across horizontal lines and W_v across vertical lines, (b) follows if also the jump of W_u at the diagonal is ≥ 0 for growing v. Then (a) holds: along (A,B), AB ≤ 0, the second derivative is A²W_uu+2ABW_uv+B²W_vv ≤ 0, and the slope jumps have to be checked in the u- and v-directions only.
**(I).** W_p is the minimum of three functions (H = M+log(1/p), M+h(u), M+h(v)), each used only where it is the smallest. *uu:* (u(1−u))″ = −2, (u(1−u)(Λ+2log(1/u)))″ = −2Λ−4log(1/u)−2/u+6 < 0 for Λ > 3; ((1−u)Π_p(u))″ ≤ 2κ; −Δ²(1−v)B₁″(u) ≤ −ϵΔ²(1−v)(1+log(1/u)). As κ² ≪ Δ², (c) holds. *vv:* the same. *uv:* 1+Δ²(B₁′(u)+B₁′(v)) plus terms ≥ −4κ², plus K′κ∂_uv(…) ≥ −½: H ≤ M+c₅/κ, so |K′κ∂_uv(uv(1−u)(1−v)H)| ≤ 2K′(κM+c₅)+4K′κ ≤ ½ for small c₅. So W_uv > 0.
**(II).** *uu:* F\*_uu ≤ 0 and F\* is C¹ in u; −Δ²ϵB₀″ = −ϵΔ²(1+log(1/u)); −Δ²B₁″y ≤ 0; (1−u)Π_p gives ≤ 2κ²(1+y₁); c·2/u₀² ≤ 180Δ^{5/2}. For Ξ: Ξ_X = min(y,T+X/θ), Ξ_T = min(θ(y−T)₊,X) ≥ 0, Ξ_XX, Ξ_XT ≥ 0, Ξ_TT ≥ −θ, T″ > 0, |X″| ≤ 6K′κ/u (at u = ½, X′ jumps up, which is a concave jump of −Ξ), X′ ≥ −2K′κ. So −∂_uuΞ ≤ (T+X/θ)·6K′κ/u+16K′κΔ+θT′² ≤ C(κΔ+κ²θ^{−1}log(1/u))+16θΔ²u² ≤ ¼ϵΔ²(1+log(1/u)), because θ = ϵ/128, κ/Δ → 0. This gives (c). *yy* (u fixed): (Δ²F\*(u,y/Δ))_yy = F\*_νν, which is 0 for ν < u²/2, 2(u−s)/s for u < s ≤ 1 (s = (2ν)^{1/2}), −2(1−u) for ν ≥ ½. The convex terms: −Ξ_yy = θ only if u < ½, ν > 2u² (then s > 2u, F\*_νν ≤ −1); c″ ≤ 90Δ only if u < u₀, ν ≥ 1/5 (then F\*_νν ≤ −1); (1−u)q″ = 2ϵ(1−u) only if ν ≥ 1. So W_yy ≤ 0. *uv* = −W_uy: 1−ΔF\*_uν+…, |ΔF\*_uν| ≤ Δ+2y₁, ∂_uΞ_y ≥ −2K′κ, the terms with q, c, B₁ give ≥ 0; so W_uv ≥ ½.

**(III).** W_uu = 0. For y > 0: (χ/y)′ = 1−(c/y)′−(q/y)′ ≥ ½, so W_uv = −W_uy ≥ ½. W_yy = −χ″−u(χ/y)″, χ″ ≥ 2−90Δ−2ϵ, and with |u| ≤ y: |u|·|(c/y)″| ≤ CΔ, |u|(q/y)″ = |u|2ϵΔ²/y³ ≤ 2ϵ (y ≥ Δ); so W_yy ≤ −1.
**(IV), 0 ≤ u ≤ 1.** At v = −y₁, W_p(·,−y₁) is concave on [0,1] with slope ≥ −λ at u = 1 (it is ≥ −y₁−3κ−q(y₁)−CΔ²). So g_p″ = −(1+y₁)W_uu(u,−y₁) ≥ 0, g_p′ ≤ 0, g_p(1) = 0, g_p ≥ 0; hence W_uu = −g_p″/(1+y) ≤ 0, W_uv = −g_p′/(1+y)² ≥ 0, W_yy = −2g_p/(1+y)³ ≤ 0.
**(IV), −y ≤ u ≤ 0.** Put W₀ = W_p(0,−y) = 1−λy−g/(1+y), g = g_p(0), D₁ = κ_p(1+y₁)². From (II), g = 1+y₁³−(1+y₁)(q(y₁)+c_∞)−ζy₁(1+y₁)−D₁ (c_∞ = c(y₁)), and q(y₁) ≥ 2y₁³; so 0 < g < 1−D₁. Now (W₀−D₁)/y = −λ+(1−D₁)/(1+y)+(1−D₁−g)/(y(1+y)) is decreasing and convex in y, and W_p = W₀+(u/y)(W₀−D₁). Thus W_uv = −((W₀−D₁)/y)′ ≥ 0, W_yy ≤ 0, W_uu = 0. **(V)** is clear.
**Slope jumps.** *v = 0, 0 < u < 1:* W_v(u,0−)−W_v(u,0+) ≥ Δu(1−u)+X(u)−K′κu(1−u)(M+h(u)) ≥ 0, as F\*_ν(u,0) = −u(1−u), B₁′(0) = 0, and h(u) ≤ L₀+log(4/c₃)+2(log(1/(2u)))₊. *u = 0, 0 < y ≤ y₁:* the slopes are, up to the common term −κ_p(1+y), S₋ = −y+(c+q)/y and S₊ = −y+Δ²[F\*_u(0+,ν)−1/12]−2c/u₀−q (Ξ contributes 0). So S₊ ≤ S₋ if Δ²[F\*_u(0+,ν)−1/12] ≤ (c+q)/y. For ν ≤ ½ the bracket is ν(−1+(4√2/3)√ν), ≤ 0 for ν ≤ 9/32. For ν ∈ [9/32,½] the function 8(ν−1/5)³−ν²(−1+(4√2/3)√ν) is positive, increasing and convex at 9/32 and stays so [its second derivative is 48(ν−1/5)+2−5√2·√ν > 0]; for ½ ≤ ν ≤ 2 the bracket is ν²−1/12 and 8(ν−1/5)³ ≥ ν³−ν/12; for 2 ≤ ν ≤ 3, c ≥ 46Δ³ ≥ y³; for ν ≥ 3, q ≥ (4/9)ϵy² ≥ y³ (y ≤ y₁ = ϵ/8). *u = 0, y ≥ y₁:* S₊ = −λ+(1+y₁)(λ+W_u(0+,−y₁))/(1+y) and S₋ ≥ −λ+(1−D₁)/(1+y); (1+y₁)(λ+W_u(0+,−y₁)) ≤ 1+y₁³−(1+y₁)q(y₁)−D₁+CΔ² ≤ 1−D₁. *y = y₁, 0 ≤ u ≤ 1:* W_y jumps by (1−u)[3y₁²−q(y₁)−2ϵ(y₁−Δ)+O(y₁³)+O(κ)]−ζ+Δ²B₁(u)+O(Δ²)(1−u) ≤ 0, since 3y₁² < ϵy₁. *y = y₁, u < 0:* interpolation between u = 0 (just treated) and u = −y₁, where the y-slope of the end value drops from 2κ_p(1+y₁) to 0. *u = 1, v < 1:* left slope ≥ −λ (shown for (II), (IV); for (I) it is ≥ v−κ_p−CΔ²−K′κH/4 ≥ −½). *Diagonal, v = −y < 0:* W_p = D(y)−ρ(y)|u−v|+… with ρ > 0, a concave kink, and W_u jumps by +2ρ for growing v; for u = v > 1 the same with λ. At (0,0) W_p is C¹. ∎

### 2.6 Lemma 14 (bounds for W_p)
Let r(z) ≥ 0 be the coefficient of κ_p in W_p: r = (1−u)(1−v) in (I)–(III), r = (1−u)(1+y₁)²/(1+y) in (IV), u ≥ 0, affine in u from this to (1+y₁)² at the diagonal in (IV), u ≤ 0, r = 0 in (V); so 0 ≤ r ≤ 1.1. Let g₁ := 1−L/Q (value of (w−mL)/Q at w = Q, m = 1). *For small κ and p, p′ ∈ [P,½]:*
(a) W_p−κp ≥ 1_{u+v≥2}/Q−λ|u−v|.
(b) W_{p′}−W_p ≤ (1+4κ)κ(p′−p)r if p < p′. (c) g₁−W_p ≤ (1+4κ)κ(1−p)r.
(d) W_p ≥ g₁ if max(u,v) ≥ 1, and if u,v ∈ [0,1], uv ≥ 2/(K′M).
(e) If v = −y ≤ 0 and W_p(z) > p, then 0 < u < 1, y ≤ 2κ²u, p ≤ 2κ²u²; and for v ≤ 0: min_{p}W_p(z) ≤ max{2κP,2κ²u₊²}.
(f) Let max(u,v) < 1, 0 ≤ σ ≤ 1, and let p minimize W_p(z)−pκσ over [P,½]. Then p ≥ min{½,(κ/5)max(u₊,v₊)²}, and if u,v > 0, p ≥ min{½,(1−3κ)K′uv}.
(g) If W_p(z) > p, then g₁(z) ≤ W_p(z), or W_{p°}(z) ≤ min{p°,W_p(z)} for some p° ∈ (p,½].

*Proof.* (a) (V): 1−κp ≥ 1/Q. (I), u ≥ v, t := κp: uv+κ_p(1−u)(1−v)−κp = (u−t)(v−t)/(1−t). As 0 ≤ B₁′ ≤ ½, the left side minus the right side is ≥ (v−t)²+½(u−v)+K′κuv(1−u)(1−v)H_p−2Δ²B₁(v). If v ≤ t/2, 2Δ²B₁(v) ≤ 2Δ²B₁(t) ≤ t²/4 ≤ (v−t)², because log(1/t) ≤ c₅/κ+L₀ and Δ²/κ → 0. If v ≥ t/2, the same reason gives 2Δ²B₁(v) ≤ v²/16; this is enough if |v−t| ≥ v/4 or u−v ≥ v². In the remaining case v ≤ κ, u ≤ 2v, and K′κuv(1−u)(1−v)H_p ≥ ½K′κv²(M+log(κ/(2v))) [log(1/p) = log(κ/t); h(u), h(v) are larger]; this is ≥ 2Δ²v²(1+ϵ(3+log(1/v))) ≥ 2Δ²B₁(v): for log(1/v) ≤ 3L₀ because Δ²L₀ ≪ κ, for log(1/v) ≥ 3L₀ because log(κ/(2v)) ≥ ½log(1/v). (II): the difference is ≥ u+y−uy−(1−u)y²−κu−2Δ²u−Ξ, and Ξ ≤ X(T+X/θ) ≤ u/8; so it is ≥ 0. (III): χ/y ≤ y ≤ 1 and (1−u)(1+y) ≥ 1. (IV): for u ≥ 0 the claim is g_p(u)/(1+y) ≤ 1−κp; it is (II) at y = y₁; for u ≤ 0 both sides are affine in u, and D₁ ≥ κp.
(b) Π_p and H_p do not increase in p, and κ_{p′}−κ_p ≤ (1+4κ)κ(p′−p). In (IV) use the definition through (II) at y₁.
(c) *(I):* L ≥ L_I gives g₁ ≤ uv−ζ[u(1−v)+v(1−u)]+[(Q−1)λ²+ζ²](1−u)(1−v), and Δ²B₁(u) ≤ ζu (B₁(u)/u increases). So g₁−W_p ≤ (κ+2κ²−κp)r. *(II), (III):* put M_λ = −(u+y)(y/(1+y)+ζ); then g₁ = M_λ+κ(1−u)/(1+y), and we show **W_p ≥ M_λ+κ_pr** (1), which gives (c). In (II), W_p−κ_pr−M_λ ≥ ϵΔ²a(u)+(ζ−Δ²B₁(u))y+Δ²[F\*+(1−u)ν²]−Ξ+c(y)((1−u/u₀)₊)²+(1−u)(q(y)−y³), a(u) := 5u/4−B₀(u) ≥ 0.45min(u,1−u) (concave, a(0) = a(1) = 0). The bracket is ≥ 0, Ξ ≤ 0.1ϵΔ²u for u ≤ ½. If y ≥ 3Δ, q ≥ (4/9)ϵy² ≥ y³. If y ≤ 3Δ, u ≥ ½: 27Δ³(1−u) ≤ ϵΔ²a(u). If y ≤ 3Δ, u ≤ ½: c+ζy ≥ y³ [clear for ν² ≤ 1/12; 8(ν−1/5)³+ν/12−ν³ is positive and increasing on [12^{−1/2},2]; c ≥ 46Δ³ for ν ≥ 2], and the error ≤ (2c/u₀+Δ²y)u ≤ C(Δ³/u₀)u is ≤ 0.1ϵΔ²u. In (III) the difference is ((u+y)/y)(c+q+ζy−y³/(1+y)) ≥ 0. *(IV):* at y = y₁, u ≥ 0, the same gives W_p ≥ M_λ+(1−u)(q(y₁)−y₁³) ≥ g₁, i.e. g_p(u) ≤ (1−κ)(1−u); so W_p ≥ g₁ = 1−λ(u+y)−(1−κ)(1−u)/(1+y) for y ≥ y₁, u ≥ 0; for u ≤ 0 all functions are affine in u and at the diagonal g₁ = κ. *(V):* min(a,b) ≤ 0, L = |x|, W_p = g₁.
(d) (V) is done; in (I) W_p−g₁ ≥ (K′Muv−2)κ(1−u)(1−v).
(e) In (II) the terms other than −uy and (1−u)(1+y)κ(…) have a sum ≤ 0 [F\* ≤ u/12 for ν ≤ 1/5; for ν ≥ 1/5 F\*−u/12 ≤ −1/60 if u < u₀, and c ≤ 90Δ³; for ν ≥ 1, (1−u)(q−y²) ≤ −½(1−u)y², c ≤ 90Δ·y²]. So W_p ≤ −uy+1.1κ(p+Π_p(u)), Π_p(u) ≤ κu². In (III) W_p ≤ 1.1κp; in (IV) W_p ≤ max(W_p(u,−y₁),D₁) < p; in (V) W_p ≤ 0. For the last statement take p = max{P,κu₊²} (then Π_p(u) = 0).
(f) For p < κu²/5: ∂_p[κ_p+κΠ_p(u)] = κ[(1−κp)^{−2}+1−(κu²/p)^{1/2}] < 0, all other p-derivatives are ≤ 0 (in (IV) W_p is an increasing affine function of W_p(u,−y₁)). If p ≥ (κ/5)max(u,v)² then H_p = M+log(1/p), and the derivative is ≤ κ(1−u)(1−v)[(1−κp)^{−2}−K′uv/p] < 0 for p < (1−3κ)K′uv.
(g) *v ≤ 0:* by (e) p ≤ 2κ²u²; take p° = κu²/4: p°+Π_{p°}(u) = κu²/2, while p+Π_p(u) ≥ κu²(1−3√κ); so W_{p°} < W_p and W_{p°} ≤ 1.1κp°·2 < p°. *u,v > 0, max < 1:* if uv ≥ 2/(K′M) use (d). Otherwise let p° minimize W_p(z) over [P,½]. For every p₁ ≥ p° (f) gives uv ≤ p₁/((1−3κ)K′), κmax(u,v)² ≤ 5p₁ [if p° = ½, uv < 2/(K′M) is small], so W_{p₁} ≤ uv(1+2K′c₅)+2κp₁+20κp₁ ≤ p₁, because K′ ≥ 1+ε and c₅, κ are small. So p ≥ p° is impossible, and p₁ = p° proves the claim. *max ≥ 1:* W_p = g₁. ∎

### 2.7 Lemma 15 (𝓥 ≤ 𝓕 for class d, |ε_J| ≤ 1)
*Proof.* The terminal condition for 𝓕 is Lemma 14(a). Write ŵ = w/Q, σ = (1−ŵ)/κ. Let X = (z,ŵ,1) be split into X_j = (z_j,ŵ_j,m_j), weights p_j. If 𝓕(X) = ŵ−L/Q, use that (w−mL)/Q is a supersolution. Otherwise 𝓕(X) = V_p(X) = W_p(z)−pκσ < g₁(z)−κσ, p minimizing; so max(u,v) < 1 and uv < 2/(K′M) or min(u,v) ≤ 0 (Lemma 14(d)), and (f) holds. Put 𝐠(z) = min{g₁(z),min_{p′}W_{p′}(z)}.
**(1) Bounds for the children.** *If ŵ_j ≤ 1: 𝓕(X_j) ≤ W_{p′}(z_j)−p′κσ_j for every p′ ∈ [P,½]* [clear if W_{p′}(z_j) ≤ p′, as m_j ≥ 1; otherwise use g₁ or p° of (g)]. *If ŵ_j > 1 and W_p(z_j) ≤ p: 𝓕(X_j) ≤ W_p(z_j)+p(ŵ_j−1). If ŵ_j > 1 and W_p(z_j) > p: 𝓕(X_j) ≤ ŵ_j𝐠(z_j)* [m_j ≥ ŵ_j; the minimum over p′ is attained at some p° with W_{p°} ≤ p°, or g₁ is smaller: proof of (g), and for min(u_j,v_j) ≤ 0 p° ≥ κmax² /5 by (f), while the minimum is ≤ κ²max²].
Let J be the set of the last kind, p̂ = max_J𝐠(z_j) ≤ 1. If J = ∅ or p̂ ≤ p, then 𝓕(X_j) ≤ W_p(z_j)+p(ŵ_j−1) for all j, and concavity (Lemma 13) gives the claim. Let p̂ > p be attained at j₀, z₊ := z_{j₀}, π := p_{j₀}. As some child has m_j = 1, so ŵ_j ≤ 1, **2^{−d} ≤ π ≤ 1−2^{−d}**. For j ∉ J: 𝓕(X_j) ≤ W_p(z_j)−pκσ_j−(p̂−p)κ(σ_j−(1+4κ)r(z_j))₊ [if p̂ ≤ ½ use (1) with p′ = p̂ and (b); if p̂ > ½ use 𝓕 ≤ g₁(z_j)−κσ_j, (c) and 1−p ≥ p̂−p]. For j ∈ J: 𝓕(X_j) ≤ 𝐠(z_j)+p̂(ŵ_j−1). Since Σp_jσ_j = σ ≥ 0, summation gives
Σp_j𝓕(X_j) ≤ Σp_jW_p(z_j)−Σ_Jp_j(W_p(z_j)−𝐠(z_j))−pκσ+(p̂−p)κ(1+4κ)Σ_{j∉J}p_jr(z_j).
Let W̃ = W_p+(1+4κ)κ(p̂−p)r. This is W_p with another coefficient in [0,2κ] in place of κ_p, so W̃ is concave on our lines (Lemma 13). With z₋ = the mean of all z_j, j ≠ j₀, it suffices to prove
**(★) W_p(z) ≥ πp̂+(1−π)W̃(z₋), z = πz₊+(1−π)z₋.**
**(2) Skew lines.** Let z₊ = (U,V), V > v, U < u (the other case is symmetric), so z₋ = (u₋,v₋), u₋ > u, v₋ < v. *(★) follows from (★) for the vertical splitting (U,v) = π(U,V)+(1−π)(U,v₋) with the same p, p̂:* by concavity in u, W_p(u,v)−W_p(U,v) ≥ (1−π)[W_p(u₋,v)−W_p(U,v)] ≥ (1−π)[W_p(u₋,v₋)−W_p(U,v₋)] (Lemma 13(b)) ≥ (1−π)[W̃(u₋,v₋)−W̃(U,v₋)], because r(·,v₋) does not increase on [−y₁,∞) and U ≥ −2κ² by Lemma 14(e). The conditions of (f) for p at (u,v), namely p ≥ min{½,(κ/5)max(u₊,v₊)²}, p ≥ min{½,(1−3κ)K′uv} (u,v > 0), remain true at (U,v), as does uv < 2/(K′M).
So let u = U be fixed, v₋ < v < V, W_p(u,V) > p. We use: if f is concave on [v₋,V] and f″ ≤ −k on (α,β) ⊂ [v,V], then f(v)−πf(V)−(1−π)f(v₋) ≥ kπ∫_α^β(V−s)ds. (2)
And π(W_p(z₊)−p̂) ≥ 0. So the left side of (★) minus the right side is ≥ gap+π(W_p(z₊)−p̂)−(1−π)(1+4κ)κ(p̂−p)r(z₋), r(z₋) ≤ 1.1.
**(3) Case A: u ≤ 0.** By Lemma 14(e) (with u, v exchanged) V ∈ (0,1), u ≥ −2κ², P ≤ p < p̂ ≤ 2κ²V². By (f) v₊² ≤ 5p/κ ≤ 10κV², so v ≤ V/2. By Lemma 13(c) and (2) gap ≥ (ϵ/2)Δ²πV²/8, and this is ≥ 3κ·κ²V², since κ³ ≪ Δ².
**(4) Case B: 0 < u < 1, 0 < V < 1.** Put t = uV. For p′ ∈ [P,½] we have K′κH_{p′} ≤ 2K′c₅ and
p̂ ≤ W_{p′}(z₊) ≤ (1+2K′c₅)t+κ_{p′}+κΠ_{p′}(u)+κΠ_{p′}(V). (3)
Recall K′ > K_d ≥ K₁ = 1/log 2 > 1.44, and p ≥ P.
*B1: u < κV.* (3) with p′ = max{P,κV²} gives p̂ ≤ (1+2K′c₅)t+1.1κP+1.1κ²V² ≤ 1.3κV² (use P ≤ p < p̂). Then v ≤ 0.8V: if u ≥ 20κ²V, then (1−3κ)K′uv ≤ p < p̂ ≤ 1.1uV; if u < 20κ²V, then κv²/5 ≤ p < p̂ ≤ 25κ²V². By Lemma 13(c), (2): gap ≥ (ϵ/2)Δ²(1−u)π(0.2V)²/2 ≥ 2κ·1.3κV², since κ ≪ Δ.
*B2: u ≥ κV.* So κV² ≤ t. Also κu² ≤ 10t: otherwise (3) with p′ = max{P,κu²} gives p̂ ≤ 0.11κu²+1.1κP+1.1κ²u² < max{P,κu²/5} ≤ p. We claim **p̂ ≤ (1+3K′c₅)t** (4): if P ≤ K′t ≤ ½ take p′ = K′t in (3); if K′t > ½ take p′ = ½; if K′t < P, (3) with p′ = P gives p̂ < P, which is excluded. Next v ≤ 0.8V: if p ≥ (1−3κ)K′uv this is (4); if p = ½, then t ≥ 0.45, uv < 2/(K′M) is small.
Let η₁ = η₁(d,ε) ≤ y₁ be small. *V ≥ η₁:* by W_vv ≤ −2K′κMu(1−u) on (0,1) and (2), gap ≥ 2K′κMu(1−u)π(0.2V)²/2 ≥ 0.04·2^{−d}K′Mη₁·κ(1−u)t ≥ 1.4κ(1−u)t if M ≥ M(d,ε,η₁), and the term to be compensated is ≤ (1+4κ)κp̂·1.1(1−u).
*V < η₁:* p′ := K′t ∈ [P,½], p′ > p, p′ ≥ c₃κmax(u,V)², p ≥ κu²/5 ≥ c₃κu². With p_\* = max{p,c₃κV²}
W_p(z₊)−p̂ ≥ W_p(z₊)−W_{p′}(z₊) ≥ (1−u)(1−V)κt[K′log(K′t/p_\*)−K′+p/t−Cκ]. (5)
If p < c₃κV² (≤ c₃t), the bracket is ≥ K′(log(K′/c₃)−1)−Cκ ≥ 2^{d+2} (choice of c₃), and π·(5) is ≥ 3(1−u)κt, enough. Otherwise let x = p/t ∈ (0,1+3K′c₅), Λ(x) = K′log(K′/x)−K′+x. The function m(x) = πΛ(x)−(1−π)(1−x) has its minimum at x = πK′ (m′ = 1−πK′/x), so
**m(x) ≥ πK′log(1/π)−(1−π) ≥ m₀ = m₀(d,ε) > 0 for 2^{−d} ≤ π ≤ 1−2^{−d}**, (6)
because (1−π)/(π log(1/π)) decreases in π and equals K_d at π = 2^{−d}. If v₋ ≥ −η₁, then r(z₋) ≤ (1−u)(1+η₁), and the left side of (★) minus the right side, divided by (1−u)κt, is ≥ π(1−η₁)(Λ(x)−Cκ)−(1−π)(1+η₁)(1+4κ)(1+3K′c₅−x), which is ≥ m₀/2 for small η₁, c₅, κ (if πΛ(x) ≥ 4 it is ≥ 1). If v₋ < −η₁: on −η₁ < v < −Δ we have W_vv ≤ −(1−u), so gap ≥ c(d)η₁²(1−u) ≥ 2κ(1−u)t.
**(5) Case C: 0 < u < 1 ≤ V.** p̂ ≤ 1−λ(V−u) ≤ u. As in B2, v ≤ 0.8, and gap ≥ 2K′κMu(1−u)π∫_{0.8}^1(1−s)ds ≥ 1.4κu(1−u) for large M. ∎
*Order of the constants:* ε; ϵ, θ, y₁; m₀; η₁, c₅; c₃; M; then κ → 0.

### 2.8 Lemma 16 (removal of the remainder κP at the corner)
Lemma 15 gives U(z,Q)/Q ≤ κ_P (not 0) at u = v = 0. Put ζ₂ = P^{1/3} (extremely small: ζ₂ ≤ κ^n for every n and κ ≤ κ(n)), N′ = {u,v ≤ −ζ₂}, Z = {min(u,v) ≤ −ζ₂}, and for v = min(u,v) = −y put M₀ = −y(u+y)/(1+y). For 0 < p ≤ P let Λ₁ = log(1/(κP)), s_p = ζ₂Λ₁/log(1/(κp)) ∈ (0,ζ₂], and on Z (symmetrically in u, v)
W^B_p = 2κp+¼M₀+e_p, e_p := ⅛((3ζ₂−y−s_p)₊)²; V^B_p = m(W^B_p−p)+pŵ.
𝓕₂ := min{𝓕,inf_{0<p≤P}V^B_p} for z ∈ N′, 𝓕₂ := 𝓕 otherwise. *Then 𝓥 ≤ 𝓕₂.*
*Proof.* **(B1)** *W^B_p is concave on every line with du·dv ≤ 0 through a point (u⁰,v⁰) ∈ N′ (such a line stays in Z).* For v = min: ∂_uuM₀ = 0, ∂_uvM₀ = (1+y)^{−2}, ∂_vvM₀ = −2(1−u)(1+y)^{−3}. Vertical lines (u ≤ −ζ₂): for v < u, −½(1+y)^{−3}(1−u)+¼ ≤ 0 where e_p″ ≠ 0; for v > u it is affine; at v = u the slope drops from ≥ ¼y/(1+y) to −¼y/(1+y). Skew lines, say u grows by A dt and v decreases by |B|dt: the second derivative is ≤ ½(1+y)^{−3}|B|[−A(1+y)+(u−1)₊|B|]−½(1−u)₊(1+y)^{−3}B²+¼B²1_{y≤3ζ₂}. Here (u−1)|B| ≤ A(v⁰−v) ≤ Ay; and if y ≤ 3ζ₂, then either u ≤ 0.4, or A/|B| ≥ 0.4/(2ζ₂) ≥ 10; so it is ≤ 0.
**(B2)** *For z ∈ Z there is p′ ∈ [P,½] with W_{p′}(z) ≤ min{p′,⅜M₀+1.2κP}.* Take p′ = max{P,κu₊²}, so Π_{p′}(u) = 0. (III): W_P = −(χ/y)(u+y)+κ_P(1−u)(1+y), χ/y ≥ y/2. (II): if u ≥ s = (2y/Δ)^{1/2}, then uy ≥ 10y², and W_{p′} ≤ −uy−ϵΔ²B₀(u)+1.1κ_{p′}+2q; if u < s, W_{p′} ≤ −uy−(1−u)(1−ϵ)y²+100Δy²−ϵΔ²B₀(u)+1.1κ_{p′}; and 1.2κ²u² ≤ ϵΔ²B₀(u). (IV), u ≥ 0: true at y = y₁, and ∂_yW_{p′} ≤ −1+(1−u)(1+y)^{−2} ≤ ⅜∂_yM₀; u ≤ 0: affine in u. (V) (any p′): 1−λ(u+y) ≤ min(0,⅜M₀).
**(B3)** *If z ∈ Z∖N′, then W^B_p(z) ≥ W_{p′}(z)+0.05ζ₂²−1.2κP ≥ W_{p′}(z)+κP:* with w = y−ζ₂ ≥ 0, u ≥ −ζ₂: ⅛|M₀|+e_p ≥ ζ₂w/16·(1−o(1))+⅛((ζ₂−w)₊)² ≥ 0.05ζ₂².
**(B4)** *Let W^B_p(z) > p, z ∈ Z, 0 < p ≤ P. Then there is a bound g_\* (one of the numbers W_{p′}(z) from (B2), or W^B_{p″}(z), with parameter p_\* ∈ [p,½] and g_\* ≤ p_\*) such that W^B_p(z)−g_\* ≥ κ_\*g_\*, κ_\* := 2^{d+1}κ.* Let τ = 3ζ₂−y. *Key estimate:* if 0 < τ ≤ ζ₂, s_{p″} = τ and p ≤ 4κp″, then e_p ≥ 4κp″; and if τ ≥ ζ₂, p ≤ 4κP, then e_p ≥ 4κP. Indeed log(1/(κp)) ≥ ζ₂Λ₁/τ+L₀−2, so τ−s_p ≥ τ²(L₀−2)/(2ζ₂Λ₁), e_p ≥ ζ₂²ξ^{−4}(L₀−2)²/(32Λ₁²), ξ = ζ₂/τ ≥ 1, while κp″ = e^{−ξΛ₁} ≤ ξ^{−4}κP; and ζ₂² = P^{2/3} ≫ PΛ₁². The second case is the same with τ replaced by ζ₂. Now e_p > (1−2κ)p. If e_p ≥ 2.4κP, take g_\* = W_{p′}(z) ≤ 1.2κP+⅜M₀. If e_p < 2.4κP, then τ < ζ₂ (by the key estimate, and p > 4κP would give e_p > 3.9κP) and τ > s_p > 0; take p″ with s_{p″} = τ, p″ > p, g_\* = W^B_{p″}(z) = 2κp″+¼M₀ ≤ p″; e_p ≥ 3.9κp″ in both cases p ≤ 4κp″, p > 4κp″.
**(B5)** *One-step inequality.* On N′, W^B_p−κp ≥ κp−¼|u−v| ≥ −λ|u−v|, so the terminal condition holds. Let X = (z,ŵ,1) be split into X_j. If 𝓕₂(X) = 𝓕(X), use 𝓕₂ ≤ 𝓕. Otherwise z ∈ N′, and it suffices to show Σp_j𝓕₂(X_j) ≤ V^B_p(X) for every p ∈ (0,P]. All z_j ∈ Z. By (B3), (B4) (and as in (1) of Lemma 15): if ŵ_j ≤ 1, 𝓕₂(X_j) ≤ W^B_p(z_j)−pκσ_j; if ŵ_j > 1, then 𝓕₂(X_j) ≤ W^B_p(z_j)+p(ŵ_j−1), or z_j ∈ N′, W^B_p(z_j) > p and 𝓕₂(X_j) ≤ ŵ_jg_\*(z_j). In the last case, if p̂ := max g_\*(z_j) > p is attained at z₊ with weight π ≥ 2^{−d}, then the excess over Σp_j[W^B_p(z_j)+p(ŵ_j−1)] is ≤ (p̂−p)Σ_{ŵ_j>1}p_j(ŵ_j−1)−π(W^B_p(z₊)−p̂) ≤ κp̂−2^{−d}·2^{d+1}κp̂ ≤ 0. By (B1) Σp_jW^B_p(z_j) ≤ W^B_p(z). ∎

### 2.9 Theorem (upper bounds in Claims 2(b), 2(c) and 7), all d ≥ 1, |ε_J| ≤ 1
*(i) C^{(d)}(Q) ≤ 2Q(1+(1/12+o(1))δ²), δ = K_dκlog(1/κ). (ii) limsup_{Q→1+}δ^{−2}[U^{(d)}(2Q(1−u),2Q(1+δν),Q)/Q+δuν] ≤ F\*(u,ν) for 0 ≤ u ≤ 1, ν ∈ ℝ. (iii) C^{loc}(Q) ≤ 2Q(1+(1/12+o(1))κ²log²(1/κ)).*
*Proof.* (i) At u = v = −3ζ₂ we have e_p = 0, M₀ = 0, W^B_p = 2κp for all p ∈ (0,P]. So U(c₁,c₁,s) ≤ 0 for all s, c₁ := 2Qλ(1+3ζ₂). For |ε_J| ≤ 1 the function x ↦ U(c₁−x,c₁+x,s) is even and concave, so it is ≤ 0, and C^{(d)}(Q) ≤ c₁ by (C2). As λ = 1+Δ²(1/12+5ϵ/4), Δ/δ → (1+ϵ)(1+ε), ζ₂ = o(δ²), limsup (C^{(d)}(Q)/(2Q)−1)/δ² ≤ (1+ϵ)²(1+ε)²(1/12+5ϵ/4); let ε, ϵ → 0.
(ii) The point has the own coordinates u′ = (u+ζ)/λ, v′ = (−δν+ζ)/λ, so u′v′ = −δuν+ζu+O(δ³). Use U/Q ≤ W_p(u′,v′) with p = ϵδ²/κ (∈ [P,½]); then κ_pr ≤ 2ϵδ², κ²-terms are o(δ²), and log(1/p) = (1+o(1))log(1/κ). *ν > 0 (region (II)):* W_p ≤ u′v′+Δ²[F\*(u′,|v′|/Δ)−u′/12]+ϵ(1+ν²)O(δ²)+o(δ²), and ζu−Δ²u/12 = O(ϵ)δ²; so W_p+δuν ≤ δ²[F\*(u,ν)+O_ν(ε+ϵ)]+o(δ²). *ν ≤ 0 (region (I)):* W_p ≤ u′v′+K′κlog(1/κ)u(1−u)δ|ν|(1+o(1))−Δ²B₁(u′)+O(ϵ)δ²+o(δ²), and ζu−Δ²B₁(u) = Δ²(u−u⁴)/12+O(ϵ)δ²; so W_p+δuν ≤ δ²[(u−u⁴)/12+u(1−u)|ν|+O_ν(ε+ϵ)]+o(δ²). Let κ → 0, then ε, ϵ → 0.
(iii) Take K′ = 1+ε. Lemmas 13, 14 and (B1)–(B4) hold for every K′ ≥ 1+ε. 𝓕 and 𝓕₂, as functions of (z,s), have the properties (i)–(iii) of Claim 7: (i): V_p and V^B_p are concave in (z,s) on admissible segments, and on Z∖N′ V^B_p ≥ 𝓕 by (B3), so taking the minimum with V^B_p on N′ only does not destroy concavity; (iii) is the terminal condition; (ii): V_p/s is nondecreasing if W_p(z) ≤ p, and if W_p(z) > p then by Lemma 14(g) V_p ≥ (s−L)/Q or V_p ≥ V_{p°} with W_{p°}(z) ≤ p° (all s), so such p can be omitted; the same for W^B_p by (B4). So U^{loc}/Q ≤ 𝓕₂, and (i) of this theorem applies with K_d replaced by 1. ∎
**Together with Lemma 9 and 3.4: Claim 2(b), Claim 2(c) (for every d, |ε_J| ≤ 1 and ±1) and the limit 1/6 in Claim 7 are proved.** [δ² = K_d²κ²log²(1/κ) ~ K_d²(Q−1)²log²(1/(Q−1)); for d = 1, K₁ = 1/log 2.]

### 2.10 The hints (level 2 file), read at 00:02 PT after 2.4–2.9 had been written
They are not used in the proofs above. What I checked:
* *The criterion (Lemma 3 there) is correct.* Short proof: for m = 1, ŵ = w/Q ≤ 1 put Y(ζ,ŵ) = min_p[ȳ_p(ζ)−p(1−ŵ)], and V̂ = mY(ζ,ŵ/m). Terminal data: on a horizontal segment from (v,v) to (1,v), (A), (B) give y_p(u,v)−κp ≥ −T|u−v|. Y is concave in (ζ,ŵ) on admissible segments. For ŵ = 1 and N children of weight 1/N let ζ₊ be a child with ŵ₊ > 1 and the largest value p₊ = ȳ₀(ζ₊) > 0; every other child has a value ≤ ȳ_{p₊}(ζ_j)+p₊(ŵ_j−1), so by concavity the mean is ≤ p₊/N+(1−1/N)ȳ_{p₊}(ζ₋) ≤ ȳ₀(ζ) by (C). By concavity (C) then holds for every weight π ≥ 1/N of ζ₊, and the case ŵ < 1 follows by crossing ŵ = 1 on the segment between the two groups. This is the same mechanism as (★) in Lemma 15; it is slightly shorter, since only the weight 1/N has to be considered.
* *Elementary formulas:* continuity of R, λ/μ² = 1−ε, (G1), (G2), h₂ ≤ ε, h₃″ ≥ ε, σ ≤ (1+ε)(1−u) in the example, φ\*(ω) = ω−1−log ω+A(log ω−1+1/ω), Φ_ω(r²) = −r²φ\*(ω), y₀(0,0) = 0, y_p(t,t) = κp/(1−C₁κ) for t ≤ 0, and (B) at u = 1 [y_p(1,v) = Tv−δ²(c+h₃(1)+h₃(v)) > Tv−δ²(c+3ε)] are right as stated; (G3) is right for small κ. I found no false formula.
* *One remark on "κ small":* for fixed u,v > 0 the bracket in (8.1) is uv[Λ+1+log(1/(uv))+o(1)] with Λ = 2log(r/κ) = 2log(θK_d𝓁), and for the concavity in v (condition (A), p = 0) one needs about Λ ≥ 0, i.e. 𝓁 ≥ 1/(θK_d), because of the factor σ(v). For ε = 1/10, d = 1 this is 𝓁 ≥ 10³. A numerical test with κ = 10^{−60} indeed shows violations of (A) near (u,v) = (0.1,0.45) and of (C) near v₊ = 0.96; they are no contradiction to the hints, but κ(ε,d) must be chosen with log(θK_d𝓁) large, which should be said. (In my family this role is played by the constant M.)
* I did not write out a proof of (A), (C) for the hint family: the upper bounds are proved by the family of 2.4.

**Numerical test of my own family** (not used in the proof): concavity and the full one-step inequality for 𝓕 at about 40 000 random splittings, d = 1, 2, 3, κ = 10^{−18}, M = 3000, 113-bit arithmetic: no violation above the rounding level 3·10^{−34}; with K′ = 0.7K_d instead of K′ > K_d violations of size 10^{−24} appear. On 6000 chain steps (z₋ near v = 0, z₊ far) with K′ = 1.1K_d the smallest value of (left side − right side of the one-step inequality)/(κg(z₊)(1−u)) was 0.0500, 0.0750, 0.0875 for d = 1, 2, 3, which is exactly εK_dπlog(1/π) = ε(1−2^{−d}) at π = 2^{−d}, as (6) in Lemma 15 predicts; with K′ = 0.85K_d it is negative.

## 4. Claim 8 (d ≥ 2, Q → ∞)

"[A]" is the file `targets/weak-type-supersolution/constructor_A_asymptotics.md` (d = 1). R := 1/ρ = 1/(1−2^{−d}) ∈ (1,4/3], h(θ) := (θ/2)e^{2/θ−1}. (log h)′ = 1/θ−2/θ² < 0 on (0,2), h(1) = e/2 > 4/3, h(2) = 1; so θ_d ∈ (1,2) exists, is unique, and **h(θ) ≤ R ⇔ θ ≥ θ_d for 1 ≤ θ ≤ 2**.

### 4.1 The limit problem
**Lemma 10.** *Let G be concave on (0,1), θ ∈ ℝ, and*
(4) G(σ) ≥ ½Σ_±(1±ξ)[G(σ±D)−θlog(1±ξ)]+|D||ξ| for |ξ| < 1, σ, σ±D ∈ (0,1);
(5_d) G(σ) ≥ G(σ′)−θlog R+σ−σ′ for 0 < σ′ ≤ σ < 1.
*Then θ ≥ θ_d.*
*Proof.* As in [A], Lemma 4 (this part does not use (5)): (4) implies θ > 0 and that N_± = e^{(G±σ)/θ} are positive and concave on (0,1); N₊ = e^{2σ/θ}N₋. By (5_d) N₋(σ′) ≤ R·N₋(σ) for σ′ ≤ σ. A positive concave function N on (0,1) satisfies N(λσ) ≥ λN(σ), 0 < λ < 1.
*θ ≤ 1 is impossible:* let first θ < 1. N₊(θ/2) ≥ ½N₊(θ) is N₋(θ/2) ≥ (e/2)N₋(θ); with σ′ = θ/2, σ = θ this gives R ≥ e/2 > 4/3, a contradiction. If θ = 1 use σ → 1−, σ′ = σ/2: N₋(σ/2) ≥ ½e^{σ}N₋(σ), again R ≥ e/2.
*1 < θ < 2:* let θ/2 < σ < 1. N₊(θ/2) ≥ (θ/(2σ))N₊(σ), i.e. N₋(θ/2) ≥ (θ/(2σ))e^{2σ/θ−1}N₋(σ). With (5_d), R ≥ (θ/(2σ))e^{2σ/θ−1}; σ → 1 gives R ≥ h(θ), so θ ≥ θ_d. For θ ≥ 2 > θ_d there is nothing to prove. ∎

### 4.2 Lower bound: liminf C^{(d)}(Q)/(Q log Q) ≥ θ_d
Let K = C^{(d)}(Q), k = K/Q, and V(x,y,w,m) = sup{|I|⁻¹ω{ψ ≥ 1}−K⟨|φ|ω⟩} for the class d. The a priori bound k ≤ C(d)log Q follows from 4.3 below. The properties (V1)–(V6) of [A], §3.1, hold for cubes with the same proofs: in (V1) one has V(X) ≥ Σp_jV(X_j) for splittings with weights in 2^{−d}ℕ, in particular for halves; in (V4) go down from a cube always to a child with the smallest mean of ω (it is ≤ the mean of the parent). Hence Lemma 1(a), (b), (c) and Lemma 2(a), Lemma 3(a), (c) of [A], which use only (V2)–(V6) and halves, hold as they stand. The step over w = Qm is replaced by the following one.
**(d′)** *Let x > 0, |Y| = x, D ≥ 0, y+Y, y−(2^d−1)^{−1}Y ∈ [0,1], σ−D ≥ 1/Q. Then with y₊ = y+Y, y₋ = y−Y/(2^d−1):*
u(x,y,σ) ≥ ρu(x/ρ,y₋,σ−D)+ρD(α(y₊)−α(y₋))−1/Q.
*Proof.* Split (x,y,σQ,1) into (0,y₊,σ₊Q,m₊), σ₊ = σ+(2^d−1)D, m₊ = max(1,σ₊), with weight 2^{−d} and (x/ρ,y₋,(σ−D)Q,1) with weight ρ. The means are right and |y₊−y₋| = |Y|/ρ = |0−x/ρ|. If σ₊ ≥ 1, the first value is σ₊Qα(y₊) by homogeneity; if σ₊ < 1 it is ≥ σ₊Qα(y₊)−1 by Lemma 1(b) of [A]. Divide by Q, subtract σα(y), and use 2^{−d}σ₊α(y₊)+ρ(σ−D)α(y₋)−σα(y) = σ[2^{−d}α(y₊)+ρα(y₋)−α(y)]+ρD(α(y₊)−α(y₋)), where the bracket is ≥ 0 by convexity. ∎
*Averages.* With ϵ, η = ϵ/k, ϕ, L₀ = log(2/η), L₁ = log(ϵQ), h(L,σ) = e^Lϕ(e^{−L},σ) as in [A], §§3.3, 3.4, let 0 < x ≤ η/2, D ≥ 0, σ−D ≥ 1/Q and integrate (d′) with Y = x over y ∈ [η,1−η]; put Y′ = x/(2^d−1) ≤ x, so x+Y′ = x/ρ. Since −kx/ρ−1/Q ≤ u(x/ρ,·,·) ≤ 0, the shift by Y′ costs at most Y′(kx/ρ+1/Q) ≤ 2ϵx. Since α(y) ≥ 1−k(1−y) and α(y) ≤ y on [0,1],
∫_η^{1−η}(α(y+x)−α(y−Y′))dy = ∫_{1−η−Y′}^{1−η+x}α−∫_{η−Y′}^{η+x}α ≥ (x/ρ)(1−2kη−2η) ≥ (x/ρ)(1−4ϵ).
Hence ϕ(x,σ) ≥ ρϕ(x/ρ,σ−D)+(1−4ϵ)Dx−2ϵx−1/Q, and for L₀ ≤ L ≤ L₁, after multiplication by e^L (e^L/Q ≤ ϵ, e^Lρϕ(e^{−L}/ρ,·) = h(L−log R,·)):
**h(L,σ) ≥ h(L−log R,σ−D)+(1−4ϵ)D−3ϵ.** (This replaces Lemma 3(b) of [A].)
The rest of [A], §3.4, is unchanged: average with the trapezoidal weight χ, use (2) there with a = log R, let Q → ∞ along a sequence with k/log Q → κ_\* := liminf C^{(d)}(Q)/(Q log Q), then ϵ → 0. One gets a concave G on (0,1) and θ ≤ κ_\* with (4) and (5_d). Lemma 10: κ_\* ≥ θ_d. ∎

### 4.3 Upper bound: C^{(d)}(Q) ≤ θQ log Q+C_θQ for every θ ∈ (θ_d,2) and Q ≥ Q_θ
Let N = 2^d, θ_d < θ′ < θ. We take the construction of [A], §4, with these changes.
*Profile.* p(s) = se^{−s/θ′} on (0,θ′]; let ω₀, τ > 0, 1+ω₀+τ < θ′ (θ′ > 1), G(σ) = θ′log p(σ+τ)+const on [0,1+ω₀], min G = 0. Then G′ = θ′/(σ+τ)−1 ≥ 0 and −θ′G″ = (1+G′)², i.e. (6) of [A]. Put
(7_d) μ = θlog R−max_{0≤σ′≤σ≤1}[(1+ϵ₁)(σ−σ′)+G(σ′)−G(σ)].
*μ > 0 for small τ, ϵ₁:* n(s) = p(s)e^{−s/θ′} = se^{−2s/θ′} increases on [0,θ′/2] and then decreases, so the maximum is ≤ ϵ₁+θ′max{0,log(n(θ′/2)/n(1+τ))}, and n(θ′/2)/n(1) = h(θ′) < R, because θ′ > θ_d.
*Parameters.* b = cω₀/(4N) instead of cω₀/4; Ψ₀″ = θ/|x| on 1/Q < |x| < 3Nx₀ (instead of 3x₀), 0 beyond; k := κ₁+C₂+θlog(3NQx₀)+2/x₀, K = Qk; G_\* = max G. In (P3), (P4), (P5) the constants are enlarged by factors depending only on N, as stated in 4.4. The order of choice is the same: ω₀, τ, ϵ₁; c, b, δ, M₁; r, x₀, η; κ₁; C₂; Q.
*What remains true without change:* (10)–(14) (with 3Nx₀ in (12), (13)), (C0)–(C3), and (C4) (concavity of v on admissible segments in |x| ≤ x₀): their proofs use only (6), (P1), (P5), b, c > 0 and Ψ₀″ = θ/|x| on (1/Q,x₀). [In (C3) one needs c ≥ b(1+ω₀)², which holds.] So also (i)–(iii) of [A], §4.6.

### 4.4 Lemma 11 (replaces (C5) of [A]; all steps over w = Qm)
*Let |x| < x₀, y ∈ ℝ, 1/Q ≤ σ ≤ 1. Let p_j ∈ 2^{−d}ℕ, σ_j ≥ 1+ω₀, (x_j,y_j) for j ∈ J ≠ ∅, and p₋ > 0, (x₋,y₋,σ₋), σ₋ ≥ 1/Q, be such that Σ_Jp_j+p₋ = 1, the means are x, y, σ, and y_j−y = ε(x_j−x), y₋−y = ε(x₋−x), |ε| ≤ 1. Then Σ_Jp_jσ_jv(x_j,y_j,1)+p₋v(x₋,y₋,σ₋) ≤ v(x,y,σ).*
*Proof.* Let x ≥ 0. Note p_j ≥ 1/N, p₋ ∈ [1/N,ρ], σ_j ≤ N, Σ_Jp_jσ_j ≤ 1, σ₋ < σ; D := σ−σ₋ ∈ (0,1], X := Σ_Jp_j|x_j|. c_N denotes constants that depend only on N. Let Δ = (left side)−(right side) = Δ_α+Δ_x (terms with α; the rest).
*α-terms.* Σ(all)p_jσ_j(y_j−y) = ε[Σ_Jp_j(σ_j−σ₋)x_j−Dx], since Σp_j(x_j−x) = 0 and Σ_Jp_j(σ_j−σ₋) = D. So its absolute value is ≤ Dx+NX. For the terms with 1/Q in a(σ) = σ−(c+bσ²)/Q use α(y_j) ≥ α(y)+α′(y)(y_j−y), Σ_Jp_jσ_j+p₋ ≥ 1+ω₀/N and b = cω₀/(4N). One gets
Δ_α ≤ A₀+(1/Q)[−(cω₀/(2N))α(y)+c|α′(y)|(NX+x)], A₀ = Σp_jσ_j(α(y_j)−α(y)), and A₀ ≤ |α′(y)|(Dx+NX)+½M₁Σp_jσ_j(x_j−x)², also A₀ ≤ (1+ϵ₁)Σp_jσ_j|x_j−x|.
*Case 1: X ≥ ηx.* As p₋|x₋−x| = |Σ_Jp_j(x_j−x)| ≤ X+x, Δ_α ≤ c_N(X+x) ≤ c_N(1+1/η)X. By convexity Ψ(x) ≤ Σ_Jp_jΨ(x_j)+p₋Ψ(x₋), and Ψ ≥ κ₁|·|, σ_j ≥ 1+ω₀; so Δ_x ≤ NG_\*X+G_\*(X+x)−ω₀κ₁X. Hence Δ ≤ X[c_N(1+G_\*)(1+1/η)−ω₀κ₁] ≤ 0 by the choice of κ₁ **(P4)**.
*Case 2: X < ηx, 1/Q ≤ x < x₀.* Then |x_j| ≤ Nηx (j ∈ J), t := p₋x₋/x ∈ [1−η,1+η], x ≤ x₋ ≤ 2Nx (η ≤ 1/N). Δ_α ≤ x[(1+ϵ₁)D+2Nη+c_NM₁x₀+c_N/Q]. In Δ_x: Σ_Jp_jσ_jρ(x_j)G(1) ≤ NG_\*ηx; p₋ρ(x₋)G(σ₋)−ρ(x)G(σ) ≤ x[G(σ₋)−G(σ)+ηG_\*+(r/2)G_\*]. For the Ψ-terms use σ_j ≥ 1, convexity of κ₁|·|, and (12) (Ψ₀ = Ψ₁ at x, x₋ ∈ [1/Q,3Nx₀], Ψ₀ ≥ Ψ₁ near 0): with ζ_j = |x_j|/x they are
≤ −θx[Σ_Jp_jζ_jlog ζ_j+t log(t/p₋)]−(θlog(Qx)+C₂−θ)(Σp_j|x_j|−x) ≤ −θxlog R+θx[3η+Nηlog(1/(Nη))],
since log(1/p₋) ≥ log R (**p₋ ≤ ρ: here the dyadic structure enters**), t log t ≥ −η, log R ≤ 1, Qx ≥ 1, C₂ ≥ θ. Altogether Δ ≤ x{(1+ϵ₁)D+G(σ−D)−G(σ)−θlog R+err} ≤ x(−μ+err) ≤ 0, where err → 0 as η, r, x₀, 1/Q → 0 (in this order the other constants are fixed) **(P3)**.
*Case 3: X < ηx, 0 < x < 1/Q.* Again |x_j| ≤ Nηx, x₋ ≤ 2Nx. By α′² ≤ 2M₁α, c_N|α′(y)|x ≤ (cω₀/(2NQ))α(y)+c_NM₁Qx²/(cω₀), so Δ_α ≤ c_NM₁(1+1/(cω₀))Qx². By (11) the ρ-terms are ≤ c_N(G_\*/r)Qx². The Ψ-terms are ≤ Ψ(x)−Σ_Jp_jΨ(x_j)−p₋Ψ(x₋) ≤ −Σ_Jp_j[Ψ₀(x_j)−Ψ₀(x)−Ψ₀′(x)(x_j−x)] ≤ −(1/N)·½C₂Q(1−Nη)²x² (all other terms of this Jensen gap are ≥ 0; [x_j,x] ⊂ (−1/Q,1/Q)). So Δ ≤ 0 if C₂ is large **(P5)**. If x = 0, Case 1 applies. ∎

### 4.5 End of the proof of Claim 8
Let B₁ = min{w,G̃}, G̃ = KF+Qm·v(f,1−λ,w/(Qm)). *One-step inequality for class d:* let V = (F,f,λ,w,1) be split into V_j with weights p_j ∈ 2^{−d}ℕ, min m_j = 1, λ_j−λ = ε(f_j−f). If B₁(V) = w it is trivial; so let B₁(V) = G̃(V), |f| < x₀. Let J = {j: w_j > (1+ω₀)Q}. For j ∉ J replace m_j by 1 (B₁ does not decrease, (i) of [A], §4.6) and then all these children by their mean V̄₋ (B₁ is concave on admissible segments for fixed m, (iii) there). If J = ∅ we are done. If j ∈ J, then m_j ≥ w_j/Q =: σ_j, and B₁(V_j) ≤ G̃(F_j,f_j,λ_j,w_j,σ_j) = KF_j+Qσ_jv(f_j,1−λ_j,1). With B₁(V̄₋) ≤ G̃(V̄₋), Lemma 11 gives Σp_jB₁(V_j) ≤ KF+Qv(f,1−λ,w/Q) = B₁(V). Steps (v), (vi) of [A], §4.6, now give C^{(d)}(Q) ≤ K = θQlog Q+C_θQ. With 4.2: **lim C^{(d)}(Q)/(Q log Q) = θ_d for every d ≥ 2.** ∎

## 3. Claim 7

U^{loc} is the infimum of all functions with (i)–(iii); it has these properties itself (a common lower bound is −s|x|). U^{(d)} is taken with |ε_J| ≤ 1. V^{loc}(z,w,m) := mU^{loc}(z,w/m); (ii) says that V^{loc} is nonincreasing in m.

### 3.1 Elementary facts
(a) *U^{loc} ≤ U^{(d)} ≤ U\*, and U^{(1)} ≤ U^{(d)}.* U^{(d)} has (i) (0.3) and (iii). (ii) is V(z,w,m′) ≥ V(z,w,m) for w/Q ≤ m′ ≤ m: take near-optimal data for (z,w,m), constant on the cubes of generation N, go down from I always to a child with the smallest mean of ω to a cube L of generation N (so all means on the path are ≤ w), and change ω on L to m′ on a tiny subcube E ⊂ L and to a constant ≥ ω_L on L∖E with the same integral; every cube J ⊃ L has ⟨ω⟩_J ≤ w ≤ Qm′, every J with E ⊊ J ⊂ L has a mean ≤ ω_L ≤ w; let |E| → 0. Dyadic trees are finite trees, so U^{(d)} ≤ U\*. V^{(d)} satisfies the inequality for splittings into two halves (2^{d−1} equal children each), so by 0.2 (class 1) V^{(1)} ≤ V^{(d)}.
(b) *U^{loc}(z,s) ≥ s−|x| if min(a,b) ≤ 0; U^{loc}(c,c,s) ≥ 0 for all c, s; symmetry in (a,b); U^{loc}(λz,s) is nonincreasing in λ > 0.* If a = b ≤ 0 then U^{loc}(a,a,s) ≥ sU^{loc}(a,a,1) ≥ s by (ii), (iii). If a ≤ 0 ≤ b (or a ≤ b ≤ 0), use (i) on the line a = const from (a,a,s′) to (a,T,1), where U^{loc} ≥ −(T−a)/2, T → ∞, s′ → s: this gives s−(b−a)/2. U^{loc}(c,c,s) ≥ sU^{loc}(c,c,1) ≥ 0. The function (z,s) ↦ U^{loc}(λz,s) is the least function for the terminal data 1_{y≥0}−λ|x|, which decrease in λ.
So {c: U^{loc}(c,c,Q) = 0} = [C^{loc}(Q),∞). For c ≥ C(Q) we have U^{(1)}(c,c,Q) ≤ 0 by the definition of C(Q), so **C^{loc}(Q) ≤ C(Q)**.
(c) *Chain.* Let 0 < u < 1, 0 < v < 1. Then U^{loc}(2Q(1−u),2Q(1−v),Q) ≥ Quv·v^{−κ(1−u)}. Proof: write g(v) for the left side and let 0 < π < 1, v ≤ π. The state (2Q(1−u),2Q,Q(1−κ(1−u))) is on the segment from (0,2Q,Q) to (2Q,2Q,1), so U^{loc} ≥ 0 there. By (i), at the point v and s_π := πQ+(1−π)Q(1−κ(1−u)) = Q(1−(1−π)κ(1−u)) we have U^{loc} ≥ πg(v/π). By (ii) g(v) ≥ (Q/s_π)πg(v/π) ≥ π(1+(1−π)κ(1−u))g(v/π). Take π = v^{1/n}; after n steps v/π^n = 1 and g(1) = U^{loc}(2Q(1−u),0,Q) ≥ Qu. So g(v) ≥ Quv(1+(1−v^{1/n})κ(1−u))^n, and n(1−v^{1/n}) → log(1/v).
(d) **C^{loc}(Q) > 2Q.** With u = ½, (c) gives g(Q,2Q(1−v₀)) ≥ ½Qv₀(1+E), 1+E := v₀^{−κ/2}. Steps 2–4 of Lemma 7 use only concavity in a and in b, symmetry, U(0,b,Q) ≥ Q−b/2 and U(b,b,Q) ≥ 0. So C^{loc}(Q) ≥ 2Q(1+ζ_p) for every v₀ ∈ (0,½], 0 < p < min(1,E), and ζ_p > 0. [In Step 4 use, for c < C′: U^{loc}(c,c,Q) > 0.]

### 3.2 *U^{loc}(a,b,Q) < U^{(d)}(a,b,Q) for all Q > 1, d ≥ 1, 0 < 4a < b ≤ 1*
D^{loc} := s−L−U^{loc}. By 3.1(a) it is enough to compare with d = 1 (signs ±1).
*Upper bound for D^{(1)}.* For d = 1, b₁ = 1, Step n = 1 in the proof of Lemma 1 gives D^{(1)}(a,1,Q) ≤ κa²/8 for 0 < a ≤ 1 (no error term). D^{(1)}(a,0,Q) = 0 and D^{(1)}(a,·,Q) is convex on [0,2], so D^{(1)}(a,b,Q) ≤ κa²b/8 for 0 ≤ b ≤ 1.
*Lower bound for D^{loc}.* For 0 ≤ α ≤ 1 let c_α = 1+κα/2, λ_α = 1−1/c_α, E(b) = ∫₀^bλ_αdα, χ_α = αλ_α−E(α) ≥ 0, and
G_α = L^{c_α}−(χ_α/4)min(a,2) for a ≥ 0, G_α = L for a ≤ 0; Λ_α = max{L, sup_{0≤α′≤α}G_{α′}}.
(1) Λ_α is convex on lines with AB ≤ 0: on {a > 0} each G_{α′} is convex by (L1) (−min(a,2) is convex); G_{α′} = L for a ≤ 0; so max(L,G_{α′}) is convex by (0.6), and suprema of convex functions are convex. Λ_α ≤ L^{c_α} ≤ c_α1_{a+b>0}+|x|.
(2) For 0 ≤ a,b ≤ 2 we have L^{c_{α′}}−L = (ab/4)λ_{α′}, so G_{α′}−L = (a/4)(λ_{α′}b−χ_{α′}). The α′-derivative of the bracket is λ′_{α′}(b−α′), λ′ > 0. So for 0 ≤ b ≤ 1, Λ_α(a,b)−L = (a/4)(λ_{α∧b}b−χ_{α∧b}); in particular Λ_α(a,b) = Λ_b(a,b) for α ≥ b, and Λ_b(a,b)−L = (a/4)E(b).
(3) F(z,s) := inf_{0≤α≤1}V_α, V_α := s−Λ_α(z)+(α/2)(1−s/Q), has (i) and (iii) as in Lemma 6. For (ii) note V_α/s = 1−α/(2Q)−(Λ_α(z)−α/2)/s is nondecreasing in s if Λ_α(z) ≥ α/2. By (L3) this holds for all α ≤ 1 if max(a,b) ≥ 1. If 0 ≤ a,b < 1, then by (2) V_α ≥ V_b for α ≥ b, so F = inf_{0≤α≤b}V_α, and for α ≤ b: Λ_α ≥ L ≥ b/2 ≥ α/2. If a ≤ 0 or b ≤ 0 then Λ_α = L (for b ≤ 0: L^c = L and χ ≥ 0), so F = V₀ and F/s = 1−L/s. So (ii) holds and U^{loc} ≤ F.
Hence for 0 < a ≤ 2, 0 < b ≤ 1: D^{loc}(a,b,Q) ≥ (a/4)E(b), and E(b) = ∫₀^b(κα/2)/(1+κα/2)dα ≥ (κb²/4)/(1+κb/2) ≥ κb²/6. So D^{loc} ≥ κab²/24 > κa²b/8·(b/(3a)) ≥ κa²b/8 ≥ D^{(1)}, because b > 4a > 3a. ∎ (The proof gives the inequality for 0 < 3a < b ≤ 1.)

### 3.3 lim_{Q→∞}C^{loc}(Q)/(Q log Q) = ½
*Upper bound.* Let ½ < θ < 1. In [A], §4, take ½ < θ′ < θ (instead of θ′ > 4/(8−e)); p is positive on (0,2θ′) ⊃ (0,1]. Drop (P2) and (C5). (C0)–(C4) and (i)–(iii) of §4.6 remain true (they do not use θ′ > 4/(8−e)). So B₁ = min{w,G̃} is, for fixed m, concave on admissible segments with w ≤ Qm, and nonincreasing in m; B₁ ≥ 0, B₁ = w for |1−λ| ≥ 1, B₁(F,f,1,w,m) ≤ KF, K = θQlog Q+C_θQ. Then F̃(x,y,w,m) := sup_{F≥|x|m}(B₁(F,x,1−y,w,m)−KF) is finite, and mŨ := F̃ (threshold ψ ≥ 1, cost K) has (i), (ii), (iii) after the change of variables x → Kx, y → K(y−1): concavity on segments is inherited by the supremum over F of a jointly concave function; the monotonicity in m also (the domain F ≥ |x|m shrinks when m grows); for w = m, y ≥ 1: F̃ ≥ m−K|x|m. At y = 0: F̃ ≤ 0. So U^{loc}(K−x,K+x,s) ≤ 0, C^{loc}(Q) ≤ K.
*Lower bound.* Let K = C^{loc}(Q), k = K/Q, and V(x,y,w,m) := mU^{loc}(z,w/m) at the point z with x-coordinate Kx and y-coordinate K(y−1) (threshold 1, cost K). By the upper bound k = O(log Q). V has the properties (V1)–(V6) of [A], §3.1, with (V1) for halves with equal m (concavity (i)): (V2) is 3.1(b) and V ≤ w−K|x|m [U^{loc} ≤ U^{(1)}], (V3) symmetry and homogeneity, (V4) is (ii), (V6) follows from (V1), (V2) as in [A] (only concavity in the directions dy = 0 and dy = dx is used). (V5): V(x,0,w,m) ≤ 0, because x ↦ U^{loc}(K−x,K+x,s) is even and concave (AB < 0), so it is ≤ U^{loc}(K,K,s) ≤ (s/Q)U^{loc}(K,K,Q) = 0. Hence Lemma 1(a), (b), (c), Lemma 2(a), Lemma 3(a), (c) and the averaging of §3.4 of [A] apply, and they give a concave G on (0,1) and θ ≤ liminf C^{loc}(Q)/(Q log Q) with (4) (but without (5)). By the proof of Lemma 4 of [A], (4) gives θ > 0 and positive concave functions N_± = e^{(G±σ)/θ}. If θ < 1, then N₊(θ−h) ≥ (1−h/θ)N₊(θ), so N₋(θ−h) ≥ (1+h/θ+O(h²))N₋(θ), the slope of N₋ to the right of θ is ≤ −N₋(θ)/θ, and 0 < N₋(σ) ≤ (2−σ/θ)N₋(θ) for θ ≤ σ < 1; σ → 1 gives θ ≥ ½. ∎
As C(Q)/(Q log Q) → 4/(8−e) > ½, C^{loc}(Q) < C(Q) for large Q.

### 3.4 Q → 1: lower bound for C^{loc}
Let δ₁ = κlog(1/κ) (this is δ with K_d replaced by 1). As in Lemma 9 put F_Q(u,ν) = δ₁^{−2}[U^{loc}(2Q(1−u),2Q(1+δ₁ν),Q)/Q+δ₁uν] and F₋ = liminf F_Q. The obstacle bounds use only (i) and 3.1(b). For ν < 0, v = δ₁|ν|, 3.1(c) gives U^{loc}/Q ≥ uv(1+κ(1−u)log(1/v)) = δ₁u|ν|(1+(1+o(1))δ₁(1−u)), so F₋(u,ν) ≥ u(1−u)|ν|. By Lemma 8, F₋ ≥ F\*, and as in Lemma 9(ii) C^{loc}(Q) ≥ 2Q(1+(1/12−o(1))δ₁²). So liminf_{Q→1+}(C^{loc}(Q)−2Q)/((Q−1)²log²(1/(Q−1))) ≥ 1/6. The upper bound is 2.9(iii).
