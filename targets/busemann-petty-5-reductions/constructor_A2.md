Curated by Paata Ivanisvili

# N112, additions to `constructor_A.md` (which is frozen, see `MAIN_READY.txt`)

**Time:** 22 December 2026, 00:25 PT. **STATUS: PROVED (two further statements about all solutions of (1); not yet audited).** Notation as in `constructor_A.md`: K = −K ⊂ ℝⁿ satisfies (1), that is h_K(u)A_K(u) = C on S^{n−1}, and ψ = h_{ΠK} − C‖·‖_K. The problem itself stays open. The statements without proofs are in `blind_statements_A2.md`.

> **Theorem D** (n ≥ 3; an explicit uniqueness region). For a positive definite symmetric matrix M = (m_{ij}) put Δ_M = Σm_{ij}∂_i∂_j and |ξ|²_M = Σm_{ij}ξ_iξ_j, and let μ_M be the signed measure Δ_M(‖x‖_K^{1−n}) on ℝⁿ∖{0}. Let K satisfy (1).
> (D1) ∫Φ(‖x‖_K)ψ(x)dμ_M(x) = 0 for every continuous Φ with compact support in (0,∞) and every M.
> (D2) If μ_M ≥ c|x|^{−n−1}dx for some M and some c > 0, then K is an ellipsoid.
> (D3) Suppose that ½‖x‖_K² is C^{1,1} outside 0 and that there are a positive definite quadratic form G₀ and θ ≥ 1 with θ² < (n+1)/n and θ^{−1}G₀ ≤ D²(½‖x‖_K²) ≤ θG₀ for almost all x. Then K is an ellipsoid.
>
> **Theorem E** (n ≥ 2; every solution is close to an ellipsoid). If K satisfies (1), there is an ellipsoid 𝓔 with 𝓔 ⊂ K ⊂ √6·𝓔. If n = 3, there is an ellipsoid 𝓔 with 𝓔 ⊂ K ⊂ 1.3·𝓔.

**Meaning.** Alfonseca, Nazarov, Ryabogin and Yaskin (Adv. Math. 390 (2021), 107920) proved that a solution that is sufficiently close to a ball in the Banach–Mazur distance is an ellipsoid. Theorem E says that every solution is close to an ellipsoid in a fixed sense: a counterexample to Problem 5 can only have a distance between their ε(n) and √6 (in ℝ³: 1.3) from the ellipsoids. Theorem D gives an explicit neighbourhood without other solutions, in a stronger topology: it needs second derivatives, but no smallness. For a body with C² boundary the hypothesis of (D2) with M = I says that h·H + II(x^T,x^T)/h < n at every boundary point x, where h is the distance of 0 from the tangent plane, H the sum of the principal curvatures, II the second fundamental form and x^T the tangential part of x. For the unit ball the left-hand side is n−1.

---

## 1. Proof of Theorem D

Write p = ‖·‖_K.

**1.1. A chain rule.** Let F ∈ C²((0,∞)). On ℝⁿ∖{0}, in the sense of distributions,

Δ_M(F(p)) = F'(p)Δ_Mp + F''(p)|∇p|²_M dx. (1.1)

Here Δ_Mp is a nonnegative locally finite measure, because p is convex and M is positive definite. Proof: for the mollified functions p_ε = p∗ρ_ε the formula holds pointwise. On compact subsets of ℝⁿ∖{0}, as ε → 0, p_ε → p uniformly, ∇p_ε → ∇p almost everywhere and boundedly, and Δ_Mp_ε dx → Δ_Mp weakly as measures. So all terms converge in the sense of distributions.

**1.2. Homogeneity.** For t > 0 and g ∈ C_c^∞(ℝⁿ∖{0}), ∫g(x/t)dΔ_Mp(x) = ∫p(x)t^{−2}(Δ_Mg)(x/t)dx = t^{n−1}∫g dΔ_Mp. As ψ is homogeneous of degree 1, the image λ₁ of the signed measure ψΔ_Mp under the map p: ℝⁿ∖{0} → (0,∞) satisfies λ₁(tE) = t^nλ₁(E). (λ₁ is locally finite, because {a ≤ p ≤ b} is compact.) Hence λ₁ = I₁r^{n−1}dr with a real number I₁. In the same way the image of ψ|∇p|²_M dx is I₂r^ndr, since ∇p is homogeneous of degree 0.

**1.3. The relation I₁ = nI₂.** Let F ∈ C_c^∞((0,∞)). Extended by 0, it is one of the test functions in (A2). Multiplying (A2) by m_{ij} and adding up we get ∫F(p)dΔ_Mψ = 0. As F(p) is a Lipschitz function with compact support in ℝⁿ∖{0} and ψ is locally Lipschitz, two integrations by parts (first with ∇ψ, then with ∇F(p); justified by mollification of F(p) and of ψ) give
0 = ∫F(p)dΔ_Mψ = −∫⟨∇F(p),∇ψ⟩_M dx = ∫ψ dΔ_M(F(p)).
By (1.1) and 1.2 the right-hand side is
I₁∫₀^∞F'(r)r^{n−1}dr + I₂∫₀^∞F''(r)r^ndr = (I₁ − nI₂)∫₀^∞F'(r)r^{n−1}dr.
Choose F ≥ 0, F ≢ 0. Then ∫F'(r)r^{n−1}dr = −(n−1)∫F(r)r^{n−2}dr < 0. So I₁ = nI₂.

**1.4. Proof of (D1).** By (1.1) with F(r) = r^{1−n},
μ_M = (1−n)p^{−n}Δ_Mp + n(n−1)p^{−n−1}|∇p|²_M dx. (1.2)
By 1.2 and 1.3,
∫Φ(p)ψdμ_M = (1−n)I₁∫Φ(r)r^{−n}r^{n−1}dr + n(n−1)I₂∫Φ(r)r^{−n−1}r^ndr = (n−1)(nI₂ − I₁)∫Φ(r)dr/r = 0. ∎

**1.5. Proof of (D2).** Let Φ ≥ 0, Φ ≢ 0. Since ψ ≥ 0 by (A1), 0 = ∫Φ(p)ψdμ_M ≥ c∫Φ(p)ψ|x|^{−n−1}dx ≥ 0. So ψ = 0 on the open set {Φ(p) > 0}, which meets every ray, and by homogeneity ψ = 0. By (A3) K is an ellipsoid. ∎

**1.6. Proof of (D3).** Let M be the inverse of the matrix of G₀, and q = ½p². Almost everywhere D²q = pD²p + ∇p⊗∇p, and Δ_Mp has no singular part, because p is C^{1,1} outside 0. So pΔ_Mp = tr(M·D²q) − |∇p|²_M ≤ nθ − |∇p|²_M. By Euler's identities D²q(x)[x,x] = 2q(x) = p(x)², so G₀(x,x) ≤ θp(x)², and
|∇p(x)|²_M = sup_{w≠0}⟨∇p(x),w⟩²/G₀(w,w) ≥ ⟨∇p(x),x⟩²/G₀(x,x) = p(x)²/G₀(x,x) ≥ 1/θ.
Hence n|∇p|²_M − pΔ_Mp ≥ (n+1)|∇p|²_M − nθ ≥ (n+1)/θ − nθ > 0, and by (1.2) μ_M = (n−1)p^{−n−1}(n|∇p|²_M − pΔ_Mp)dx satisfies the hypothesis of (D2). ∎

*The geometric form.* For M = I and p of class C²: at x ∈ ∂K with unit normal ν we have |∇p| = 1/h, and D²p = II/h on the tangent space. As D²p(x)x = 0 and x = hν + x^T, D²p(ν,ν) = D²p(x^T,x^T)/h² = II(x^T,x^T)/h³. So h²(n|∇p|² − Δp) = n − hH − II(x^T,x^T)/h.

## 2. Proof of Theorem E

Let γ = C/|K|, and let Q(u) = |K|^{−1}∫_K⟨x,u⟩²dx, a positive definite quadratic form. For u ∈ S^{n−1} let f_u(s) = |K∩{⟨x,u⟩ = s}|/|K|. This is an even probability density on [−h_K(u),h_K(u)] with ∫s²f_u(s)ds = Q(u), f_u(0) = A_K(u)/|K| = γ/h_K(u) by (1), and by the Brunn–Minkowski theorem f_u^{1/(n−1)} is concave on this interval.

**2.1. All n.** *For an even log-concave probability density f on ℝ, 1/12 ≤ f(0)²∫s²f ≤ 1/2.* (This is classical; it goes back to D. Hensley, Proc. Amer. Math. Soc. 79 (1980), 619–625.) Proof. f(0) = max f. Among the densities ≤ f(0) the uniform density on [−1/(2f(0)),1/(2f(0))] has the smallest second moment, 1/(12f(0)²). For the upper bound let g(s) = f(0)e^{−2f(0)|s|}, a density with g(0) = f(0). On [0,∞) log(f/g) is concave (with value −∞ outside the support of f) and vanishes at 0; as ∫₀^∞f = ∫₀^∞g, there is s₁ > 0 with f ≥ g on [0,s₁] and f ≤ g on [s₁,∞). So ∫₀^∞(s²−s₁²)(f−g)ds ≤ 0, hence ∫s²f ≤ ∫s²g = 1/(2f(0)²).

Apply this to f_u: γ²Q(u)/h_K(u)² ∈ [1/12,1/2], that is 2γ²Q(u) ≤ h_K(u)² ≤ 12γ²Q(u). Let 𝓔 be the ellipsoid with h_𝓔(u)² = 2γ²Q(u). Then h_𝓔 ≤ h_K ≤ √6h_𝓔. ∎

**2.2. n = 3.** Let F_u(t) = h_K(u)f_u(h_K(u)t), t ∈ [−1,1]. Then F_u is even, F_u(0) = γ *for every u*, ∫F_u = 1, ∫t²F_u = Q(u)/h_K(u)² =: m(u), and √F_u is concave on [−1,1]. We have ½ ≤ γ < 0.886: the first inequality because F_u ≤ F_u(0), the second one is (B2).

*Bounds for m(u) in terms of γ.* Put k = (F_u/γ)^{1/2} on [0,1]: k is concave and nonincreasing, k(0) = 1, k ≥ 0, ∫₀¹k² = 1/(2γ), m(u) = 2γ∫₀¹t²k².
(α) Let ℓ(t) = 1−τt with τ ∈ [0,1] and ∫₀¹ℓ² = 1−τ+τ²/3 = 1/(2γ). (τ exists and is unique, because the left-hand side decreases from 1 to 1/3 on [0,1], and 1/(2γ) ∈ (0.56,1].) The function k−ℓ is concave, vanishes at 0, and ∫₀¹(k²−ℓ²) = 0. So k = ℓ, or there is t₁ ∈ (0,1) with k ≥ ℓ on [0,t₁], k ≤ ℓ on [t₁,1]. Hence ∫(t²−t₁²)(k²−ℓ²) ≤ 0 and
m(u) ≤ m₊ := 2γ∫₀¹t²(1−τt)²dt = 2γ(1/3 − τ/2 + τ²/5).
(β) Let k₀ = 1 on [0,1−L] and k₀(t) = (1−t)/L on [1−L,1], with L ∈ [0,1] and ∫₀¹k₀² = 1 − 2L/3 = 1/(2γ). (If L = 0, then k = k₀ = 1.) On [0,1−L] k ≤ k₀. On [1−L,1] k−k₀ is concave, ≤ 0 at the left end and ≥ 0 at the right end; so it is ≤ 0 on an initial interval and ≥ 0 afterwards. Hence there is t₂ with k ≤ k₀ on [0,t₂], k ≥ k₀ on [t₂,1], and ∫(t²−t₂²)(k²−k₀²) ≥ 0, that is
m(u) ≥ m₋ := 2γ∫₀¹t²k₀² = 2γ((1−L)³/3 + L/3 − L²/2 + L³/5) = 2γ(1/3 − 2L/3 + L²/2 − 2L³/15).
So Q(u)/m₊ ≤ h_K(u)² ≤ Q(u)/m₋ for all u, with numbers m_± that do not depend on u. With h_𝓔(u)² = Q(u)/m₊ we get 𝓔 ⊂ K ⊂ (m₊/m₋)^{1/2}𝓔.

*m₊/m₋ ≤ 1.69 = 1.3².* The two normalizations give L = (3τ−τ²)/2, and then m₋/(2γ) = D(τ), m₊/(2γ) = N(τ) with
D(τ) = 1/3 − τ + (35/24)τ² − (6/5)τ³ + (23/40)τ⁴ − (3/20)τ⁵ + τ⁶/60, N(τ) = 1/3 − τ/2 + τ²/5.
As γ < 0.886, 1−τ+τ²/3 > 1/1.772, which gives 0 ≤ τ < 0.529 (at τ = 0.529 the left-hand side is 0.56428 < 0.56433). Let W = 1.69D − N. On [0,0.529]
W''(τ) = 1.69(35/12 − (36/5)τ + (69/10)τ² − 3τ³ + τ⁴/2) − 2/5 ≥ 1.69·0.594 − 0.4 > 0,
because 35/12 − (36/5)τ + (69/10)τ² − 3τ³ is decreasing (its derivative −36/5 + (69/5)τ − 9τ² has a negative discriminant) and is larger than 0.594 at 0.529. So W' is increasing, W'(0.529) = −0.0134… < 0, hence W is decreasing on the interval and W(τ) ≥ W(0.529) = 0.00021… > 0 (the two values were computed in rational arithmetic). ∎

## 3. Remarks and checks

1. (D1) was tested numerically in the following form, which holds for every smooth K = −K ⊂ ℝ³ and every M (it is the identity behind (A2)): ∫_{S²}h_{ΠK}Δ_M(p^{−2}) = 2∫A_K|v|²_MdS_K(v) and ∫_{S²}pΔ_M(p^{−2}) = 2∫|v|²_M/h_K(v)dS_K(v). For a generic smooth body and two matrices M both sides agree to five or six digits (`code_A/check_D.py`).
2. Theorem E for ellipsoids: F_u(t) = (3/4)(1−t²) in ℝ³, m = 1/5, γ = 3/4; for γ = 3/4 the bounds are m₋ = 0.1625, m₊ = 0.2573.
3. Theorem E also holds for n = 2, where solutions of (1) that are not ellipses exist (Radon curves); so it cannot by itself solve the problem.
4. *What was tried for the full problem in ℝ³, without success.* With Y = ρ_K² and W = 1/h_K, normalized to equal means on S², (1) says that W is the average of Y over great circles. In the position in which ρ_K² has no component of degree 2, the quantity ⟨Y,A_K⟩ − ⟨Y,W⟩ would have to vanish for a solution. It is positive for all polytopes tested (cube, octahedron, the five Platonic solids, random polytopes, K₀), but negative for the ball cut by 12 planes at the distance cos 24° in the icosahedral directions; so there is no such inequality for all symmetric bodies. The iteration K ↦ (IK)° in the class of bodies with icosahedral symmetry converged to the ball from the icosahedron and from the dodecahedron, with the rate 5/8 per step that the linearization predicts. [numerical, not used]

## 4. Literature for these additions

The local theorem of Alfonseca–Nazarov–Ryabogin–Yaskin is quoted above. That sections through the centre of a symmetric convex body are controlled by its covariance is Hensley's theorem; that this makes every solution of (1) uniformly close to an ellipsoid is an immediate consequence which I have not seen stated. (D1)–(D3): NEW AS FAR AS WE CAN TELL (same searches as in `constructor_A.md`).

## 5. Proposed addition to the sheet text

```latex
(d) Every solution of (1) is close to an ellipsoid: there is an ellipsoid $\mathcal E$ with
$\mathcal E\subset K\subset\sqrt6\,\mathcal E$, and with $\mathcal E\subset K\subset1.3\,\mathcal E$ if $n=3$. (By (1) the density at $0$ of
$\langle x,u\rangle/h_K(u)$, $x$ uniform in $K$, does not depend on $u$; now use Hensley's inequality.) (e) For every positive definite
matrix $M$ one has $\int\Phi(\|x\|_K)\,\psi\,d\Delta_M(\|x\|_K^{1-n})=0$; hence a solution $K$ is an ellipsoid if $\|x\|_K^{1-n}$ is strictly
subharmonic outside $0$ for some Euclidean structure, for instance if
$\theta^{-1}G_0\le D^2(\frac12\|x\|_K^2)\le\theta G_0$ with a fixed quadratic form $G_0$ and $\theta^2<\frac{n+1}n$.
```

---

## Errata after the audit (22 December 2026, 00:30 PT; the text above is unchanged, md5 of the audited text dabb4612d7c3d35a241fcabe4fb2ce44)

No proof changes. S1, m1–m4 refer to `audit_hostile_A2.md`.

1. *(S1.)* The first half of Theorem E is Hensley's theorem (Proc. Amer. Math. Soc. 79 (1980), 619–625, Theorem 1' with J = 1, constants 1/√12 and 1/√2), applied to K° = C^{−1}IK.
2. *(m1.)* For n ≤ 6 John's theorem gives the better constant √n for every origin-symmetric convex body.
3. *(D3) holds under the weaker condition θ² < n/(n−1)* (`blind_reconstruction_A2.md`, Section 4). With H̃ = M^{1/2}D²qM^{1/2} and α = |∇p|²_M there is a unit vector e with α = ⟨H̃e,e⟩ ≥ 1/θ; hence tr H̃ ≤ α + (n−1)θ and n|∇p|²_M − pΔ_Mp = (n+1)α − tr H̃ ≥ n/θ − (n−1)θ.
4. *(Theorem E, n = 3.)* The bound C < 0.886|K| is not needed: 1.69·D(τ) − N(τ) > 0 on all of [0,1] (exact arithmetic, two independent programs).
5. *(m2, m3.)* (D1) is (A2) contracted with M; it also holds for the cube. "Strictly subharmonic" means the hypothesis of (D2).
6. *(m4.)* The time in the header should be 00:11 PT.
7. Section 5 is replaced by the text on the sheet N112, item (x).
