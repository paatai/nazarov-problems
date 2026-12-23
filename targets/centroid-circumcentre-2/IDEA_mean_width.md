Curated by Paata Ivanisvili

# Idea: |g−o| < κ_d·w̄(K) for all convex bodies in every dimension d ≥ 4 (continuation of Theorem 11 (a), problem N121)

Written on 22 December 2026, first version 11:03 PT. Frozen for the audit at 11:30 PT. Own work after the blind reconstruction; not audited. [B] is `targets/centroid-circumcentre-3/blind_reconstruction_A2.md`. For d = 4, 5, 6 the last step is a computer check of explicit inequalities between elementary functions of at most three real variables (Section 7); everything else is proved here.

## 1. Results

κ_d = (d−1)/(2(d+1)γ_d), M(K) = w̄(K)/(2γ_d), so κ_dw̄(K) = ((d−1)/(d+1))M(K).

**Theorem 1.** *For every d ≥ 4 and every convex body K ⊂ ℝ^d, |g−o| < κ_dw̄(K).*

For d ≥ 7 this is [B], Section 4, without a computer. For d = 2 it is false. For d = 3 it is open; the numerical experiments of Section 6 are inconclusive.

**Theorem 2.** *Let K ⊂ ℝ^d, d ≥ 2, be a convex body with circumradius R.*
*(a) |g−o| ≤ R·((1+(d+1)²(d²−1))^{1/2}−1)/(d+1)². More precisely, let R = 1, o = 0, g = Gv, |v| = 1, G > 0, and let p_j ∈ K be unit vectors, λ_j > 0, Σλ_j = 1, Σλ_jp_j = 0, t = −min_j⟨p_j,v⟩. Then (d+1)²G²+2(1+dt)G ≤ d²−1.*
*(b) |g−o| ≤ C_dR with the constants of the table.*

| d | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|
| √((d−1)/(d+1)) (quoted in the statements) | .5774 | .7071 | .7746 | .8165 | .8452 |
| (a) | .4769 | .6474 | .7357 | .7892 | .8250 |
| (b) C_d | .4327 | .6025 | .6954 | .7540 | .7950 |

In the plane the sharp constant is .42787… (Dutkevich, Scott; see [B], Section 8), so (b) is nearly sharp there.

## 2. Identities for the centroid

Let μ be the uniform probability measure on K and p ∈ K. In polar coordinates with the centre p, x = p+ρ(y−p), where y ∈ ∂K is the end point of the ray, ρ ∈ [0,1] has the density dρ^{d−1} and is independent of y. Let V_p be the distribution of y and E_ρ the mean over ρ, E_ρρ^k = d/(d+k). Then for every bounded Borel function F

(2.1) ∫F dμ = ∫E_ρF(p+ρ(y−p))dV_p(y).

F(x) = x gives ∫y dV_p = q_p := ((d+1)g−p)/d; so q_p ∈ K (Minkowski, Radon). F(x) = ⟨x−p,w⟩² and Jensen's inequality give

(2.2) ⟨p−g,w⟩² ≤ d(d+2)∫⟨x−g,w⟩²dμ for p ∈ K, w ∈ ℝ^d.

Indeed ∫⟨x−p,w⟩²dμ = (d/(d+2))∫⟨y−p,w⟩²dV_p ≥ (d/(d+2))⟨q_p−p,w⟩² = ((d+1)²/(d(d+2)))⟨g−p,w⟩², and one subtracts ⟨g−p,w⟩². (This is known: K−g lies in √(d(d+2)) times the inertia ellipsoid; Kannan, Lovász, Simonovits, Discrete Comput. Geom. 13 (1995), 541–559.)

## 3. Proof of Theorem 2

**(a)** Let p = p_j with ⟨p,v⟩ = −t. As |y| ≤ 1, ∫|y−p|²dV_p ≤ 2−2⟨q_p,p⟩ = (2(d+1)/d)(1−⟨g,p⟩), and (2.1) for |x−p|² gives

(3.1) d(d+2)∫|x−g|²dμ ≤ d²−d(d+2)G²−2dGt.

Let τ_j = ⟨p_j,v⟩, p_j = τ_jv+r_j, and w_j = (p_j−v)/(1−τ_j)^{1/2} for p_j ≠ v, w_j = 0 for p_j = v. As Στ_jλ_j = 0 and Σλ_jr_j = 0,

Σλ_jw_jw_j^T = vv^T+Σ_{p_j≠v}λ_jr_jr_j^T/(1−τ_j) ≤ I,

because the last sum lives on v^⊥ and has the trace Σ_{p_j≠v}λ_j(1+τ_j) ≤ 1. Since ⟨p_j−g,p_j−v⟩ = (1+G)(1−τ_j), (2.2) gives

d(d+2)∫|x−g|²dμ ≥ Σλ_jd(d+2)∫⟨x−g,w_j⟩²dμ ≥ Σλ_j⟨p_j−g,w_j⟩² = (1+G)²Σλ_j(1−τ_j) = (1+G)².

With (3.1) this is (a). As t ≥ 0, the first inequality of (a) follows. ∎

**(b)** Let H_1, H_2 be polynomials in b = ⟨x,v⟩ and n = |x|², and for unit vectors p let F_p(x) = ⟨p,xH_1(x)+vH_2(x)⟩. F_p is linear in p, so Σλ_jF_{p_j} = 0. Let c_0 be a number such that

(3.2) P(p,y) := c_0+E_ρF_p(p+ρ(y−p))−⟨y,v⟩ ≥ 0 for all unit vectors p and all |y| ≤ 1.

By (2.1), Σλ_j∫E_ρF_{p_j}(p_j+ρ(y−p_j))dV_{p_j}(y) = ∫Σλ_jF_{p_j}dμ = 0, and ∫⟨y,v⟩dV_{p_j} = ((d+1)G−τ_j)/d. So the sum of (3.2) over j with the weights λ_j, integrated over V_{p_j}, gives (d+1)G/d ≤ c_0.

Take H_1 = e_0+e_1b+e_2b²+e_3n, H_2 = f_0+f_1b+f_2b²+f_3b³+f_4n+f_5bn, and c_0 = (d+1)C_d/d, with

| d | e_0 | e_1 | e_2 | e_3 | f_0 | f_1 | f_2 | f_3 | f_4 | f_5 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 3.763 | −2.758 | 1.800 | −3.080 | −.981 | −2.214 | −.238 | .409 | 2.869 | 1.415 |
| 3 | 3.109 | −1.875 | 1.185 | −2.755 | −.964 | −1.874 | −.869 | .946 | 2.576 | 1.136 |
| 4 | 2.782 | −1.222 | .824 | −2.728 | −.869 | −1.835 | −1.488 | 1.215 | 2.369 | 1.420 |
| 5 | 2.610 | −.849 | .630 | −2.725 | −.674 | −1.974 | −1.826 | 1.453 | 2.022 | 1.726 |
| 6 | 2.552 | −.699 | .619 | −2.790 | −.496 | −2.167 | −1.872 | 1.353 | 1.671 | 2.165 |

P is a polynomial in ⟨p,v⟩, ⟨y,v⟩, ⟨y,p⟩, |y|², affine in |y|². So it is enough to check |y| = 1 and y ∈ span(p,v); both are inequalities between trigonometric polynomials in two angles and one radius. (Check: Section 7.) ∎

## 4. Lower bounds for the mean width

Let R = 1, o = 0, g = Gv, p_j, λ_j, τ_j, t as in Theorem 2 (a), and r := (d+1)G/(d−1). The claim G < κ_dw̄(K) is M(K) > r. We have M(K) > 1: Theorem A of [B] with x = p_1 gives M(K) ≥ 1+0.17Σλ_j(1−⟨p_j,p_1⟩²), and if this sum is 0, then all p_j are ±p_1, so K contains [−p_1,p_1], and M(K) > 1 by strict monotonicity, because K has interior points. So let r > 1. Let b′ = (d−1)r/d. K contains the points p_j and q_j = ((d+1)g−p_j)/d = b′v−p_j/d.

For a unit vector u with b = ⟨u,v⟩ > 0 let α = max_j⟨p_j,u⟩, β = −min_j⟨p_j,u⟩. Then max_j⟨q_j,u⟩ = b′b+β/d, so w_K(u) ≥ b·W(α/b,β/b) with W(α,β) = max(α,b′+β/d)+β. Exactly as in [B], Lemmas 1 and 2, this gives: *if φ: ℝ → ℝ satisfies φ(0) ≤ b′ and*

(4.1) βφ(α)+αφ(−β) ≤ (α+β)W(α,β) *for all α, β > 0, then M(K) ≥ Σλ_jJ_φ(τ_j),*

(4.2) J_φ(τ) = ¼∫_{−π/2}^{π/2}φ(τ+(1−τ²)^{1/2}tan θ)cos θ dθ = 1+((1−τ²)/4)∫_ℝ(φ(m)−2|m|)(1−2mτ+m²)^{−3/2}dm

(the second form for |τ| < 1; substitute m = τ+(1−τ²)^{1/2}tan θ and use that φ(m) = 2|m| gives 1).

So it is enough to find for each r a function φ and a number c with J_φ(τ) > r+cτ for all τ ∈ [−t,1], because Σλ_jτ_j = 0.

**Function 1.** φ^♯(α) = 2α+(b′−α)_+ for α ≥ 0; φ^♯(−β) = 2β+(κ−β)²/κ with κ = b′+β/d for 0 ≤ β ≤ r, and φ^♯(−β) = 2β for β ≥ r. (κ ≥ β is equivalent to β ≤ r.)

*(4.1) holds.* With ψ = φ^♯−2|·| it reads βψ(α)+αψ(−β) ≤ (α−β)²+(α+β)(κ−α)_+. For β ≤ r: if α ≥ κ, then ψ(α) = 0 and (α−β)²/α ≥ (κ−β)²/κ, because α ↦ (α−β)²/α increases for α ≥ β. If α < κ, then (α−β)²+(α+β)(κ−α)−α(κ−β)²/κ = β(κ−α)(1+β/κ) ≥ βψ(α), as κ ≥ b′. For β > r: ψ(−β) = 0, and (α+β)(κ−α)_+ ≥ β(b′−α)_+ = βψ(α). ∎

**Function 2.** Let 0 < ϱ ≤ 1 ≤ σ < d, s > 0, s ≤ b′/(1−ϱ/d), α_2 = b′/(1−σ/d) (so α_2 > s), k = 1+1/d, w_1(α,β) = (1/α+1/β)(b′+kβ). Define φ(α) = αg_+(α), φ(−β) = βg_−(β), φ(0) = b′, where

g_+(α) = 2+b′(1/α−1/s)+kϱ log(s/α) for α ≤ s, g_+(α) = 2−b′(1/s−1/α)−kσ log(α/s) for s ≤ α ≤ α_2, g_+(α) = g_+(α_2)−(σ−1/σ)log(α/α_2) for α ≥ α_2;

g_−(β) = w_1(s,β)−2 for ϱs ≤ β ≤ σs, g_−(β) = g_−(ϱs)+b′(1/β−1/(ϱs))−kϱ log(ϱs/β) for β ≤ ϱs, g_−(β) = g_−(σs)+b′(1/β−1/(σs))+kσ log(β/(σs)) for σs ≤ β ≤ σα_2, g_−(β) = g_−(σα_2)+(σ−1/σ)log(β/(σα_2)) for β ≥ σα_2.

*(4.1) holds.* (4.1) is g_+(α)+g_−(β) ≤ w(α,β) := (1/α+1/β)W(α,β) = max(w_1,w_2), w_2 = 2+α/β+β/α; w = w_1 for α ≤ b′+β/d and w = w_2 for α ≥ b′+β/d. Let 𝖡(α) = ϱα for α < s and 𝖡(α) = σα for α > s. The points (α,𝖡(α)) lie in the first region for α < α_2 and in the second for α > α_2, and by construction

g_+′(α) = ∂_αw_i(α,𝖡(α)) (i = 1 for α < α_2, i = 2 for α > α_2), g_+(α)+g_−(β) = w(α,β) if β = 𝖡(α), or if α = s, ϱs ≤ β ≤ σs.

(For β < ϱs, for example, g_−′(β) = −b′/β²+kϱ/β = ∂_βw_1(β/ϱ,β).) Fix β and let α_β be the value with contact, that is, g_+(α_β)+g_−(β) = w(α_β,β). We need g_+(α)−g_+(α_β) ≤ w(α,β)−w(α_β,β). Note that ∂_αw_1 = −(b′+kβ)/α² and ∂_αw_2 = 1/β−β/α² decrease in β.

- α > α_β. For α_β < a < α, 𝖡(a) ≥ β. If (a,β) is in the first region, so is (a,𝖡(a)), and g_+′(a) = ∂_αw_1(a,𝖡(a)) ≤ ∂_αw_1(a,β). If (a,β) is in the second region, then g_+′(a) is either ∂_αw_2(a,𝖡(a)) ≤ ∂_αw_2(a,β), or −(b′+k𝖡(a))/a² ≤ −β/a² < ∂_αw_2(a,β).
- α < α_β. For α < a < α_β, 𝖡(a) ≤ β. If (a,𝖡(a)) is in the first region, so is (a,β), and g_+′(a) ≥ ∂_αw_1(a,β). If (a,𝖡(a)) is in the second region, then g_+′(a) = 1/𝖡(a)−𝖡(a)/a² is at least ∂_αw_2(a,β) and larger than −β/a² ≥ ∂_αw_1(a,β).

Integrate over a. ∎

J_φ for function 2 is elementary: with D(m) = (1−2mτ+m²)^{1/2} the integrals of cos θ, m cos θ, m²cos θ, m log|m| cos θ over m ∈ [m_1,m_2] have the primitives (m−τ)/D, (mτ−1)/D, τ²(m−τ)/D−2τ(1−τ²)/D+(1−τ²)[log(m−τ+D)−(m−τ)/D], and ((mτ−1)/D−1)log|m|+log(D−1+mτ)−τ log(D+m−τ).

## 5. Proof of Theorem 1 for d = 4, 5, 6

Suppose M(K) ≤ r; then r > 1. By Theorem 2 (a), with ε = 1−t and t′ = (1+dt)/(d+1) = 1−dε/(d+1),

(5.1) r ≤ r_d(ε) := ((d²−1+t′²)^{1/2}−t′)/(d−1).

r_d is increasing and convex, r_d(0) = 1. Let ε_d be the inverse function; so τ_j ≥ −1+ε_d(r) > −1 for all j. By Theorem 2 (b), r ≤ r_c := (d+1)C_d/(d−1), that is, r_c = 1.159, 1.131, 1.113 for d = 4, 5, 6.

**Case 1: r ≤ r_d(.05).** Use function 1. By (4.2), J_{φ^♯}(τ) = 1+(1−τ²)A(τ;r) with

A(τ;r) = ¼∫_0^{b′}(b′−m)(1−2mτ+m²)^{−3/2}dm+¼∫_0^r((d−1)²(r−β)²/(d((d−1)r+β)))(1+2βτ+β²)^{−3/2}dβ.

A increases with r (b′−m and (r−β)²/((d−1)r+β) do), and it is convex in τ, since the weights are nonnegative and (1−2mτ+m²)^{−3/2} is convex in τ. Let A_1 = A(·;1). It is enough that

(5.2) (1+τ)A_1(τ) > r_d(min(1+τ,.05))−1 for −1 < τ ≤ 1;

then J(τ) ≥ 1+(r−1)(1−τ) for all τ ∈ [−1+ε_d(r),1], with equality only for τ = 1 (J(1) = φ^♯(1)/2 = 1, because b′ < 1). As Σλ_jτ_j = 0, some τ_j is less than 1, so M(K) ≥ Σλ_jJ(τ_j) > r, a contradiction. For τ ≤ −.95, convexity of r_d gives r_d(1+τ)−1 ≤ (1+τ)(r_d(.05)−1)/.05, and A_1(τ) ≥ A_1(−.95) because A_1′(−.95) < 0. For τ ≥ −.95 one uses the tangents of A_1 at −.95 (on [−.95,−.9]) and at −.1 (on [−.9,1]). Values:

| d | A_1(−.95) | (r_d(.05)−1)/.05 | A_1′(−.95) | A_1(−.1) | A_1′(−.1) |
|---|---|---|---|---|---|
| 4 | .2257 | .2013 | −1.131 | .1138 | −.0008 |
| 5 | .2486 | .1676 | −1.263 | .1255 | .0014 |
| 6 | .2642 | .1435 | −1.353 | .1335 | .0031 |

**Case 2: r_d(.05) ≤ r ≤ r_c.** Use function 2 with ϱ = .9, σ = 5/4, s = .95 for all r and d. (s ≤ b′/(1−ϱ/d) holds.) The check of Section 7 gives for each of 25 subintervals of r a number c with J_φ(τ) > r+cτ for all τ ∈ [−1+ε_d(r),1]. So M(K) > r, a contradiction. The margin J_φ(τ)−r−cτ is at least about .015. ∎

## 6. The case d = 3 (open)

- Theorem 2 gives r ≤ 1.205, so |g−o| ≤ .6025R. For the best function φ in (4.1) a linear program (floating point, on a grid) gives a positive margin at the tested values r ≤ 1.13 and a negative margin at the tested values 1.14 ≤ r ≤ 1.205. So the method of Sections 4 and 5 alone does not settle d = 3.
- *A stronger joint inequality.* The points p_j, q_j are too few: K contains the points y of (2.1), whose mean over V_{p_j} is q_j. Let δ_j(u) = ∫⟨y−q_j,u⟩_+dV_{p_j}(y). As ⟨y,u⟩ ≤ h_K(u) for V_{p_j}-almost all y, h_K(u) ≥ ⟨q_j,u⟩+δ_j(u), and in the same way h_K(−u) ≥ −⟨q_j,u⟩+δ_j(u). So one may add to φ a term with a function ω ≥ 0:

(6.1) βφ(α)+αφ(−β)+βω(α)δ+αω(−β)δ′ ≤ (α+β)[max(α,b′+β/3+δ′,b′−α/3+δ)+max(β,α/3−b′+δ,−β/3−b′+δ′)] for all α, β > 0, δ, δ′ ≥ 0, with φ(0) ≤ b′, ω(0) ≤ 1.

Then M(K) ≥ Σλ_j∫[J_φ(τ_j)+Θ(p_j,y)]dV_{p_j}(y), Θ(p,y) = 2∫_{⟨u,v⟩>0}ω(⟨p,u⟩/⟨v,u⟩)⟨y−q_p,u⟩_+dσ(u). The terms E_ρF_p(p+ρ(y−p)) of Section 3 (b) and ⟨y−q_p,V_1(τ)v+V_2(τ)p⟩ have the total mean 0. So the claim for a given r follows if

(6.2) J_φ(τ)+Θ(p,y)+E_ρF_p(p+ρ(y−p))+⟨y−q_p,V_1(τ)v+V_2(τ)p⟩ > r for all unit vectors p with τ = ⟨p,v⟩ ≥ −1+ε_3(r) and all |y| ≤ 1.

- *Numerical status: inconclusive.* For given r this is a linear program in φ, ω, V_1, V_2 and the coefficients of H_1, H_2; let s be the margin in (6.2). A first discretization gave s between .0049 and .0545 at 11 values of r in [1.13,1.205]. These numbers prove nothing: the solution for r = 1.19 violates (6.1) between the grid points, by .06 for some α < .2 and by more than 1 for some α > 3. The present version of the program tests both inequalities at random points and adds violated constraints. Then s decreases from round to round:

| round | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| r = 1.17: s | .0350 | .0123 | .0072 | .0051 | .0049 |
| violation of (6.1) (relative) / (6.2) | .671 / .0250 | .056 / .0065 | .158 / .0032 | .0026 / .0029 | .0104 / .0008 |
| r = 1.19: s | .0386 | .0118 | .0058 | .0037 | .0033 |
| violation of (6.1) (relative) / (6.2) | .676 / .0389 | .050 / .0155 | .161 / .0208 | .0058 / .0056 | .0104 / .0029 |

The runs were stopped after round 4. The violations are still about as large as s, so it is not known whether (6.1) and (6.2) have a solution with s > 0 in the whole range.

- I know no convex body in ℝ³ that violates the inequality, but I made no systematic search. One example: for the planar body of [B], Section 6 (d), with a small thickness proportional to the height, |g−o|/(κ_3w̄) tends to .9346.

## 7. Computer checks

Folder `code_blind_A_part5/`:
- `check_centroid_bound.py`, `.txt`: inequality (3.2) for d = 2,…,6. Adaptive subdivision of (angle of p, angle of y, |y|); on each cell a Taylor bound of order two, with global bounds for the second derivatives from the Fourier coefficients. Double precision, safety margin 10⁻⁹ (the rounding error is about 10⁻¹⁴).
- `check_width.py`, `.txt`: (5.2) and Case 2 for d = 4, 5, 6 with ball arithmetic (rigorous). The file also tests (4.1) and the closed form of J_φ numerically.
- `joint_lp_d3.py`, `.txt`: the linear program of Section 6 for d = 3 (floating point, inconclusive). No theorem of this file uses it.

## Errata after the audit (22 December 2026, 12:32 PT; added when the result was recorded)

The text above is unchanged. The status is now: Theorems 1 and 2 verified (`AUDIT.md`, Part 6). The word "Idea" in the title and "not audited" in the header describe the state of 11:30 PT.

* **F1 (required by the audit).** Section 7: `code_blind_A_part5/check_centroid_bound.py` works in double precision and is not a proof of inequality (3.2). The proof is `code_audit_mean_width/prove_poly.py` (exact rational coefficients, ball arithmetic), with the coefficients of the table in Section 3. This program is a part of the proof of Theorem 2 (b).
* **Section 5.** In place of Theorem 2 (b) one can use |g−o| < c_dR (Theorem 10 of `../centroid-circumcentre/constructor_A3.md`, verified). Then r_c = 1.149, 1.122, 1.104 for d = 4, 5, 6, inside the range of r for which the inequalities are proved. So Theorem 1 does not need Theorem 2 (b).
* **Section 7.** The inequalities of Section 5 were proved a second time by `code_audit_mean_width/prove_width.py` with other formulas.
