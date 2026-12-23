Curated by Paata Ivanisvili

# N112: the fifth Busemann–Petty problem has a positive answer in an explicit neighbourhood of the ellipsoids, in every dimension n ≥ 3

**Target:** volume-product-global. **Constructor pass A4** (continues `constructor_A.md`, quoted as [A]; this file can be read alone). Tuesday 22 December 2026, 12:50 PT.

**STATUS: PROVED (to be audited).** For every n ≥ 3: if h_K(u)·|K∩u^⊥| does not depend on u and the Banach–Mazur distance of K and the ball is at most 1+1/(90n²), then K is an ellipsoid; for n ≥ 7 the bound 1+3/(5n²) is enough. In the natural linear position ("no part of degree 2") the neighbourhood is larger: max ρ_K/min ρ_K ≤ 1.0036, 1.0185, 1.0335, 1.044 for n = 3, 4, 5, 6 and (max ρ_K/min ρ_K)^{n−1} ≤ 1+n²/140 for n ≥ 7. No smoothness is assumed. The proof is elementary; it uses only spherical harmonics and convexity.
**Not claimed:** that solutions lie in this neighbourhood. For a fixed dimension Problem 5 stays open.

---

# 1. Claims

> **Notation.** S = S^{n−1}, σ the uniform probability measure on S, E the mean over S. K ⊂ ℝⁿ is an origin-symmetric convex body, h_K and ρ_K its support function and radial function. K *solves Problem 5* if h_K(u)·|K∩u^⊥| does not depend on u ∈ S. B is the unit ball, d_BM(K,B) = min{λ ≥ 1: B ⊂ TK ⊂ λB for some T ∈ GL(n)}.
>
> **Theorem 6.** Let n ≥ 3 and let K ⊂ ℝⁿ solve Problem 5.
> (a) Assume that E[ρ_K(w)^{n−1}w⊗w] is a multiple of the identity and that max ρ_K/min ρ_K ≤ R_n, where
>  R_3 = 1.0036, R_4 = 1.0185, R_5 = 1.0335, R_6 = 1.044, R_n = (1+n²/140)^{1/(n−1)} for n ≥ 7.
> Then K is a ball.
> (b) Assume that d_BM(K,B) ≤ 1+ε_n, where ε_3 = 0.0013, ε_4 = 0.0062, ε_5 = 0.0099, ε_6 = 0.0116, ε_n = 3/(5n²) for n ≥ 7. Then K is an ellipsoid. In particular d_BM(K,B) ≤ 1+1/(90n²) is enough for every n ≥ 3.

(Examples: R_7 = 1.051, R_10 = 1.061, R_20 = 1.073, R_50 = 1.061, R_100 = 1.044. Every origin-symmetric convex body has a linear image with the property in (a): maximize ∫_K|Tx|^{−1}dx over T ∈ SL(n), see Section 5.)

| Item | Content | Tag |
|---|---|---|
| Lemma 7 | three inequalities for solutions | [proved] |
| Proposition 8 | the uniqueness criterion with free parameters | [proved] |
| Section 4 | the numbers R_n | [proved]; for n ≤ 300 with ball arithmetic (`code_A4/table.py`), for n > 300 by hand |
| Lemma 9 | the position "no part of degree 2" near the ball | [proved] |
| Theorem 6 | | [proved] |

**Conventions.** ∇ is the gradient on S. f_k is the projection of f ∈ L²(σ) to the harmonics of degree k, ‖f‖² = Ef², E_k = k(k+n−2). 𝓡f(u) is the mean of f over S∩u^⊥; 𝓡 is the multiplication by λ_k on the harmonics of degree k, λ_k = 0 for odd k and
 λ_k = (−1)^{k/2}·1·3·5⋯(k−1)/((n−1)(n+1)⋯(n+k−3)) for even k.
|λ_k| decreases in k (k even). 𝒩 = {6, 10, 14, …}: the degrees k ≥ 4 with λ_k < 0. x_+ = max(x,0).

**Idea.** For a solution the inequality 1−e^{−d} ≤ ⟨∇ψ,∇φ⟩ of [A, Lemma 5(a)] (φ = log ρ_K, ψ = log h_K, d = ψ−φ ≥ 0), integrated against the right weight, becomes a quadratic form in r = ρ_K^{n−1}/Eρ_K^{n−1} that is diagonal in spherical harmonics, and the degrees 4, 8, 12, … enter with the good sign. So d is small in the mean, compared with the part of r in the degrees 6, 10, 14, …. On the other hand the equation says that d is a constant minus log 𝓡r+(n−1)^{−1}log r; tested with r−1 it bounds ‖r−1‖² by the mean of d times the oscillation of r. Together: ‖r−1‖² ≤ θ‖r−1‖² with θ < 1.

---

# 2. Three inequalities

Let K solve Problem 5, ρ = ρ_K, h = h_K (on S), and
 φ = log ρ, ψ = log h, d = ψ−φ ≥ 0, r = ρ^{n−1}/Eρ^{n−1}, a = 𝓡r.
|K∩u^⊥| = κ_{n−1}·E(ρ^{n−1})·a(u), so **h·a is constant**. ρ, h, a are positive Lipschitz functions on S, and Er = Ea = 1. Put
 R = max ρ/min ρ = e^τ, e^ω = max r/min r = R^{n−1}, so ω = (n−1)τ; m = min r. Then m ≤ 1 ≤ max r = e^ωm. (2.1)
*Elementary bounds:*
 a ≥ m; 0 ≤ d ≤ τ; |∇φ|² ≤ e^{2τ}−1 almost everywhere. (2.2)
[The first is clear; h ≤ max ρ and ρ ≥ min ρ give the second. Let ρ be differentiable at w. The outer normal of K at ρ(w)w is N = (w−∇φ(w))/(1+|∇φ(w)|²)^{1/2}, so min ρ ≤ h_K(N) = ρ(w)⟨w,N⟩ = ρ(w)(1+|∇φ(w)|²)^{−1/2}.]

**Assume from now on that r_2 = 0.** This is the assumption on E[ρ^{n−1}w⊗w] in Theorem 6(a). Put
 𝒫 = E[ra⟨∇ψ,∇φ⟩], ℓ = 1+e^{τ/2}(ne^{2τ}−1).

**Lemma 7.** (a) (n−1)𝒫 = −Σ_{k≥4}E_kλ_k‖r_k‖², and E[ra(1−e^{−d})] ≤ 𝒫.
(b) E|∇r|² = Σ_{k≥4}E_k‖r_k‖² ≤ (n−1)²e^ωℓ𝒫.
(c) e^{−ω−τ}‖r−1‖² ≤ −m(n−1)Σ_{k≥4}λ_k‖r_k‖²+(1−m)e^τ(n−1)𝒫.

*Proof.* (a) First, 1−e^{−d} ≤ ⟨∇ψ,∇φ⟩ almost everywhere [A, Lemma 5(a)]: let φ, ψ be differentiable at w; the point x = h(w)(w+∇ψ(w)) (the gradient of h_K at w) belongs to K, and y = ρ(w)^{−1}(w−∇φ(w)) (the gradient of the gauge of K at w) belongs to K°; so 1 ≥ ⟨x,y⟩ = e^{d(w)}(1−⟨∇ψ(w),∇φ(w)⟩). Multiply by ra > 0 and take the mean; this is the second claim. As ha is constant, ∇ψ = −∇a/a, and ∇φ = ∇r/((n−1)r). So (n−1)𝒫 = −E⟨∇a,∇r⟩ = −ΣE_kλ_k‖r_k‖²; r is even and r_2 = 0.

(b) The gauge of K is convex and homogeneous of degree 1, so (Δ+n−1)e^{−φ} ≥ 0 on S in the sense of distributions, i.e. E⟨∇f,∇e^{−φ}⟩ ≤ (n−1)E[fe^{−φ}] for every Lipschitz function f ≥ 0. Take f = e^φrd. As ∇r = (n−1)r∇φ, ∇f = e^φr(n d∇φ+∇d), and ∇e^{−φ} = −e^{−φ}∇φ, so
 −E[r⟨∇d,∇φ⟩]−nE[rd|∇φ|²] ≤ (n−1)E[rd].
Here ⟨∇d,∇φ⟩ = ⟨∇ψ,∇φ⟩−|∇φ|². With (2.2),
 E[r|∇φ|²] ≤ E[r⟨∇ψ,∇φ⟩]+E[rd(n−1+n|∇φ|²)] ≤ E[r⟨∇ψ,∇φ⟩]+(ne^{2τ}−1)E[rd].
By (a) ⟨∇ψ,∇φ⟩ ≥ 0, so with a ≥ m the first term is ≤ 𝒫/m. Moreover
 d ≤ 2sinh(d/2) = e^{d/2}(1−e^{−d}) ≤ e^{τ/2}(1−e^{−d}), (2.3)
so E[rd] ≤ m^{−1}e^{τ/2}E[ra(1−e^{−d})] ≤ e^{τ/2}𝒫/m. Hence E[r|∇φ|²] ≤ ℓ𝒫/m, and E|∇r|² = (n−1)²E[r²|∇φ|²] ≤ (n−1)²·e^ωm·ℓ𝒫/m.

(c) Let p = 1/(n−1). ae^d = ah/ρ is a constant times r^{−p}, say ae^d = γr^{−p}. Taking means, γE r^{−p} = E[ae^d] ≥ Ea = 1 and E r^{−p} ≤ m^{−p}; so γ ≥ m^p. By the mean value theorem (r−1)(r^{−p}−1) ≤ −p(max r)^{−p−1}(r−1)², because 1 ≤ max r. As E(r−1) = 0,
 −(n−1)E[(r−1)ae^d] = −(n−1)γE[(r−1)(r^{−p}−1)] ≥ m^p(max r)^{−p−1}‖r−1‖² = e^{−τ}(e^ωm)^{−1}‖r−1‖², (2.4)
since (m/max r)^p = e^{−ω/(n−1)} = e^{−τ}. On the other hand E[(r−1)a] = Σ_{k≥4}λ_k‖r_k‖², and by (2.2) and (a)
 −E[(r−1)a(e^d−1)] ≤ E[(1−r)_+r^{−1}·e^d·ra(1−e^{−d})] ≤ (m^{−1}−1)e^τ𝒫.
Add the two, compare with (2.4), and multiply by m. ∎

---

# 3. The criterion

**Proposition 8.** *Let n ≥ 3, let K solve Problem 5, r_2 = 0, and R ≥ max ρ_K/min ρ_K. Let t ≥ 0 and suppose that*
 η := 1−(n−1)tR^{n−1}(1+R^{1/2}(nR²−1)) > 0,
 (E1) (n−1)|λ_6|·Rⁿ < 1,
 (E2) R·[(n−1)|λ_k|+(R^{n−1}−1)R·E_k(|λ_k|−t)_+/η] < 1 *for all* k ∈ 𝒩.
*Then K is a ball.*

*Proof.* The left sides of (E1), (E2) and 1/η increase with R. So we may assume R = max ρ/min ρ = e^τ, R^{n−1} = e^ω, and use Section 2. By Lemma 7(b), t·E|∇r|² ≤ (1−η)(n−1)𝒫. Subtract this from Lemma 7(a):
 η(n−1)𝒫 ≤ −Σ_{k≥4}E_k(λ_k+t)‖r_k‖² ≤ Σ_{k∈𝒩}E_k(|λ_k|−t)_+‖r_k‖²,
as λ_k > 0 for k ≥ 4, k ∉ 𝒩, k even. Insert this in Lemma 7(c), with ‖r−1‖² = Σ_{k≥4}‖r_k‖²:
 Σ_{k≥4}e^{−ω−τ}‖r_k‖² ≤ Σ_{k∈𝒩}c_k‖r_k‖², c_k = m(n−1)|λ_k|+(1−m)e^τE_k(|λ_k|−t)_+/η. (3.1)
Here e^{−ω} ≤ m ≤ 1 by (2.1), and c_k is an affine function of m. For m = 1 its value is (n−1)|λ_k| ≤ (n−1)|λ_6| < e^{−ω−τ} by (E1). For m = e^{−ω} it is e^{−ω}[(n−1)|λ_k|+(e^ω−1)e^τE_k(|λ_k|−t)_+/η] < e^{−ω−τ} by (E2). So c_k < e^{−ω−τ} for all k ∈ 𝒩, and (3.1) shows that r_k = 0 for all k ≥ 4. So r = 1 and ρ is constant. ∎

---

# 4. The numbers

We use (n−1)|λ_6| = 15/((n+1)(n+3)) and E_6|λ_6| = 90(n+4)/((n−1)(n+1)(n+3)).

**n ≥ 7.** Take t = 0; so η = 1. Put q_k = E_k|λ_k|. For even k ≥ 2, q_{k+2}/q_k = (1+2/k)(1+2/(n+k−2))(k+1)/(n+k−1). This decreases in n, and for n = 7 it is < 1, because k(k+5)(k+6)−(k+2)(k+7)(k+1) = k²+7k−14 > 0. So q_k and |λ_k| decrease in k, and (E2) has to be checked for k = 6 only. With Rⁿ⁻¹ = 1+n²/140 it reads
 R·[15/((n+1)(n+3))+(n²/140)·R·90(n+4)/((n−1)(n+1)(n+3))] < 1. (4.1)
For 7 ≤ n ≤ 300, (4.1) and (E1) were checked with ball arithmetic (for n = 7 the left side of (4.1) is 0.995; this is the worst case). For n > 300: 1+n²/140 ≤ n²/139, so log R ≤ (n−1)^{−1}log(n²/139) ≤ 0.0217, R ≤ 1.022, and n²(n+4)/((n−1)(n+1)(n+3)) ≤ 1.004; so the left side of (4.1) is ≤ 1.022·(0.0002+(9/14)·1.022·1.004) < 0.68. (E1): 15(1+n²/140)R/((n+1)(n+3)) ≤ 15(1/n²+1/140)·1.022 < 0.12.

**n = 6.** t = 0. Here |λ_k| = 3y with y = 1/((k+1)(k+3)), and E_k|λ_k| = 3(1−3y) (it increases to 3). With Q = (R⁵−1)R the bracket in (E2) is 15y+3Q(1−3y) = 3Q+(15−9Q)y. For R = 1.044 one has Q < 0.26, so the bracket is largest for k = 6, y = 1/63.

**n = 3, 4, 5.** Take t = 0.1154, 0.0317, 0.0041. For the degrees with |λ_k| ≤ t, (E2) reads R(n−1)|λ_k| < 1 and follows from (E1). So only k ≤ 46, 30, 50 have to be checked. *Example n = 4:* |λ_k| = 1/(k+1), E_k = k(k+2), R = 1.0185, R³ = 1.05653, η = 0.5802; the left sides of (E2) for k = 6, 10, 14, 18, 22, 26, 30 are 0.976, 0.996, 0.995, 0.92, 0.76, 0.51, 0.15, and (E1) is 0.4286·1.0761 = 0.461 < 1.

All these checks: `code_A4/table.py`, output `code_A4/table.out` (exact rational input, ball arithmetic with 120 bits). This proves Theorem 6(a). ∎

---

# 5. The position near the ball

**Lemma 9.** *Let n ≥ 3, τ₀ ≥ 0, x₀ > 0 and*
 1−e^{−2x₀} > (2(n+2)/(π(n−1)))·(e^{(n−1)τ₀}−1). (5.1)
*Let K₀ be an origin-symmetric convex body with max ρ_{K₀}/min ρ_{K₀} ≤ e^{τ₀}. Then there is T ∈ SL(n) such that K = TK₀ satisfies: E[ρ_K^{n−1}w⊗w] is a multiple of the identity, and max ρ_K/min ρ_K ≤ e^{τ₀+x₀}.*

*Proof.* We may assume 1 ≤ r₀ ≤ e^{(n−1)τ₀} =: 1+β for r₀ = ρ_{K₀}^{n−1}. For T ∈ SL(n) put F(T) = E[r₀(w)|Tw|^{−1}]. Let 𝒯 be the set of all positive definite T with det T = 1 whose largest and smallest eigenvalues satisfy s_max ≤ e^{x₀}s_min. This set is compact and F is continuous; let T be a point of maximum of F on 𝒯.

*Interior case: s_max < e^{x₀}s_min.* For symmetric N with trace 0 and small |v|, e^{vN}T = O_vT_v with O_v orthogonal and T_v ∈ 𝒯, and F(e^{vN}T) = F(T_v). So the derivative at v = 0 vanishes: E[r₀(w)⟨NTw,Tw⟩|Tw|^{−3}] = 0. By polar coordinates and the change of variables x = Ty this mean is (n−1)/|S| times ∫_{K₀}⟨NTy,Ty⟩|Ty|^{−3}dy = ∫_K⟨Nx,x⟩|x|^{−3}dx, i.e. it is equal to E[ρ_K^{n−1}(w)⟨Nw,w⟩]. So E[ρ_K^{n−1}w⊗w] is a multiple of Id. The point of the boundary of K in the direction Tw has the norm ρ_{K₀}(w)|Tw|, hence max ρ_K/min ρ_K ≤ e^{τ₀}s_max/s_min ≤ e^{τ₀+x₀}.

*Boundary case: s_max² = A, s_min² = D, A = e^{2x₀}D.* We show that this contradicts (5.1). Let T be diagonal with the eigenvalues s_1, …, s_n, I₊ = {i: s_i² = A}, I₋ = {j: s_j² = D}. Let N = −|I₊|^{−1}Σ_{I₊}e_i⊗e_i+|I₋|^{−1}Σ_{I₋}e_j⊗e_j. For small v > 0 e^{vN}T belongs to 𝒯, so the right derivative of F(e^{vN}T) at 0 is ≤ 0. This is the statement that the average over all pairs (i,j) ∈ I₊×I₋ of E[r₀f_{ij}] is ≤ 0, f_{ij}(w) = |Tw|^{−3}(Aw_i²−Dw_j²). So there is a pair (i,j) with E[r₀f] ≤ 0, f = f_{ij}. As 1 ≤ r₀ ≤ 1+β, E[r₀f] ≥ E f₊−(1+β)E f₋, so
 E f ≤ β·E f₋. (5.2)
f is homogeneous of degree −1, so (5.2) holds also for the mean over a standard Gaussian vector g in ℝⁿ instead of w. Use |y|^{−3} = c∫_0^∞v^{1/2}e^{−v|y|²}dv and put
 W(v) = v^{1/2}(1+2vA)^{−1}(1+2vD)^{−1}∏_{l≠i,j}(1+2vs_l²)^{−1/2}.
With E e^{−vs²g_1²} = (1+2vs²)^{−1/2} and E s²g_1²e^{−vs²g_1²} = s²(1+2vs²)^{−3/2},
 E f(g) = c∫_0^∞v^{1/2}∏_l(1+2vs_l²)^{−1/2}·(A/(1+2vA)−D/(1+2vD))dv = c(A−D)∫W(v)[(1+2vA)(1+2vD)]^{−1/2}dv. (5.3)
For the negative part put y₁ = A^{1/2}g_i, y₂ = D^{1/2}g_j, α₁ = 2v+1/A ≤ α₂ = 2v+1/D. Then
 E(Dg_j²−Ag_i²)₊e^{−v(Ag_i²+Dg_j²)} = (2π)^{−1}(AD)^{−1/2}∫_{ℝ²}(y₂²−y₁²)₊e^{−(α₁y₁²+α₂y₂²)/2}dy.
Where y₂² > y₁² we have α₁y₁²+α₂y₂² ≥ ½(α₁+α₂)|y|² ≥ (α₁α₂)^{1/2}|y|². So the right side is ≤ (AD)^{−1/2}(α₁α₂)^{−1}E(g_2²−g_1²)₊ = (AD)^{1/2}[(1+2vA)(1+2vD)]^{−1}·(2/π); here E(g_2²−g_1²)₊ = ½E|g_1−g_2||g_1+g_2| = E|g_1|·E|g_2| = 2/π. Therefore
 E f₋(g) ≤ (2/π)(AD)^{1/2}c∫W(v)dv. (5.4)
As 1+2vA ≤ (A/D)(1+2vD), [(1+2vA)(1+2vD)]^{−1/2} ≥ (D/A)^{1/2}(1+2vD)^{−1}. Let W₁(v) = v^{1/2}(1+2vD)^{−(n+2)/2}. W/W₁ is a product of powers of the functions (1+2vD)/(1+2vs²), s² ≥ D, so it is non-increasing, and so is (1+2vD)^{−1}. By Chebyshev's inequality for two monotone functions
 ∫W(1+2vD)^{−1}dv/∫W dv ≥ ∫W₁(1+2vD)^{−1}dv/∫W₁dv = B(3/2,(n+1)/2)/B(3/2,(n−1)/2) = (n−1)/(n+2)
(B(·,·) the beta function). So (5.2)–(5.4) give (A−D)(AD)^{−1/2}(D/A)^{1/2}(n−1)/(n+2) ≤ 2β/π. The left side is (1−D/A)(n−1)/(n+2) = (1−e^{−2x₀})(n−1)/(n+2). This contradicts (5.1). ∎

**Proof of Theorem 6(b).** The hypothesis h_K(u)|K∩u^⊥| = const is invariant under linear maps [h_{TK}(u) = h_K(Tᵗu), |TK∩u^⊥| = |det T|·|K∩(Tᵗu)^⊥|/|Tᵗu|]. So let B ⊂ K₀ ⊂ (1+ε_n)B, K₀ a linear image of K. Apply Lemma 9 with e^{τ₀} = 1+ε_n, e^{x₀} = R_n/(1+ε_n). (5.1) reads
 1−((1+ε_n)/R_n)² > (2(n+2)/(π(n−1)))((1+ε_n)^{n−1}−1). (5.5)
For n ≤ 300 this was checked with ball arithmetic (`code_A4/table.py`). For n > 300: log R_n ≥ n^{−1}log(n²/140) ≥ 6.4/n and ε_n ≤ 0.002/n, so x₀ ≥ 6.39/n and the left side is ≥ 1−e^{−12.78/n} ≥ 12/n; the right side is ≤ 0.65·(e^{0.6/n}−1) ≤ 0.4/n. So a linear image of K satisfies the assumptions of (a), and K is an ellipsoid. Finally 1/(90n²) ≤ ε_n for every n ≥ 3. ∎

*Remark.* That every origin-symmetric convex body K₀ has a linear image with the property in (a): F has a maximum on SL(n), because F(T) → 0 as |T| → ∞ in SL(n). [F(T) ≤ C(K₀)∫_0^∞v^{−1/2}∏(1+2vs_i²)^{−1/2}dv, s_i the singular values, ∏s_i = 1. The part v > V is ≤ C∫_V^∞v^{−1/2}(2v)^{−n/2}dv, small for large V; the part v ≤ V is ≤ ∫_0^Vv^{−1/2}(1+2vs_max²)^{−1/2}dv → 0.]

---

# 6. Comments

1. *What is new.* Alfonseca, Nazarov, Ryabogin and Yaskin proved that there is some neighbourhood of the ball (in the Banach–Mazur distance) in which only ellipsoids solve Problem 5; its size is not explicit. On the other side, every solution is within a factor √6 of an ellipsoid, for n = 3 within 1.3 (`targets/busemann-petty-5-reductions/constructor_A2.md`, Theorem E). So in a fixed dimension Problem 5 is a question about bodies whose distance to the ball lies between two explicit numbers: in ℝ³ between 1.0013 and 1.3, in ℝ⁷ between 1.012 and √6.
2. *Size of the neighbourhood.* For n → ∞ the criterion with t = 0 allows R^{n−1} = (1/90−o(1))n². For t = 0 the only loss in the limit of small amplitude is the oscillation of r in front of 𝒫 in Lemma 7(c).
3. *Low dimensions.* For n = 3, 4, 5 the numbers E_k|λ_k| are unbounded in k, and the high degrees are controlled by Lemma 7(b), i.e. by a second use of convexity. This is the main loss for n = 3: for small amplitude Lemma 7(b) has the factor n(n−1)².
4. *The degree 6.* For small amplitude the inequality of Lemma 7(c) contains the factor 1−(n−1)|λ_6| = 1−15/((n+1)(n+3)), the spectral gap found in `targets/busemann-petty-5-8/constructor_A.md`, Section 5.

# 7. Credit and literature

- The pointwise inequality in Lemma 7(a) is Lemma 5(a) of [A]; it was found on the same day in `targets/busemann-petty-5-linear/constructor_A.md` (Proposition 2), where also the integrated form with the weight ra and the sign of the degrees 4, 8, 12, … appear for the first time (Proposition 3 there). Lemma 7(b), (c), Proposition 8, Lemma 9 and the numbers are new here.
- M. A. Alfonseca, F. Nazarov, D. Ryabogin, V. Yaskin, *The solution of the fifth and the eighth Busemann–Petty problems in a small neighborhood of the Euclidean ball*, Adv. Math. 390 (2021), 107920, arXiv:2101.08384: the local theorem.
- Searches of 22 December 2026 as in [A, Section 8]; the folders `busemann-petty-5-*` were searched for "explicit" and "neighbourhood": an explicit local theorem in the C² topology was only sketched (`busemann-petty-5-8`), and `busemann-petty-5-reductions/constructor_A2.md`, Theorem D, has an explicit region described by the second derivatives of ‖·‖_K².

*Verdict.* Theorem 6: NEW AS FAR AS WE CAN TELL.

# 8. What an auditor should attack hardest

1. Lemma 7(b): the test function e^φrd in the distributional inequality, the factor n in front of rd|∇φ|², and that ⟨∇ψ,∇φ⟩ ≥ 0 is used when a is replaced by its minimum.
2. Lemma 7(c): γ ≥ m^p; the direction of the mean value estimate; m = min r is a free number in [e^{−ω},1].
3. (3.1): a convex combination in m, so two conditions are enough.
4. Lemma 9, boundary case: several equal extreme eigenvalues; (5.2) for Gaussian means; the bound for E f₋; the comparison of W and W₁.
5. The numbers: for t > 0 only finitely many degrees; for n = 6 the supremum over k is attained at k = 6 although E_k|λ_k| increases.

# 9. Proposed sheet text (LaTeX)

```latex
\item[(xiii)] \emph{An explicit neighbourhood.} \emph{Let $n\ge3$, and let $K\subset\R^n$ be an origin-symmetric convex body satisfying (1) whose Banach--Mazur
distance to the ball is at most $1+\frac1{90n^2}$ (for $n\ge7$: at most $1+\frac3{5n^2}$). Then $K$ is an ellipsoid.} The local theorem of Alfonseca, Nazarov,
Ryabogin and Yaskin has a neighbourhood that is not explicit. \emph{Idea of the proof.} Let $\varphi=\log\varrho_K$, $\psi=\log h_K$, $d=\psi-\varphi\ge0$,
$r=\varrho_K^{n-1}$ normalized to mean $1$, and $a=\mathcal Rr$, so that $h_Ka$ is constant; by a linear map one can remove the part of $r$ of degree $2$.
Convexity gives $1-e^{-d}\le\langle\nabla\psi,\nabla\varphi\rangle$ almost everywhere. With the weight $ra$ the right-hand side integrates to
$-\frac1{n-1}\sum k(k+n-2)\lambda_k\|r_k\|^2$, where the degrees $4,8,12,\dots$ have the good sign. So $d$ is small in the mean, in terms of the degrees $6,10,\dots$
of $r$; for $n\le5$ the high degrees are absorbed with a second convexity inequality for $\int|\nabla r|^2$. The equation, tested with $r-1$, bounds
$\|r-1\|^2$ by the mean of $d$ times the oscillation of $r$, and the product of the two constants is less than $1$.
```

---

# Errata after the audit (22 December 2026, 14:23 PT; appended by the recorder)

The text above is the audited version (md5 d9c3188ce37e09c6d514f30b4a0a1c32); it was not changed. The hostile audit (`audit_hostile_A4.md`) and the blind reconstruction (`blind_reconstruction_A4.md`, level 1) confirm Theorem 6 and Lemma 9 with the stated numbers.

1. *Section 7.* The title of the paper of 2021 is "A solution to the fifth and the eighth Busemann–Petty problems in a small neighborhood of the Euclidean ball".
2. *Statement on the sheet.* The hypothesis is written as an inclusion, B ⊂ TK ⊂ (1+1/(90n²))B for a linear map T. In the survey of the same authors (2023) the Banach–Mazur distance is the logarithm of this factor.
3. *Idea of the proof (Section 9).* The linear map has to leave the body near the ball; this is the content of Lemma 9. The bound for ‖r−1‖² has a second term, (15/((n+1)(n+3)))‖r−1‖², from the first term in Lemma 7(c).
4. *Range.* For n ≥ n₀ Theorem 6(b) is contained in Theorem 1 of [A]. It concerns Problem 5 only; for Problem 8 see `constructor_A5.md`.
5. *Lemma 9.* Convexity of K₀ is not used. The blind reconstruction has another proof with the same constant.
