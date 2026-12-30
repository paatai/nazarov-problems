Curated by Paata Ivanisvili

# N027: is there an equation in one variable for C(Q)? (constructor D, third text)

**Status: 29 December 2026, 23:29 PT.** Answer so far: **no equation found.** Section 1 is PROVED (by hand, unchecked). Section 2 is NUMERICAL, Section 3 FORMAL; nothing there is proved. d = 1, multipliers ±1. Notation of `constructor_D2.md`: κ = 1−1/Q, y = y_κ = U(Q·,Q)/Q, x_p = x_p[y] (level functions, value κp on the diagonal), Γ(κ) = C(Q)/Q; "line" = horizontal or vertical line; "jump" P = ½(P₊+P₋): P₊ is the heavy child, P₋ the light one.

## 1. What is proved

**Proposition 1 (C(Q) as a supremum of explicit rational functions of κ).** Γ(κ) = sup_τ α_κ(τ)/B_κ(τ), where τ runs through the strategies of `constructor_D2.md`, Section 2, that start at (1,1) and have α_κ(τ) > 0,
α_κ(τ) = Σ_e P_eΠ_j(1+κt_j), B_κ(τ) = Σ_e P_e|ξ_e|Π_j(1+κt_j)
(sum over the gain leaves e, product over the jumps above e with e on the heavy side; P_e, ξ_e, t_j do not depend on κ).
*Proof.* By Lemma 1 there and by scaling y_κ(c,c) = sup_τ(α_κ(τ)−cB_κ(τ)). If B_κ(τ) = 0 < α_κ(τ), this would be > 0 for all c. So c < Γ(κ) if and only if c < α_κ(τ)/B_κ(τ) for some τ. ∎

**Proposition 2 (where the children of an optimal jump lie).** Let P = (a,b), a, b > 0, P_± = (a,b_±), P = ½(P₊+P₋), p = y(P₊) > 0, and let the jump be optimal: y(P) = ½y(P₊)+½x_p(P₋). Suppose that y(a,·) is not affine in any neighbourhood of b. Then:
(1) The heavy child is on top (s = Q) by definition of the jump; the light child is **not**: x_p(P₋) > y(P₋), and its weight satisfies s₋ < Q.
(2) y(a,·) is not affine near b₊, and x_p(a,·) is not affine near b₋.
(3) b₊ ≥ 0 and b₋ > 0. So the light child never lies in {min(a,b) ≤ 0}; the heavy child lies there only if b₊ = 0 exactly.
(4) If x_p(a,·) is differentiable at b₋, then y(a,·) is differentiable at b with the same slope. If moreover y(a,·) is differentiable at b₊ and x_p(P₋) at p, then
 y_b(P) = (1+κt)·y_b(P₊) = ∂_bx_p(P₋), κt = ∂_px_p(P₋) (t = probability that the light child dies). (1)
*Proof.* (1) If x_p(P₋) = y(P₋), then y(P) is the mean of y(P₊), y(P₋), and y(a,·) is affine between b₊ and b₋. (2) The first part is Lemma 14 of [R]. Let x_p(a,·) be affine near b₋. Keep P₊; then ½p+½x_p(a,b₋+2δ) ≤ y(a,b+δ) for small δ with equality at δ = 0. A concave function that is ≥ an affine function with equality at an interior point is equal to it; so y(a,·) is affine near b. (3) For b' < 0 all these functions are 1−|a−b'|/2, affine in b'; so b_± < 0 is impossible by (2), and b₋ = 0 is impossible by (1), since x_p = y there. (4) The inequality in the proof of (2) gives ∂_b^−x_p(P₋) ≥ y_b^−(P) ≥ y_b^+(P) ≥ ∂_b^+x_p(P₋). For the other equality keep P₋ and move P₊. ∎

By (1) the slope of y at a top point is the slope at the end of the chain of heavy children times the product of the factors 1+κt_j.

## 2. Numerical facts (Q = 2 unless stated; lattice of mesh 0.025, 81 levels; `code_D/`)

(N1) *One chord is enough.* In all chains of optimal jumps that I followed (nine lines a = const, about 60 jumps; `chain_d.cpp`) the light child P₋ = (a,b₋), a < b₋, uses only the segment on the line b = b₋ from a top point (α,b₋), α < a, to the dead point (b₋,b₋): x_p(P₋) agrees with this chord up to the error of the level interpolation (≤ 2·10⁻³). So numerically y is the least function that is concave on lines, has the known boundary values and satisfies an inequality without auxiliary functions:
2y(a,b) ≥ y(a,b₊)·[1+κ(a−α)/(b₋−α)]+y(α,b₋)·(b₋−a)/(b₋−α), b₊+b₋ = 2b, 0 ≤ α ≤ a < b₋. (2)
(N2) *Why this does not close.* For a ≤ 1.5 nearly all contact points have α = 0 (known values, y = 1−b₋/2 in normalized units). For larger a the first jump has its contact point in the zone where y is affine in b (constructor F's zone b, given by his function φ), but the contact points of the later jumps lie inside the jump zone of α, at new places. So (2) is a triangular recursion in the smaller coordinate for a function of two variables. I found no way to reduce it to finitely many functions of one variable. This agrees with constructor F.
(N3) *Above the jump zone everything is explicit in φ, also below the top.* If (α,b) is in zone b, y(α,b) = φ(α)²−(b−α)σ(α), σ' = −φ'², q = −φ' (constructor F, not normalized), and ϖ = (p(Q−1))^{1/2}, then the level p touches y at (α,b) for b = α+(φ(α)−ϖ)/q(α), and X_p(a,b) = ϖ²−(b−a)[σ(α)−q(α)(φ(α)+ϖ)] for α ≤ a ≤ b. (Tangent from (b,ϖ²) to a parabola in α; grid test: differences ≤ 3·10⁻³.) For p = 0 this is his free boundary.
(N4) *The power at the free boundary is less than 2.* On grids refined at (C,C) down to 5·10⁻⁴ (`zoom.cpp`) U(c,c,Q) = A(C−c)^{p₀} fits with relative errors of 10⁻³ over two decades:

| Q | 1.2 | 2 | 4 |
|---|---|---|---|
| p₀ | 1.78 | 1.54 | 1.37 |
| C(Q) on the grid | 2.4605 | 4.5723 | 10.630 |

So the power 2 in the nondegeneracy theorem is not sharp, and φ(a) ~ (C−a)^{p₀/2} is not linear at C. The reason: jumps occur at all scales near the corner, each doubling of the distance to the corner changes the slope by a factor 1+κt, see (1).

## 3. A one-variable equation at the corner (formal)

If U(C−ξ,C−η,Q) is asymptotically homogeneous of degree p₀ for (ξ,η) → 0, i.e. ~ ξ^{p₀}γ(η/ξ) for ξ > 0 with γ(r) = r^{p₀}γ(1/r) for r > 0, then (2) becomes an equation for the function γ of one variable and the number p₀:
2γ(r) = max over r₊ > r, s ≥ 1 of γ(r₊)·[1+κ(s−1)/(s−r₋)]+s^{p₀}γ(r₋/s)·(1−r₋)/(s−r₋), r₋ = 2r−r₊ < 1, (3)
on the set of r where jumps occur; elsewhere one of the two lines is extremal. Both sides are homogeneous in γ, so p₀ = p₀(κ) is an eigenvalue. This is the closest analogue of the equation for r in the case of arbitrary filtrations that I can offer: it describes the shape of the function at the point that determines C(Q), and the exponent p₀(Q), but **not C(Q) itself**, which depends on the whole function. (My attempts to solve (3) numerically by iteration were unstable; the numbers in (N4) come from the full problem.)

## 4. Is there a formula for Q ↦ C(Q) at all?

Formal expansion for Q → 1 (with constructor F, `NOTE_D_for_F.md`): C(Q)−2Q = (κ²Q/6)(L−log₂L+c(ϑ)+o(1))², L = log₂(1/κ), ϑ = log₂(κL) mod 1. In a model for the inner region c depends on ϑ, with an amplitude of about 10⁻⁴ only. If c is not constant, C is not definable in any o-minimal expansion of the real field, and there is no finite formula for the constant. A proof would need the complete second-order asymptotics, and the first-order outer function is itself complicated (it is not affine between the points v = 2^{−n}; for u = ½ it is ½v(1−v) for v near 1). I do not expect a short proof.
