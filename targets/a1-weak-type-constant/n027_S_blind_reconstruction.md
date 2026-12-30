Curated by Paata Ivanisvili

# Blind reconstruction N027 (statements S, S2): the approximants C_n, the size of g near the vertex

Started: 30 December 2026, 03:16 PT. Finished: 30 December 2026, 04:27 PT. Level 1. Input: `blind_inputs/n027_S_blind_statements.md` (md5 ef4162adea2e923cbc02b60703667303), `blind_inputs/n027_S2_blind_statements.md` (md5 1c7a29eb6bff8bd4bf42a2e86fe8b72b), `briefs/CHECK_BRIEF.md`. No other file on this problem was opened.

| statement | d = 1 | every d | level | where |
|---|---|---|---|---|
| 1 | PROVED (also with κ²/66) | PROVED (also with κ²/66) | 1 | Sections 1–3 |
| 3 | PROVED | PROVED | 1 | Section 4 |
| 2 | PROVED | PROVED | 1 | Sections 1–3 |
| 4 | PROVED | PROVED (not claimed; φ exists and is unique for every d) | 1 | Section 5 |

## 0. Conventions

All proofs are written for both versions at the same time. A *triple* is (z,z₊,z₋) with z = ϖz₊+(1−ϖ)z₋, where in version 1 (d = 1, ϖ = ½) z₊−z₋ is horizontal or vertical, and in version 2 (every d ≥ 1, ϖ = 2^{−d}) z₊−z₋ = (α,β) with αβ ≤ 0. We use only: horizontal and vertical z₊−z₋ are allowed in both versions; the maps z ↦ λz (λ > 0), z ↦ z+(t,t), (a,b) ↦ (b,a) send triples to triples; and
**(T)** in a triple at least one coordinate of z₊ is ≥ the same coordinate of z.
*HV-concave* means concave in a and in b. N = {min(a,b) ≤ 0}, O = {a,b > 0}, Δ⁺ = {(b,b): b > 0}, E = Q−|a−b|/2. For a function G we write D_G(b) = G(b,b).
**(0.1)** If f is HV-concave and f = E on N, then f ≤ E ≤ Q (for 0 < a ≤ b the concave function f(·,b) has slope ½ on (−∞,0]). Such an f is locally bounded (its minimum on a rectangle is at a corner), hence locally Lipschitz.

*The hull.* For h ≤ E, h = E on N, h ≥ 0 on Δ⁺ and p ≤ 1 let X_p[h] be the least HV-concave function that is ≥ h, equal to E on N and ≥ p(Q−1) on Δ⁺ (E is such a function). For p ≤ 0 this is X₀[h]. It is obtained by iteration: h⁰ = h off Δ⁺, h⁰ = max(h,p(Q−1)) on Δ⁺, h^{j+1}(z) = sup{αh^j(z₁)+(1−α)h^j(z₂)} over all z = αz₁+(1−α)z₂, z₁−z₂ horizontal or vertical; h^j ≤ E, and X_p[h] = sup_jh^j. X_p[h] is nondecreasing in p and h.
**(0.2)** If h_j ↑ h and p_j ↑ p, then X_{p_j}[h_j] ↑ X_p[h] (the limit is HV-concave, ≥ h, = E on N, ≥ p(Q−1) on Δ⁺).

## 1. The hidden convexity along rays

A finite function h on ℝ² is *ray-convex* if λ ↦ h(λz) is convex on (0,∞) for every z. E is ray-convex; suprema of ray-convex functions are ray-convex.

**Lemma 1.1.** If h is as above and ray-convex, then (p,λ) ↦ X_p[h](λz) is convex on (−∞,1]×(0,∞) for every z.
*Proof.* This is true for h⁰: h⁰(λz) = h(λz), or max(h(λz),p(Q−1)) if z ∈ Δ⁺. If it is true for h^j, then for h^{j+1}: the decompositions of λz are λ times those of z, so h^{j+1}(λz) is a supremum of functions αh^j(λz₁)+(1−α)h^j(λz₂), jointly convex in (p,λ). Take the supremum over j. ∎

**Lemma 1.2.** Let f be HV-concave and ray-convex, f = E on N. Then f is concave on every segment with direction (α,β), αβ ≤ 0, and in O, in the sense of distributions,
  f_ab ≥ 0, a²f_aa+2ab f_ab+b²f_bb ≥ 0. (1.1)
*Proof.* Let f_ε(a,b) = ∬f(λ₁a,λ₂b)ρ_ε(λ₁)ρ_ε(λ₂)dλ₁dλ₂ with a smooth probability density ρ_ε on (1−ε,1+ε). It is smooth in O, HV-concave and ray-convex, and f_ε → f locally uniformly. For f_ε the second inequality in (1.1) is the convexity along rays; the first one follows, because f_aa, f_bb ≤ 0. So α²f_aa+2αβf_ab+β²f_bb ≤ 0 for αβ ≤ 0. Let ε → 0: (1.1) holds, and f is concave on the segments of these directions in the closed quadrant Ō. A line L with direction (1,−m), 0 < m < ∞, that meets O enters it at a point (0,b₀) and leaves it at (a₀,0). Before (0,b₀) and after (a₀,0) f = E is affine on L with the slopes ±(1+m)/2, and in between f ≤ E is concave, with equality at the two points, where E has the same slopes ±(1+m)/2 from inside. So f is concave on L. If L does not meet O, f = E on L. ∎

**Lemma 1.3.** (a) g₀ is the least HV-concave function with g₀ = E on N, g₀ ≥ 0 on Δ⁺. For n ≥ 1 g_n is the least HV-concave function f with f = E on N, f ≥ g_{n−1}, and
  (J) f(z) ≥ ϖy+(1−ϖ)X_{y/Q}[f](z₋), y = g_{n−1}(z₊), for all triples with y > 0,
with the HV-hull X. (So in version 2 concavity on horizontal and vertical lines is enough, and y = 0 can be omitted.) (b) All g_n and g are ray-convex; they are concave on all segments with αβ ≤ 0, and (1.1) holds. (c) g₀ ≤ g₁ ≤ …, g_n → g.
*Proof.* Let h₀ = E on N and h₀(a,b) = h₀(b,a) = (1−a/b)(Q−b/2) for 0 < a ≤ b. h₀ is ray-convex (affine on the rays in O), and h₀ ≤ f for all HV-concave f with f = E on N, f ≥ 0 on Δ⁺ (concavity on [(0,b),(b,b)]). So X₀[h₀] is the least such function; by Lemmas 1.1, 1.2 it is ray-convex and concave on all segments with αβ ≤ 0. Hence it is g₀.
Let n ≥ 1, and let the claims hold for n−1; g_{n−1} ≤ g. For an HV-concave ray-convex h with g_{n−1} ≤ h ≤ g let Jh(z) be the maximum of h(z) and of the supremum of ϖy+(1−ϖ)X_{y/Q}[h](z₋), y = g_{n−1}(z₊), over the triples of z with y > 0. Then Jh ≤ g, because X_{y/Q}[h] ≤ X_{y′/Q}[g] for y′ = g(z₊) ≥ y, and g has the jump property. *Jh is ray-convex:* for a fixed triple put y(λ) = g_{n−1}(λz₊) ≤ Q, a convex function, and Θ(λ) = ϖy(λ)+(1−ϖ)X_{y(λ)/Q}[h](λz₋). By Lemma 1.1 and the monotonicity in p, Θ is convex on (0,∞). If y(λ) ≤ 0, then Θ(λ) = ϖg_{n−1}(λz₊)+(1−ϖ)h(λz₋) ≤ h(λz) by Lemma 1.2. So Jh(λz) is the maximum of h(λz) and of the supremum of all Θ(λ), without the condition y > 0. Let h⁰ = g_{n−1}, h^{i+1} = X₀[Jh^i], f_n = sup_ih^i ≤ g. By induction all h^i are HV-concave and ray-convex, and so is f_n. By (0.2) f_n satisfies (J). If f is any function as in (a), then h^i ≤ f by induction; so f_n is the least function in (a).
*f_n is the function g_n of the statement.* By Lemmas 1.1, 1.2 f_n and X_p[f_n] are concave on all segments with αβ ≤ 0. So X_p[f_n] is also the hull for these segments, and f_n satisfies the inequality of the definition for y > 0; for y = 0 it says f_n(z) ≥ (1−ϖ)f_n(z₋)+ϖg_{n−1}(z₊), which is true by concavity. So g_n ≤ f_n. On the other hand g_n is a function as in (a), because hulls for more segments are larger. So g_n = f_n.
(c) g_∞ = sup g_n ≤ g is HV-concave and ray-convex. Let y = g_∞(z₊). If y > 0, let n → ∞ in (J) and use (0.2); if y = 0, use concavity. So g_∞ has all the properties of which g is the least function, and g_∞ = g. ∎

By the symmetry of the definitions g_n(a,b) = g_n(b,a).

**Lemma 1.4.** Let G = g_n or G = g. (a) G(a,b) ≤ G(a−t,b−t) for t ≥ 0. (b) D_G is continuous, nonincreasing and convex on [0,∞), D_G(0) = Q; {D_G = 0} = [C_G,∞), where C_G = C_n or C(Q). C_n → C(Q). (c) G(a,b) ≤ 0 if a ≤ b and b ≥ C_G. So G(a,b) > 0 implies max(a,b) < C_G.
*Proof.* (a) Let f(z) = g_n(z−(t,t)). On N f = E(z−(t,t)) = E(z). On Δ⁺ f ≥ 0. By induction f ≥ g_{n−1}(·−(t,t)) ≥ g_{n−1}. For a triple with y = g_{n−1}(z₊) > 0 let y′ = g_{n−1}(z₊−(t,t)) ≥ y. Then f(z) ≥ ϖy′+(1−ϖ)X_{y′/Q}[g_n](z₋−(t,t)) ≥ ϖy+(1−ϖ)X_{y/Q}[f](z₋), because the function X_p[g_n](·−(t,t)) is HV-concave, ≥ f, equal to E on N, and at (b,b) it is ≥ p(Q−1) (for b ≤ t it is Q). So f ≥ g_n. Let n → ∞.
(b) follows from (a), (0.1), ray-convexity, and C_G < ∞. The C_n are nondecreasing and ≤ C(Q). If c > lim C_n, then g_n(c,c) = 0 for all n, so g(c,c) = 0 and c ≥ C(Q).
(c) Suppose that G(a,b) > 0, a < b, b ≥ C_G. By continuity G(a,b′) > η > 0 for all b′ in an interval I = [b,b+ε]. Let c, c+h ∈ I, c > b, 0 < h < c−a. D_G(c) = D_G(c+h) = 0. By concavity on the horizontal lines at the heights c and c+h, G(c−h,c) > 0 and G(c+h,c) = G(c,c+h) > 0. So D_G(c) ≥ ½G(c−h,c)+½G(c+h,c) > 0, a contradiction. ∎

## 2. The last step of g_n. Statement 2

Let n ≥ 0, G = g_n, C′ = C_{n−1}, and *suppose that C_n > C′* (true for n = 0: C₀ > 0 = C_{−1}; for n ≥ 1 this is proved in Section 3 by induction). Let F(b) = G(C′,b), b ≥ C′. F is concave, F(C′) = D_G(C′) > 0, F(b) ≤ E(C′,b) → −∞. So F has exactly one zero C₁ > C′; F > 0 on [C′,C₁), F < 0 on (C₁,∞). Let D̂ = 0 on [C₁,∞) and
  D̂(b) = 2(b−C′)²∫_b^{C₁}F(t)(t−C′)^{−3}dt (C′ < b ≤ C₁), P̂(b) = (F(b)−D̂(b))/(b−C′) (b > C′).

**Lemma 2.1.** C_n = C₁, and g_n(a,b) = D̂(b)+(b−a)P̂(b) for C′ ≤ a ≤ b, b > C′. So g_n(·,b) is affine on [C′,b] for every b > C′.
*Proof.* Induction on n. Let Ĝ(a,b) = Ĝ(b,a) = D̂(b)+(b−a)P̂(b) for C′ ≤ a ≤ b, b > C′, and Ĝ = G outside R = {a,b > C′}. (On a = C′ both definitions give F.)
*Step 1: Ĝ ≤ G.* Let D = D_G, P(b) = (F(b)−D(b))/(b−C′). By concavity on the segments [C′,b]×{b}, G(b−h,b) ≥ D(b)+hP(b) and G(b+h,b) = G(b,b+h) ≥ D(b+h)+hP(b+h) for small h > 0. So D(b) ≥ ½G(b−h,b)+½G(b+h,b) gives D(b)−D(b+h) ≥ h(P(b)+P(b+h)). Hence D′ ≤ −2P almost everywhere, that is (D(b)(b−C′)^{−2})′ ≤ −2F(b)(b−C′)^{−3}. Integrate from b to C₁, D(C₁) ≥ 0: D ≥ D̂ on (C′,C₁]; on [C₁,∞) this is clear. As Ĝ(a,b) = [(b−a)F(b)+(a−C′)D̂(b)]/(b−C′), concavity of G(·,b) gives Ĝ ≤ G.
*Step 2: Ĝ is HV-concave.* By symmetry consider Ĝ(a,·) for fixed a. For a ≤ C′ it is G(a,·). Let a > C′. On (−∞,C′] it is G(a,·), on [C′,a] it is affine with the end values F(a) = G(a,C′) and D̂(a) ≤ D(a), so its slope there is at most that of G(a,·) at C′−. On [a,∞):
 – on (C′,C₁) D̂′ = −2P̂; F = D̂+(b−C′)P̂ gives (b−C′)P̂′ = F′+P̂, and then (b−C′)P̂″ = F″ ≤ 0 (as measures). So P̂ is concave on (C′,C₁) and ∂_b²Ĝ = D̂″+2P̂′+(b−a)P̂″ = (b−a)P̂″ ≤ 0; (2.1)
 – on (C₁,∞) Ĝ(a,b) = (b−a)F(b)/(b−C′). With t = b−C′, α = a−C′ ≤ t: ∂_b²Ĝ = (1−α/t)F″+2αt^{−3}(tF′−F) ≤ 0, because tF′(b)−F(b) ≤ −F(C′) ≤ 0;
 – at b = C₁ > a: F = D̂ = P̂ = 0, and the derivatives of Ĝ(a,·) from the left and from the right are (C₁−a)F′(C₁∓)/(C₁−C′); F is concave;
 – at b = a: the slope from the left is −P̂(a). From the right it is D̂′(a)+P̂(a) = −P̂(a) if a < C₁, and P̂(a) = F(a)/(a−C′) ≤ 0 ≤ −P̂(a) if a ≥ C₁.
So Ĝ(a,·) is concave.
*Step 3.* Ĝ = E on N (for n ≥ 1 C′ ≥ C₀ > 0; for n = 0 F(b) = Q−b/2), and D̂ ≥ 0, so Ĝ ≥ 0 on Δ⁺. For n = 0 this proves Ĝ ≥ g₀ = G. Let n ≥ 1.
*Step 4: Ĝ ≥ g_{n−1}.* Outside R this is clear. Let C′ ≤ a ≤ b, b > C′ = C_{n−1}. By induction g_{n−1}(·,b) is affine on [C_{n−2},b] ⊃ [C′,b], and g_{n−1}(b,b) = 0. So g_{n−1}(a,b) = ((b−a)/(b−C′))g_{n−1}(C′,b) ≤ ((b−a)/(b−C′))F(b) ≤ Ĝ(a,b).
*Step 5: (J).* Let y = g_{n−1}(z₊) > 0. By Lemma 1.4(c) both coordinates of z₊ are < C_{n−1} = C′; by (T) z ∉ R. So Ĝ(z) = G(z) ≥ ϖy+(1−ϖ)X_{y/Q}[G](z₋) ≥ ϖy+(1−ϖ)X_{y/Q}[Ĝ](z₋).
By Lemma 1.3(a) Ĝ ≥ g_n = G. So Ĝ = G, D_G = D̂, and C_n = C₁. ∎

For n = 0: F(b) = Q−b/2, C₀ = C₁ = 2Q, D̂(b) = (2Q−b)²/(4Q), and g₀(a,b) = (2Q−a)(2Q−b)/(4Q) on [0,2Q]².

**Proposition 2.2.** Let C = C_n, k_n = −F′(C−)/(C−C′) = −P̂′(C−) > 0. Then g_n(a,C) = 0 for C′ ≤ a ≤ C, and
  k_n(C−b)(b−a) ≤ g_n(a,b) for C′ ≤ a ≤ b (also for b > C), g_n(a,b) ≤ k_n(C−a)(C−b) for C′ ≤ a ≤ b ≤ C. (2.2)
Moreover P̂ is concave and nonincreasing on (C′,C).
*Proof.* k_n > 0, since F is concave, F > 0 on [C′,C) and F(C) = 0. *Upper bound.* P̂ is concave on (C′,C), P̂(C) = 0, P̂′(C−) = −k_n; so P̂(b) ≤ k_n(C−b), D̂(b) = 2∫_b^CP̂ ≤ k_n(C−b)², and g_n = D̂+(b−a)P̂ ≤ k_n(C−b)(C−a).
*Lower bound, b ≤ C.* In the triangle C′ < a < b < C we have ∂_a²g_n = 0, ∂_a∂_bg_n = −P̂′(b), ∂_b²g_n = (b−a)P̂″(b). By (1.1) P̂′ ≤ 0 and b²(b−a)P̂″ ≥ 2abP̂′(b) ≥ −2abk_n, as P̂′ ≥ P̂′(C−) = −k_n. So ∂_b²g_n(a,·) ≥ −2k_n on (a,C). Since g_n(a,C) = 0 and ∂_bg_n(a,C−) = (C−a)P̂′(C−) = −k_n(C−a), we get g_n(a,b) ≥ k_n(C−a)(C−b)−k_n(C−b)² = k_n(C−b)(b−a); for a = C′ use continuity.
*Lower bound, b > C.* Let C′ < a < C. Near λ = 1−, g_n(λa,λC) = D̂(λC)+λ(C−a)P̂(λC) has the left derivative −k_nC(C−a) at λ = 1, and g_n(a,C) = 0. By ray-convexity g_n(λa,λC) ≥ −(λ−1)k_nC(C−a) for λ > 1. By Lemma 2.1 the left side is λ(C−a)F(λC)/(λC−C′). So F(b)/(b−C′) ≥ −k_nC(b−C)/b ≥ −k_n(b−C) for b > C, and g_n(a,b) = (b−a)F(b)/(b−C′) ≥ −k_n(b−a)(b−C) for C′ ≤ a ≤ b. ∎

**Statement 2 is proved for every d ≥ 1** (as soon as C_n > C_{n−1} is known for all n). ∎

## 3. Statement 1

**Proposition 3.1.** C_{n+1}−C_n > (κ²/66)(C_n−C_{n−1}) for all n ≥ 0, for every d ≥ 1.
*Proof.* Induction: let C_n > C_{n−1}, so that Section 2 applies to n. Let C = C_n, C′ = C_{n−1}, s = C−C′, k = k_n, f = g_{n+1} ≥ g_n, t = κs/9, b = C−t, ℓ = b−C′ = s−t. The points z₊ = (C′,b), z₋ = (b,b), z = (b−ϖℓ,b) form a triple. By (2.2) y = g_n(z₊) ≥ ktℓ > 0. By (J), f(z) ≥ ϖy+(1−ϖ)X_{y/Q}[f](b,b) ≥ (ϖ+(1−ϖ)κ)y, since X_{y/Q}[f](b,b) ≥ (y/Q)(Q−1) = κy. Also f(z₊) ≥ y. Let a = b−ℓ/2 = C−(s+t)/2. As ϖ ≤ ½, (a,b) lies on [z₊,z], (a,b) = [(½−ϖ)z₊+½z]/(1−ϖ). By concavity
  f(a,C−t) ≥ y[½−ϖ+½ϖ+½(1−ϖ)κ]/(1−ϖ) = ½(1+κ)y ≥ ½(1+κ)kt(s−t).
(The value without the jump would be about ½y; the factor 1+κ is the gain.) By (2.2), f(a,C+t) ≥ g_n(a,C+t) ≥ −kt(C+t−a) = −½kt(s+3t). For 0 < v < t, by concavity of f(a,·),
  2t f(a,C+v) ≥ (t−v)f(a,C−t)+(t+v)f(a,C+t) ≥ ½kt{t[(1+κ)(s−t)−(s+3t)]−v[(1+κ)(s−t)+(s+3t)]}.
The first bracket is κs−(4+κ)t ≥ κs−5t = 4κs/9, the second one is (2+κ)s+(2−κ)t ≤ (3+1/9)s < (29/9)s. So f(a,C+v) > 0 for v = κ²s/66 < (κs/9)(4κ/9)(9/29). As a < C+v, Lemma 1.4(c) for f gives C+v < C_{n+1}. ∎

**Statement 1.** C₀ = 2Q (Section 2), C_n → C(Q) (Lemma 1.4(b)), and C_{n+1}−C_n > (κ²/66)(C_n−C_{n−1}) > (κ²/486)(C_n−C_{n−1}). By induction C_{n+1}−C_n > (κ²/486)^{n+1}·2Q > 0. Since C(Q) ≥ C_{n+1}, C_n < C(Q) and C(Q)−C_n > 2Q(κ²/486)^{n+1} for all n ≥ 0. **Statement 1 is proved for every d ≥ 1**, with 66 in place of 486. ∎

## 4. Statement 3: the profile above the vertex

Let C = C(Q), D = D_g (D > 0 on [0,C), D = 0 on [C,∞)). Constants K, c > 0 depend only on Q, d, and all proofs hold for every d ≥ 1. We use the hull rule for g:
**(4.1)** *g is the least HV-concave function f with f = E on N, f ≥ 0 on Δ⁺ and f(z) ≥ ϖy+(1−ϖ)X_{y/Q}[f](z₋), y = f(z₊), for all triples with y > 0.* (g has these properties. If f has them, then g_n ≤ f by Lemma 1.3(a) and induction, as X is monotone in y; so g ≤ f.)
**(4.2)** For a < a′ < b: g(a,b)/(b−a) ≤ g(a′,b)/(b−a′) (concavity on [a,b], D(b) ≥ 0). Moreover g(a,b) ≤ D(a) for 0 < a < b: with h = b−a, D(a) ≥ ½g(a−h,a)+½g(a+h,a), and both terms are ≥ ½g(a,a+h) by Lemma 1.4(a) and symmetry.

**Lemma 4.1.** Let F(b) = g(C,b), p(b) = −F(b)/(b−C) for b > C. Then g(a,b) = −p(b)(b−a) for C ≤ a ≤ b, and g(a,b) ≤ −p(b)(b−a) for a ≤ C. As a function of ζ = ζ_b = 1/C−1/b ∈ (0,1/C), p is concave and nondecreasing; 0 < p < ½.
*Proof.* F is concave, F ≤ 0 = F(C) (Lemma 1.4(c)). Let ĝ(a,b) = ĝ(b,a) = (b−a)F(b)/(b−C) for C ≤ a ≤ b, b > C, and ĝ = g outside R = {a,b > C}. As D = 0 on [C,∞), concavity gives ĝ ≤ g. ĝ is HV-concave: this is Step 2 of Lemma 2.1 with C′ = C₁ = C (for a > C, ĝ(a,·) is g(a,·) on (−∞,C], affine from F(a) to 0 on [C,a], and on [a,∞) concave because tF′−F ≤ −F(C) = 0; the slopes at b = a are −F(a)/(a−C) ≥ 0 and F(a)/(a−C) ≤ 0). If y = ĝ(z₊) > 0, then g(z₊) > 0, both coordinates of z₊ are < C (Lemma 1.4(c)), and by (T) z ∉ R; so ĝ(z) = g(z), ĝ(z₊) = g(z₊), and ĝ has the property in (4.1). Hence ĝ = g. The second claim is (4.2) with a′ = C.
For ϱ ∈ (0,1), t ↦ g(ϱt,t) = −(1−ϱ)t p(t) is convex on (C/ϱ,∞). So t p(t) is concave on (C,∞), and then p is concave as a function of x = 1/t (perspective), so of ζ. From (1−C/b)(Q−b/2) ≤ g(C,b) ≤ E(C,b) we get ½−Q/(b−C) ≤ p(b) ≤ ½−Q/b. So p < ½, p → ½ as b → ∞; a concave function that tends to its supremum at the right end is nondecreasing. If p(b₁) = 0 for some b₁, then p = 0 on (C,b₁], and p ≤ 0 everywhere by concavity, a contradiction. ∎

**Lemma 4.2.** Let b₂ > C, ζ₂ = ζ_{b₂}, and let p₂′ be a supergradient of p (as a function of ζ) at ζ₂; p₂′ ≥ 0 by Lemma 4.1. If 0 < a < b and ab₂ ≥ Cb, then g(a,b) ≥ −(b−a)[p(b₂)−(ζ₂−ζ_b)p₂′], ζ_b = 1/C−1/b (b ≤ C is allowed). In particular g(a,b) ≥ −(b−a)p(b₂) if b ≤ b₂.
*Proof.* Let first ab₂ > Cb, ϱ = a/b. h(t) = g(ϱt,t) is convex on (0,∞), so h̃(x) = xh(1/x) is convex on (0,∞). For x < ϱ/C, h̃(x) = −(1−ϱ)p(1/x) by Lemma 4.1. At x₂ = 1/b₂ < ϱ/C the number (1−ϱ)p₂′ is a subgradient of h̃ (dζ = −dx). So h̃(1/b) ≥ −(1−ϱ)p(b₂)+(1−ϱ)p₂′(1/b−1/b₂); multiply by b. For ab₂ = Cb use continuity. ∎

**Lemma 4.3 (comparison with a rescaled copy of g).** Let 0 < a₀ < C, η, Λ > 0, and g(a,b) ≤ η−Λ(b−a) for all a ≤ a₀ ≤ b. Then C ≤ a₀+Cη/(2Λ).
*Proof.* Let μ = 2Λ/η, ẑ = μ(z−(a₀,a₀)), g̃(z) = ηg(ẑ). On M = {min(a,b) ≤ a₀} g̃ = η(Q−μ|a−b|/2) = Qη−Λ|a−b|. Let R = {a,b > a₀}, f = min(g,g̃) on R, f = g outside R. On the part of M with max(a,b) ≥ a₀ we have g ≤ η−Λ|a−b| ≤ g̃. So on each horizontal line {b}, b > a₀, f = min(g,g̃), and for b ≤ a₀ f = g; hence f is HV-concave. f = E on N, f ≥ 0 on Δ⁺.
*Jump property.* Let y = f(z₊) > 0. If f(z) = g(z), it follows from that of g (f ≤ g). Let z ∈ R, f(z) = g̃(z). By (T), used also for z₋, max(z₊) > a₀ and max(z₋) > a₀. So y ≤ ỹ := g̃(z₊) ≤ Qη, whether z₊ ∈ R or not. The jump property of g at ẑ, multiplied by η, is g̃(z) ≥ ϖỹ+(1−ϖ)X̃(z₋), where X̃(z) = ηX_{ỹ/(ηQ)}[g](ẑ) is HV-concave, ≥ g̃, equal to Qη−Λ|a−b| on M, and ≥ κỹ at (b,b), b > a₀. It is enough to show X_{y/Q}[f](z₋) ≤ X̃(z₋). First, X_{y/Q}[g] ≤ g+κy, because min(g+κy,E) is HV-concave, ≥ g, = E on N and ≥ κy on Δ⁺. So on M∩{max(a,b) ≥ a₀}
  X_{y/Q}[g] ≤ η−Λ|a−b|+κQη = Qη−Λ|a−b| = X̃. (4.3)
Let Y = min(X_{y/Q}[g],X̃) on R, Y = X_{y/Q}[g] outside R. By (4.3) Y is HV-concave (as for f); Y ≥ f, Y = E on N, Y ≥ κy on Δ⁺. So X_{y/Q}[f] ≤ Y, and Y(z₋) ≤ X̃(z₋), by definition if z₋ ∈ R, and by (4.3) if not.
By (4.1) f ≥ g, so g ≤ g̃ on R, and D(b) ≤ ηD(μ(b−a₀)) = 0 for b ≥ a₀+C/μ. ∎

**Proposition 4.4.** p(C+v) ≤ (1−ε₂)p(C+11v) for 0 < v ≤ C/4, ε₂ = 1/(2C+7). Hence p(C+v) ≤ Kv^{η₁}, η₁ = log(1/(1−ε₂))/log 11 > 0.
*Proof.* Let p₀ = p(C+11v), ε = ε₂, and suppose p(C+v) > (1−ε)p₀. Let b′ = C+v, b″ = C+3v, a₀ = C−v. Let C−2v ≤ a ≤ a₀, a₀ ≤ b ≤ b′. By Lemma 4.1 g(a,b′) ≤ −(1−ε)p₀(b′−a). By Lemma 4.2 with b₂ = C+11v, g(a,b″) ≥ −p₀(b″−a) ((C−2v)(C+11v) ≥ C(C+3v), as 22v ≤ 6C). Since g(a,·) is concave, its value at b is at most that of the line through its points at b′, b″:
  g(a,b) ≤ −p₀(b−a)+εp₀(b′−a)[1+(b′−b)/(b″−b′)] ≤ −p₀(b−a)+2εp₀(b−a+2v) = 4εp₀v−(1−2ε)p₀(b−a).
For a ≤ C−2v, by (4.2) and b−(C−2v) ≥ v, g(a,b) ≤ −(1−6ε)p₀(b−a). For b ≥ b′, a ≤ a₀, Lemma 4.1 gives g(a,b) ≤ −p(b)(b−a) ≤ −(1−ε)p₀(b−a). So Lemma 4.3 applies with η = 4εp₀v, Λ = (1−6ε)p₀, and v = C−a₀ ≤ 2Cεv/(1−6ε), that is ε ≥ 1/(2C+6), a contradiction. Iterate, p ≤ ½. ∎

**Upper bound in Statement 3.** Let 0 < u ≤ C/2, a = C−u. g(a,C) ≤ 0, and by Lemma 4.2 with b₂ = C+5u, g(a,C+u) ≥ −2u p(C+5u) ((C−u)(C+5u) ≥ C(C+u)). By concavity of g(a,·), D(a) ≤ 2g(a,C)−g(a,C+u) ≤ 2u p(C+5u). So D(C−u) ≤ Ku^{1+η₁} for u ≤ C/20, and for larger u this is trivial, as D ≤ Q. ∎

**Proposition 4.5.** Let π(ζ) = p/ζ (nonincreasing). Then π(ζ/2) ≥ (1+ε₃)π(ζ) for 0 < ζ < 1/C, ε₃ = κ²/1000.
*Proof.* Let ε = ε₃, m = π(ζ₁), and suppose π(ζ₂) < (1+ε)m for ζ₂ = ζ₁/2. Every supergradient at ζ₂ satisfies p₂′ ≥ (p(ζ₁)−p(ζ₂))/(ζ₁−ζ₂) ≥ (1−ε)m, and p(ζ₂) ≤ (1+ε)mζ₂. Let U = C²ζ₂ < C/2; b₂ = C²/(C−U), and ab₂ ≥ Cb means a ≥ b(1−U/C). By Lemma 4.2
  g(a,b) ≥ −(b−a)m[2εζ₂+(1−ε)ζ_b] for b ≤ b₂, a ≥ b(1−U/C). (4.4)
Let t = κU/10, w = κU/20, n = m/C². (4.4) at (C−U,C−t), where −ζ_b ≥ t/C²: y := g(C−U,C−t) ≥ n(U−t)[(1−ε)t−2εU] > 0. The jump from z₊ = (C−U,C−t) to z₋ = (C−t,C−t) gives, exactly as in the proof of Proposition 3.1, for the midpoint a = C−u′, u′ = (U+t)/2, of these two points g(a,C−t) ≥ ½(1+κ)y. On the other hand (4.4) at (C−u′,C+w) (u′+w ≤ U, C+w ≤ b₂) gives −g(a,C+w) ≤ n(u′+w)(2εU+w), and since g(a,C) ≤ 0, concavity of g(a,·) gives g(a,C−t) ≤ (t/w)(−g(a,C+w)) ≤ nt(u′+w)(1+2εU/w). So, after division by ntU/2,
  (1+κ)(1−κ/10)(1−ε−κ/50) ≤ (1+κ/5)(1+κ/25).
The left side is ≥ (1+κ)(1−0.121κ) ≥ 1+0.75κ, the right side ≤ 1+0.25κ, a contradiction. ∎

**Lower bound in Statement 3.** By Proposition 4.5 p(ζ) ≥ cζ^{1−ε₄}, ε₄ = log₂(1+ε₃) ∈ (0,1). Let J be such that (1−ε₂)^J ≤ ½, and let 0 < v ≤ C/(4·11^J). Let b₀ = C+11^Jv, ζ₀ = ζ_{b₀}, b₂ = C+v. By Proposition 4.4 p(b₂) ≤ ½p(b₀), so p₂′ ≥ (p(b₀)−p(b₂))/(ζ₀−ζ₂) ≥ p(b₀)/(2ζ₀). Let b = C/(1+2Cζ₀), so ζ_b = −2ζ₀, and a = Cb/b₂. By Lemma 4.2 and (4.2)
  D(a) ≥ g(a,b) ≥ (b−a)[2ζ₀p₂′−p(b₂)] ≥ ½(b−a)p(b₀).
Here b ≥ C/3, b−a = bv/(C+v) ≥ v/6, ζ₀ ≥ v/(2C²), and C−a ≤ 2C²ζ₀+v ≤ K₃v, K₃ = 2·11^J+1. Since D is nonincreasing, D(C−K₃v) ≥ D(a) ≥ cv^{2−ε₄}. For the other c ∈ [0,C) D has a positive lower bound. So D(C−u) ≥ c₁u^{2−ε₄} for 0 ≤ u ≤ C. ∎

**Statement 3 is proved for every d ≥ 1**, with γ₁ = 1+η₁, γ₂ = 2−ε₄. (γ₁ ≤ γ₂ and so η₁ < 1 follow from the two bounds as u → 0.) ∎

## 5. Statement 4

The proof is for every d ≥ 1. Let φ be concave and nonincreasing on [0,C], φ(0) = √Q, φ(C) = 0, ∫₀^Cφ′² = ½ (so φ > 0 on [0,C)), σ(a) = ∫_a^Cφ′², and Φ(a,b) = φ(a)²−(b−a)σ(a) for 0 ≤ a ≤ C and *all* b ≥ a. Let θ_a(b) = Φ(a,b)−g(a,b), b ≥ a; it is convex in b, and θ₀ = 0, because Φ(0,b) = Q−b/2 = g(0,b).

**Lemma 5.1.** Let 𝒦 ⊂ (0,C) be relatively closed, φ affine on each component of (0,C)∖𝒦, and for each a ∈ 𝒦 let there be β(a) ∈ [a,C] with θ_a(β(a)) = 0. Let a* ∈ 𝒦, δ > 0, q* = |φ′(a*−)|. Then θ_{a*} ≤ 0 on [β(a*),∞), or θ_{a*}(b_N) ≤ (b_N−a*)δq*², where b_N is the zero of the secant line of φ through a**, a* for some a** < a*, and a*−a** ≤ δ or φ is affine on [a**,a*]. Always b_N ≥ C.
*Proof.* Choose 0 = a⁰ < a¹ < … < a^N = a* with aⁱ ∈ 𝒦 (i ≥ 1), such that for each i aⁱ−a^{i−1} ≤ δ or φ is affine on [a^{i−1},aⁱ]: let aⁱ be the largest point of 𝒦 in (a^{i−1},min(a*,a^{i−1}+δ)], and if there is none, the smallest point of 𝒦 in (a^{i−1}+δ,a*]. Two steps together advance by more than δ (or end at a*), so this is finite. Let −q_i be the slope of the secant line of φ through a^{i−1}, aⁱ; q_i is nondecreasing in i. If q_i > 0, let b_i be its zero. By concavity b_i ≥ C, and b_i ≤ b_{i−1}, since the two secant lines have the point at a^{i−1} in common.
*Horizontal move.* Let q_i > 0. By (4.2) g(aⁱ,b_i)/(b_i−aⁱ) ≥ g(a^{i−1},b_i)/(b_i−a^{i−1}). As φ(aʲ) = q_i(b_i−aʲ) for j = i−1, i, we have Φ(aʲ,b_i)/(b_i−aʲ) = q_i²(b_i−aʲ)−σ(aʲ), so
  Φ(aⁱ,b_i)/(b_i−aⁱ)−Φ(a^{i−1},b_i)/(b_i−a^{i−1}) = ∫_{a^{i−1}}^{aⁱ}(φ′²−q_i²) = ∫_{a^{i−1}}^{aⁱ}(φ′+q_i)² =: v_i.
With e_i = θ_{aⁱ}(b_i)/(b_i−aⁱ): e_i ≤ θ_{a^{i−1}}(b_i)/(b_i−a^{i−1})+v_i. (5.1)
*Vertical move.* If i = 1, the first term on the right of (5.1) is 0. If i ≥ 2 and q_{i−1} > 0, let A = a^{i−1}, β = β(A) ≤ C ≤ b_i ≤ b_{i−1}. If b_{i−1} = β, then b_i = β and θ_A(b_i) = 0. Let b_{i−1} > β. θ_A is convex and θ_A(β) = 0, so θ_A(b_i) ≤ ((b_i−β)/(b_{i−1}−β))θ_A(b_{i−1})⁺, and since (b−β)/(b−A) is nondecreasing in b, θ_A(b_i)/(b_i−A) ≤ e_{i−1}⁺. If q_{i−1} = 0, then φ = √Q on [0,A], σ(A) = ½, Φ(A,b) = Q−(b−A)/2, and g(A,b) ≥ (1−A/b)(Q−b/2) gives θ_A(b) ≤ AQ/b → 0 (b → ∞); by convexity θ_A ≤ 0 on [β,∞).
So e_N⁺ ≤ Σv_i, or (q_N = 0) θ_{a*} ≤ 0 on [β(a*),∞). Here v_i = 0 if φ is affine on [a^{i−1},aⁱ], and otherwise v_i ≤ δω_i², ω_i the oscillation of φ′ on (a^{i−1},aⁱ); Σω_i ≤ q*. So Σv_i ≤ δq*². ∎

**Proof of Statement 4.** Let φ be as in the statement and 𝒦 the set of the a ∈ (0,C) near which φ is not affine. By hypothesis θ_a ≥ 0 on [a,C] for all a, and θ_a(β(a)) = 0 for some β(a) ∈ [a,C], if a ∈ 𝒦.
*Contact at b = C.* Let a ∈ 𝒦. By Lemma 5.1 and convexity (a ≤ β(a) ≤ C ≤ b_N; the case b_N = β(a) = C is trivial) θ_a(C) ≤ ((C−a)/(b_N−a))θ_a(b_N)⁺ ≤ (C−a)δq*², or θ_a(C) ≤ 0. Let δ → 0: θ_a(C) = 0. Also θ₀(C) = 0, and Φ(C,C) = 0 = g(C,C). Let (a₁,a₂) be a component of (0,C)∖𝒦. There φ has a constant slope −q, σ′ = −q², and ∂_a²Φ(a,C) = 2q²+2σ′ = 0. So Φ(·,C) is affine on [a₁,a₂], g(·,C) is concave, g(·,C) ≤ Φ(·,C), with equality at a₁ and a₂. So g(·,C) = Φ(·,C) on [a₁,a₂]. Hence for all u ∈ [0,C]
  ψ(u) = −g(C−u,C) = −Φ(C−u,C) = uσ(C−u)−φ(C−u)².
*The formula.* Let χ(u) = φ(C−u), concave, χ(0) = 0. Then ψ(u)/u = ∫₀^uχ′²−χ(u)²/u, and almost everywhere (ψ/u)′ = χ′²−2χχ′/u+χ²/u² = (χ′−χ/u)². As χ′ ≤ χ/u, √((ψ/u)′) = χ/u−χ′ = −u(χ/u)′. χ/u is locally Lipschitz on (0,C], and χ(C)/C = √Q/C. Integrate (χ/s)′ = −s^{−1}√((ψ(s)/s)′) from u to C: χ(u) = u[√Q/C+∫_u^Cs^{−1}√((ψ(s)/s)′)ds].
*|φ′| → ∞.* With b = a, φ(C−u)² ≥ g(C−u,C−u) ≥ c₁u^{γ₂}, γ₂ < 2 (Statement 3). So the mean φ(C−u)/u of |φ′| over [C−u,C] tends to ∞ as u → 0. |φ′| is nondecreasing, so |φ′(a)| → ∞ as a → C. ∎

**Existence and uniqueness of φ, every d.** *Uniqueness* follows from the formula. *Existence* (a known fact for d = 1): let ψ(u) = −g(C−u,C). ψ is convex, ψ ≥ 0 = ψ(0), and by Lemma 4.2 (b = C, b₂ = C²/(C−u)) and Proposition 4.4 ψ(u)/u ≤ p(b₂) → 0. Let τ = √(uψ′−ψ); it is nondecreasing, and τ² ≤ uψ′(u) ≤ ψ(2u) = o(u). Let χ(u) = u[√Q/C+∫_u^Cτ(s)s^{−2}ds], the formula of the statement. Then χ² = o(u) as u → 0, χ′ = (χ−τ)/u, dχ′ = −dτ/u ≤ 0, so χ is concave. (ψ/u+χ²/u)′ = (χ−τ)²/u² = χ′² gives ∫₀^uχ′² = (ψ(u)+χ(u)²)/u; for u = C this is ½, because χ(C)² = Q, ψ(C) = C/2−Q. As ψ′(C−) = ∂_ag(0+,C) ≤ ½, τ(C)² ≤ Q, so χ′(C−) ≥ 0 and χ is nondecreasing. So φ(a) = χ(C−a) has the first properties, and Φ(a,C) = −ψ(C−a) = g(a,C) for all a. We show g ≤ Φ for a ≤ b ≤ C. Let 0 < a < C. Apply Lemma 5.1 with 𝒦 = (0,C), β ≡ C, and let δ → 0. Either θ_a ≤ 0 on [C,∞), or b_N → b* = a+φ(a)/|φ′(a−)| ≥ C and θ_a(b*) ≤ 0. If b* > C (or in the first case), then θ_a is convex, θ_a(C) = 0 and θ_a ≤ 0 at a point > C; so θ_a ≥ 0 on [a,C]. The case b* = C is impossible: φ would be affine on [a,C], so τ = 0 and ψ is linear on [0,C−a], and ψ = 0 there since ψ(u)/u → 0. Then for fixed z = (C−u,C), 0 < u < C−a, ray-convexity and the local Lipschitz continuity of g give g((1+t)z) ≥ 2g(z)−g((1−t)z) ≥ −Kt, while g((1+t)z) ≤ −p((1+t)C)(1+t)u by Lemma 4.1. So p(C+w) ≤ K′w for small w, against p(C+w) ≥ cw^{1−ε₄}. ∎

So **Statement 4 is proved, and it holds for every d ≥ 1**, with contact of g and Φ at b = C for every a.

## 6. Summary for a hostile reader

*Main idea.* The defining problem is invariant under dilations z ↦ λz, and E(λz) is affine in λ. So all g_n and g are **convex along the rays from the origin** (Lemmas 1.1–1.3; in terms of V this is the homogeneity in (x,y)). Together with concavity in a and in b this gives g_ab ≥ 0 in the quadrant. Consequences:
1. concavity on horizontal and vertical lines is enough for every d, and only the weights and the directions of the jumps depend on d;
2. the lower bound of Statement 2, and the one-sided control of g_n above the height C_n (2.2), with the *same* constant k_n on both sides of the vertex; this gives Statement 1 with a gain factor 1+κ against 1;
3. the profile p(b) = −g(C,b)/(b−C), b > C, is concave in 1/b. This is the monotone quantity for Statement 3: p(ζ)/ζ grows by a factor 1+κ²/1000 when ζ is halved, because otherwise g ≈ const·(C−a)(C−b) near the vertex and a jump would give more; and p decreases by a factor 1−ε₂ when b−C is divided by 11, because otherwise g ≈ −p₀|a−b| near the vertex, and a rescaled copy of g is a competitor that vanishes too early.

*Points to check first.*
1. Lemma 1.3: the iterates h^i are ray-convex (joint convexity of X_p[h](λz) in (p,λ), monotonicity in p, convexity of λ ↦ g_{n−1}(λz₊); the values y(λ) ≤ 0).
2. Lemma 2.1, Steps 2 and 5: concavity of Ĝ, and that no jump with y > 0 starts in {a,b > C_{n−1}}. This is where (T) is used for oblique segments.
3. Lemma 4.3: the competitor min(g,g̃) and the hull estimate (4.3); the constants fit exactly, since κQη+η = Qη.
4. Lemma 4.2: the supporting line of the convex function x ↦ xg(ϱ/x,1/x).
5. Lemma 5.1: only concavity, D ≥ 0 and g(0,b) = Q−b/2 are used there, not the minimality of g.

*Does each statement hold for every d ≥ 1?* Statements 1, 2, 3: yes, with the same proof and the same absolute constants in Statement 1 (66 instead of 486). Statement 4: yes (it is claimed only for d = 1); for every d there is exactly one φ with the stated properties.

*Numerical sanity checks* (`n027_S_blind_code/`, d = 1, Q = 2, grids with 160 and 320 cells on [0,14]; no proof depends on them): the convexity along rays, g_ab ≥ 0, the monotonicity of p and p/ζ hold up to the grid error; C₁ ≈ 4.08, C(2) ≈ 4.55–4.6; the local exponent of g(c,c) at C(2) is about 1.6 and that of p about 0.5, both between the bounds of Statement 3.

*Used without proof:* the facts marked "Known" in the two input files, nothing else from the project; no literature result is used. *Not checked:* the facts marked "Known", novelty, credit. No hints were asked for or read; no second reader has gone through this report.
