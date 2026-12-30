Curated by Paata Ivanisvili

# N027: infinitely many nested jumps, the exponents at the corner (C(Q),C(Q)), and why there is no closed system of chain type (constructor A)

**Status: 30 December 2026, version 2** (version 1 treated d = 1 only). Sections 1, 2 (every d ≥ 1) and Proposition 3.1 (d = 1): PROVED by hand. Not yet read by anybody else. The rest of Section 3 and Section 4: numerical, as marked.
Notation of the sheet: d ≥ 1, ϖ = 2^{−d}, |ε_J| ≤ 1, g(a,b) = U^{(d)}(a,b,Q), C = C^{(d)}(Q), κ = 1−1/Q, X_p(z) = max_{1≤s≤Q}[U^{(d)}(z,s)+p(Q−s)] = W_p(z)+pQ. *Admissible segment:* da·db ≤ 0 along it. "𝒜-concave" = concave on all admissible segments; H-line, V-line: horizontal, vertical line in the (a,b)-plane. (For d = 1 and multipliers ±1 read "H- or V-segment" for "admissible segment"; nothing else changes.) E(a,b) = Q−|a−b|/2, D(c) = g(c,c).

## 0. Results and facts used

**Theorem 1 (levels).** Let g_n be the value with at most n nested jumps (definition in Section 1), C_n the first zero of g_n(c,c), C_{−1} = 0. Then C₀ = 2Q, C_n ↑ C^{(d)}(Q), and for all n ≥ 0
 C_{n+1}−C_n > (κ²/486)(C_n−C_{n−1}); so **C_n < C_{n+1} < C^{(d)}(Q) and C^{(d)}(Q)−C_n > 2Q(κ²/486)^{n+1}.**
So for no Q > 1 and no d do boundedly many nested jumps give C^{(d)}(Q); an accuracy ε needs at least c(Q)·log(1/ε) of them. (For all dimensions together finitely many steps of the recursion for r give exact values.)

**Theorem 2 (corner).** For every Q > 1 and d ≥ 1 there are 1 < γ₁ ≤ γ₂ < 2 and c₁, c₂ > 0 with
 c₁(C−c)^{γ₂} ≤ U^{(d)}(c,c,Q) ≤ c₂(C−c)^{γ₁} for 0 ≤ c ≤ C = C^{(d)}(Q).
So the power 2 in Theorem "const" (a) of the sheet is not the best one, for any Q and d.

Facts used. (G1) g is continuous, symmetric, 𝒜-concave, g = E if min(a,b) ≤ 0, g(b,b) ≥ 0 for b > 0; D(c) > 0 for 0 ≤ c < C, D(c) = 0 for c ≥ C.
(G2) If z = ϖz₊+(1−ϖ)z₋, z₊−z₋ admissible, y = g(z₊) ≥ 0, then g(z) ≥ ϖy+(1−ϖ)X_{y/Q}(z₋). X_p is 𝒜-concave, X_p ≥ g, X_p(b,b) ≥ p(Q−1) for b > 0; so X_{y/Q} ≥ κy on the diagonal.
(G3) For every z the function t ↦ g(tz), t > 0, is convex: replace (φ,ψ) by (tφ,tψ); the set {ψ ≥ 0} does not change and the cost E|φ|ω gets the factor t; so g(tz) is a supremum of functions A′−tB′.
(G4) g is the least function with the properties in Proposition "rec" of the sheet.

## 1. Theorem 1

For an 𝒜-concave f with f = E for min(a,b) ≤ 0 let X_p[f], 0 ≤ p ≤ 1, be the least 𝒜-concave function that is ≥ f, equals E for min(a,b) ≤ 0 and is ≥ p(Q−1) at (b,b), b > 0. (It exists: f ≤ E, since the slope of f in a at a = 0 is ≤ ½ for b ≥ 0, and symmetrically; and E satisfies the conditions.) X_p[f] does not decrease in p and f; X₀[f] = f if f(b,b) ≥ 0 for b > 0.
**Definition.** 𝓕₀ is the set of the 𝒜-concave f with f = E for min(a,b) ≤ 0, f(b,b) ≥ 0 for b > 0; g₀ = min 𝓕₀. For n ≥ 1 let 𝓕_n be the set of all f ∈ 𝓕₀ with f ≥ g_{n−1} and
(1) f(z) ≥ ϖy+(1−ϖ)X_{y/Q}[f](z₋), y = g_{n−1}(z₊), whenever z = ϖz₊+(1−ϖ)z₋, z₊−z₋ is admissible and y ≥ 0;
g_n = min 𝓕_n. (The heavy child of a jump has one jump less, the light child has not: n counts how often the essential infimum of the weight increases along a branch.)

The minimum exists: g ∈ 𝓕_n by (G2), monotonicity, X_p[g] ≤ X_p and induction (g_{n−1} ≤ g); and the infimum of 𝓕_n is in 𝓕_n, because the right side of (1) does not decrease in f. So g_{n−1} ≤ g_n ≤ g. All g_n are symmetric. The limit g_∞ of g_n is ≤ g, and it has the properties in (G4) (for y = g_∞(z₊) > 0 pass to the limit in (1): the functions X_{y_n/Q}[g_n] increase to an 𝒜-concave function that is ≥ X_{y/Q}[g_∞]; for y = 0 use concavity). So g_n ↑ g.

**Lemma 1.0.** Let λ ≥ 0 be nondecreasing on (t,∞) and let λ(b)(b−t) be convex. Then F(a,b) = F(b,a) = −λ(b)(b−a), t ≤ a ≤ b, is concave on the admissible segments in [t,∞)².
*Proof.* On a V-line put τ = b−t, α = a−t ≤ τ, H(τ) = λ(b)(b−t); −F = H(1−α/τ), (−F)″ = H″(1−α/τ)+2α(τH′−H)/τ³ ≥ 0, since H/τ = λ does not decrease. On an admissible segment that is not horizontal, with a ≤ b, let a = a₀−s(b−b₀), s ≥ 0. Then b−a = (1+s)(b−a\*), a\* = (a₀+sb₀)/(1+s) ∈ [a₀,b₀]; so −F = (1+s)λ(b)(b−a\*) is convex by the first case. On H-lines F is affine for a ≤ b. If the segment crosses the diagonal, F = 0 is its maximum there, and F is concave on both sides. ∎

*g₀ = (2Q−a)(2Q−b)/(4Q) for a,b ∈ [0,2Q].* Let F be equal to this on [0,2Q]², F(a,b) = −(½−Q/b)(b−a) for 0 ≤ a ≤ b, b ≥ 2Q, symmetric, F = E for min(a,b) ≤ 0. F is 𝒜-concave (∂_a∂_bF ≥ 0 on the square; Lemma 1.0 with t = 0; at b = 2Q the gradient is continuous; at a = 0 ∂_bF is continuous and ∂_aF does not increase). So g₀ ≤ F. Concavity in a between (0,b) and (b,b), b ≥ 2Q, and then in b between (a,0) and (a,2Q) gives g₀ ≥ F.

**Lemma 1.1.** For every z and n the function t ↦ g_n(tz), t > 0, is convex.
*Proof.* Induction on n. Let t₁,t₂ > 0, λ₁+λ₂ = 1, λ_i > 0, λ₁t₁+λ₂t₂ = 1 and f(z) = Σλ_ig_n(t_iz). We show f ∈ 𝓕_n; then g_n ≤ f, which is the claim. f is 𝒜-concave with the right boundary values, f(b,b) ≥ 0, and f ≥ Σλ_ig_{n−1}(t_iz) ≥ g_{n−1}(z) by induction. Let z, z_±, y be as in (1), y_i = g_{n−1}(t_iz₊). By (1) if y_i ≥ 0, by concavity if y_i < 0: g_n(t_iz) ≥ ϖy_i+(1−ϖ)X_{y_i⁺/Q}[g_n](t_iz₋). Here Σλ_iy_i ≥ y by induction, and Y(z′) = Σλ_iX_{y_i⁺/Q}[g_n](t_iz′) is 𝒜-concave with the right boundary values, ≥ f, and ≥ Σλ_iy_i⁺(Q−1)/Q ≥ (y/Q)(Q−1) at (b,b). So Y ≥ X_{y/Q}[f], and f(z) ≥ ϖy+(1−ϖ)X_{y/Q}[f](z₋). For n = 0 only the first part is needed. ∎

So D_n(c) = g_n(c,c) is convex in c > 0, ≥ 0, and 0 for c ≥ C. Hence there is C_n ∈ (0,C] with D_n > 0 on (0,C_n), D_n = 0 on [C_n,∞); C₀ = 2Q, C_n ≤ C_{n+1}, and C_n → C because D_n(c) → D(c) > 0 for c < C.

**Lemma 1.2.** (a) g_n(a,b) ≤ 0 for 0 ≤ a ≤ b, b ≥ C_n. (b) For b > C_n the function g_n(·,b) is affine on [C_n,b].
*Proof.* (a) By continuity let b > C_n, a < b and suppose g_n(a,b) > 0. Take a′ ∈ (max(a,C_n),b) so close to b that g_n(a,a′) > 0. Then g_n(a′,a) > 0, and g_n(a′,b) > 0 by concavity between (a,b) and (b,b). So g_n(a′,a′) > 0 by concavity on {first variable = a′}; but a′ > C_n.
(b) Induction on n. Let f = g_n outside the square (C_n,∞)², f(a,b) = f(b,a) = −λ(b)(b−a), λ(b) = −g_n(C_n,b)/(b−C_n), for C_n < a ≤ b. As g_n(C_n,·) is concave, ≤ 0 on [C_n,∞) and 0 at C_n, Lemma 1.0 applies. f ≤ g_n by concavity in a. *f is 𝒜-concave:* inside the square by Lemma 1.0; at a point of an edge of the square f = g_n, and f ≤ g_n inside, so the one-sided derivative of f into the square is not larger than that of g_n. For n ≥ 1: f ≥ g_{n−1}, because g_{n−1}(·,b) is affine on [C_n,b] by induction, f(C_n,b) = g_n(C_n,b) ≥ g_{n−1}(C_n,b) and both vanish at (b,b). *(1) for f:* if z is not in the square, f(z) = g_n(z) and X_p[f] ≤ X_p[g_n]. If z is in the square, we claim y ≤ 0. The segment through z and z₊ is admissible, so one coordinate of z₊ is ≥ the same coordinate of z, hence > C_n ≥ C_{n−1}; if the other one is ≥ 0, y ≤ 0 by (a) for n−1; if it is negative, y < Q−C_n/2 ≤ 0. So y = 0, X₀[f] = f, and f(z) ≥ ϖf(z₊)+(1−ϖ)f(z₋) ≥ (1−ϖ)f(z₋), as f(z₊) ≥ g_{n−1}(z₊) = 0. Hence f ∈ 𝓕_n and g_n ≤ f. ∎

**Lemma 1.3 (comparison at the corner).** Let n ≥ 0, C_{n−1} < t < C_n, G(b) = g_n(t,b) for b ≥ t, and let b\* ∈ (t,C_n] with G(b\*) = 0. Let F be symmetric on Σ = [t,∞)² with, for t ≤ a ≤ b,
 F(a,b) = k(b\*−a)(b\*−b) if b ≤ b\*, F(a,b) = G(b)(b−a)/(b−t) if b ≥ b\*, k = −G′(b\*−)/(b\*−t).
Then g_n ≤ F on Σ.
*Proof.* G is concave and G(t) = D_n(t) > 0 = G(b\*); so k > 0 and G < 0 on (b\*,∞). *F is concave on admissible segments in Σ.* On [t,b\*]² ∂_a∂_bF = k > 0 and ∂²_aF = ∂²_bF = 0. Where max(a,b) ≥ b\*, F has the form in Lemma 1.0 with λ(b) = −G(b)/(b−t) for b ≥ b\* and λ = 0 for b < b\*; λ does not decrease, because G is concave and G(t) ≥ 0, and λ(b)(b−t) = max(0,−G(b)) is convex. On the line b = b\*, a < b\*, ∂_aF is 0 from both sides, and ∂_bF is −k(b\*−a) from below and G′(b\*+)(b\*−a)/(b\*−t) ≤ −k(b\*−a) from above. An admissible segment through (b\*,b\*) has F ≤ 0 on both sides near this point.
On the edge a = t F(t,b) = −G′(b\*−)(b\*−b) ≥ G(b) for b ≤ b\*, and F(t,b) = G(b) for b ≥ b\*.
Let f = min(g_n,F) on Σ, f = g_n elsewhere. *f is 𝒜-concave:* inside Σ it is a minimum of two concave functions; on the edges f = g_n, and f ≤ g_n inside, so the derivative of f into Σ is not larger than that of g_n. f has the right boundary values, and f(b,b) ≥ 0, as F(b,b) ≥ 0. *f ∈ 𝓕_n.* For n = 0 nothing else is needed. Let n ≥ 1. f ≥ g_{n−1}: let (a,b) ∈ Σ, a ≤ b. By Lemma 1.2(b) g_{n−1}(·,b) is affine on [C_{n−1},b] and 0 at a = b; f(·,b) is concave, f(C_{n−1},b) = g_n(C_{n−1},b) ≥ g_{n−1}(C_{n−1},b) (as C_{n−1} < t) and f(b,b) ≥ 0. (1) for f: as in Lemma 1.2, since a point z ∈ Σ has both coordinates > C_{n−1} ≥ 2Q. So g_n ≤ f. ∎

**Lemma 1.4 (the corner of g_n).** Let C_{n−1} < C_n. There is k_n > 0 such that, with u = C_n−a:
(a) g_n(a,C_n) = 0 for C_{n−1} < a < C_n;
(b) g_n(a,C_n−v) ≤ k_nuv for a, C_n−v ∈ (C_{n−1},C_n];
(c) g_n(a,C_n−v) ≥ k_nv(u−v) for C_{n−1} < a < C_n−v, v > 0;
(d) g_n(a,C_n+x) ≥ −k_nx(u+x) for x > 0, C_{n−1}+x ≤ a < C_n.
*Proof.* (a) By Lemma 1.2(a) g_n(t,C_n) ≤ 0. If g_n(t,C_n) < 0 for some t ∈ (C_{n−1},C_n), then G has a zero b\* ∈ (t,C_n), and Lemma 1.3 gives D_n(b) ≤ F(b,b) = 0 for b ∈ (b\*,C_n), a contradiction.
(b) For C_{n−1} < a < C_n let m(a) = −∂_bg_n(a,C_n−) = lim_{v↓0}g_n(a,C_n−v)/v; it is positive because D_n(a) > 0 = g_n(a,C_n). Lemma 1.3 with b\* = C_n gives g_n(a,C_n−v) ≤ k_t(C_n−a)v for a, C_n−v ∈ [t,C_n], k_t = m(t)/(C_n−t). So m(a)/(C_n−a) does not increase in a. On the other hand m ≥ 0 is concave on (C_{n−1},C_n), as a limit of the concave functions g_n(·,C_n−v)/v; so m(a)/(C_n−a) does not decrease in a. Hence m(a) = k_n(C_n−a) with a constant k_n, and (b) follows (t ↓ C_{n−1}).
(c), (d) Let a ∈ (C_{n−1},C_n), u = C_n−a and r(τ) = g_n(τa,τC_n), a convex function with r(1) = 0. The concave functions g_n(·,C_n−v)/v converge to m locally uniformly; so r(1−ε)/ε → C_nm(a) = C_nk_nu, r′(1−) = −C_nk_nu, and r(τ) ≥ −(τ−1)C_nk_nu for all τ > 0. For τ < 1 put v = (1−τ)C_n, a′ = τa, u′ = C_n−a′ = u+va/C_n ≤ u+v: g_n(a′,C_n−v) ≥ k_nuv ≥ k_nv(u′−v). For τ > 1 put x = (τ−1)C_n, a′ = τa, u′ = u−xa/C_n ≥ u−x: g_n(a′,C_n+x) ≥ −k_nux ≥ −k_nx(u′+x). The points a = a′C_n/(C_n−v), a = a′C_n/(C_n+x) are in (C_{n−1},C_n) under the conditions in (c), (d). ∎

*Proof of Theorem 1.* We show the inequality for n under the assumption C_{n−1} < C_n; this starts the induction at n = 0 (C_{−1} = 0 < C₀ = 2Q). Write C\* = C_n, k = k_n, ℓ = C_n−C_{n−1}, u = ℓ/3, a = C\*−u, α = C\*−2u. Let μ = 4κ/9, η = μ/4, τ = μ²/32 and
 v₊ = ηu, t = τu, x = (t+ϖv₊)/(1−ϖ) ≤ (2τ+η)u ≤ 0.13u.
Then (a,C\*+t) = ϖ(a,C\*−v₊)+(1−ϖ)(a,C\*+x). By Lemma 1.4(c) y := g_n(a,C\*−v₊) ≥ kv₊(u−v₊) > 0. By (1) for g_{n+1}, and since X_{y/Q}[g_{n+1}](·,C\*+x) is concave, ≥ g_n at α and ≥ κy at the diagonal,
 g_{n+1}(a,C\*+t) ≥ ϖy+(1−ϖ)[πκy+(1−π)g_n(α,C\*+x)], π = (a−α)/(C\*+x−α) = u/(2u+x) ≥ 4/9.
As α−C_{n−1} = u ≥ x, Lemma 1.4(d) gives g_n(α,C\*+x) ≥ −kx(2u+x), and (1−π)(2u+x) = u+x, (1−ϖ)x = t+ϖv₊. So, with κπ ≥ μ,
 g_{n+1}(a,C\*+t) ≥ k[(ϖ+(1−ϖ)κπ)v₊(u−v₊)−(t+ϖv₊)(u+x)] ≥ ku²[(1−ϖ)μ(η−η²)−ϖη²−τ−(τ+ϖη)²/(1−ϖ)].
Divided by μ² the bracket is ≥ (1−ϖ)/4−(1−ϖ)μ/16−ϖ/16−1/32−(μ/32+ϖ/4)²/(1−ϖ); since μ ≤ 4/9 and ϖ ≤ ½ this is ≥ 0.125−0.0139−0.0313−0.0313−0.0386 > 0 (each term is worst for ϖ = ½, except (1−ϖ)(¼−μ/16), which is smallest there). By Lemma 1.2(a) for n+1, C_{n+1} > C\*+t = C_n+μ²u/32 = C_n+κ²ℓ/486. ∎

*Remarks.* (1) **g(a,C) < 0 for all 0 ≤ a < C.** For if g(a₀,C) = 0, then g(·,C) = 0 on [a₀,C], and for a ∈ (a₀,C) (G2) with the light child at (a,C) gives g(a,C−ϖv) ≥ (ϖ+(1−ϖ)κπ)g(a,C−v), π = (a−a₀)/(C−a₀) > 0, if g(a,C−v) > 0; so g(a,C−v)/v is unbounded as v → 0, but g(a,·) is concave on ℝ and g(a,C) = 0.
(2) By the proof of Proposition "rec", level by level, g_n should be the value for weights whose essential infimum increases at most n times along every branch. This interpretation is not used and was not checked in detail.

## 2. Theorem 2


**2.1 Notation, and what happens for b > C.** By Lemma 1.2 (n → ∞): g(a,b) ≤ 0 for 0 ≤ a ≤ b, b ≥ C, and for x > 0 the function g(·,C+x) is affine on [C,C+x], with the value 0 at a = C+x. Put
 l(x) = −g(C,C+x)/x, Y(x) = (1+x/C)l(x), N(x) = Y(x)/x (x > 0).
(2) g(a,C+x) ≤ −l(x)(C+x−a) for all a ≤ C+x, with equality for C ≤ a ≤ C+x (concavity in a).
l does not decrease, since g(C,C+x) is concave in x and 0 at x = 0. For b = C+x multiply φ, ψ by C/b: the cost is ≥ |a−b|/2, so 0 ≥ g((C/b)(C,b)) ≥ g(C,b)+(1−C/b)·(b−C)/2 by 1.2(a); hence l(x) ≥ x/(2(C+x)) and Y > 0.
*Y is concave.* Let x₁ > 0, 0 < ϵ < x₁/(C+x₁). For x ≥ x₁ the points ((1−ϵ)(C+x),C+x) lie on one ray, (1−ϵ)(C+x) ≥ C, and by (2) g = −l(x)ϵ(C+x) = −ϵC·Y(x) there. By (G3) this is convex in x. As Y > 0 is concave on (0,∞), it does not decrease, and N does not increase; so Y(tx) ≤ tY(x) for t ≥ 1.

**Lemma 2.1.** (a) Let 0 ≤ u < C, x ≥ 0, u+x > 0, x₁ = C(u+x)/(C−u). Then g(C−u,C+x) ≥ −(u+x)[2Y(x₁)−Y(2x₁−x)] ≥ −(u+x)Y(x₁).
(b) Let 0 < u < C, ψ(u) = −g(C−u,C) ≥ 0, x ≥ uC/(C−u), j ≥ 1. Then Y(jx) ≤ jY(x)−(j−1)ψ(u)/u.
(c) g(a,b) ≤ D(a) for 0 < a ≤ b, and D does not increase.
(d) For 0 < u < C there is a number p(u) with uY(x) ≤ ψ(u)+xp(u) for all x > 0 and D(C−u−v) ≥ vp(u)−ψ(u) for 0 < v ≤ C−u.
(e) Let q(u) = −∂_bg(C−u,b)|_{b=C−}. Then g(C−u,C−v) ≤ −ψ(u)+q(u)v for all real v, q(u) ≤ [−ψ(u)−g(C−u,C+x)]/x for x > 0, ψ(u) ≤ uq(u), and for u ≤ C/3: q(u) ≤ 2Y(3u), D(C−u) ≤ 6uY(u).
*Proof.* (a) Let z = (C−u,C+x), τ₁ = (C+x₁)/(C+x), τ₂ = 2τ₁−1. The first coordinate of τ₁z is C, the second C+x₁; the second coordinate of τ₂z is C+2x₁−x, the first is ≥ C. The difference of the coordinates of τz is τ(u+x). So by (2) g(τ₁z) = −(u+x)·C/(C+x)·Y(x₁), g(τ₂z) = −(u+x)·C/(C+x)·Y(2x₁−x), and g(z) ≥ 2g(τ₁z)−g(τ₂z) by (G3). The bracket is ≥ 0 and ≤ Y(x₁), because x ≤ x₁ and Y does not decrease.
(b) Let r(τ) = g(τ(C−u),τC). For τ = 1+x/C, x ≥ uC/(C−u), the first coordinate is ≥ C and r(τ) = −l(x)τu = −uY(x). Use convexity at 1+x/C = (1−1/j)·1+(1/j)(1+jx/C).
(c) D is convex, ≥ 0, and 0 for large c. Let s(a,h) = [g(a,a+h)−D(a)]/h, h > 0. Concavity in the first variable at (a+h,a+h) between (a,a+h) and (a+2h,a+h) gives D(a+h) ≥ ½[D(a)+hs(a,h)+D(a+h)+hs(a+h,h)]; so s(a,h)+s(a+h,h) ≤ (D(a+h)−D(a))/h ≤ 0. For 0 < h < h′ s(a+h,h) ≥ s(a+h,h′) → s(a,h′) as h → 0. So s(a,0+)+s(a,h′) ≤ 0, and h′ → 0 gives s(a,0+) ≤ 0. Now use concavity in b.
(d) p(u) = −r′(1+)/C with r from (b). Then r(τ) ≥ −ψ(u)−(τ−1)Cp(u) for all τ > 0. For τ = 1+x/C (2) gives r(τ) ≤ −l(x)τu = −uY(x). For τ = 1−v/C the point is (C−u′,C−v), u′ = u+v(C−u)/C ≤ u+v; by (c) g ≤ D(C−max(u′,v)) ≤ D(C−u−v) there.
(e) The first two statements are concavity in b; 0 ≤ D(C−u) ≤ −ψ(u)+uq(u); for the last use x = u, (a) with x₁ = 2uC/(C−u) ≤ 3u, and Y(3u) ≤ 3Y(u). ∎

**Lemma 2.2 (barrier; the argument of Theorem "const" (a)).** Let c₁, δ, S > 0 and g(a,b) ≤ δ−S|a−b| for all (a,b) with max(a,b) ≥ c₁. Then C ≤ c₁+Cδ/(2ϖQS).
*Proof.* Let A = δ/(ϖQ), ν = 2S/A, e = (c₁,c₁), L(z) = A·g(ν(z−e)), Σ = [c₁,∞)², |z| = |a−b|. Where min(a,b) ≤ c₁, L = δ/ϖ−S|z|, and δ/ϖ ≥ 2δ. Let f = min(g,L) on Σ, f = g elsewhere. On the edges of Σ L ≥ g, so f is 𝒜-concave (as in Lemma 1.3); it has the right boundary values and f(b,b) ≥ 0. For p ∈ [0,1] and h = f or g: X_p[h] ≤ h+p(Q−1), because the minimum of both sides satisfies the conditions that define X_p[h]. Let z = ϖz₊+(1−ϖ)z₋, z₊−z₋ admissible, y = f(z₊) ≥ 0. We show f(z) ≥ ϖy+(1−ϖ)X_{y/Q}[f](z₋); by (G4) then g ≤ f. The inequality with g(z) on the left is clear from (G2) and monotonicity. Let z ∈ Σ. As the segment is admissible, z₊ and z₋ have a coordinate ≥ c₁; so y ≤ g(z₊) ≤ δ−S|z₊|. We show L(z) ≥ ϖy+(1−ϖ)X_{y/Q}[f](z₋).
(i) z₊,z₋ ∈ Σ. Let W(z′) = A·X_{y/(AQ)}[g](ν(z′−e)), y/(AQ) = ϖy/δ ≤ ϖ. W is 𝒜-concave, W ≥ L, W(b,b) ≥ κy for b > c₁, and W = δ/ϖ−S|z| where min(a,b) ≤ c₁. On the edges of Σ X_{y/Q}[f] ≤ g+κy ≤ 2δ−S|z| ≤ W. So min(X_{y/Q}[f],W) on Σ, continued by X_{y/Q}[f], satisfies the conditions that define X_{y/Q}[f]; hence X_{y/Q}[f] ≤ W on Σ. As y ≤ L(z₊), (G2) for g, scaled, gives L(z) ≥ ϖL(z₊)+(1−ϖ)A·X_{L(z₊)/(AQ)}[g](ν(z₋−e)) ≥ ϖy+(1−ϖ)W(z₋).
(ii) z₊ ∉ Σ: y ≤ L(z₊)−(1/ϖ−1)δ and X_{y/Q}[f](z₋) ≤ f(z₋)+κy ≤ L(z₋)+δ (for z₋ ∉ Σ because f = g ≤ L there); use concavity of L.
(iii) z₊ ∈ Σ, z₋ ∉ Σ: y ≤ L(z₊), X_{y/Q}[f](z₋) ≤ g(z₋)+κy ≤ 2δ−S|z₋| ≤ L(z₋); use concavity of L.
So g ≤ L on Σ, and D(c) ≤ A·D(ν(c−c₁)) = 0 for c ≥ c₁+C/ν = c₁+Cδ/(2ϖQS). ∎

**Lemma 2.3 (nondegeneracy).** There are K ≥ 1, u₀ > 0, depending on Q, with D(C−Ku) ≥ uY(u) for 0 < u ≤ u₀.
*Proof.* Let J′ = 5C/(ϖQ), J = 6J′, and suppose D(C−Ku) < uY(u), Ku < C/3. Put Y₁ = Y(u), ε₁ = 2(J+1)/K, ε₂ = J(2u/C+ε₁), ε₃ = 2(ε₁+ε₂); if K is large and then u small, ε₃ ≤ ϖQ/(4C) ≤ 1/16.
*Step 1: ψ(s) ≥ (1−ε₁)sY(s) for u ≤ s ≤ Ju.* By 2.1(d) with v = Ku/2, p(s) ≤ (2/(Ku))(uY₁+ψ(s)), and with x = s: sY(s) ≤ ψ(s)+sp(s) ≤ ψ(s)(1+2J/K)+(2/K)sY(s).
*Step 2: Y₁ ≤ Y ≤ (1+ε₂)Y₁ on [u,Ju].* Use 2.1(b) with x = uC/(C−u) ≤ u(1+2u/C), j = J, and Step 1 for s = u: Y(Ju) ≤ J(1+2u/C)Y₁−(J−1)(1−ε₁)Y₁ ≤ (1+ε₂)Y₁.
*Step 3.* Let U = J′u, u ≤ s ≤ 2U, a = C−s. By 2.1(e) and (a) with x = s (then x₁ ≤ 3s ≤ Ju) q(s) ≤ −ψ(s)/s+2Y(Ju) ≤ (1+ε₁+2ε₂)Y₁. So for 0 ≤ v ≤ s
(3) g(C−s,C−v) ≤ −ψ(s)+q(s)v ≤ −Y₁(s−v)+ε₃sY₁; and g(C−s,C+x) ≤ −ψ(s)−q(s)x ≤ −ψ(s)(1+x/s) ≤ −(1−ε₁)Y₁(s+x) for x ≥ 0.
*Step 4: g(a,b) ≤ δ−½Y₁|a−b| if max(a,b) ≥ c₁ := C−U, with δ = Y₁(2ε₃U+2u).* Let a ≤ b, b ≥ c₁.
b ≥ C+u: by (2) and since l does not decrease, g ≤ −l(u)(b−a) ≤ −½Y₁(b−a).
C ≤ b ≤ C+u: for a ≥ C−u g ≤ 0 and b−a ≤ 2u; for C−U ≤ a ≤ C−u use (3); for a < C−U the slope of g(·,b) is not smaller than its mean slope between C−U and b, which is ≥ (1−ε₁)Y₁ by (3) and g(b,b) = 0; so g(a,b) ≤ −(1−ε₁)Y₁(b−a).
c₁ ≤ b ≤ C: for a > C−u g ≤ D(C−u) ≤ D(C−Ku) < uY₁ and b−a ≤ u; for C−2U ≤ a ≤ C−u use (3); for a < a₂ := C−2U the mean slope of g(·,b) between a₂ and b is ≥ Y₁−2ε₃UY₁/(b−a₂) ≥ (1−2ε₃)Y₁, because g(b,b) ≥ 0 and b−a₂ ≥ U; so g(a,b) ≤ −(1−2ε₃)Y₁(b−a)+2ε₃UY₁.
By Lemma 2.2 with S = ½Y₁: U ≤ (C/(ϖQ))(2ε₃U+2u) ≤ ½U+2Cu/(ϖQ), that is J′ ≤ 4C/(ϖQ), a contradiction. ∎

**Lemma 2.4.** There are ε′ > 0, u₁ > 0 with Y(u/(4K)) ≤ (1−ε′)Y(u) for 0 < u ≤ u₁. So Y(u) ≤ const·u^τ, τ = log(1/(1−ε′))/log(4K) > 0.
*Proof.* Let ε′ = 1/(40K), suppose Y(x) > (1−ε′)Y₁ for x = u/(4K), Y₁ = Y(u), and let s = u/4, a = C−s, ε = ε′+x/C. By (2) g(a,C+x) ≤ −(1−ε)Y₁(s+x). By 2.1(a) g(a,C+x+s) ≥ −(2s+x)Y(x₁), x₁ = C(2s+x)/(C−s) ≤ u; so the slope of −g(a,·) on [C−,C+x] is at most [(2s+x)Y₁−(1−ε)Y₁(s+x)]/s ≤ (1+2ε)Y₁. Hence q(s) ≤ (1+2ε)Y₁ and −ψ(s) = g(a,C) ≤ −(1−ε)Y₁(s+x)+x(1+2ε)Y₁, so ψ(s) ≥ Y₁(s−ε(s+3x)) ≥ (1−4ε)sY₁, and D(C−s) ≤ −ψ(s)+sq(s) ≤ 6εsY₁. By Lemma 2.3 D(C−s) ≥ (s/K)Y(s/K) ≥ (1−ε′)sY₁/K (s/K = x). So 6ε ≥ (1−ε′)/K, which is false for small u. ∎

**Lemma 2.5.** There are ε > 0, u₂ > 0 with N(w/6) ≥ (1+ε)N(w) for 0 < w ≤ u₂. So N(u) ≥ const·u^{−δ₁}, δ₁ = log(1+ε)/log 6 > 0.
*Proof.* Suppose N(w/6) < (1+ε)N₁, N₁ = N(w); then N₁ ≤ N ≤ (1+ε)N₁ on [w/6,w]. Let u = w/12, a = C−u, α = C−4u, x = ε₄u with ε₄ ≤ 1. By 2.1(a) for α, x₁ = C(4u+x)/(C−4u) ∈ [4u,6u) and 2x₁−x < w (w small), so
g(α,C+x) ≥ −(4u+x)[2x₁(1+ε)N₁−(2x₁−x)N₁] ≥ −N₁(4u+x)(x+12εu).
By 2.1(e) g(a,C−v) ≤ q(u)v ≤ 2Y(3u)v ≤ 12N₁uv for v ≥ 0. By Lemma 2.3 D(a) ≥ (u/K)²N(u/K) ≥ N₁u²/K².
Let v₀ = u, v_{j+1} = ϖv_j−(1−ϖ)x, so v_j+x = ϖ^j(u+x), and y_j = g(a,C−v_j), y₀ = D(a). If y_j ≥ 0, (G2) with z₊ = (a,C−v_j), z₋ = (a,C+x) and the light child split between (α,C+x) and the diagonal (probability π = 3u/(4u+x) ≥ ½, 1−π = (u+x)/(4u+x)) gives
y_{j+1} ≥ (ϖ+(1−ϖ)κπ)y_j−(1−ϖ)N₁(u+x)(x+12εu) ≥ ϱy_j−2N₁u²e, ϱ = ϖ+(1−ϖ)κ/2 < ¾, e = ε₄+12ε.
So y_j ≥ N₁u²(ϱ^jK^{−2}−8e) as long as this was positive before. Choose k with (ϱ/ϖ)^kK^{−2} ≥ 26 (ϱ/ϖ ≥ 1+κ/2), then ε₄, ε so small that ε₄ < ϖ^k/2 (then v_k > 0) and 8e ≤ ϖ^k (then ϱ^jK^{−2} > 8e for j ≤ k). As y_k ≤ 12N₁uv_k ≤ 24ϖ^kN₁u², we get (ϱ/ϖ)^kK^{−2} ≤ 24+8eϖ^{−k} ≤ 25, a contradiction. ∎

*Proof of Theorem 2.* For small u: D(C−u) ≤ 6uY(u) ≤ const·u^{1+τ} by 2.1(e) and 2.4; D(C−u) ≥ (u/K)²N(u/K) ≥ const·u^{2−δ₁} by 2.3 and 2.5. For the other c change the constants. ∎

**Corollaries.** (1) U(c,c,Q)/(C−c)² → ∞ as c ↑ C. (2) Let d = 1 and let φ be the function of Theorem "char". Since D ≤ φ² and φ is concave with φ(C) = 0, |φ′(a)| ≥ φ(a)/(C−a) ≥ const·(C−a)^{−δ₁/2} → ∞ as a ↑ C; so φ is not affine near C, its derivative is unbounded, and points of supp φ″ accumulate at C. (3) In Theorem "const" (b) C(Q)−C_K = O(K^{−1/γ₂}) instead of O(K^{−1/2}).

## 3. What the function φ of Theorem "char" is; what a closed system would have to contain

**Proposition 3.1 (PROVED).** Let d = 1, let φ be the function in 𝒯(C(Q)), u = C−a, ψ(u) = −U(C−u,C,Q). Then ψ(u) = uσ−φ² (σ = ∫_a^Cφ′²) for all 0 < u ≤ C, and
 φ(C−u) = u·[√Q/C + ∫_u^C (1/s)·√((ψ(s)/s)′) ds].
So φ is an explicit transform of the trace of U(·,·,Q) on the line b = C(Q), and carries no other information.
*Proof.* (i) with b = C gives −ψ ≤ φ²−uσ. Conversely let L_a(b) = φ(a)²−(b−a)σ(a). If a ∈ supp φ″, 0 < a < C, there is β ∈ [a,C] with g(a,β) = L_a(β), and by the proof of Theorem "char" there is b > C with g(a,b) ≥ L_a(b) (b = a+φ/|φ′(a+)| > C, as φ is not affine near C); concavity in b gives g(a,C) ≥ L_a(C). On an interval where φ is affine a ↦ L_a(C) is affine, and g(·,C) is concave; the end points are in supp φ″ or a = 0, where g(0,C) = Q−C/2 = L₀(C). So −ψ ≥ φ²−uσ everywhere. With m(u) = φ(C−u)/u and ϱ = |φ′(C−u)|: (ψ/u)′ = (σ−φ²/u)′ = (ϱ−m)², m′ = (ϱ−m)/u ≤ 0, m(C) = √Q/C. ∎
*Remark (NUMERICAL).* The function φ in the certificates of Theorem "cert" (c) and in Conjecture F1\* is another one: its last contacts are at β(a) > C, and uσ−φ² is 1 to 3 % smaller than ψ for Q = 2. Both have the three normalizations and the same c.

**3.2 Chain-type systems are not exact (NUMERICAL; the computation in (b) is exact).** The all-dimensions equation comes from strategies that never increase min(a,b), except to end on the diagonal with s = 1. The analogue for d = 1 is a march: a upwards from 0; on each V-line p downwards from 1; X_p(a,·) = concave majorant in b of the known values (b < a), of p(Q−1) at b = a, of the chords from (α,b), α < a, to (b,b) with the end value p(Q−1), and of the V-jumps with q > p. This is a closed causal system (one pass, no iteration), and it gives lower bounds.
(a) On lattices (`code_A/full.cpp`) the true X_p is larger: for Q = 2 by 8.8·10⁻⁴ for p = 0 near (1.56,1.64) and by 3.4·10⁻³ for p = ½ near (1.60,1.84), independent of the mesh; for Q = 1.2 by 1.7·10⁻⁴ and 8.8·10⁻⁴. With the true values X_p(b,b) at the end of the chords a difference of 4·10⁻⁴ remains (Q = 2, p = ½, near (0.96,2.32)). For b ≥ 2Q the difference is only the mesh error.
(b) In the first-order problem for Q → 1 (g = Q[uv+κΦ+…], a = 2Q(1−u), b = 2Q(1−v); Φ least with: 0 on the boundary of [0,1]², concave in u and in v, Φ(u,v) ≥ ½Φ(u,2v)+uv(1−u), and symmetric) the march gives Φ = ½u(1−u)−(v−½)T(u), T(u) = −(u−½)log(2u−1), for ½ ≤ v ≤ u, u ≥ u\*, where u\* = 0.6035… solves T = (1−u)². There the contact at v = ½ is lost, and just below u\* the march has ∂²_uΦ(u,½) = −1+(T′+2(1−u))²/(4(1−u)) = +0.085: it is not concave in u. The true Φ uses horizontal moves from (u,½) to (½,½) and has bilinear squares near the diagonal; by u → u/2 this repeats at all dyadic scales. Lattice values without mesh error: true minus march 1.1·10⁻⁴ at (0.456,0.425), value 0.139.
So a closed system would have to contain the free boundaries of these patches as well, for every p. I do not see one.

**3.3 On Conjecture F1\*.** (a) L_a(b)−F_φ(a,b) = (b−a)∫_{A(b)}^a(|φ′(t)|−φ(t)/(b−t))²dt for b ≥ B(a) (differentiate σ(t)−φ(t)²/(b−t)). (b) If g = L_a on [β,B(a)] and β < B(a), then L_a(β) ≤ 0: otherwise the jump with the heavy child β and the light child in (β,B(a)) gives more than L_a. (c) NUMERICAL (`code_A/selfjump.cpp`): F_φ dominates its own jumps in zone a for Q = 1.05; for Q = 1.5, 2 it does not (by 7·10⁻⁴, 3.7·10⁻³ at b = B(a)). So for Q near 1 zone a needs only φ, for larger Q one needs a bound of g at the heavy child. F1\* is still open.

## 4. Numbers (NUMERICAL)

C_n for Q = 2 (`code_A/levels.cpp`, extrapolated): 4, 4.081, 4.173, 4.263, 4.327, 4.383, 4.423, 4.456 for n = 0,…,7; C(2)−C_n decreases by the factor 0.78 from n = 2 on. The statements of Lemma 1.4 hold within the mesh error (Q = 8, 40; g_n/(k_nuv) between 0.94 and 1 on the corner square, g_n(a,C_n) ≈ 0).
Local exponents of φ² from the certified nodes for C−a ∈ [C/256,C/32], [C/32,C/8], [C/8,C/2]:

| Q | 1.1 | 1.2 | 1.5 | 2 | 3 | 4 |
|---|---|---|---|---|---|---|
| exponent | 1.89, 1.85, 1.84 | 1.79, 1.77, 1.76 | 1.63, 1.64, 1.62 | 1.50, 1.53, 1.51 | 1.41, 1.43, 1.40 | 1.35, 1.38, 1.35 |

If φ(a) = Λ(C−a)^θ near C, the equations σ′ = −φ′², B = a+φ/|φ′| give B(a)−C = ((1−θ)/θ)(C−a); at C−a = C/64 the nodes give 0.23, 0.32, 0.40, 0.50 for Q = 1.5, 2, 3, 4, and the formula 0.23, 0.33, 0.42, 0.48. So the picture near (C,C) is self-similar with an exponent 2θ = γ(Q) that is not 2 (the remark "vanishes about quadratically" in NUMERICS.md is not correct). Not proved: that the exponent exists, and an equation for it.
