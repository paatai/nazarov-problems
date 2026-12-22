Curated by Paata Ivanisvili

# N069: no vertex of degree one on the sphere, for every number N ≥ 2 of points

Target `skeleton-sphere-pendant`. Constructor A, 21–22 December 2026 (Pacific time).

**Status: PROVED (awaiting hostile audit and blind reconstruction).** (1) For every nonconstant meromorphic ψ in the disc whose spherical image has area (with multiplicity) at most half of the sphere, |∫(1/η+η̄)ρ dA| < 2∫ρ dA, ρ = |ψ′|²/(1+|ψ|²)². (2) Hence on a simply connected domain of the sphere of area at most 2π the Neumann problem Δ_SV = −k with a point sink at one prime end has a solution without interior critical points. (3) Hence, for every Morse–Smale configuration of N ≥ 2 points on the sphere, every vertex of the skeleton has degree at least two, and each side of the closed curve formed by the two descending separatrices of a loop saddle contains a point of the configuration. For N = 3 this excludes the two maps with a pendant edge that were still open; together with the earlier results only the figure-eight, the theta graph and the digon with a loop remain, and no skeleton of three points has an isthmus. No numerics are used. Not claimed: whether the digon with a loop occurs for N = 3; the classification for N ≥ 4. The inequality in the form in which it was suggested (all univalent ψ, no bound on the area) is false; see Section 7.

---

## 1. Claims

> **Notation.** 𝔻 = {|η| < 1}, 𝕋 = ∂𝔻, dA area measure on ℂ. S² is the unit sphere, identified with ℂ∪{∞} by stereographic projection, metric 4|dz|²/(1+|z|²)², area 4π; ∇_S, Δ_S its gradient and Laplacian. For ψ meromorphic in 𝔻, ρ_ψ = |ψ′|²/(1+|ψ|²)² (smooth, also at the poles); 4ρ_ψdA is the pull-back of the area measure of S².
>
> **Theorem 1.** Let ψ be a nonconstant meromorphic function in 𝔻 with ∫_𝔻ρ_ψdA ≤ π/2. Then |∫_𝔻(1/η+η̄)ρ_ψ(η)dA(η)| < 2∫_𝔻ρ_ψdA.
>
> **Theorem 2.** Let D ⊂ S² be a simply connected domain with |D| ≤ 2π, Φ : 𝔻 → D a conformal bijection, s_0 ∈ 𝕋, k > 0, and ϱ = 4ρ_Φ. (i) There is a real V ∈ C^∞(D), unique up to an additive constant, such that v = V∘Φ ∈ W^{1,1}(𝔻) and
>  (WP) ∫_𝔻∇v·∇ϕdA = k∫_𝔻ϕϱdA − k|D|ϕ(s_0) for all ϕ ∈ C¹(𝔻̄);
> it satisfies Δ_SV = −k in D. (ii) ∇_SV has no zero in D.
>
> **Theorem 2′.** Let D ⊂ S² be a Jordan domain with |D| ≤ 2π, a_0 ∈ ∂D; assume that every b ∈ ∂D∖{a_0} has a neighbourhood in which D is, in a smooth chart, the set above the graph of a C^{1,α} function, α = α(b) ∈ (0,1). Let V ∈ C²(D)∩C¹(D̄∖{a_0}) be real, Δ_SV = −k in D (k > 0 constant), ∂_nV = 0 on ∂D∖{a_0}, |V(x)| ≤ C(1+|log|x−a_0||) in D. Then ∇_SV has no zero in D.
>
> **Part II.** A = {a_1,…,a_N} ⊂ S², N ≥ 2, U = Σlog|x−a_i|, gradient curves: trajectories of −∇_SU; A is Morse–Smale if all critical points are nondegenerate and no gradient curve joins two saddles. Skeleton K_A: vertices = local maxima, edges e_s = {s}∪(the two ascending separatrices of the saddle s). Loop saddle: both descending separatrices δ_1(s), δ_2(s) end at the same a ∈ A; J_s = δ_1∪δ_2∪{s,a}. deg(m) = number of ascending separatrices coming from m.
>
> **Theorem 3.** Let N ≥ 2 and A Morse–Smale. (a) If s is a loop saddle, each of the two components of S²∖J_s contains a point of A. (b) Every vertex of K_A has degree at least 2.
>
> **Corollary 4.** N = 3: no skeleton has an isthmus; the figure-eight with a pendant edge (maps (5), (6) of `paper/sphere-skeletons`, Figure 1) does not occur; every skeleton of a Morse–Smale configuration of three points is the figure-eight (1), the theta graph (2) or the digon with a loop (3).
>
> **Remark (some bound on the area is needed).** For a spherical cap D with |D| > 3π and a_0 ∈ ∂D the solution of Theorem 2′ has a critical point in D.

## 2. Claim ledger
| Claim | Tag |
|---|---|
| Theorem 1 | [proved], Section 3 (checked numerically, `code_A/check_ineq.py`; not needed) |
| Theorems 2, 2′ | [proved], Section 4 |
| Remark on caps | [proved], Section 7 |
| Theorem 3 | [proved] from Theorem 2′ and standard facts on Morse–Smale flows, Section 5 |
| Corollary 4 | [proved] from Theorem 3 and Theorems 1.4(d), 1.8(c), 1.10(a) of the project's verified paper `paper/sphere-skeletons` |
| Exclusion of map (3) for N = 3; classification for N ≥ 4 | not claimed |

**Idea of Theorem 1.** The spherical density is ¼Δlog(1+|ψ|²), not a sum of squares of moduli of holomorphic functions, so the flat argument (Cauchy–Schwarz for the coefficients of Φ) does not apply to ψ. Multiply (1,ψ) by the outer function q with |q|²(1+|ψ|²) = 1 on 𝕋. This changes log(1+|ψ|²) by a harmonic function and turns (1,ψ) into a holomorphic disc f = q(1,ψ) in the unit ball of ℂ² with boundary on the unit sphere. For f both sides of the inequality are expressions in the Taylor coefficients, and unitarity on the circle gives two identities that make the Cauchy–Schwarz inequality sufficient, with an exact threshold computation at area ½.

## 3. Proof of Theorem 1

### 3.1. Reduction to a disc in the ball
Write ψ = g_1/g_0 with g_0, g_1 holomorphic in 𝔻 without common zeros, L = log(|g_0|²+|g_1|²) ∈ C^∞(𝔻). A direct computation gives ¼ΔL = |g_0g_1′−g_1g_0′|²/(|g_0|²+|g_1|²)² = ρ_ψ =: ρ. Fix 0 < r < 1 and put ψ_r(η) = ψ(rη), ρ_r(η) = r²ρ(rη) = ρ_{ψ_r}(η). The function −½L(re^{iθ}) is real-analytic on 𝕋, so its Fourier coefficients decay exponentially and it is the real part on 𝕋 of a function H holomorphic in a neighbourhood of 𝔻̄. Let
 f(η) = e^{H(η)}(g_0(rη),g_1(rη)) = Σ_{n≥0}f_nη^n, f_n ∈ ℂ²,
holomorphic in a neighbourhood of 𝔻̄. With ⟨a,b⟩ = a_1b̄_1+a_2b̄_2, ‖a‖² = ⟨a,a⟩:
 ‖f‖ = 1 on 𝕋, f has no zeros in 𝔻̄, and ¼Δlog‖f‖² = ρ_r in 𝔻, (3.1)
because log‖f(η)‖² = L(rη)+2Re H(η). Comparing Fourier coefficients in ‖f(e^{iθ})‖² = 1:
 Σ_{n≥0}‖f_n‖² = 1, Σ_{n≥0}⟨f_{n+1},f_n⟩ = 0. (3.2)
Put P = 1−‖f_0‖² = Σ_{n≥1}‖f_n‖². P > 0, since otherwise f and ψ_r would be constant.

### 3.2. Two formulas
**Lemma 1.** Let λ = (1/π)∫_𝔻ρ_rdA, M_r = ∫_𝔻(1/η+η̄)ρ_rdA, β = ⟨f_1,f_0⟩/‖f_0‖². Then
 λ = Σ_{n≥1}n‖f_n‖², M_r/π = 2Σ_{n≥1}n⟨f_{n+1},f_n⟩−β.
*Proof.* Let B = log‖f‖²; B = 0 on 𝕋, and there ∂_{|η|}B = ∂_{|η|}‖f‖² = Σ_{n,m}(n+m)⟨f_n,f_m⟩e^{i(n−m)θ}. The divergence theorem gives πλ = ¼∫_0^{2π}∂_{|η|}Bdθ = ¼·2π·Σ2n‖f_n‖². The function k(η) = 1/η+η̄ is harmonic in 𝔻∖{0}, and k = 2e^{−iθ} on 𝕋. By Green's formula on {ϵ < |η| < 1}
 ∫kρ_rdA = ¼∫_0^{2π}2e^{−iθ}∂_{|η|}Bdθ − lim_{ϵ→0}¼∫_{|η|=ϵ}(k∂_{|η|}B−B∂_{|η|}k)ϵdθ.
The first term is πΣ_{m≥0}(2m+1)⟨f_{m+1},f_m⟩ = 2πΣ_{m≥1}m⟨f_{m+1},f_m⟩ by (3.2). Near 0, B = B(0)+2Re(βη)+O(|η|²) with β = ∂_ηB(0) = ⟨f_1,f_0⟩/‖f_0‖²; on |η| = ϵ, k = e^{−iθ}/ϵ+O(ϵ), ∂_{|η|}k = −e^{−iθ}/ϵ²+O(1). So
 ∫k∂_{|η|}Bϵdθ → ∫e^{−iθ}2Re(βe^{iθ})dθ = 2πβ and −∫B∂_{|η|}kϵdθ → 2πβ,
and the second term is −¼·4πβ = −πβ. ∎

### 3.3. The estimate
**Lemma 2.** If λ ≤ ½, then 2λ−|M_r|/π ≥ δ(P), where δ(P) = 2−√(1−2P)−√((1+P)/(1−P)), 0 < P ≤ ½. The function δ is positive and increasing on (0,½].
*Proof.* First P = Σ_{n≥1}‖f_n‖² ≤ Σn‖f_n‖² = λ ≤ ½. By Cauchy–Schwarz
 |Σ_{n≥1}n⟨f_{n+1},f_n⟩| ≤ (Σ_{n≥1}n‖f_{n+1}‖²)^{1/2}(Σ_{n≥1}n‖f_n‖²)^{1/2} = ((λ−P)λ)^{1/2}, (3.3)
because Σ_{n≥1}n‖f_{n+1}‖² = Σ_{m≥2}(m−1)‖f_m‖² = λ−P.
Next let κ = Σ_{n≥1}⟨f_{n+1},f_n⟩; by (3.2) ⟨f_1,f_0⟩ = −κ, so |β| = |κ|/(1−P). On the one hand
 |κ| ≤ ½Σ_{n≥1}(‖f_{n+1}‖²+‖f_n‖²) = P−½‖f_1‖²;
on the other hand ‖f_1‖² ≥ |⟨f_1,f_0⟩|²/‖f_0‖² = |κ|²/(1−P). So |κ|+|κ|²/(2(1−P)) ≤ P; dividing by 1−P, |β|+½|β|² ≤ P/(1−P), i.e. (1+|β|)² ≤ (1+P)/(1−P), and
 |β| ≤ √((1+P)/(1−P))−1. (3.4)
By Lemma 1, (3.3), (3.4),
 2λ−|M_r|/π ≥ [2λ−2√(λ(λ−P))]−√((1+P)/(1−P))+1.
The bracket equals 2P/(1+√(1−P/λ)), which is nonincreasing in λ ∈ [P,∞); for λ ≤ ½ it is ≥ its value 1−√(1−2P) at λ = ½. This gives 2λ−|M_r|/π ≥ δ(P).
*Positivity.* Since 2−√(1−2P) > 0, δ(P) > 0 is equivalent to (2−√(1−2P))² > (1+P)/(1−P), i.e. to 5−2P−(1+P)/(1−P) > 4√(1−2P), i.e. (multiply by (1−P)/2) to 2−4P+P² > 2(1−P)√(1−2P). Both sides are ≥ 0 for 0 ≤ P ≤ ½, and with x = 1−2P, (1−P)² = x+P²,
 (2−4P+P²)²−4(1−P)²(1−2P) = (2x+P²)²−4x(x+P²) = P⁴ > 0.
*Monotonicity.* δ′(P) = (1−2P)^{−1/2}−(1−P)^{−3/2}(1+P)^{−1/2} on (0,½), which is > 0 because (1−P)³(1+P) = 1−2P+2P³−P⁴ > 1−2P. ∎

### 3.4. End of the proof
Let λ_r = (1/π)∫_𝔻ρ_rdA = (1/π)∫_{|η|<r}ρdA ≤ (1/π)∫_𝔻ρdA ≤ ½. By Lemma 2, 2λ_r−|M_r|/π ≥ δ(P_r), where 1−P_r = ‖f_0‖² = exp(L(0)+2Re H(0)) = exp(L(0)−(1/2π)∫_0^{2π}L(re^{iθ})dθ). As L is subharmonic, P_r is nondecreasing in r. So for ½ ≤ r < 1
 2λ_r−|M_r|/π ≥ δ(P_{1/2}) > 0.
As r → 1, πλ_r → ∫_𝔻ρdA, and M_r = ∫_{|ζ|<r}(r/ζ+ζ̄/r)ρ(ζ)dA(ζ) → ∫_𝔻(1/ζ+ζ̄)ρdA by dominated convergence (|r/ζ+ζ̄/r| ≤ 1/|ζ|+2 for r ≥ ½, and ρ is bounded near 0 and integrable). Hence 2∫ρdA−|∫(1/η+η̄)ρdA| ≥ πδ(P_{1/2}) > 0. ∎

## 4. Proof of Theorems 2 and 2′

### 4.1. Theorem 2(i)
For ζ ∈ 𝔻, η ∈ 𝔻∪𝕋 let N(ζ,η) = −(1/2π)(log|ζ−η|+log|1−ζη̄|)+(|ζ|²+|η|²)/4π.
(4.1) *N(·,η) ∈ W^{1,1}(𝔻), ∫_𝔻∇_ζN(ζ,η)·∇ϕ(ζ)dA(ζ) = ϕ(η)−(1/π)∫_𝔻ϕdA for ϕ ∈ C¹(𝔻̄), and sup_η∫_𝔻|∇_ζN(ζ,η)|dA(ζ) < ∞.* For η ∈ 𝔻, Δ_ζN = −δ_η+1/π, and for |ζ| = 1 the normal derivative of log|ζ−η|+log|1−ζη̄| is Re[ζ/(ζ−η)−ζη̄/(1−ζη̄)] = 1, since ζ/(ζ−η) = 1/(1−ηζ̄) is conjugate to 1/(1−ζη̄); so ∂_nN = 0, and Green's formula gives the identity. The bound |∇_ζN| ≤ C(1+|ζ−η|^{−1}+|ζ−1/η̄|^{−1}) gives the supremum; for η ∈ 𝕋 let tη → η, t ↑ 1 (convergence in W^{1,1}).
*Existence:* ϱ ≥ 0, ∫_𝔻ϱdA = |D|. Let v_0(ζ) = k∫_𝔻N(ζ,η)ϱ(η)dA(η)−k|D|N(ζ,s_0). By Fubini and (4.1), v_0 ∈ W^{1,1}(𝔻) satisfies (WP) (the terms with ∫ϕ cancel).
*Uniqueness:* let u ∈ W^{1,1}(𝔻), ∫∇u·∇ϕ = 0 for all ϕ ∈ C¹(𝔻̄). By Weyl's lemma u = Σ_{n∈ℤ}c_n|ζ|^{|n|}e^{inθ}; for n ≠ 0 take ϕ = |ζ|^{|n|}e^{−inθ}: 0 = lim_{R↑1}∫_{|ζ|<R}∇u·∇ϕ = lim_{R↑1}∫_{|ζ|=R}u∂_nϕds = 2π|n|c_n. So u is constant.
*Regularity:* −Δv = kϱ in 𝔻, so v is smooth, and Δ_SV = −k since Δ_S corresponds to ϱ^{−1}Δ.
*Independence of Φ:* if T is an automorphism of 𝔻, then v∘T solves (WP) for (Φ∘T,T^{−1}(s_0)) by conformal invariance of the Dirichlet integral. So V is not changed (up to constants) if Φ is replaced by Φ∘T.

### 4.2. Theorem 2(ii)
Let x_0 ∈ D. By the last remark we may assume Φ(0) = x_0. From ∂_ζlog|ζ−η| = 1/(2(ζ−η)), ∂_ζlog|1−ζη̄| = −η̄/(2(1−ζη̄)): 2∂_ζN(0,η) = (1/2π)(1/η+η̄), which is s̄_0/π for η = s_0. As ϱ is smooth near 0, differentiation under the integral sign is allowed at ζ = 0, and with ϱ = 4ρ_Φ, |D| = 4∫ρ_ΦdA,
 2∂_ζv(0) = (2k/π)[∫_𝔻(1/η+η̄)ρ_ΦdA − 2s̄_0∫_𝔻ρ_ΦdA]. (4.2)
∫_𝔻ρ_ΦdA = |D|/4 ≤ π/2, so the bracket is not 0 by Theorem 1. As Φ is conformal at 0, ∇_SV(x_0) ≠ 0. ∎

### 4.3. Theorem 2′
Since D is a Jordan domain, S²∖D̄ is not empty; rotate the sphere so that ∞ ∉ D̄. Then D is a bounded Jordan domain in ℂ, V satisfies ΔV = −4k(1+|z|²)^{−2} in D, ∂_nV = 0 on ∂D∖{a_0} (Euclidean normal; the metrics are conformal), and |V| ≤ C(1+|log|z−a_0||). By Carathéodory's theorem Φ extends to a homeomorphism 𝔻̄ → D̄. Let s_0 = Φ^{−1}(a_0), v = V∘Φ, ϱ = 4ρ_Φ = 4|Φ′|²(1+|Φ|²)^{−2} ≤ 4|Φ′|², and v_0 as in 4.1. We show that u = v−v_0 is constant; then Theorem 2 applies.

*Step 1 (regularity off s_0).* Let ζ_1 ∈ 𝕋∖{s_0}, b = Φ(ζ_1). *Φ′ extends continuously to a neighbourhood of ζ_1 in 𝔻̄ and does not vanish there.* After a rotation D = {y > h(x)} near b = 0 with h ∈ C^{1,α} (a smooth change of charts preserves this form up to a rotation of the axes). Let G′ be a C^∞ Jordan domain in {0 < t < ϵ, |x| < ϵ} whose boundary contains [−ϵ/2,ϵ/2]×{0}, and G its image under (x,t) ↦ (x,t+h(x)), ϵ small: G ⊂ D is a C^{1,α} Jordan domain whose boundary contains an arc of ∂D around b. Let g : 𝔻 → G be conformal. By the Kellogg–Warschawski theorem (Pommerenke, *Boundary Behaviour of Conformal Maps*, Theorems 3.5, 3.6) g′ extends to a nonvanishing continuous function on 𝔻̄. χ = Φ^{−1}∘g is holomorphic and injective in 𝔻, continuous up to an open arc I ∋ g^{−1}(b), |χ| = 1 on I; by the reflection principle χ extends holomorphically and injectively across I near g^{−1}(b), so χ′ ≠ 0 there, and Φ = g∘χ^{−1} near ζ_1.
So v ∈ C¹(𝔻̄∖{s_0}), ∂_nv = 0 on 𝕋∖{s_0}, and ϱ is bounded near every point of 𝕋∖{s_0}. Then also v_0 ∈ C¹(𝔻̄∖{s_0}), ∂_nv_0 = 0 there: near ζ_1 the part of ϱ close to ζ_1 is bounded, |∇_ζN| ≤ C(1+|ζ−η|^{−1}) for |ζ|, |η| ≤ 1 (note |ζ−1/η̄| ≥ |ζ−η| for ζ, η ∈ 𝔻̄, η ≠ 0), so one may differentiate under the integral up to the boundary, and ∂_nN(·,η) = 0 on 𝕋∖{η}. Hence u is harmonic in 𝔻, C¹ on 𝔻̄∖{s_0}, ∂_nu = 0 on 𝕋∖{s_0}.

*Step 2 (growth).* |u(ζ)| ≤ C(1+log(1/(1−|ζ|))) in 𝔻. *For v:* by Koebe's theorems dist(Φ(ζ),∂D) ≥ ¼(1−|ζ|²)|Φ′(ζ)| ≥ c(1−|ζ|)², so c(1−|ζ|)² ≤ |Φ(ζ)−a_0| ≤ diam D. *For v_0:* |1−ζη̄| ≥ 1−|ζ|, |ζ−s_0| ≥ 1−|ζ|, and ∫_𝔻|log|ζ−η||ϱ(η)dA(η) ≤ C(1+log(1/(1−|ζ|))): for |η−ζ| ≥ δ := (1−|ζ|)/2 bound the logarithm; for |η−ζ| < δ use ϱ ≤ 4|Φ′|² ≤ 4|D|_e/(πδ²) (|D|_e the Euclidean area; mean value property of Φ′) and ∫_{|η−ζ|<δ}|log|ζ−η||dA ≤ πδ²(1+log(1/δ)).

*Step 3 (reflection).* Put u(ζ) = u(1/ζ̄) for |ζ| > 1. As ∂_nu = 0, the extended function is C¹ across 𝕋∖{s_0}, hence harmonic in ℂ∪{∞}∖{s_0} and bounded near ∞. For ζ = s_0(1+te^{iϑ}), 0 < t < ½, ||ζ|−1| ≥ (t/3)|2cos ϑ+t|, so by Step 2 ∫_0^{2π}|u|dϑ ≤ C(1+log(1/t)). For j ≠ 0 the j-th Fourier coefficient of u in ϑ is A_jt^{|j|}+B_jt^{−|j|}, and the bound forces B_j = 0. So u−c log|ζ−s_0| extends harmonically to s_0 for some c; this entire harmonic function is O(log|ζ|) at ∞, hence constant, and since u is bounded at ∞, c = 0. ∎

(This is the argument of target `skeleton-topology-2`, Section 3.4, with the density 2|Φ′|² replaced by kϱ; it is repeated here so that the proof is complete.)

## 5. Proof of Theorem 3

### 5.1. Standard facts
Let A be Morse–Smale, N ≥ 2. Off A, Δ_SU = −N/2 (each log|x−a_i| has Laplacian 2πδ_{a_i}−½), so critical points are local maxima or saddles, finitely many. U increases backward along gradient curves and S² is compact, so: (F1) backward, a nonconstant gradient curve converges to a local maximum or to a saddle; forward, it reaches a point of A or converges to a saddle. By the Morse–Smale property ascending separatrices come from local maxima and descending separatrices end at points of A. (F2) Around each a ∈ A there are arbitrarily small closed discs whose boundary is crossed only inward and in which every gradient curve ends at a; in a chart with a = 0, U = log|z|+smooth, a gradient curve is there a graph over |z|, and it has a limit direction at a. So the basins B(a) are open. (F3) Near a saddle the flow is topologically conjugate to a linear saddle (Hartman–Grobman). The curve δ_1(s)∪{s}∪δ_2(s) is the unstable manifold of s: it is a C^∞ curve, and the stable manifold (the two ascending separatrices and s) crosses it transversally at s.

**Lemma 3 (saddle passage).** Let σ be an ascending separatrix of a saddle s, q_∞ ∈ σ, q_j → q_∞ with q_j on one fixed side of σ. Then for large j the gradient curves of q_j end at the endpoint a_i(s) of one of the descending separatrices δ_i(s) (the two sides give i = 1 and i = 2), and every limit point of points of these forward curves lies in σ⁺∪{s}∪δ_i(s)∪{a_i(s)}, σ⁺ the part of σ from q_∞ to s.
*Proof.* For a linear saddle this is clear up to the exit from a small neighbourhood of s close to δ_i(s); use (F3), continuous dependence along compact parts of σ⁺ and δ_i(s), and (F2) at a_i(s). ∎

**Lemma 4.** Let m be a local maximum from which at most one ascending separatrix comes. Then exactly one comes from m; it belongs to a loop saddle s, and the component of S²∖J_s that contains m contains no point of A.
*Proof.* For small η > 0 the component Q of {U > U(m)−η} containing m is a disc with smooth boundary Γ, Q̄ contains no other critical point and no point of A, and each gradient curve coming from m crosses Γ exactly once. Let W be the union of {m} and of all gradient curves coming from m; W is open, W = Q∪⋃_{q∈Γ}T(q), T(q) the forward curve from q (including q), and W∩A = ∅. By (F1), T(q) ends at a point of A unless q lies on an ascending separatrix, which happens for at most one q_* ∈ Γ. As Γ∖{q_*} is connected and the basins are open and disjoint, all T(q), q ≠ q_*, end at the same a ∈ A.
*There is a q_*.* Otherwise let x_j ∈ W, x_j → x ∉ W. Then x_j ∈ T(q_j) for large j and q_j → q_∞ ∈ Γ along a subsequence, and continuous dependence and (F2) give x ∈ T(q_∞)∪{a}, so x = a. So W is open and closed in the connected set S²∖{a}, W = S²∖{a}, and A = {a}, contradicting N ≥ 2.
*Identification.* q_* lies on an ascending separatrix σ of a saddle s, coming from m. By Lemma 3, points of Γ close to q_* on its two sides have curves ending at a_1(s) and at a_2(s). So a_1(s) = a_2(s) = a: s is a loop saddle. Let x_j ∈ W, x_j → x ∉ W, x_j ∈ T(q_j), q_j → q_∞. If q_∞ ≠ q_*, then x = a as before. If q_∞ = q_*, Lemma 3 (and σ ⊂ W) gives x ∈ {s}∪δ_1(s)∪δ_2(s)∪{a} = J_s. So ∂W ⊂ J_s. The component Ω of S²∖J_s containing m (m ∉ J_s) is connected, meets W and not ∂W; so Ω ⊂ W, and Ω∩A = ∅. ∎

### 5.2. Theorem 3(a)
Let s be a loop saddle at a and suppose that a component Ω of the complement of the Jordan curve J_s contains no point of A.
*Area.* For small ϵ let Ω_ϵ = Ω∖D̄(a,ϵ) (chart with a = 0, U = log|z|+h, h smooth). By (F2) δ_1(s), δ_2(s) cross |z| = ϵ once each, so Ω∩{|z| = ϵ} is an arc, and Ω_ϵ has a piecewise smooth boundary consisting of this arc and of parts of δ_1∪{s}∪δ_2, where ∂_nU = 0. Green's formula gives (N/2)|Ω_ϵ| = −∫_{Ω_ϵ}Δ_SU = ∫_{Ω∩{|z|=ϵ}}∂_{|z|}U|dz| ≤ (1/ϵ+C)·2πϵ. Letting ϵ → 0, |Ω| ≤ 4π/N ≤ 2π.
*No critical point.* ∂Ω∖{a} = δ_1∪{s}∪δ_2 is a C^∞ curve; U is smooth on Ω̄∖{a}, Δ_SU = −N/2 in Ω, ∂_nU = 0 on ∂Ω∖{a} because ∇_SU is tangent to δ_i and vanishes at s, and |U| ≤ C(1+|log|x−a||). By Theorem 2′ with k = N/2, U has no critical point in Ω.
*Contradiction.* By (F3) one of the two ascending separatrices of s enters Ω at s; it does not meet J_s (distinct gradient curves are disjoint, a is not on it), so it lies in Ω, and it comes from a local maximum m ∈ Ω̄. J_s contains no local maximum, so m ∈ Ω is a critical point. Contradiction. ∎

### 5.3. Theorem 3(b)
A vertex m with deg(m) ≤ 1 gives by Lemma 4 a loop saddle s and a component of S²∖J_s without points of A. This contradicts (a). ∎

## 6. Three points: Corollary 4
By `paper/sphere-skeletons` (verified; Theorem 1.4(d) "Structure", Theorem 1.8(c) "Small N", Theorem 1.10(a) "Three points"): e_s is an isthmus of K_A iff s is a loop saddle; every skeleton of a Morse–Smale configuration of three points is one of the six maps (1)–(6); the dumbbell (4) does not occur. Maps (5) and (6) have a vertex of degree one, so Theorem 3(b) excludes them. Among the six maps exactly (4), (5), (6) have an isthmus. So every skeleton is (1), (2) or (3), and none has an isthmus. ∎

*Consequences for the paper.* 𝒯_3 ⊂ {(1),(2),(3)}, and (1), (2) ∈ 𝒯_3. Conjecture 𝒯_3 = {(1),(2)} is now equivalent to the statement that map (3) does not occur. In Lemma "T0"(b) there, the case x_1 = x_2 of the endpoints of the descending separatrices of s′ never happens. In Proposition "walls"(c) (configurations on the wall Π_60) the type is always theta.

## 7. Why a bound on the area is needed
**Caps.** Let D be the cap Φ(ζ) = cζ, c > 0, s_0 = 1. Then ρ_Φ = c²/(1+c²|ζ|²)² = ¼Δlog(1+c²|ζ|²), |D| = 4πc²/(1+c²), and v = −½log(1+c²|ζ|²)+(2c²/(1+c²))log|ζ−1| satisfies −Δv = 2ρ_Φ in 𝔻 and ∂_nv = −c²/(1+c²)+c²/(1+c²) = 0 on 𝕋∖{1} (on the circle ∂_n log|ζ−1| = ½): it is the solution for k = ½. By symmetry ∂_yv = 0 on the real axis, and for 0 < x < 1
 (d/dx)v(−x) = 0 ⟺ 2(1+c²x²) = (1+c²)x(1+x) ⟺ ((c²−1)x−2)(x−1) = 0.
So there is a critical point ζ = −2/(c²−1) ∈ 𝔻 if c² > 3, that is |D| > 3π. This proves the Remark.
**The suggested inequality for all univalent ψ is false.** Keep the cap with c² > 3, put x_0 = 2/(c²−1), take a base point −x with x_0 < x < 1, let T be the automorphism of 𝔻 with T(0) = −x, T(1) = 1, T′(0) > 0 (it is real on the real axis), and ψ = Φ∘T, a univalent function. By (4.2) for ψ, s_0 = 1, k = ½, and by symmetry (the integral M := ∫(1/η+η̄)ρ_ψdA is real),
 (1/π)(M−2∫ρ_ψdA) = 2∂_ζ(v∘T)(0) = ∂_x(v∘T)(0) = −T′(0)·(d/dx)v(−x) > 0,
because (d/dx)v(−x) > 0 for 0 < x < x_0 (its value at x = 0 is 2c²/(1+c²)) and it changes sign at the simple zero x_0. So M > 2∫ρ_ψdA. For x = x_0 there is equality. (Another example with equality: ψ(ζ) = cζ/(1−ζ)², c > 0, whose image is the complement of the slit [−∞,−c/4], with s_0 = 1: here V = −½log(1+|z|²) has the critical point 0.) So large area must be excluded; the applications only need area ≤ 4π/N ≤ 2π.

## 8. Edge cases and sanity checks
1. *Flat limit:* replace ψ (with ψ(0) = 0 and coefficients φ_n) by cψ, c → 0. Then f = (1+O(c²),cψ+O(c³)), and Lemma 1 gives λ = c²Σn|φ_n|²+O(c⁴) and M/π = c²[2Σ_{n≥1}nφ_{n+1}φ̄_n+Σ_{n≥1}φ_{n+1}φ̄_n]+O(c⁴) (the last sum is −β by (3.2)), the flat formula of `skeleton-topology-2`.
2. *N = 2:* the area bound is exactly 2π; Theorem 1 includes the case of equality ∫ρ = π/2. (For N = 2 the skeleton is a loop at one vertex, degree 2; consistent.)
3. *Two sinks:* the theorem uses one sink. A vertex of degree two lies in a region with two boundary sinks; nothing is claimed there.
4. *Numerics:* `code_A/check_ineq.py` compares Lemma 1 with direct quadrature (agreement to 14 digits) and tests 850 functions ψ with λ ≤ ½, half of them with λ = ½ and adversarial shape: the largest ratio |M|/(2πλ) found was 0.9936, and 2λ−|M|/π−δ(P) ≥ 0.0019.
5. *Multiplicity:* injectivity of Φ is not used in Theorem 1.
6. *The point a_0 may be a corner of any angle, a cusp or a spiral* in Theorem 2′; only the logarithmic bound is used.

## 9. Match with the sheet; what remains
**Verbatim question.** "Choose N independent points a_1,…,a_N uniformly distributed on the Riemann sphere and consider the gradient flow of the random spherical potential V … Describe all possible skeletons of the gradient flow on Ĉ of the potential V that are realized with positive probability." 
*Answered here:* a necessary condition for all N ≥ 2: no vertex of degree one (and both sides of every loop saddle contain a point of the configuration). For N = 3 two of the three open candidates are excluded. *Open:* for N = 3 the digon with a loop (a pair of saddles joining the same two points, with a vertex of degree two between them); the classification for N ≥ 4; whether almost every configuration is Morse–Smale for N ≥ 4; whether isthmuses occur on the sphere for some N ≥ 4 (for the plane they do, `skeleton-topology-2`).
*For the lead:* lead 10 of `catalog/recheck/sweep2_C1.md` is settled: the inequality holds when the spherical area is at most half of the sphere, which is all that is needed, and it is false in general.

## 10. Literature and novelty
*Read:* `paper/sphere-skeletons` (Sections 1, 2, 7), `skeleton-topology-2` (constructor file); the references named there for the hot spots problem were not opened again. *Method:* the normalisation |q|²(1+|ψ|²) = 1 on the circle turns a map to the sphere into a proper holomorphic disc in the ball of ℂ²; this is a standard device (outer functions, inner vectors), but I have not seen it used for a Neumann problem. For the classical limit c → ∞ in ψ = cf, f univalent and normalised, the inequality becomes |f″(0)/2| ≤ 2 (Bieberbach); so without a bound on the area it would have to interpolate between the flat inequality and Bieberbach's theorem, which explains why univalence alone is not the right hypothesis. *Searches:* those recorded in the sheet and in the sweep of 21 December 2026 (OpenAlex, arXiv: gravitational allocation, stagnation points of vortices on the sphere, Weinstein skeletons, hot spots with point sinks, narrow escape on spherical caps): nothing on Theorems 1–3. *Verdict:* NEW AS FAR AS WE CAN TELL.

## 11. Steps an auditor should attack hardest
1. Lemma 1: the contribution −πβ of the pole at 0, and the use of (3.2) for the factor 2m+1 → 2m.
2. (3.4): the two bounds for κ and the algebra (1+|β|)² ≤ (1+P)/(1−P).
3. The threshold: monotonicity in λ and the identity with P⁴.
4. The passage r → 1 with a uniform lower bound (P_r nondecreasing).
5. Lemma 4 on the compact sphere (the case without q_* and the use of N ≥ 2).
6. Section 5.2: |Ω| ≤ 4π/N, and that Ω may be either component of S²∖J_s.

## 12. Proposed sheet text
```latex
\textbf{No vertex of degree one (all $N\ge2$).} For every Morse--Smale configuration of $N\ge2$ points every vertex of the skeleton has degree at
least two, and if both descending separatrices of a saddle $s$ end at the same $a_i$, then each of the two domains bounded by them contains
another point of the configuration. For $N=3$ this excludes the figure-eight with a pendant edge, so every skeleton is the figure-eight, the
theta graph or the digon with a loop, and it has no isthmus.

\emph{Proof in brief.} A vertex of degree one would lie in a simply connected domain $D$ without points $a_i$, of area at most $4\pi/N\le2\pi$, in
which the potential solves $\Delta_SU=-N/2$ with zero normal derivative and one point sink on the boundary. Let $\Phi:\mathbb D\to D$ be conformal,
$\Phi(0)=x_0$, with the sink at $\Phi(s_0)$, and $\rho=|\Phi'|^2/(1+|\Phi|^2)^2$. Then $\nabla U(x_0)=0$ if and only if
$\int_{\mathbb D}(\eta^{-1}+\bar\eta)\rho\,dA=2\bar s_0\int_{\mathbb D}\rho\,dA$. Let $q$ be the outer function with $|q|^2(1+|\Phi|^2)=1$ on the circle
and $f=q\cdot(1,\Phi)=\sum f_n\eta^n$, so that $\sum\|f_n\|^2=1$, $\sum\langle f_{n+1},f_n\rangle=0$. With $\lambda=\sum n\|f_n\|^2=|D|/4\pi$ and
$\beta=\langle f_1,f_0\rangle/\|f_0\|^2$,
\[
\frac1\pi\int_{\mathbb D}\Bigl(\frac1\eta+\bar\eta\Bigr)\rho\,dA=2\sum_{n\ge1}n\langle f_{n+1},f_n\rangle-\beta ,
\]
and the Cauchy--Schwarz inequality gives for $\lambda\le\frac12$, $P=1-\|f_0\|^2$, that the modulus of the right-hand side is at most
$2\lambda-\bigl(2-\sqrt{1-2P}-\sqrt{(1+P)/(1-P)}\bigr)<2\lambda$. So $U$ has no critical point in $D$, although an ascending separatrix of the
saddle must come from a local maximum in $D$.

\emph{Still open:} whether the digon with a loop occurs for $N=3$; the classification for $N\ge4$.
```

## 13. Errata after the audit (22 December 2026, added by the recorder)
The audited version of this file has the md5 6bef601cbe4a9daa7493ab7825fb6d67. The proofs are unchanged; no gap was found. The following points concern the wording (`audit_hostile_A.md`, Section 2) and are applied on the sheet N069.
1. (F1) *Morse–Smale.* Theorem 3 is about Morse–Smale configurations. For N ≥ 4 it is not known that almost every configuration is Morse–Smale, so for N ≥ 4 the theorem alone is not an almost sure statement. Section 12 (sheet text) must say this under "Still open", as Section 9 does. (For N = 3 almost every configuration is Morse–Smale, `paper/sphere-skeletons`, Theorem 1.10(b).)
2. (F2) *Isthmuses.* Section 9 lists "whether isthmuses occur on the sphere for some N ≥ 4" as open. This is withdrawn: the auditor has a proof that they occur for every N ≥ 13 (`audit_hostile_A.md`, Section 5, S3). It has one reader only; until a second reader has confirmed it, the question is neither listed as open nor as settled.
3. (F3) *Credits.* The planar version (`skeleton-topology-2`, problem N068) came first. The reduction in Section 5 and the comparison argument in Section 4.3 are its transfer to the sphere. New are Theorem 1 and the condition on the area. Nearest work outside the project: H. Deng, X. Jiang, X. Yang, J. Zou, arXiv:2611.38451 (November 2026, preprint, automated assistance disclosed by the authors), on first Neumann eigenfunctions; a different problem, and it does not imply Theorem 2.
4. (F4) *Section 12.* Read "a vertex of degree at most one" for "a vertex of degree one", and define q after replacing Φ(η) by Φ(rη), r < 1; the bound 2λ−δ(P) is uniform as r → 1, because P increases with r and δ is increasing.
5. (F5) *N = 3 in Section 12.* "every skeleton" → "the skeleton of every Morse–Smale configuration", that is, almost surely the skeleton.
6. *Size of the area (addition).* The bound 2π is what the method gives; it is not claimed to be necessary, only that some bound is. Numerically (not proved) the inequality of Theorem 1 already fails for a suitable ψ that is not univalent with ∫ρ = 0.70π (audit), and Theorem 2 for a suitable domain of area 2.964π (blind reconstruction, Section 7). For spherical caps the threshold is exactly 3π.
