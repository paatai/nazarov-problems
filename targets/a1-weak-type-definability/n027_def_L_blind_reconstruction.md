Curated by Paata Ivanisvili

# Blind reconstruction N027, definability of Q → C(Q), part 1: outer function, Theorem L, two phases, first number

Started: 30 December 2026, 11:50 PT. Finished: 30 December 2026, 14:19 PT. Level 1. Input: `blind_inputs/n027_def_blind_statements.md` (md5 4d3ee461c50233e30032809fddcdab35), the sheet `problems/N027-*/problem.tex`, `briefs/CHECK_BRIEF.md`. My own earlier report `n027_S_blind_reconstruction.md` (md5 c7c2e129efce394d688ee0f9de53d48e) is used where it is cited. No file with "a1-weak-type-definability" or "n027_def" in its name was opened, except the statements file.

| part | verdict | level | where |
|---|---|---|---|
| (1) Facts on the outer function: S_out, y ≥ uv+κh | PROVED | 1 | Sections 0, 1 |
| (1′) upper comparison y ≤ uv+κ(1+κ^{1/2})h+δ²[…]+(log Λ)²κδ(1−u)(1−v) | PROVED (with 5 instead of (log Λ)²) | 1 | Section 1, Proposition 1.4 |
| (2) Theorem L | PROVED | 1 | Sections 2, 3 |
| (3) two phases ⇒ not definable | PROVED | 1 | Section 4 |
| (4) first number: P[lim S_out](log₂(5/4)) ≥ 1.26918 | PROVED (computer-assisted, double precision with margins) | 1 | Section 5 |

## 0. Normalization

g(a,b) = U(a,b,Q), d = 1. *Biconcave* means concave in each of the two variables. By the characterization of g (given in the N027 statements; in this form (4.1) of my report `n027_S_blind_reconstruction.md`, below cited as [S]), y(u,v) = g(2Q(1−u),2Q(1−v))/Q is the least biconcave function on ℝ² with
 (Y1) y = 1−|u−v| if max(u,v) ≥ 1; (Y2) y(u,u) ≥ 0 for u < 1;
 (Y3) y(z) ≥ ½y₊+½X_{y₊}(z₋), y₊ = y(z₊), whenever z = (z₊+z₋)/2 on a horizontal or vertical line and y₊ > 0.
Here, for 0 ≤ p ≤ 1, X_p is the least biconcave function with X_p ≥ y, X_p = 1−|u−v| for max(u,v) ≥ 1, X_p(u,u) ≥ κp for u < 1 (a value p(Q−1) of the hull of g is κp after division by Q). X_p is nondecreasing in p, X₀ = y, y ≤ X_p ≤ 1−|u−v|. y and X_p are locally Lipschitz ([S, (0.1)]).
From [S, Lemma 1.4]: y(u,v) = y(v,u); y ≥ uv on [0,1]² (this is g ≥ g₀); there is u* < 0 with y(u,u) > 0 for u* < u < 1, y(u,u) = 0 for u ≤ u*; and y(u,v) ≤ 0 if v ≤ u* and v ≤ u. As a = 2Q(1−u), C(Q) = 2Q(1−u*), so
  |u*| = (C(Q)−2Q)/(2Q) = κ²T²/12. (0.1)

## 1. The outer function

For q = 0 the condition in the definition of h is concavity. h is symmetric. The infimum of a family of functions with the defining properties of h has them too (g ↦ g_q is monotone), so h exists as soon as there is one such function.

**Lemma 1.1.** E1(u,v) = uv[(1−u)log₂(1/v)+log₂(1/u)] has the defining properties of h. So 0 ≤ h ≤ E1, and h = 0 on the boundary of [0,1]².
*Proof.* Write s = 1/ln 2, A(u) = u(1−u). E1 ≥ 0 is biconcave. It is enough to find for each jump a biconcave Z′ ≥ E1 on [0,1]² with Z′(u,0) ≥ q(1−u), Z′(0,v) ≥ q(1−v), and E1(z) ≥ ½E1(z₊)+½Z′(z₋), because then Z′ ≥ (E1)_q. Let 0 < q ≤ 1 and
 (I) Z′ = uv log₂(1/u)+q(1−u)(1−v) for u ≤ q ln 2;
 (II) Z′ = uv log₂(1/u)+(1−u)[q+uv(log₂(u/(q ln 2))−s)] for u ≥ q ln 2, uv ≤ q ln 2;
 (III) Z′ = E1 for uv ≥ q ln 2.
In (II) Z′(u,·) is the tangent of E1(u,·) at v* = q ln 2/u, with the value q(1−u) at v = 0. So Z′ is C¹ across uv = q ln 2; it is C¹ across u = q ln 2 too (both formulas give there q(1−v)(1−u)+uv log₂(1/u), and the u-derivative v(log₂(1/u)−s)−q(1−v)). Z′ is affine or concave in v. In u: (I) and (III) are concave, and in (II) ∂_u²Z′ = −vs−2v log₂(u/(q ln 2)) < 0. So Z′ is biconcave. Z′ ≥ E1: clear in (II) (tangent) and (III); in (I) Z′−E1 = (1−u)[q(1−v)−uv log₂(1/v)] ≥ 0, since v log₂(1/v) ≤ s(1−v) and us ≤ q. The boundary values are q(1−u), q(1−v).
Let f(x) = (1+s+log₂ln 2)x−(1+x)log₂(1+x). f is concave, f(0) = 0, f(ln 2) = 0.0403… > 0, so f ≥ 0 on [0,ln 2].
*Vertical jumps.* z± = (u,v±), q = uv₊ ≤ u, x = v₋/v₊. If x ≥ ln 2, then Z′(z₋) = E1(z₋): concavity. If x < ln 2, we are in (II), and 2E1(z)−E1(z₊)−Z′(z₋) = A(u)v₊f(x) ≥ 0 (the terms uv log₂(1/u) cancel).
*Horizontal jumps.* z± = (u±,v), q = u₊v, x = u₋/u₊. If x ≥ ln 2, then Z′(z₋) = E1(z₋). Let x < ln 2. Then
  2E1(z)−E1(z₊)−E1(z₋) = ½v log₂(1/v)(u₊−u₋)²+u₊v[1+x−(1+x)log₂(1+x)+x log₂x].
In (II) Z′(z₋)−E1(z₋) = (1−u₋)u₊v B(x), B(x) = 1+x log₂x−(s+log₂ln 2)x, and B ≥ B(ln 2) = 0 is decreasing. In (I) Z′(z₋)−E1(z₋) ≤ u₊v[1−v−x log₂(1/v)] ≤ u₊vB(x), because the maximum over v is at v = sx. So the difference is ≥ u₊v[1+x−(1+x)log₂(1+x)+x log₂x−B(x)] = u₊vf(x) ≥ 0. ∎

**Proposition 1.2.** For 0 < u ≤ 1, 0 < v ≤ 1: S_out(u,v/2) ≥ S_out(u,v), and −A(u) ≤ S_out(u,v) ≤ u log₂(1/u). So π_u(x) = lim_nS_out(u,2^{−n−x}) exists, is 1-periodic in x, and has the same bounds.
*Proof.* The jump from (u,v/2) to z₊ = (u,v), z₋ = (u,0) has q = uv and h_q(u,0) ≥ uv(1−u) = A(u)v. So 2h(u,v/2) ≥ h(u,v)+A(u)v; divide by v and subtract A(u)(log₂(1/v)+1). The upper bound is h ≤ E1. The lower bound: for v ∈ [½,1], S_out ≥ −A(u)log₂(1/v) ≥ −A(u); for smaller v use the monotonicity. ∎

**Proposition 1.3 (lower comparison).** y ≥ uv+κh on [0,1]², for every Q > 1.
*Proof.* Let F = (y−uv)/κ on [0,1]². F is biconcave and F ≥ 0. Let z = (z₊+z₋)/2 be a jump in [0,1]², q the product of the coordinates of z₊. If q = 0, use concavity. If q > 0, then y₊ ≥ q > 0, and (Y3) and X_{y₊} ≥ X_q give, as uv is affine on the line, F(z) ≥ ½F(z₊)+½G(z₋), G = (X_q−uv)/κ. On [0,1]² G is biconcave and ≥ F. X_q(0,0) ≥ κq and X_q(1,0) = 0, so G(u,0) ≥ q(1−u), and G(0,v) ≥ q(1−v). So G ≥ F_q, and F has the defining properties of h. Hence F ≥ h. ∎

### Upper comparison

**Proposition 1.4.** For small κ, on [0,1]²: y ≤ uv+κ(1+κ^{1/2})h+δ²[(1−v)g1(u)+(1−u)g1(v)]+5κδ(1−u)(1−v). (So the statement holds, with the constant 5 instead of (log Λ)².)

*Proof.* By leastness of y it is enough to find a biconcave f with (Y1)–(Y3) (with the hulls X_p[f] of f) that is at most the right side. Let κ′ = κ(1+κ^{1/2}), q₁ = 4δ, w = δ²/12, and use s = (u+w)/(1+w), r = (v+w)/(1+w); so 1−|u−v| = 1−(1+w)|s−r| =: E. As κ → 0, δ/κ^{1/2} → 0 and δΛ → 0.

*(a) A truncated outer function.* Let H be the least biconcave function on [0,1]² with H(s,0) ≥ q₁(1−s), H(0,r) ≥ q₁(1−r) and H(z) ≥ ½H(z₊)+½H_q(z₋) for all jumps, q the product of the coordinates of z₊ (H_q = H for q ≤ q₁). First, H ≤ h+q₁(1−s)(1−r), because this function has the required properties: its hull for q > q₁ is ≤ h_q+q₁(1−s)(1−r). Second, H ≤ Z′_{q₁}, the function of the proof of Lemma 1.1 for q = q₁: for q ≥ q₁ we have Z′_{q₁}(z₊) = E1(z₊), and Z′_{q₁}(z) ≥ E1(z) ≥ ½E1(z₊)+½Z′_q(z₋), where Z′_q ≥ Z′_{q₁} (∂_qZ′_q ≥ 0). So H(s,0) = q₁(1−s), H = 0 for s = 1 or r = 1, and H_r(s,0+) ≤ ∂_rZ′_{q₁}(s,0+). For s ≥ q₁ln 2 the last number is A(s)[log₂(1/q₁)+log₂(1/ln 2)−1/ln 2]+s²log₂(1/s) ≤ A(s)(Λ−1.47), since s log₂(1/s) ≤ (1−s)/ln 2; for s < q₁ln 2 it is s log₂(1/s)−q₁(1−s), and it has the same bound for small κ. Because δ ≤ 0.4κ^{1/2} for small κ,
  κ′H_r(s,0+) ≤ (δ−κ′)A(s). (1.1)

*(b) The function f.* Let χ(t) = t+½δA(t), G(t) = ∫₀^tχ′² = t+δA(t)+δ²I(t), I(t) = ∫₀^t(½−x)²dx, so G(1) = 1+w. Let Φ₁(s,r) = χ(s)²−(s−r)G(s) = rG(s)−ws⁴ (from ¼A²−tI = −t⁴/12), r*(t) = t−χ/χ′ = −δt²/(2χ′), a decreasing function, t* its inverse, and N(t) = χχ′−G; N(0) = 0, N′ = −δχ ≤ 0. For r ≤ 0, r ≤ s ≤ 1 let
  Ψ(s,r) = Φ₁(s,r) if r ≥ r*(s); (s−r)N(t*(r)) if r*(1) ≤ r < r*(s); (s−r)[1/(1−r)−1−w] if r < r*(1).
Ψ ≤ 0, Ψ(r,r) = 0, Ψ(1,r) = 1−(1+w)(1−r), and Ψ is C¹ and biconcave for r < 0: ∂_s²Φ₁ = 2χ″(χ−(s−r)χ′) ≤ 0 for r ≥ r*(s), with the tangent property Φ₁−(s−r)∂_sΦ₁ = (χ−(s−r)χ′)²; Φ₁ is affine in r; with d/dr N(t*(r)) = χ′², ∂_r²[(s−r)N(t*(r))] = −2χ′²+2(s−r)χ′³/χ ≤ 0 (χ, χ′ at t*(r) ≥ s); in the last region ∂_r² = −2(1−s)/(1−r)³; the values and the derivatives agree at r*(s), r*(1).
For q̄ ≥ q₁ let f_{q̄}(s,r) = rs+κ′H_{q̄}(s,r)−w[s⁴(1−r)+r⁴(1−s)] on [0,1]², f_{q̄} = Ψ(s,r)+κ′q̄(1−s⁺) for r ≤ 0, r ≤ s ≤ 1, and symmetrically for s ≤ 0, s ≤ r ≤ 1. Let f be min(f_{q₁},E) for max(s,r) < 1 and f = E otherwise.
*f_{q̄} is biconcave for max(s,r) ≤ 1.* By symmetry consider vertical lines. For 0 < s < 1 the slope at r = 0− is G(s), and at r = 0+ it is, as H_{q̄} ≤ H+(q̄−q₁)(1−s)(1−r) with equality at r = 0, by (1.1) and s⁴/12 ≤ I(s) at most
  s+κ′H_r(s,0+)+ws⁴ ≤ G(s)−κ′A(s). (1.2)
For s = 0 the slopes are 0 and −κ′q̄; for s < 0 at r = s they are −N(t*(s)) ≥ 0 and N(t*(s)) ≤ 0 (similarly for s < r*(1)), and at r = 0 the slope decreases by κ′q̄. Since f_{q̄} = E if s = 1 or r = 1, min(f_{q̄},E), continued by E, is biconcave on ℝ² (E has the same slope on both sides of these lines). So f is biconcave, (Y1) holds, and (Y2) too.

*(c) The hull.* Let 0 < p ≤ 1, q̃ = p(1+2κ)/(1+κ^{1/2}), q̄ = max(q̃,q₁). Then X_p[f] ≤ min(f_{q̄},E) (continued by E): this function is biconcave and ≥ f; for r = s ≤ 0 it is ≥ κ′q̄ ≥ κp (or E = 1); for r = s ∈ (0,1), H_{q̄}(r,r) ≥ q̄(1−r)², so f_{q̄}(r,r) ≥ (1−2w)r²+κ′q̄(1−r)² ≥ κ′q̄(1−1.4κ) ≥ κp for small κ.
*Bound for q̃.* Let p = f(z₊) > 0. If a coordinate of z₊ is ≤ 0, then p ≤ κ′q₁ and q̃ ≤ q₁. If z₊ ∈ (0,1]², q the product: for q ≥ q₁, H(z₊) ≤ E1(z₊) ≤ q log₂(1/q) ≤ qΛ, so p ≤ q(1+2δ), q̃ ≤ q; for q < q₁, H(z₊) ≤ q log₂(1/q)+q₁ ≤ q₁Λ and q̃ ≤ q₁. So always q̄ ≤ max(q,q₁).

*(d) (Y3).* Where f(z) = E(z), (Y3) follows from f, X_p[f] ≤ E and the concavity of E. So let max(z) < 1, f(z) = f_{q₁}(z), and by symmetry let z = (s,r), z± = (s,r±), s < 1. If r₋ > 1, then X_p[f](z₋) = f(z₋): concavity. If r₊ > 1, let W = X_{p₁}[f](s,·), p₁ = f(s,1) ≥ p; the line through (r₊,E(z₊)) and (r₋,W(r₋)) is at most E(s,1) at 1, so its value at r is at most ½E(s,1)+½W(2r−1) (W is concave, W(1) = E(s,1)): this is the case r₊ = 1. So let r± ≤ 1. If q̄ = q₁, use concavity. Let q̄ = q̃ > q₁; then s, r₊ > 0 and q̃ ≤ q = sr₊. Let P(·) = f_{q₁}(s,·), a concave function on (−∞,1], and e = κ′(q̃−q₁)(1−s) ≥ 0.
 – r₋ ≥ 0: rs is affine on the line, −w[…] is concave, and H(z) ≥ ½H(z₊)+½H_q(z₋) ≥ ½H(z₊)+½H_{q̃}(z₋).
 – r₋ < 0 ≤ r: here f_{q̃}(z₋) = P(r₋)+e. By the first case with z₋ = (s,0), P(½r₊) ≥ ½P(r₊)+½P(0)+½e. The slope of P is ≤ G(s) on [0,1] and ≥ G(s) for r < 0. So P(r) ≥ P(½r₊)−½|r₋|G(s), P(r₋) ≤ P(0)−|r₋|G(s), and P(r) ≥ ½P(r₊)+½(P(r₋)+e).
 – r < 0: let g ≥ G(s) be the slope of P at r−. P(r₋) ≤ P(r)−(r₊+|r|)g, P(0) ≤ P(r)+|r|g, P(r₊) ≤ P(0)+r₊P′(0+). By (1.2) P(r₊)+P(r₋) ≤ 2P(r)−r₊(g−P′(0+)) ≤ 2P(r)−κ′r₊A(s) ≤ 2P(r)−e, as e ≤ κ′q(1−s).
So (Y3) holds, and y ≤ f.

*(e) Back to u, v.* rs−uv−w[u(1−v)+v(1−u)] is bilinear in (u,v) with the values w²/(1+w)², −w²/(1+w), −w²/(1+w), 0 at (0,0), (1,0), (0,1), (1,1). As s ≥ u, 1−r = (1−v)/(1+w): −ws⁴(1−r) ≤ −wu⁴(1−v)+w²u(1−v)/(1+w), and similarly for the other term. The sum is ≤ δ²[(1−v)g1(u)+(1−u)g1(v)]+w²(1−u)(1−v). By (1.1), H_r(s,·) ≤ ΛA(s) ≤ Λ(1−u), and r−v ≤ w(1−v); so H(s,r) ≤ H(u,v)+2wΛ(1−u)(1−v) ≤ h(u,v)+(q₁+2wΛ)(1−u)(1−v). Since κ′q₁+2κ′wΛ+w² ≤ 5κδ for small κ, the claim follows. ∎

## 2. The limit problem

*Data.* π = π_t(x), 0 < t ≤ 1, is 1-periodic and lower semicontinuous in x, Borel in t, |π| ≤ 1; θ is the phase; H_t(η) = η[−A(t)log₂η+π_t(θ−log₂η)]. For η ≥ t²/4 let ρ_j = ρ_j(t,η) = t(2^{j+1}η−t²/2) ≥ 0, j ≥ 0. Iteration of J(t,η) = ½J(t,2η)+½c_{ρ₀}(t) with J ~ H_t at infinity and c_ρ = ρ(1−t)+tK_ρ gives (the terms A(t)η cancel)
  J[K](t,η) = H_t(η)−½A(t)t²+tΣ_{j≥0}2^{−j−1}K_{ρ_j}(t). (2.1)
Let F_ρ[K](t) = sup_{η≥t²/4}(J[K](t,η)−c_ρ(t))/η. (LP) means K_ρ(t) = ∫_t^1F_ρ[K](s)ds. Let w(ρ) = (1+ρ)^{1/2}. Since ρ_j ≤ 2^{j+1}η and Σ_{i≥1}2^{−i/2} < 2.5,
  Σ_j2^{−j−1}w(ρ_j) ≤ 1+2.5η^{1/2}, (t/η)(1+2.5η^{1/2}) ≤ 4/t+5 (η ≥ t²/4). (2.2)

**Lemma 2.1.** (LP) has exactly one solution with K continuous in ρ and sup_{t≥t₀,ρ}|K_ρ(t)|/w(ρ) < ∞ for all t₀ > 0. Moreover, with absolute constants C:
(a) if π¹ ≥ π², then K¹ ≥ K²; (b) K_ρ(t) is nonincreasing in ρ, and K_ρ(t)−K_{ρ′}(t) ≤ (4/t)(ρ′−ρ) for ρ < ρ′; (c) −Cw(ρ) ≤ K_ρ(t) ≤ C for all t ∈ (0,1]; K₀(0+) exists, and |K₀(t)−K₀(0+)| ≤ Ct(1+log(1/t)); (d) if π^{(n)} ↑ π pointwise, then K^{(n)} ↑ K and P[π^{(n)}](θ) → P[π](θ).
*Proof.* J[K](t,·) is lower semicontinuous, so the supremum may be taken over η = rt²/4, r ≥ 1 rational; F_ρ[K] is Borel in t. By (2.2) |F_ρ[K]−F_ρ[K′]| ≤ (8/t+5)w(ρ)sup_{ρ′}|K_{ρ′}−K′_{ρ′}|/w(ρ′); F_ρ[0] is bounded by C_{t₀}w(ρ) (upper bound: −A log₂η ≤ A log₂(4/t²); lower bound: η = 1+ρ), and |F_ρ[K]−F_{ρ′}[K]| ≤ (4/t²)|c_ρ−c_{ρ′}|. So Picard iteration on [t₀,1] gives existence and uniqueness.
(a) Let D = K²−K¹, ω(t) = sup_ρD_ρ(t)⁺/w(ρ). Where D_ρ > 0, c²_ρ−c¹_ρ = tD_ρ > 0, so F²_ρ−F¹_ρ ≤ sup_η(t/η)Σ2^{−j−1}D_{ρ_j}⁺ ≤ (4/t+5)ω. As D_ρ(1) = 0, D_ρ(t)⁺ ≤ ∫_t^1(4/s+5)ω(s)ds; divide by w(ρ) ≥ 1, take the supremum: ω = 0 by Gronwall.
(b) Let E = K_{ρ′}−K_ρ. Where E > 0, c_{ρ′} > c_ρ, so F_{ρ′} ≤ F_ρ; hence E⁺ = 0. Then c_{ρ′}−c_ρ ≤ ρ′−ρ, F_ρ−F_{ρ′} ≤ (4/t²)(ρ′−ρ); integrate.
(c) By (b) Σ2^{−j−1}K_{ρ_j} ≤ K₀, so F₀ ≤ sup_η(−A log₂η+π) ≤ A log₂(4/t²)+1, which is integrable; so K_ρ ≤ K₀ ≤ C. For the lower bound let ω(t) = sup_ρ(K_ρ(t))⁻/w(ρ). Where K_ρ < 0, η = 1+ρ gives by (2.2) F_ρ ≥ −C(1+log₂(1+ρ))−(1/η)(1+2.5η^{1/2})ω ≥ −Cw(ρ)−4ω. So ω(t) ≤ C+4∫_t^1ω, ω ≤ Ce⁴. With η = 1, F₀(t) ≥ −C. So |F₀(t)| ≤ C(1+log(1/t)).
(d) By (a) K^{(n)} increases to some K^∞ ≤ K, and by (b), (c) K^∞ is continuous in ρ, with the same bounds. For fixed t, F_ρ^{(n)}[K^{(n)}] → F_ρ[K^∞]: "liminf ≥" holds for each η separately, and "limsup ≤" because J^{(n)}[K^{(n)}] ≤ J[K^∞] and t(K^∞_ρ−K^{(n)}_ρ)/η ≤ (4/t)(K^∞_ρ−K^{(n)}_ρ) → 0. By dominated convergence K^∞ solves (LP), so K^∞ = K. By the last bound in (c), which is uniform in n, P[π^{(n)}] → P[π]. ∎

**Lemma 2.2.** Let π = lim S_out. Then H_t is concave in η, π_t(x) is Lipschitz in x with an absolute constant, and P[π] is continuous on ℝ/ℤ.
*Proof.* With v = 2^{−N−θ}η, 2^{N+θ}h(t,v)−A(t)(N+θ)η = η[−A(t)log₂η+S_out(t,v)] is concave in η and tends to H_t(η) as N → ∞. H_t is concave and |H_t| ≤ C on [½,4], so |H_t′| ≤ C on [1,2]; this gives the Lipschitz bound for π_t(θ−log₂η). Let |θ−θ′| = e. The data for θ′ and θ differ by at most Ce. If the data are increased by Ce, then F increases by at most Ce+(4/t+5)ω, ω as in (a); by Gronwall K₀(t₀) changes by at most C(t₀)e. With the last bound in (c), P is continuous. ∎

## 3. Theorem L

### 3.1 Exact inequalities
Let χ(t) = t+½δA(t), so χ′ = 1+δ(½−t) ∈ [1−δ/2,1+δ/2], χ″ = −δ; σ(t) = 1−∫_t^1χ′², Φ(t,v) = χ(t)²−(t−v)σ(t) (0 ≤ t ≤ 1, v ∈ ℝ), v*(t) = t−χ/χ′ = −δt²/(2χ′(t)), ℓ = t−v* = χ/χ′, so t ≤ ℓ ≤ t+δ. With B(t) = ∫_t^1(½−x)²dx ≥ 0 we have σ = t+δA−δ²B, and since ¼A²+tB = g1(t) = (t−t⁴)/12,
  Φ(t,v) = v(t+δA(t))+δ²(g1(t)−vB(t)). (3.1)
Φ is affine in v with slope σ, Φ(1,v) = v. With N̄ = Φ(t,v*)/ℓ = χχ′−σ we get N̄′ = χχ″ = −δχ, σ+N̄ = χχ′, and (v*)′ = χχ″/χ′² = −δχ/χ′² < 0.
For t ∈ (0,1], η ∈ ℝ, ρ ≥ 0 (δρ ≤ 1) let
  J(t,η) = (y−Φ)(t,v*(t)+δη)/(κδ), c_ρ(t) = (X_{δρ}−Φ)(t,v*(t))/(κδ), m_ρ = (c_ρ−ρ)/ℓ, K^κ_ρ = ρ+m_ρ.
So c_ρ = (1−ℓ)ρ+ℓK^κ_ρ. c_ρ and K^κ_ρ are continuous in (t,ρ) and locally Lipschitz in t; X₀ = y gives c₀(t) = J(t,0).

**Lemma 3.1.** (a) For all ρ, for almost every t ∈ (0,1) and all η > 0: −(K^κ_ρ)′(t) ≥ [J(t,η)−c_ρ(t)]/(χ′η)+δm_ρ/χ′. Moreover K^κ_ρ(1) ≥ 0.
(b) If 0 ≤ v₊ := v*(t)+2δη ≤ 1, then J(t,η) ≥ ½J(t,2η)+½c_ρ(t) with ρ = tv₊/δ = t(2η−t²/(2χ′)).
(c) If v = v*(t)+δη ∈ (0,1] and η′ = v/δ = η−t²/(2χ′), then J(t,η) ≥ η′[−A(t)log₂η′+S_out(t,δη′)]−Λg1(t).
*Proof.* (a) Let X = X_{δρ}, N(t) = (X(t,v*(t))−κδρ)/ℓ(t); so N−N̄ = κδm_ρ. Let t be a point of differentiability, s < t, s → t; v*(s) > v*(t). X ≥ κδρ at (v*(s),v*(s)), and X is concave in the first variable, so N(s) ≥ (X(t,v*(s))−κδρ)/(t−v*(s)). By concavity in the second variable X(t,v*(s)) ≥ (1−λ)X(t,v*(t))+λX(t,v*(t)+δη), λ = (v*(s)−v*(t))/(δη). There is equality at s = t; so the derivatives with respect to −s satisfy
  −N′(t) ≥ |(v*)′|{[X(t,v*+δη)−X(t,v*)]/(δηℓ)+N/ℓ}.
Here X(t,v*+δη) ≥ y = Φ+κδJ(t,η), X(t,v*) = Φ+κδc_ρ, and Φ has slope σ. So −N′ ≥ (|(v*)′|/ℓ){σ+N+κ(J−c_ρ)/η}. As −N̄′ = δχ = (|(v*)′|/ℓ)(σ+N̄) and |(v*)′|/ℓ = δ/χ′, subtraction and division by κδ give the claim. For t = 1, X(1,v*) = v* = Φ(1,v*), so c_ρ(1) = 0, m_ρ(1) = −ρ/ℓ(1) ≥ −ρ.
(b) (Y3) with z₊ = (t,v₊), z₋ = (t,v*); y(z₊) ≥ tv₊ = δρ, X is monotone in p, Φ(t,·) is affine. If v₊ = 0, use concavity.
(c) By Proposition 1.3 y ≥ tv+κv[A log₂(1/v)+S_out(t,v)]; by (3.1) Φ ≤ tv+δvA+δ²g1. Divide the difference by κδ; δ/κ = Λ and log₂(1/v)−Λ = −log₂η′. ∎

### 3.2 The data
Let κ → 0 along a sequence with Λ mod 1 → θ. Fix n₀ ≥ 1, ε ∈ (0,½). Let π⁰_t(x) = S_out(t,2^{−n₀−x}) for 0 ≤ x < 1, 1-periodic. By Proposition 1.2
  S_out(t,v) ≥ π⁰_t(log₂(1/v)) for 0 < v ≤ 2^{−n₀}, (3.2)
and π⁰ is lower semicontinuous in x (at the integers it jumps up from the left side: S_out(t,2^{−n₀−1}) ≥ S_out(t,2^{−n₀})). Let π̂_t(x) = min_{|x′−x|≤ε}π⁰_t(x′), and let K = K_ρ(t) be the solution of (LP) with the data π̂ and the phase θ. C denotes constants independent of κ, t, ρ, η, n₀, ε; "κ small" may depend on n₀, ε, and on t₀ where t₀ occurs. Let R = 3Λ³. (All powers of Λ times δ tend to 0.)

**Lemma 3.2.** Let t₀ > 0, and let t ≥ t₀, t²/4 ≤ η ≤ Λ⁴, or t > 0 and 1 ≤ η ≤ Λ⁴. Let η̂ = (1+δ)η, M = min{i ≥ 0: 2^iη ≥ Λ³}, ρ̂_j = t(2^{j+1}η̂−t²/(2χ′)). For κ small, 0 ≤ ρ̂_j ≤ R for j < M, and
  J(t,η̂) ≥ H_t[π̂](η)−½A(t)t²+ℓΣ_{j<M}2^{−j−1}K^κ_{ρ̂_j}(t)−CηΛ^{−2}. (3.3)
*Proof.* 1/χ′ ≤ 1+δ, so η̂ ≥ t²/(4χ′) and ρ̂_j ≥ 0; ρ̂_j ≤ 2^{j+1}η̂ ≤ (1+δ)2^Mη, and 2^{M−1}η < Λ³ if M ≥ 1; so ρ̂_j ≤ 2(1+δ)Λ³ ≤ R for j < M. By Lemma 3.1(b), J(t,η̂) ≥ 2^{−M}J(t,2^Mη̂)+Σ_{j<M}2^{−j−1}c_{ρ̂_j}(t). Apply Lemma 3.1(c) at 2^Mη̂, η′ = 2^Mη̂−t²/(2χ′) ≥ Λ³−1. Then δη′ ≤ 2^{−n₀}, and log₂(1/(δη′)) = Λ−M−log₂η+O(Λ^{−3}) differs from θ−log₂η, modulo 1, by at most ε if κ is small. So S_out(t,δη′) ≥ π̂_t(θ−log₂η) by (3.2). As 2^{−M} ≤ ηΛ^{−3} and 2^{−M}η′ = η+O(ηΛ^{−3}), 2^{−M}J(t,2^Mη̂) ≥ η[−A(t)(M+log₂η)+π̂_t(θ−log₂η)]−CηΛ^{−2}. Finally c_{ρ̂} = (1−ℓ)ρ̂+ℓK^κ_{ρ̂} and (1−ℓ)ρ̂_j ≥ A(t)2^{j+1}η−½A(t)t²−δ−δ2^{j+2}η, so Σ_{j<M}2^{−j−1}(1−ℓ)ρ̂_j ≥ MA(t)η−½A(t)t²−δ−2δMη. The terms MA(t)η cancel, and δ+2δMη ≤ ηΛ^{−2} for κ small. ∎

### 3.3 Comparison with the solution of (LP)

**Lemma 3.3 (a priori bound).** For κ small, K^κ_ρ(t) ≥ −C₁w(ρ) for 0 < t ≤ 1, 0 ≤ ρ ≤ R.
*Proof.* Let ω₁(t) = sup_{0≤ρ≤R}K^κ_ρ(t)⁻/w(ρ), a finite continuous function on (0,1]. Fix ρ ≤ R, η = 1+ρ ≤ Λ⁴. Where K^κ_ρ < 0 we have c_ρ ≤ ρ and m_ρ ≥ K^κ_ρ−R. By (3.3), (2.2) (for ρ̂_j ≤ 2^{j+1}η̂) and |π̂| ≤ 1, J(t,η̂)/η ≥ −C(1+log₂(1+ρ))−Cω₁. So Lemma 3.1(a), with η̂, gives −(K^κ_ρ)′ ≥ −Cw(ρ)−Cω₁w(ρ)−1. As K^κ_ρ(1) ≥ 0, ω₁(t) ≤ C+C∫_t^1ω₁(s)ds. Use Gronwall's lemma. ∎

**Lemma 3.4.** Let t₀ ∈ (0,1). As κ → 0, sup{(K_ρ(t)−K^κ_ρ(t))⁺/w(ρ): t₀ ≤ t ≤ 1, 0 ≤ ρ ≤ R} → 0.
*Proof.* Let d_ρ = K_ρ−K^κ_ρ, ω(t) = sup_{0≤ρ≤R}d_ρ(t)⁺/w(ρ). Fix ρ ≤ R and t ≥ t₀ with d_ρ(t) > 0, for which Lemma 3.1(a) holds. Then −C₁w(ρ) ≤ K^κ_ρ(t) < K_ρ(t) ≤ C.
*Choice of η.* Let η ≥ t²/4 with (J[K](t,η)−c_ρ[K])/η ≥ F_ρ[K](t)−Λ^{−1}. If η > Λ⁴, replace η by 2^{−i}η ∈ (½Λ⁴,Λ⁴]: π̂ does not change, −A log₂η increases, and all other terms of (J[K]−c_ρ[K])/η are O((1+R+η^{1/2})/η) = O(Λ^{−1}). So we may take η ≤ Λ⁴, with an error CΛ^{−1}.
*Comparison.* In (2.1), Σ_{j≥M}2^{−j−1}K_{ρ_j} ≤ C2^{−M} ≤ CηΛ^{−3}, and |ρ̂_j−ρ_j| ≤ 5δΛ³ for j < M; so by Lemma 2.1(b) K_{ρ_j} ≤ K_{ρ̂_j}+C(t₀)δΛ³. Further tK_{ρ̂}−ℓK^κ_{ρ̂} = t d_{ρ̂}−(ℓ−t)K^κ_{ρ̂} ≤ tω w(ρ̂)+δC₁w(ρ̂). With (3.3) and (2.2) (ρ̂_j ≤ 2^{j+1}η̂)
  J[K](t,η) ≤ J(t,η̂)+tω(t)(1+3η^{1/2})+CηΛ^{−2} (κ small).
Also c_ρ−c_ρ[K] = −(ℓ−t)ρ−t d_ρ+(ℓ−t)K^κ_ρ ≤ Cδ. Hence (J(t,η̂)−c_ρ)/η ≥ F_ρ[K](t)−(4/t+6)ω(t)−CΛ^{−1}. Now apply Lemma 3.1(a) with η̂: χ′η̂ = η(1+O(δ)), |F_ρ[K](t)| ≤ C(t₀)w(ρ), δ|m_ρ| ≤ Cδ(1+R), and therefore −(K^κ_ρ)′ ≥ F_ρ[K](t)−(4/t+7)ω(t)−CΛ^{−1} for κ small. (If the left-hand quantity (J−c_ρ)/η is larger than this bound, the inequality is only better.) As −K_ρ′ = F_ρ[K], we get −d_ρ′ ≤ (4/t+7)ω+CΛ^{−1} almost everywhere on {d_ρ > 0}. Since d_ρ(1) ≤ 0, d_ρ(t)⁺ ≤ ∫_t^1[(4/s+7)ω(s)+CΛ^{−1}]ds. Divide by w(ρ) ≥ 1 and take the supremum; Gronwall's lemma gives ω ≤ C(t₀)Λ^{−1} on [t₀,1]. ∎

### 3.4 The vertex

**Theorem L.** Let π = lim S_out. Then liminf_{κ→0}(T−Λ−P[π](Λ mod 1)) ≥ 0.
*Proof.* P[π] is continuous and periodic (Lemma 2.2), so it is enough to show liminf(T−Λ) ≥ P[π](θ) if Λ mod 1 → θ. Let n₀, ε, K be as in 3.2, t₀ ∈ (0,1), t₁ = Λ^{−1/2} < t₀.
*From t₀ to t₁.* By (3.3) with η = 1 and Lemma 3.3, J(t,1+δ) ≥ −C₂ for all t ∈ (0,1). So for almost every t ≤ t₀, by Lemma 3.1(a) for ρ = 0 (m₀ = K^κ₀, c₀ = ℓK^κ₀), −(K^κ₀)′ ≥ −2C₂−3t₀(K^κ₀)⁺−1 for small κ. By Lemma 3.4 K^κ₀(t₀) ≥ K₀(t₀)−o(1), and K₀(t₀) ≤ C. So k := min(K^κ₀(t₁),C) ≥ K₀(t₀)−o(1)−C₃t₀; k is bounded below by Lemma 3.3.
*Points with y > 0.* Let v = −V, 0 ≤ V ≤ |v*(t₁)|. By concavity of y(t₁,·) on [v*,v*+(1+δ)δ] and affinity of Φ, (y−Φ)(t₁,v) ≥ κδ[(1−λ)c₀(t₁)+λJ(t₁,1+δ)], λ ≤ |v*(t₁)|/δ ≤ t₁². As c₀ = ℓK^κ₀ ≥ ℓk and t₁ ≤ ℓ ≤ t₁+δ, the bracket is ≥ t₁k−Ct₁². By (3.1) (−vB ≥ 0) Φ(t₁,−V) ≥ −V t₁(1+δ)+δ²t₁(1−t₁³)/12. So y(t₁,−V) > 0 if
  V(1+δ) < δ²/12+κδk−C(δ²t₁³+κδt₁).
Here δ²t₁³ = κδΛt₁³ = κδΛ^{−1/2} = κδt₁. So we may take V = (1−δ)[δ²/12+κδ(k−C₄Λ^{−1/2})]; for small κ this is in [0,|v*(t₁)|], because δ²/12 = κδΛ/12 dominates κδ, and |v*(t₁)| ≥ δ/(3Λ) is much larger than δ². Since −V ≤ t₁ and y(t₁,−V) > 0, Section 0 gives −V > u*. By (0.1) and δ = κΛ
  T² = 12|u*|/κ² > 12V/κ² = (1−δ)[Λ²+12Λ(k−C₄Λ^{−1/2})],
so T ≥ Λ+6k−o(1), and liminf(T−Λ) ≥ 6K₀(t₀)−6C₃t₀. Let t₀ → 0: liminf(T−Λ) ≥ P[π̂](θ).
*The limit of the data.* Let π̂ = π̂^{(n)} belong to n₀ = n, ε = 1/(2n+1). By Proposition 1.2 π⁰ increases with n₀; so π̂^{(n)} increases with n. Its limit is π: it is ≤ π, and for fixed m and n ≥ m, π̂^{(n)}_t(x) ≥ min_{|x′−x|≤1/(2n+1)}π⁰^{(m)}_t(x′) → π⁰^{(m)}_t(x) (lower semicontinuity), and π⁰^{(m)} ↑ π. By Lemma 2.1(d) P[π̂^{(n)}](θ) → P[π](θ). ∎

*Remark (used in Section 5).* The proof shows liminf(T−Λ) ≥ P[π′](θ) for every admissible datum π′ ≤ lim S_out. By Lemma 2.1(a) a lower bound for S_out(t,2^{−n₀−x}) at one level n₀ is enough for a lower bound of P[lim S_out].

## 4. Two phases with different limits ⇒ not definable

**Proposition 4.1.** Let θ₁, θ₂ be such that l₁ := liminf(T−Λ) along Λ ≡ θ₁ (mod 1) is larger than l₂ := limsup(T−Λ) along Λ ≡ θ₂ (mod 1), κ → 0. Then for no ε > 0 is C(Q), 1 < Q < 1+ε, definable (with parameters) in an o-minimal expansion of the real field.
*Proof.* Suppose that C on (1,1+ε) is definable in such a structure 𝔐. Then T, as a function of κ ∈ (0,κ₀), Q = 1/(1−κ), is definable in 𝔐.
*T ~ Λ.* By the monotonicity theorem T is monotone or constant for small κ. Λ is a continuous decreasing function of κ near 0 and Λ → ∞ (κ = 2^{−Λ}/Λ). So each of the two phases occurs once while Λ grows by 1. Since l₁ > −∞, T ≥ Λ−C at the small κ with phase θ₁; so T is unbounded, hence nonincreasing in κ, and T ≥ Λ−C−1 for all small κ. Since l₂ < ∞, T ≤ Λ+C at the small κ with phase θ₂, and T ≤ Λ+C+1 for all small κ, again by monotonicity. So T−Λ is bounded, and as Λ+log₂Λ = log₂(1/κ), T/log₂(1/κ) → 1.
*exp is definable.* By C. Miller's dichotomy (Exponentiation is hard to avoid, Proc. Amer. Math. Soc. 122 (1994), 257–259; the case of the real field), either exp is definable in 𝔐, or 𝔐 is polynomially bounded, and then for every definable f: (0,κ₀) → ℝ that is not 0 near 0 there are c ≠ 0 and r ∈ ℝ with f(κ) = (c+o(1))κ^r (C. Miller, Expansions of the real field with power functions, Ann. Pure Appl. Logic 68 (1994), 79–94). T(κ) ~ log₂(1/κ) has no such asymptotics: r < 0 gives a power, r ≥ 0 a bounded function. So exp, log₂ are definable.
*Conclusion.* Λ is defined by Λ ≥ 2, κΛ = 2^{−Λ}; so Λ, and T−Λ, are definable functions of κ. By the monotonicity theorem the bounded function T−Λ has a limit as κ → 0. So l₁ = l₂, a contradiction. ∎

With Theorem L and Theorem U: if P[lim S_out](θ₁) > P[π](θ₂) for an admissible π ≥ S_out, then l₁ ≥ P[lim S_out](θ₁) > P[π](θ₂) ≥ l₂, and Proposition 4.1 applies.

## 5. The first number

**Theorem 5.1 (computer-assisted).** P[lim S_out](log₂(5/4)) ≥ 1.26918.

The bound is a finite computation (programs `outer2.cpp`, `lp2.cpp` in `n027_def_L_blind_code/`) in which every step replaces a quantity by a lower bound. Rounding errors of the double precision arithmetic are not enclosed by interval arithmetic; they are covered by explicit margins (below).

### 5.1 Lower bounds for h
At level k = 0,…,10 the program keeps numbers h_k(i,j) at the nodes (i,j)2^{−k}/N, 0 ≤ i,j ≤ N, of the square [0,2^{−k}]². They are lower bounds of h, because they start from 0 (or from values of a coarser lattice or of level k−1, extended by averages: h is biconcave) and are changed only by
 – chords on horizontal and vertical lines, and the symmetry h(u,v) = h(v,u);
 – jumps 2h(z) ≥ h(z₊)+h_q(z₋), q the exact product of the coordinates of z₊, with a lower bound for h_q(z₋).
*Lower bounds for h_q.* Let α be a lower bound of h, and start at the nodes with α+βq, β = 0 inside, and α = 0, β = 1−u at (u,0), β = 1−v at (0,v). Chords of such functions keep the property α+βq ≤ h_q for *all* q ≥ 0 (h_q is biconcave, and h_q ≥ h). The chords are chosen as the biconcave hull for a node q_l of a geometric grid (64 nodes per octave), and the pair (α,β) is then used for all q next to q_l. For q < 4^{−k}/128, and at the levels k ≥ 6, only the chords from (u,0) on the line u are used.
By Proposition 1.2, for v = 2^{−k}j/N, h_k/v−A(t)log₂(1/v) ≤ S_out(t,v) ≤ π_t(log₂(1/v)), π = lim S_out, for all nodes t, and for t between two nodes if h_k is interpolated linearly (h(·,v) is concave).

### 5.2 A lower bound for the solution of (LP)
Let 2^θ = 5/4. For t ∈ [2^{−k−1},2^{−k}] use the m values v_p = 2^{−k}(m+p)/N, 0 ≤ p < m, and the heights η_e = 2^n(5/4)(m+p)/N, n ∈ ℤ. Since log₂(1/v_p) ≡ θ−log₂η_e (mod 1) and log₂(1/v_p)+log₂η_e = θ+n+k,
  H_t(η_e)/η_e ≥ h_k(t,v_p)/v_p−(θ+n+k)A(t). (5.1)
*Affine minorants.* The program keeps finitely many pairs (a_i,S_i), S_i ≤ 0, with K_ρ(t) ≥ a_i(t)+S_i(t)ρ for all ρ ≥ 0; at t = 1 a_i = S_i = 0. In a step [τ,T] the pair i uses one height η = η_{e(i)} ≥ T²/4, and a_i, S_i solve
  −a′ = (J_*(t,η)−ta)/η, −S′ = −((1−t)+tS)/η, (5.2)
where J_*(·,η) ≤ J[L](·,η), L = the maximum of all minorants (and of the a priori bound below). Then a_i+S_iρ satisfies −∂_t(a_i+S_iρ) ≤ (J[L]−c_ρ[a_i+S_iρ])/η, and the proof of Lemma 2.1(a), applied to L_ρ−K_ρ, gives L ≤ K. Between two steps a pair may be replaced by the pair of a neighbour.
*A priori bound.* K_ρ(t) ≥ −(1−t)(2.2+log₂(1+ρ)): with η = 1+ρ, π ≥ −A and Σ2^{−j−1}log₂(1+2^{j+1}η) ≤ 2+log₂(1+η) the right side of (LP) for this function is ≥ −¼log₂(1+ρ)−9/8−1 ≥ −(2.2+log₂(1+ρ)).
*J_*.* By (2.1), J = H_t+D, D(t,η) = ½D(t,2η)+½[tK_{ρ₀}(t)−½A(t)t²], tρ₀ = 2ηt²−½t⁴. For the largest heights (η > 2^{25}) D ≥ −½At²−A(t)(4.2+log₂(1+η)) by the a priori bound. Downwards, K_{ρ₀}(t) is replaced by a_q+(T−t)α_q+(S_q+(T−t)σ_q)ρ₀ with one minorant q = q(e), where α_q, σ_q are numbers that are checked to be lower bounds of −a_q′, −S_q′ on the whole step. The result is an explicit polynomial in t; it is at least its chord on [τ,T] minus ⅛(T−τ)²·max|second derivative|, with
  |second derivative of the bracket| ≤ 2|α_q|+(4η+6T²)(|S_q|+(T−τ)|σ_q|)+2(4ηT+2T³)|σ_q|+3T+6T².
In H_t/η the first term of (5.1) is linear on the step (the steps respect the lattice in t), and A(t) = chord+(t−τ)(T−t) exactly. So J_*(t,η)/η is a known polynomial j(t) of degree 2.
*The step.* With y = (t²−τ²)/(2η), X = y(T): a(τ) = a(T)e^{−X}+∫_τ^Tj e^{−y}dt, S(τ) = S(T)e^{−X}−∫_τ^T((1−t)/η)e^{−y}dt, and 0 ≤ e^{−y}−(1−y) ≤ ½X². The integrals with 1−y are polynomials of degree ≤ 4 and are computed exactly by the Gauss formula with 3 points; the remainders max|j|·½X²(T−τ) and ½X²(T−τ)/η are subtracted.
*The rates.* r = −a′ = j−(t/η)a, r′ = j′−a/η+(t/η)r. A bound R_m with |r(T)|+(T−τ)Q ≤ R_m, Q the resulting bound for |r′|, gives |r| ≤ R_m on the step, and r ≥ r(T)−(T−τ)(sup r′)⁺; −S′ ≥ −((1−τ)+τS(T))/η. If one of the used numbers α_q, σ_q is larger than the bound found in this way, it is lowered and the step is repeated. The choice of e(i) and q(e) influences only the quality of the bound.
*The end.* At t_e = 5·10^{−4} use η = 1: H_t(1) ≥ −A(t), D(t,1) ≥ −½t³−5.2t; so K₀(0+) ≥ a₀(t_e)−½(6.3+a₀⁺)t_e².
*Margins.* All numbers are bounded combinations of numbers of moderate size. In each step 4·10^{−15}(1+|a|), 10^{−15}(1+|S|) and, for the rates, 10^{−13}(1+|r|)+10^{−14}(T/η)|a| are subtracted, h_k/v is lowered by 10^{−12}(1+h_k/v), and the result by 10^{−9}; the accumulated rounding errors are much smaller.

### 5.3 Results
Lower bounds for P[lim S_out](log₂(5/4)) (N: lattice; m: phases per octave; ν: at most T/ν per step; R: ρ-nodes per octave):

| N | m | ν | R | bound |
|---|---|---|---|---|
| 128 | 32 | 4000 | 64 | 1.269063 |
| 256 | 64 | 1000 | 64 | 1.269115 |
| 256 | 64 | 2000 | 64 | 1.269147 |
| 256 | 64 | 4000 | 64 | 1.269155 |
| 512 | 64 | 4000 | 64 | 1.269171 |
| 512 | 128 | 4000 | 64 | 1.269178 |
| 512 | 128 | 8000 | 128 | **1.2691827** |

The step-size error is of second order; the values increase with N, m, the number of ρ-nodes and 1/step, as they must. This agrees with the numerical value 1.26922 of the statements file. For log₂(7/4) the same program gives the lower bound 1.268868 (statements file: 1.26891); this is not used. A first version of the second program, with a first-order scheme and other data structures, gave 1.268502 from a weaker lattice function (only the chords from (u,0)); `lp2` gives 1.268515 from the same data.

## 6. Summary for a hostile reader

*Main idea of Theorem L.* Let Φ be the explicit profile function of Section 3.1 (affine in v, with the free boundary v*(t) = −δt²/(2χ′)). For the exact function y, the deviations c_ρ (on the free boundary, with the diagonal raised to κδρ) and J (at the height v*+δη), in units of κδ, satisfy *exact* inequalities: concavity in the two variables gives −(K^κ_ρ)′ ≥ (J−c_ρ)/(χ′η)+δm_ρ/χ′, a jump gives J(t,η) ≥ ½J(t,2η)+½c_ρ. These are the equations of (LP) with ≥. The outer function enters only through y ≥ uv+κh at heights ≥ Λ³δ. The limit problem is a cooperative system, so Gronwall's lemma gives the comparison. The vertex is read off at t = Λ^{−1/2}.

*Points to check first.*
1. Lemma 3.1(a): the derivative along the free boundary (three identities: N̄′ = −δχ, σ+N̄ = χχ′, |(v*)′|/ℓ = δ/χ′).
2. Lemma 3.2: the cancellation of MA(t)η, and the phase of the outer function with only monotonicity in n and lower semicontinuity in x.
3. Lemma 2.1(c): the bounds are uniform as t → 0; without this P would not depend continuously on the data.
4. Proposition 1.4 (d): the case r < 0, where (1.2) is used with the extra term κ′A(s).
5. Section 5: which quantities are lower bounds on the whole step (the numbers α_q, σ_q), and the use of (α,β) for all q.

*Verdicts.* (1) Facts on the outer function, lower and upper comparison: PROVED. The upper comparison holds with 5 in place of (log Λ)². (2) Theorem L: PROVED, for all sequences κ → 0 (P is continuous). (3) Two phases: PROVED, with Miller's growth dichotomy as the only quoted theorem. (4) P[lim S_out](log₂(5/4)) ≥ 1.26918: PROVED with computer assistance; double precision with explicit margins, no interval arithmetic. This is larger than 1.26912, the bound for the other phase in the statements file, by 6·10^{−5}.

*Used without proof:* the characterization of g = U(·,·,Q) (given in the N027 statements), my earlier report [S] (its Lemma 1.4 and (4.1)), Miller's theorems. *Not checked:* Theorem U and the second number (task of another reader), novelty, credit. No hints were asked for or read; no second reader has gone through this report.
