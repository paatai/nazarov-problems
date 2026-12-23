Curated by Paata Ivanisvili

# Blind reconstruction A: the centroid and the circumcentre relative to the diameter, large dimension (N121)

**State of this file: final version, 22 December 2026, 11:21 PT** (first version with the same proofs: 11:14 PT). Statements: `blind_statements_A.md`, md5 b0eb9cf61876993c471bcfdc33324f88.

| statement | verdict | where |
|---|---|---|
| **Theorem 1 (a)**, with both consequences | **VALID**, complete proof | Section 1 |
| **Theorem 1 (b)**, with the error term `O(d^{-3/2})` | **VALID**, complete proof | Sections 2–4 |
| **Theorem 2 (i), (ii)** | **VALID**, complete proof, with a rate in (i) | Section 5 |

*Level:* 1. No hints were used. *Corrections to the statements:* none is needed.

*Route.* (a) The part of the unit ball that lies above a regular simplex with `k` vertices in an equatorial subspace; in the remaining `d-k` directions the body is a thin cone. (b) For every contact point `x` and every function `ψ >= 0` on `K`: `E<x-p,∇ψ(p)> <= d·Eψ(p)`, where `p` is a random point of `K`, because `K` is star-shaped about `x`. This is applied to `ψ_i = V_i^2·ρ·H`, where `V_i` is an affine function that belongs to the contact point `x_i`, `ρ = (1-|p|^2)/2`, and `H` is a weight. The diameter enters through one linear-algebra lemma on the contact points. The number 4 comes from the inequality `x + 4/x >= 4`. Theorem 2 follows from the same inequality with one free parameter.

## 0. What was read
11:01 PT: the rules and `blind_statements_A.md`. Nothing else in the target folder or in the folders `targets/centroid-circumcentre*` was opened or listed. The literature was searched after the proofs were on file (Section 8).
*Disclosure.* In another task of the same day (about 07:07 PT) I had seen some lines of status reports about N121. They say that this project has settled the sharp constant relative to the circumradius in every dimension, and that the constant relative to the diameter was open for `d >= 3`; they also name planar references. They contain nothing about large dimension and nothing about a method.

## 1. Proof of Theorem 1 (a)
Let `2 <= k <= d-1` and `m = d-k >= 1`. Write `R^d = R×R^{k-1}×R^m`, with points `(t,y,z)`. Let `y_1,…,y_k` be the vertices of a regular simplex `Δ ⊂ R^{k-1}` with centre `0` and `|y_i| = 1`; so `<y_i,y_j> = -1/(k-1)` for `i ≠ j`. For `0 < δ <= 1` let
 `K_δ = {(t,y,z): t >= 0, y ∈ Δ, |z| <= δt, t^2+|y|^2+|z|^2 <= 1}`.
This is a convex body.

*Smallest ball.* `K_δ ⊂ B(0,1)`, and `K_δ` contains the points `(0,y_i,0)`. For every centre `c` the mean of `|c-(0,y_i,0)|^2` is `|c|^2+1`. So `B(0,1)` is the smallest ball that contains `K_δ`: `o = 0`, `R = 1`.

*Diameter.* The function `<y,y'>` is bilinear, so on `Δ×Δ` it is at least `-1/(k-1)`. For `p, p' ∈ K_δ`
 `|p-p'|^2 = |p|^2+|p'|^2-2tt'-2<y,y'>-2<z,z'> <= 2+2/(k-1)-2(1-δ^2)tt' <= 2k/(k-1)`,
with equality for two of the points `(0,y_i,0)`. So `diam K_δ = (2k/(k-1))^{1/2}`.

*Centroid.* By the symmetries of `Δ` and of the variable `z`, `g = (t_g,0,0)`. For fixed `y ∈ Δ` put `r_y = (1-|y|^2)^{1/2}`. The set of the `(t,z)` with `(t,y,z) ∈ K_δ` is the part of the cone `{|z| <= δt}` in the ball of radius `r_y` in `R^{m+1}`. On the cone `t >= (1+δ^2)^{-1/2}|(t,z)|`. So in polar coordinates
 `t_g >= (1+δ^2)^{-1/2} · (m+1)/(m+2) · E r_y^{m+2}/E r_y^{m+1}`, where `y` is uniformly distributed in `Δ`.
The function `φ(q) = log E r_y^q` is strictly convex on `[0,∞)`, since `r_y` is not constant. As `m+1 >= 2`, the interval `[m+1,m+2]` lies to the right of `[0,2]`, so `φ(m+2)-φ(m+1) > ½(φ(2)-φ(0))`, that is
 `E r_y^{m+2}/E r_y^{m+1} > (E r_y^2)^{1/2} = (1-E|y|^2)^{1/2}`.
Let `y = Σλ_iy_i`, `λ` uniform on the standard simplex. Then `Eλ_i^2 = 2/(k(k+1))`, `Eλ_iλ_j = 1/(k(k+1))` for `i ≠ j`, and `E|y|^2 = 2/(k+1)-1/(k+1) = 1/(k+1)`. For small `δ` we get
 `|g-o|/diam K_δ > ((k-1)/(2k))^{1/2}·(k/(k+1))^{1/2}·(m+1)/(m+2) = ((k-1)/(2(k+1)))^{1/2}·(d-k+1)/(d-k+2)`. ∎

**First consequence.** *`G_d > (1/√2)(d-1)/(d+3)` for `d >= 3`.*
*`d` odd:* `k = (d+1)/2`. The bound is `(1/√2)((d-1)/(d+3))^{1/2}(d+1)/(d+3)`, and `(d+1)^2 > (d-1)(d+3)`.
*`d >= 4` even:* `k = d/2+1 <= d-1`. The bound is `(1/√2)(d/(d+4))^{1/2}·d/(d+2)`, and `d^3(d+3)^2-(d-1)^2(d+4)(d+2)^2 = 4d^3+16d^2+12d-16 > 0`.

**Second consequence.** *`G_d > (d-2)/(2(d-1)) > c_d/2` for `d >= 5`.* The first inequality is the case `k = 3`. For the second one let `γ_0 = (d-2)/(d-1) < d/(d+1)`. The corresponding value of `η` is `(d+1)(d-2)/(d(d-1)) = 1-ε`, `ε = 2/(d(d-1))`. We show that for `γ = γ_0` the left side of the equation is smaller than the right side; then `c_d < γ_0`. With `t = 1-v`, `t-γ_0 = 1/(d-1)-v`, `(1-t^2)^{1/2} = (2v)^{1/2}(1-v/2)^{1/2}` and `t^{d-2}(1-v/2)^{1/2} <= e^{-(d-7/4)v}`. With `v = εu` the left side is at most
 `(√2 ε^{3/2}/(d-1))·I`, `I = ∫_0^1 (1-2u/d)√u e^{-λu}du`, `λ = (d-7/4)ε`.
As `√2 ε^{3/2} = 4/(d(d-1))^{3/2}`, it is enough that
 (1.1) `4(d+1)/(d^{1/2}(d-1)^{3/2}) · I < (1-ε)^d`.
*`d >= 7`:* `I <= 2/3`. The factor in front of `I` decreases in `d`, and for `d = 7` it is less than `0.823`; so the left side is less than `0.55`. The right side is at least `1-dε = 1-2/(d-1) >= 2/3`.
*`d = 6`:* `I <= ∫_0^1(1-u/3)√u du = 8/15`, the left side is less than `1.023·8/15 < 0.55`, and the right side is at least `1-6/15 = 0.6`.
*`d = 5`:* `ε = 1/10`, `λ = 0.325`, and `e^{-λu} <= 1-λu+λ^2u^2/2`. So `I <= ∫_0^1√u(1-0.4u)(1-0.325u+0.0528125u^2)du = 2/3-0.725·(2/5)+0.1828125·(2/7)-0.021125·(2/9) < 0.4243`. The factor is `3/√5 < 1.3417`, so the left side is less than `0.5693`; the right side is `0.9^5 = 0.59049`. ∎

## 2. Tools
Let `K` be a convex body with `o = 0`, `R = 1`. In Sections 2–5 `p` is a random point, uniformly distributed in `K`, and `E` is the expectation. `C` is an absolute constant that may change from line to line. Let `D = diam K` and `τ = D^2/2-1`, so `D = √2(1+τ)^{1/2}`.

**Lemma 1.** *Let `x ∈ K` and let `ψ >= 0` be a Lipschitz function on `K`. Then `E<x-p,∇ψ(p)> <= d·Eψ(p)`.*
*Proof.* For `0 < λ < 1` the set `x+λ(K-x)` is contained in `K`, so `λ^d∫_Kψ(x+λ(p-x))dp <= ∫_Kψ dp`. Hence `∫_K[ψ(p+(1-λ)(x-p))-ψ(p)]dp <= (λ^{-d}-1)∫_Kψ dp`. Divide by `1-λ` and let `λ → 1`; on the left use Rademacher's theorem and dominated convergence. ∎

**Lemma 2.** *Let `e` be a unit vector, `s = 1-<p,e>` and `σ = Es`. Then `Es^2 <= 20σ^2` and `Es^{3/2} <= 5σ^{3/2}`.*
*Proof.* `s >= 0`, as `K ⊂ B(0,1)`. By the Brunn–Minkowski theorem `F(u) = P(s > u)` has a concave power `F^{1/d}` where it is positive; so `log F` is concave there, and `F(0) = 1`. By Markov's inequality `F(2σ) <= 1/2`, so `F(u) <= F(2σ)^{u/(2σ)} <= 2^{-u/(2σ)}` for `u >= 2σ`. Hence `Es^2 = ∫_0^∞2uF(u)du <= 4σ^2+4σ^2∫_1^∞2v2^{-v}dv <= 20σ^2`, and `Es^{3/2} <= (Es·Es^2)^{1/2}`. ∎

**Contact points.** The point `0` is in the convex hull of the contact points. So there are contact points `x_1,…,x_N` (`|x_i| = 1`, `x_i ∈ K`) and `w_i > 0` with `Σw_i = 1`, `Σw_ix_i = 0`.

**Lemma 3.** (i) *`<x_i,x_j> >= -τ` for `i ≠ j`.* (ii) *For all real `β_i`: `|Σw_iβ_ix_i|^2 <= τΣw_iβ_i^2`. For all `v ∈ R^d`: `Σw_i<x_i,v>^2 <= τ|v|^2`.* (iii) *`τ >= 1/d` (Jung's theorem), `w_i <= τ/(1+τ)`, and `N >= 1+1/τ`.*
*Proof.* (i) `2-2<x_i,x_j> = |x_i-x_j|^2 <= D^2 = 2+2τ`. If we sum this over `i, j` with the weights `w_iw_j`, we get `2 <= (2+2τ)(1-Σw_i^2)`, so `τ > 0`, and `<x_i,x_j>+τ >= 0` for all `i, j`, also for `i = j`.
(ii) Since `Σ_jw_jx_j = 0`, `Σ_jw_j(<x_i,x_j>+τ) = τ` for every `i`. So
 `|Σw_iβ_ix_i|^2 = Σ_{i,j}w_iw_jβ_iβ_j(<x_i,x_j>+τ)-τ(Σw_iβ_i)^2 <= Σ_{i,j}w_iw_j½(β_i^2+β_j^2)(<x_i,x_j>+τ) = τΣw_iβ_i^2`.
With `β_i = <x_i,v>`: `Σw_iβ_i^2 = <v,Σw_iβ_ix_i> <= |v|(τΣw_iβ_i^2)^{1/2}`. This is the second inequality.
(iii) Sum the second inequality in (ii) over an orthonormal basis: `1 <= dτ`. Moreover `0 = <x_i,Σ_jw_jx_j> >= w_i-τ(1-w_i)`, so `w_i <= τ/(1+τ)`. The sum over `i` is `1 <= Nτ/(1+τ)`. ∎

## 3. The main estimate
Let `γ = |g|`, `T = dτ`. **Assumption:**
 (3.1) `|g-o| >= (1/√2)(1-5/d)D`.
**Proposition 4.** *There are absolute constants `d_0`, `C` such that for `d >= d_0` and every `K` with `R = 1` and (3.1): `1 <= T <= 30`, and for all `a ∈ [½,2]`*
 (3.8) `d(1-γ) >= 4√a-a^2T/2-Cd^{-1/2}`.

*Proof.* Below `d >= d_0`, where `d_0` is a sufficiently large absolute constant.

**3.1 First consequences.** (3.1) says `γ >= (1+τ)^{1/2}(1-5/d)`. So `σ := 1-γ <= 5/d`, `γ >= ½`, and since `γ <= 1`, `τ <= (1-5/d)^{-2}-1 <= 30/d`. With Lemma 3, `1 <= T <= 30`.
Let `e = g/γ`, `p = te+q` with `q ⊥ e`, `s = 1-t`, `ρ = ½(1-|p|^2)`. Then `Et = γ`, **`Eq = 0`**, `Es = σ`, `0 <= ρ`, `|q|^2 <= 1-t^2 <= 2s`, and
 (3.2) `s = ρ+½|q|^2+½s^2 >= ρ+½|q|^2`.
So `Eρ <= 5/d`, `E|q|^2 <= 10/d`, `E|q| <= Cd^{-1/2}`, and by Lemma 2 `E(ρ|q|) <= E(s(2s)^{1/2}) <= Cd^{-3/2}`.

**3.2 The heights of the contact points.** Let `ζ_i = <x_i,e>`. For `p ∈ K`: `2+2τ = D^2 >= |p-x_i|^2 = 2-2ρ-2<p,x_i>`, so `<p,x_i> >= -τ-ρ(p)`. The expectation is `γζ_i >= -τ-Eρ >= -35/d`, so `ζ_i >= -70/d`. As `Σw_iζ_i = 0`, `Σw_iζ_i^+ = Σw_iζ_i^- <= 70/d`.
Let `θ = d^{-1/2}`, `I = {i: ζ_i <= θ}`, `J = {i: ζ_i > θ}`, `w_I = Σ_Iw_i`, `w_J = Σ_Jw_i` (`Σ_I` is the sum over `i ∈ I`). Then `θw_J <= 70/d`, that is `w_J <= 70d^{-1/2}`, and `|ζ_i| <= θ` for `i ∈ I`. Let `b = Σ_Jw_ix_i = -Σ_Iw_ix_i`. By Lemma 3(ii) `|b|^2 <= τw_J`.

**3.3 The test functions.** Let `a ∈ [½,2]` and `c = aτ`, so `1/(2d) <= c <= 60/d`. For `i ∈ I` let
 `V_i = <q,x_i>+c`, `L = Σ_Iw_iV_i = cw_I-<q,b>`, `X = Σ_Iw_iV_i^2`.
By the Cauchy–Schwarz inequality `L^2 <= X` and `Σ_Iw_i|V_i| <= X^{1/2}`; also `|V_i| <= |q|+c`. By Lemma 3(ii)
 (3.3) `X = Σ_Iw_i<q,x_i>^2+2c(L-cw_I)+c^2w_I <= τ|q|^2+2cL-c^2w_I`.
Let `η(L) = L` for `L >= c/2`, `η(L) = 2L-c/2` for `c/4 <= L <= c/2`, `η(L) = 0` for `L <= c/4`. So `0 <= η(L) <= max(L,0)` and `|η'| <= 2`. Let `H = η(L)X^{-2}` where `η(L) > 0`, and `H = 0` elsewhere. Where `H > 0` we have `L >= c/4`, so
 (3.4) `X >= c^2/16`, `H <= X^{-3/2}`, `HX <= 4/c <= 8d`, `HX^{1/2} <= 16/c^2 <= 64d^2`.
`H` depends on `q` only, and it is a Lipschitz function on `K`: where `L > c/8` we have `X > c^2/64`, so `η(L)X^{-2}` is Lipschitz there, and `H = 0` where `L <= c/4`. The functions `ψ_i = V_i^2ρH` are Lipschitz and nonnegative on `K`.

**3.4 The inequality.** Let `z_i = x_i-ζ_ie`. We have `∇V_i = z_i`, `∇ρ = -p`, `∇H ⊥ e`, and
 `<x_i-p,z_i> = 1-ζ_i^2-<q,x_i> = 1-ζ_i^2+c-V_i`,
 `<x_i-p,-p> = |p|^2-<x_i,p> = 1-2ρ-tζ_i-<q,x_i> = 1-2ρ-tζ_i+c-V_i`.
We apply Lemma 1 to `x_i` and `ψ_i`, multiply by `w_i` and sum over `I`. As `Σ_Iw_iψ_i = ρHX`, this gives `E[2ρHL+HX+Y] <= d·E[ρHX]`, that is `E[H(dρX-2ρL-X)] >= E[Y]`, where
 `Y = 2ρH(cL-Σ_Iw_iζ_i^2V_i-X)+H((c-2ρ)X-tΣ_Iw_iζ_iV_i^2-Σ_Iw_iV_i^3)+ρΣ_Iw_iV_i^2<z_i-q,∇H>`.
*Claim:* `E[Y] >= -Cd^{1/2}`. So
 (3.5) `E[H(dρX-2ρL-X)] >= -Cd^{1/2}`.
*Proof of the claim.* We need the points with `H > 0` only, since `∇H = 0` almost everywhere on `{H = 0}`; there `L > 0`. Since `|ζ_i| <= θ` and `|t| <= 1`,
 `|Σ_Iw_iζ_i^2V_i| <= θ^2X^{1/2} = X^{1/2}/d`, `|tΣ_Iw_iζ_iV_i^2| <= θX`, `|Σ_Iw_iV_i^3| <= (|q|+c)X`.
So by (3.4) the first two groups of `Y` are at least `-2ρH(X^{1/2}/d+2X)-HX(θ+|q|+c) >= -160dρ-8d(θ+|q|+c)`. The expectation of this is at least `-Cd^{1/2}`.
*The last group.* `∇L = -(b-<b,e>e)`, `∇X = 2Σ_Iw_iV_iz_i`. By Lemma 3(ii) (an orthogonal projection does not increase norms)
 `|Σ_Iw_iV_iz_i| <= (τX)^{1/2}`, `|Σ_Iw_iV_i^2z_i| <= (τΣ_Iw_iV_i^4)^{1/2} <= (|q|+c)(τX)^{1/2}`.
Since `|b| <= τ^{1/2}` and `L <= X^{1/2}`, almost everywhere
 `|∇H| <= 2|b|X^{-2}+2LX^{-3}·2(τX)^{1/2} <= 6τ^{1/2}X^{-2}`,
 `|Σ_Iw_iV_i^2<z_i-q,∇H>| <= 6τ^{1/2}X^{-2}((|q|+c)(τX)^{1/2}+|q|X) = 6τ(|q|+c)X^{-3/2}+6τ^{1/2}|q|X^{-1}`.
By (3.4) and `τ <= 30/d` this is at most `C(d^2(|q|+c)+d^{3/2}|q|) <= C(d^2|q|+d)`. We multiply by `ρ` and use `E(ρ|q|) <= Cd^{-3/2}`, `Eρ <= 5/d`: the expectation is at most `Cd^{1/2}`. ∎ (claim)

**3.5 Normalization.** Let `r = dρ`, `l = L/c`, `x = dX/(2c)`, and `h = 4η(L)/(cx^2)` where `η(L) > 0`, `h = 0` elsewhere. Then `h = (16c/d^2)H`, and `dρX-2ρL-X = (2c/d)(r(x-l)-x)`. So (3.5) is
 (3.6) `E[h·(r(x-l)-x)] >= -Cd^{-1/2}`.
*Everywhere on `K`*
 (3.7) `r+ax >= h·(r(x-l)-x)+4(aη(L)/c)^{1/2}`.
Indeed, if `η(L) = 0`, the right side is `0`. If `η(L) > 0`, then `0 < η(L)/c <= l`. If `x > l`, then `h(x-l) <= 4l(x-l)/x^2 <= 1`, because `(x-2l)^2 >= 0`; if `x <= l`, then `h(x-l) <= 0`. So `r >= hr(x-l)`. And `ax+hx = ax+4η(L)/(cx) >= 4(aη(L)/c)^{1/2}`.

**3.6 Conclusion.** For all `l` we have `(η(L)/c)^{1/2} >= 1+½(l-1)-3(l-1)^2`. (For `l >= ½` the left side is `√l`, and `(1+v)^{1/2} >= 1+v/2-v^2/2` for `v >= -1`. For `l <= ½` the right side is at most `0`.) Now `l-1 = -w_J-<q,b>/c`. Since `Eq = 0`,
 `E(l-1) = -w_J >= -Cd^{-1/2}`, `E(l-1)^2 = w_J^2+E<q,b>^2/c^2 <= w_J^2+τw_J·E|q|^2/c^2 <= C(d^{-1}+d^{-1/2})`.
So `E(η(L)/c)^{1/2} >= 1-Cd^{-1/2}`, and by (3.6) and (3.7) `E[r+ax] >= 4√a-Cd^{-1/2}`.
Multiply (3.3) by `d/(2τ)`; since `c = aτ`, this gives `½d|q|^2 >= ax-a^2Tl+½a^2Tw_I`. As `El = w_I <= 1`, `½d·E|q|^2 >= a·Ex-½a^2T`. With (3.2):
 `d(1-γ) = d·Es >= Er+½d·E|q|^2 >= E[r+ax]-½a^2T >= 4√a-½a^2T-Cd^{-1/2}`. ∎

## 4. Proof of Theorem 1 (b)
Let `d_0` be as in Proposition 4. For all `K`, by Jung's theorem, `|g-o| <= R <= (d/(2(d+1)))^{1/2}D < D/√2`. So the claim holds for `d < d_0` if `C >= 4d_0^{1/2}`, because then `1-4/d+Cd^{-3/2} >= 1`. Let `d >= d_0`. If (3.1) is false, the claim is true. If (3.1) is true, let `R = 1`; (3.8) with `a = 1` gives
 `γ <= 1-4/d+τ/2+Cd^{-3/2}`.
Since `(1+τ)^{-1/2} <= 1-τ/2+3τ^2/8` and `τ <= 30/d`,
 `|g-o|/D = γ/(√2(1+τ)^{1/2}) <= (1/√2)(1-4/d+τ/2+Cd^{-3/2})(1-τ/2+3τ^2/8) <= (1/√2)(1-4/d+C'd^{-3/2})`. ∎

## 5. Proof of Theorem 2
Let `R(K_d) = 1`. For large `d` we have `4+η_d <= 5`, so (3.1) holds, and `1 <= T <= 30`. The hypothesis is `γ >= (1+τ)^{1/2}(1-(4+η_d)/d)`. Since `(1+τ)^{1/2} >= 1+τ/2-τ^2/8`, it gives `d(1-γ) <= 4-T/2+η_d+C/d`. With (3.8):
 (5.1) `4(√a-1)-½T(a^2-1) <= ε_d := η_d^++Cd^{-1/2}` *for all `a ∈ [½,2]`.*
Let `a = 1+u`, `u = (2-T)/60`; then `-½ <= u <= 1/60`. As `√(1+u)-1 >= u/2-u^2/2` and `T <= 30`, the left side of (5.1) is at least `2u-2u^2-Tu-½Tu^2 >= (2-T)u-17u^2 = (2-T)^2·43/3600`. So
 (5.2) `|T-2| <= 10ε_d^{1/2} → 0`.
(i) `diam K_d = √2(1+T/d)^{1/2} = √2(1+T/(2d)+O(d^{-2})) = √2(1+(1+o(1))/d)`.
(ii) Let `x_1,…,x_N` be a finite set of contact points whose convex hull contains `o`; we may omit the points with weight `0`. By Lemma 3(iii) `N >= 1+1/τ = 1+d/T = (½-o(1))d`. ∎

## 6. Remarks
1. *Where the number 4 comes from.* For the example of Section 1 with `k = κd`: `r` is close to an exponential variable with mean `1/(1-κ)`, `x` is close to `1/κ`, `T` is close to `1/κ`, and `d(1-γ)+T/2` is close to `1/(1-κ)+1/κ >= 4`, with equality for `κ = ½`. In the proof the same bound comes from `x+4/x >= 4`.
2. *Where the diameter is used:* in Lemma 3(i), for the mutual distances of the contact points, and in 3.2, for the distances of the contact points from the other points of `K` in the mean.
3. *Why a weight `H` is needed.* With `H = 1` Lemma 1 gives, up to small errors, `E[X(r-1)] >= 2E[ρL]`, and this does not give a lower bound for `E[r+x]` if `r` and `X` are correlated. The weight `L/X^2` gives a pointwise inequality.
4. *The size of the error.* The terms of relative order `d^{-1/2}` in the proof come from `Σw_iV_i^3`, from `∇H` and from the contact points with `ζ_i` of order `d^{-1/2}`. By (a) the number `C` in (b) is positive. I do not know whether `d^{-3/2}` can be replaced by `d^{-2}`.
5. *A stronger form.* For `T <= 5` the choice `a = (2/T)^{2/3}` in (3.8) gives `d(1-γ) >= 3(2/T)^{1/3}-Cd^{-1/2}`; then `T/2+3(2/T)^{1/3} >= 4`, with equality only for `T = 2`.

## 7. Tests (evidence only; programs in `code_blind_A/`)
1. *Theorem 1(a)* (`check_examples.py`). Value of the example for `δ → 0` against the bound: `(d,k) = (3,2)`: `0.2945 > 0.2722`; `(5,3)`: `0.3896 > 0.3750`; `(40,20)`: `0.6432 > 0.6420`; `(100,51)`: `0.67999 > 0.67978`. Both consequences hold for all `d <= 400`. A Monte Carlo test of the body `K_δ`, `d = 5`, `k = 3`, `δ = 0.05`, gives `|g|/D = 0.389`, `g` on the axis and no distance larger than `√3`.
2. *The numbers `c_d`:* `c_5 = 0.74812 < 3/4`, `c_6 = 0.78840 < 4/5`, `c_7 = 0.81779 < 5/6`; for `d = 3, 4` the inequality `c_d < (d-2)/(d-1)` is false (`c_4 = 0.68964 > 2/3`). So the condition `d >= 5` is right, and `d = 5` is a close case.
3. *Lemma 3* (`check_upper.py`): 4000 random simplices with contact points; the largest value of the norm of `Σw_ix_ix_i^T`, divided by `τ`, is `1.000000`.
4. *Proposition 4:* on a two-parameter family of bodies around the example the minimum of `d(1-γ)+T/2` is `3.51, 3.77, 3.87, 3.93, 3.97` for `d = 20, 50, 100, 200, 400`, always for `k` close to `d/2`. The distance from `4` is between `9.8/d` and `13.7/d`. So on this family the error is of order `1/d`, smaller than the bound `Cd^{-1/2}` in (3.8). For the convex hulls of a small ball with a regular simplex the minimum is larger than `7`.
5. *(3.6) and (3.7)* for the example with `(d,k) = (100,51), (400,201), (400,101)`: the left side of (3.6) is `-0.25, -0.06, -0.03`; (3.7) holds at all 100000 sample points.
6. *The identity of Section 3.4 and Lemma 1* (`check_identity.py`). With gradients from central differences the identity holds up to a relative error `1.4·10^{-8}` for 2922 random data (random contact simplex, random axis, `J` never empty). Lemma 1 for the functions `ψ_i` on random simplices: 1197 tests, no violation beyond the sampling error. The two bounds for `|Σ_Iw_iV_iz_i|` and `|Σ_Iw_iV_i^2z_i|` hold in all cases (largest quotient `0.84`).

## 8. Literature (searched 11:15–11:20 PT, after the proofs were on file; no result came from a copy of this repository)
- *The plane.* H. G. Eggleston, *The centroid and circumcentre of a plane convex set*, Compositio Math. 21 (1969), 125–136: the sharp constant relative to the diameter, `0.2140…`. Yu. G. Dutkevich, Mat. Zametki 19 (1976), no. 2, 161–164 (Math. Notes 19 (1976), 97–99), and P. R. Scott, Quart. J. Math. Oxford 40 (1989), 111–117: the circumradius; Dutkevich's constant is `0.4278…`. For comparison, `c_2 = 0.42787` and `c_2/2 = 0.21394`. I have seen the first page or the abstract of these papers only.
- *The source.* F. Nazarov, D. Ryabogin, V. Yaskin, Discrete Comput. Geom. 73 (2025), 1016–1036, arXiv:2305.15646, Section 7: "One can also consider other pairs of distinguished points and other notions of 'linear size' of a convex body", with the two planar results as examples.
- *Higher dimensions.* S. Myroshnychenko, D. Ryabogin, K. Tatarko, V. Yaskin, arXiv:2611.11635, treat another pair, the centroids of `K` and of `∂K`. Searches: four web searches; six queries in arXiv abstracts (centroid with circumcenter, circumcentre, circumradius, diameter and convex body; centres of mass); the works that cite Eggleston (1), Scott (3) and Nazarov–Ryabogin–Yaskin (4) in a citation index. Among the titles there is none on the centroid and the circumcentre in dimension `d >= 3`. M. Baronti, E. Casini, P. L. Papini, Geom. Dedicata 68 (1997), 157–168 (*Centroids, centers, medians: what is the difference?*), cites the planar papers; I know only its title.
- *Tools.* Jung's theorem and the Brunn–Minkowski theorem. Lemma 1 for linear `ψ` is the classical bound for the position of the centroid between two parallel supporting hyperplanes. The trace of Lemma 3(ii) is the usual proof of Jung's theorem.
- *Verdict.* I found no earlier result on this pair of centres relative to the diameter in dimension `d >= 3`. Theorems 1 and 2 are new as far as I can tell.
