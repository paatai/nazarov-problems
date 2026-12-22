Curated by Paata Ivanisvili

# Blind reconstruction (level 1, reader A): a critical-point theorem on the sphere and skeletons without pendant edges (N069)

Input: only `blind_statements_A.md` of this folder (md5 df4d8286223862ccc42595697151f1e8). No other file of the target, no paper on skeletons was opened. Started 22 December 2026, 00:13 PT; proofs complete 00:32 PT; final version 01:04 PT.

## 0. Verdict table

| Claim | Verdict | Where |
|---|---|---|
| Theorem 1 | **VALID**, including the case of equality ∫ρ = π/2 (the inequality stays strict) | §1 |
| Theorem 2 (i), (ii) | **VALID**, including \|D\| = 2π | §2 |
| Theorem 2′ | **VALID** | §3 |
| Remark (caps with \|D\| > 3π) | **VALID**; it also shows that Theorem 1 is false for areas > 3π | §4 |
| Theorem 3 (a), (b) | **VALID** | §5 |
| Corollary 4 | **VALID** (from the accepted facts); the list of six maps is complete, checked independently | §6 |

---

## 1. Theorem 1

Write A₀(ψ) := ∫_𝔻ρ dA and J(ψ) := ∫_𝔻(1/η+η̄)ρ dA. Claim: |J| < 2A₀ if A₀ ≤ π/2.

### 1.1 Normalisation by an outer function

ψ = h₁/h₂ with h₁, h₂ holomorphic in 𝔻 without common zeros (Weierstrass). For 0 < r < 1 let ψ_r(η) = ψ(rη) and h_{j,r}(η) = h_j(rη). In this subsection r is fixed and the index r is dropped; so all functions are holomorphic in a neighbourhood of 𝔻̄, 𝒩 := |h₁|²+|h₂|² > 0 on 𝔻̄, and

  ρ = |h₁′h₂−h₁h₂′|²/𝒩² = ¼Δlog𝒩.

Let E be the outer function with |E|² = 1/𝒩 on 𝕋: E = exp(−½(P[log𝒩]+i·conjugate)), a zero-free function in C^∞(𝔻̄). Put

  Φ := (h₁E, h₂E) = Σ_{n≥0}v_nη^n, v_n ∈ ℂ², so |Φ|² := |Φ₁|²+|Φ₂|² = 1 on 𝕋, Φ₁/Φ₂ = ψ, v₀ ≠ 0.

⟨·,·⟩ is the scalar product of ℂ², linear in the first argument. Let

  a := |v₀| > 0, x_n := |v_n| (n ≥ 1), g_m := ⟨v_{m+1},v_m⟩ (m ≥ 0), σ := Σ_{n≥1}x_n², T := Σ_{n≥1}n x_n².

**Lemma 1.1.** a²+σ = 1, A₀ = πT, J = π[ Σ_{m≥1}(2m+1)g_m − (σ/a²)g₀ ].

*Proof.* The first identity is ∫_𝕋|Φ|²dθ = 2π. Let Λ := log|Φ|² = log𝒩 + log|E|². As log|E|² is harmonic, ΔΛ = 4ρ. On 𝕋: Λ = 0, ∂_rΛ = ∂_r|Φ|² = 2Re⟨ηΦ′,Φ⟩.
So 4A₀ = ∮∂_r|Φ|²dθ = ∫_𝔻Δ|Φ|²dA = 4∫_𝔻|Φ′|²dA = 4πΣn|v_n|².
Let q(η) = 1/η+η̄. It is harmonic in 𝔻∖{0}, q = 2e^{−iθ} and ∂_rq = 0 on 𝕋. Green's formula in {ε < |η| < 1}, with Λ = Λ(0)+2Re(Λ_η(0)η)+O(ε²) on |η| = ε, gives for ε → 0
 4J = ∫qΔΛ dA = 2∮e^{−iθ}∂_rΛdθ − 4πΛ_η(0)
(the inner circle contributes −∮(q∂_rΛ−Λ∂_rq)εdθ → −2πΛ_η(0)−2πΛ_η(0)). From ∂_rΛ = Σ_{n,m}n(⟨v_n,v_m⟩e^{i(n−m)θ}+⟨v_m,v_n⟩e^{−i(n−m)θ}), ∮e^{−iθ}∂_rΛdθ = 2πΣ_{m≥0}(2m+1)g_m, and Λ_η(0) = ⟨Φ′(0),Φ(0)⟩/|Φ(0)|² = g₀/a². So J = πΣ_{m≥0}(2m+1)g_m − πg₀/a², and 1−1/a² = −σ/a². ∎

### 1.2 An elementary inequality

**Lemma 1.2.** Let x_n ≥ 0 (n ≥ 1), T = Σnx_n² < ∞, σ = Σx_n² < 1, a = (1−σ)^{1/2}, β = σ/(2−σ) ∈ [0,1). Then

  2T − Σ_{m≥1}(2m+1)x_mx_{m+1} − (σ/a)x₁ = W/(1−β²) + (x₁−aσ)²/(2a²) + σ²(1−2T)/(2a²),

  W := Σ_{m≥1}(m+½)[(1−β)x_m − (1+β)x_{m+1}]² ≥ 0.

*Proof.* All series converge absolutely. Let S = Σ_{m≥1}(m+½)(x_m−x_{m+1})². From
 Σ_{m≥1}(m+½)(x_m²+x_{m+1}²) = 2T−½x₁², Σ_{m≥1}(m+½)(x_m²−x_{m+1}²) = σ+½x₁²
one gets: the left side is S+½x₁²−(σ/a)x₁, and, expanding the square of (x_m−x_{m+1})−β(x_m+x_{m+1}),
 W = S − 2β(σ+½x₁²) + β²(4T−x₁²−S).
Solve for S:
 S = [W + 2β(σ−β) + β²(2−4T) + β(1+β)x₁²]/(1−β²).
Insert β = σ/(2−σ): (1+β)/(1−β) = 1/a², 2β(σ−β)/(1−β²) = σ²/2, β²/(1−β²) = σ²/(4a²). So the left side equals
 W/(1−β²) + x₁²/(2a²) − (σ/a)x₁ + σ²/2 + σ²(1−2T)/(2a²). ∎

### 1.3 Proof of Theorem 1

By Cauchy–Schwarz |g₀| ≤ ax₁, |g_m| ≤ x_mx_{m+1}. Lemmas 1.1, 1.2 give for each ψ_r

  (1.1) (2A₀−|J|)/π ≥ (σ/a²)(ax₁−|g₀|) + Σ_{m≥1}(2m+1)(x_mx_{m+1}−|g_m|) + W/(1−β²) + (x₁−aσ)²/(2a²) + σ²(1−2T)/(2a²),

and all terms on the right are ≥ 0 if T ≤ ½, i.e. A₀ ≤ π/2. This is the only place where the area hypothesis is used.

*Passage r → 1 and strictness.* A₀(ψ_r) = ∫_{|w|<r}ρ dA ↑ A₀(ψ) ≤ π/2, and J(ψ_r) = ∫_{|w|<r}(r/w+w̄/r)ρ(w)dA(w) → J(ψ) by dominated convergence. So |J(ψ)| ≤ 2A₀(ψ). Suppose there is equality. Take r_k → 1 such that all coefficients converge: v_n^{(k)} → v_n for every n (|v_n^{(k)}| ≤ 1). As Σ_{n>L}|v_n^{(k)}|² ≤ T_k/L ≤ 1/(2L), no mass is lost: a² + Σ_{n≥1}|v_n|² = 1 with a = |v₀|, and σ_k → σ = 1−a² ≤ ½. The left side of (1.1) for ψ_{r_k} tends to 0; hence so does each term on the right.
The functions Φ^{(k)} (|Φ^{(k)}| ≤ 1, since |Φ^{(k)}|² is subharmonic and = 1 on 𝕋) converge locally uniformly in 𝔻 to Φ = Σv_nη^n, and h_{2,r_k}Φ₁^{(k)} = h_{1,r_k}Φ₂^{(k)} gives h₂Φ₁ = h₁Φ₂ in 𝔻.
If σ = 0, Φ = v₀ ≠ 0 is constant, and ψ = h₁/h₂ is constant, a contradiction. If σ > 0, then x₁ = aσ > 0, (1−β)x_m = (1+β)x_{m+1}, so all x_m > 0, and |g₀| = ax₁, |g_m| = x_mx_{m+1} for all m ≥ 1. By the equality case of Cauchy–Schwarz every v_{m+1} is a multiple of v_m, so Φ = φv₀ with a scalar holomorphic φ, φ(0) = 1, and again ψ is constant, a contradiction. **Theorem 1 is proved.** ∎

*Remark.* Injectivity is not used. Neither is the number 2 of components: the proof works for ρ = ¼Δlog(|h₁|²+…+|h_d|²).

---

## 2. Theorem 2

Let N(η,w) = −(1/2π)(log|η−w| + log|1−w̄η|), η ∈ 𝔻, w ∈ 𝔻̄, η ≠ w. ϱ is smooth in 𝔻 and ∫_𝔻ϱ dA = |D|. If ψ is the stereographic coordinate of Φ, then ϱ = 4ρ with ρ as in Theorem 1.

**Lemma 2.1.** For w ∈ 𝔻̄: |∇_ηN(η,w)| ≤ 1/(π|η−w|), and for ϕ ∈ C¹(𝔻̄)

  (2.1) ∫_𝔻∇_ηN(η,w)·∇ϕ dA(η) = ϕ(w) − (1/2π)∫_𝕋ϕ dθ.

*Proof.* |1−w̄η| ≥ |η−w| for η, w ∈ 𝔻̄ gives the bound. For w ∈ 𝔻, N(·,w)+(1/2π)log|η−w| is harmonic near w, and for |η| = 1, ∂_r(log|η−w|+log|1−w̄η|) = Re[η/(η−w)] + Re[−w/(η−w)] = 1, so ∂_rN = −1/(2π) on 𝕋; Green's formula gives (2.1). For w ∈ 𝕋 take w_j = (1−1/j)w: ∇N(·,w_j) → ∇N(·,w) a.e., and these fields are bounded in L^{3/2}(𝔻), so the convergence is in L¹. ∎

**(i) Existence.** Put

  (2.2) v(η) = k∫_𝔻N(η,w)ϱ(w)dA(w) − k|D|N(η,s₀).

By Lemma 2.1 and Fubini v ∈ W^{1,1}(𝔻) (∫_𝔻dA(η)/|η−w| ≤ 4π; similarly for N itself), and integrating (2.1) against kϱ dA − k|D|δ_{s₀}, a measure of total mass 0, gives the weak equation. Taking ϕ ∈ C_c^∞(𝔻): Δv = −kϱ in the sense of distributions, so v ∈ C^∞(𝔻), and V = v∘Φ^{−1} ∈ C^∞(D) satisfies Δ_SV = ϱ^{−1}Δv = −k by conformal invariance.
*Uniqueness.* Let u ∈ W^{1,1}(𝔻) be the difference of two solutions: ∫∇u·∇ϕ = 0 for all ϕ ∈ C¹(𝔻̄). Then u is harmonic, u = Σ_mc_mr^{|m|}e^{imθ}. With ϕ = r^{|m|}e^{−imθ}, ∫_{|η|<R}∇u·∇ϕ dA = 2π|m|c_mR^{2|m|} → ∫_𝔻∇u·∇ϕ dA = 0 as R → 1. So c_m = 0 for m ≠ 0. ∎

**(ii) No critical points.** Let p ∈ D and choose an automorphism χ of 𝔻 with Φ(χ(0)) = p. χ is a smooth diffeomorphism of 𝔻̄, and ∫∇v·∇ϕ dA is conformally invariant; so v∘χ is the solution belonging to (Φ∘χ, χ^{−1}(s₀)). Hence we may assume p = Φ(0), and v is given by (2.2) up to a constant. Since ϱ is smooth near 0, we may differentiate under the integral: ∂_ηN(η,w)|_{η=0} = (1/4π)(1/w+w̄), and 1/s₀+s̄₀ = 2s̄₀. So

  (2.3) ∂_ηv(0) = (k/4π)[ ∫_𝔻(1/w+w̄)ϱ(w)dA(w) − 2|D|s̄₀ ].

ϱ = 4ρ and ∫ρ dA = |D|/4 ≤ π/2 (Φ is injective). If ∂_ηv(0) = 0, then |∫(1/w+w̄)ρ dA| = 2∫ρ dA, which contradicts Theorem 1. So ∇_SV(p) ≠ 0. ∎

(Nothing about ∂D is used: the point sink sits at a point s₀ of 𝕋, i.e. at a prime end.)

---

## 3. Theorem 2′

Choose a stereographic projection from a point of the non-empty open set S²∖D̄, and let Φ: 𝔻 → D be conformal, ψ its coordinate, a bounded univalent function. By Carathéodory Φ extends to a homeomorphism 𝔻̄ → D̄; let Φ(s₀) = a₀.

**3.1 Regularity of v = V∘Φ away from s₀.** Let b ∈ ∂D∖{a₀}, b = Φ(ζ_b). There is a Jordan domain D₁ ⊂ D with C^{1,α} boundary which coincides with D near b (in the chart, the image under (x,y) ↦ (x,y+g(x)) of a small smooth convex domain in {y > 0} whose boundary contains a segment of {y = 0}; g is the function of the graph). By Kellogg–Warschawski a conformal map Φ₁: 𝔻 → D₁ is C^{1,α} up to 𝕋 with Φ₁′ ≠ 0. Φ^{−1}∘Φ₁ maps an arc of 𝕋 into 𝕋, so by reflection it is analytic and conformal across this arc. Hence Φ = Φ₁∘(Φ^{−1}∘Φ₁)^{−1} is C¹ up to the boundary near ζ_b with non-vanishing derivative. So v ∈ C²(𝔻)∩C¹(𝔻̄∖{s₀}), Δv = −kϱ and, Φ being conformal up to the boundary there, ∂_rv = 0 on 𝕋∖{s₀}.

**3.2 Comparison with the solution v₀ of Theorem 2(i)** for (Φ,s₀,k), given by (2.2). Let u = v−v₀, a harmonic function in 𝔻. If ϕ ∈ C¹(𝔻̄) vanishes near s₀, then ∫_𝔻∇u·∇ϕ dA = 0: for v apply Green's formula in {|η| < r} and let r → 1 (∂_rv → 0 uniformly on supp ϕ); for v₀ use the weak equation with ϕ(s₀) = 0. Let ι(η) = 1/η̄ and ũ = u in 𝔻, ũ = u∘ι for |η| > 1. For ϕ ∈ C_c^∞(ℂ∖{s₀}), ∫∇ũ·∇ϕ = ∫_𝔻∇u·∇(ϕ+ϕ∘ι) = 0. Here ũ ∈ W^{1,1}_loc(ℂ∖{s₀}), because u ∈ W^{1,1}(𝔻∖B(s₀,ε)) for every ε > 0 and the traces on 𝕋 from both sides agree. So ũ is harmonic in ℂ∖{s₀}, by definition also at ∞, and U(ω) := ũ(η), ω = (s₀+η)/(s₀−η), is harmonic in the whole plane ℂ, with U(−ω̄) = U(ω).

**3.3 Growth.** For ε ∈ (0,1/10) let A_ε = {η ∈ 𝔻 : 2ε/3 < |η−s₀| < 4ε}. *Claim:* ∫_{A_ε}|u|dA = o(ε) as ε → 0.

(a) For every w ∈ 𝔻̄, ∫_{A_ε}(|log|η−w||+|log|1−w̄η||)dA(η) ≤ Cε²log(1/ε), as |A_ε| ≤ Cε² and |η−w| ≤ |1−w̄η| ≤ 2. By (2.2), ∫_{A_ε}|v₀|dA ≤ Cε²log(1/ε).

(b) By hypothesis |v| ≤ C(1+h) with h := log(C′/|ψ−ψ(s₀)|) ≥ 0 in 𝔻. h is a positive harmonic function, because ψ(s₀) ∉ ψ(𝔻). So h(η) = ∫_𝕋P(η,ζ)dν(ζ), ν a finite positive measure, P(η,ζ) = (1−|η|²)/(2π|η−ζ|²).
*ν({s₀}) = 0:* by Koebe's theorem |ψ(rs₀)−ψ(s₀)| ≥ dist(ψ(rs₀),∂ψ(𝔻)) ≥ c(1−r)², so h(rs₀) ≤ C+2log(1/(1−r)), while h(rs₀) ≥ P(rs₀,s₀)ν({s₀}) ≥ ν({s₀})/(2π(1−r)).
*Integration:* P(η,ζ) ≤ 1/(π|η−ζ|), so ∫_{A_ε}P(η,ζ)dA(η) ≤ Cε for all ζ; and if |ζ−s₀| ≥ 8ε, then P(η,ζ) ≤ Cε/|ζ−s₀|² on A_ε, so ∫_{A_ε}P(η,ζ)dA(η) ≤ Cε³/|ζ−s₀|². Therefore
 ∫_{A_ε}h dA ≤ Cε[ ν(|ζ−s₀| < 8ε) + ∫_{|ζ−s₀|≥8ε}(ε/|ζ−s₀|)²dν(ζ) ] = o(ε),
because ν has no atom at s₀ (dominated convergence for the second term). ∎

**3.4 Conclusion.** Let α_nR^n, β_nR^n be the coefficients of cos nθ, sin nθ in U(Re^{iθ}); |α_n|R^n ≤ π^{−1}∫_0^{2π}|U(Re^{iθ})|dθ. Multiply by R and integrate over R₀ < R < 2R₀: |α_n|R₀^{n+2} ≤ C∫_{R₀<|ω|<2R₀}|U|dA(ω). By the symmetry of U it suffices to integrate over Re ω > 0, i.e. η ∈ 𝔻. As |η−s₀| = 2/|ω+1| and |dω/dη| = 2/|η−s₀|², with ε = 1/R₀ this region lies in A_ε for large R₀ and the integral is ≤ Cε^{−4}∫_{A_ε}|u|dA = o(R₀³). So |α_n|R₀^{n−1} → 0, α_n = 0 for n ≥ 1, and similarly β_n = 0. So u is constant, V is the function of Theorem 2(i) up to a constant, and ∇_SV ≠ 0 in D by Theorem 2(ii). ∎

---

## 4. The Remark on caps; the area hypothesis

Let D be a cap with stereographic coordinate {|ψ| < R}, Φ ↔ ψ = Rη, s₀ = 1. Then ϱ = 4R²/(1+R²|η|²)² = Δlog(1+R²|η|²), |D| = 4πR²/(1+R²), and ∂_r log|1−η|² = 1 on 𝕋∖{1}. So
 v = −k log(1+R²|η|²) + (2kR²/(1+R²))log|1−η|²
is the solution. On the real axis v_y = 0 by symmetry, and at η = −t, 0 < t < 1, v_x = 0 means t/(1+R²t²) = 2/((1+R²)(1+t)), i.e. (1−R²)t²+(1+R²)t−2 = 0, with the roots t = 1 and t = 2/(R²−1). The second root lies in (0,1) if and only if R² > 3, i.e. |D| > 3π. **The Remark is correct**, and for caps the threshold is exactly 3π.

*Consequences for Theorem 1.* (a) *Equality case:* for ∫ρ = π/2 the inequality is still strict (1.3). (b) *Without the hypothesis it is false:* by (2.3), the critical point above gives |J| = 2∫ρ dA for the map ψ = Rη composed with an automorphism of 𝔻, for every value of ∫ρ dA in (3π/4, π). (c) Between π/2 and 3π/4 nothing is claimed; see §7 for a numerical observation. (d) The constant 2 in Theorem 1 is best possible: if ψ₀ is meromorphic in a neighbourhood of 𝔻̄, e.g. ψ₀ = Rη with small R, and χ is an automorphism of 𝔻, then |J(ψ₀∘χ)|/(2A₀(ψ₀)) → 1 as |χ(0)| → 1, since the kernel 1/w+w̄, w = χ^{−1}(z), is asymptotically a constant of modulus 2 for fixed z, and its pole contributes O((1−|χ(0)|)²).

---

## 5. Theorem 3

Facts. In stereographic coordinates |x−a|² = 4|z−z_a|²/((1+|z|²)(1+|z_a|²)); so Δ_S log|x−a| = −½ away from a, Δ_SU = −N/2 on S²∖A, and U = log|x−a_i| + smooth near a_i. U decreases strictly along gradient curves; near a_i, |x−a_i| decreases strictly along them. ω-limits of gradient curves are points of A or critical points; α-limits are critical points (critical points are isolated). Local minima do not exist, since Δ_SU < 0.

### 5.1 Proof of (a)

Let s be a loop saddle, δ₁(s), δ₂(s) → a, and suppose that a component D of S²∖J_s contains no point of A.

*D satisfies the hypotheses of Theorem 2′ with a₀ = a, V = U, k = N/2.*
– *Boundary.* {s}∪δ₁∪δ₂ is the unstable manifold of the hyperbolic rest point s of the flow of −∇_SU. By the stable manifold theorem it is a C^∞ curve near s, tangent to the unstable direction: δ₁ and δ₂ leave s in opposite directions and form a smooth arc, **not a corner**. Near any other point of δ_i the curve J_s is an arc of a regular trajectory. (No other part of J_s comes near these points, as J_s is a Jordan curve.) So J_s∖{a} is a C^∞ curve, and D lies locally on one side of it. At a no regularity is needed.
– *U ∈ C^∞(D̄∖{a})*, because D̄∩A = {a}; ∂_nU = 0 on J_s∖{a}, because J_s∖{a} consists of trajectories and the critical point s; |U| ≤ C(1+|log|x−a||) on D̄∖{a}.
– *Area.* For small ε each δ_i crosses ∂B(a,ε) exactly once. By the divergence theorem in D∖B(a,ε), whose boundary is piecewise smooth, −(N/2)|D∖B(a,ε)| = −∫_{∂B(a,ε)∩D}∂_{|x−a|}U ≥ −2π−o(1). So |D| ≤ 4π/N ≤ 2π, since N ≥ 2.

By Theorem 2′, ∇_SU has no zero in D.

*D contains a critical point.* The two ascending separatrices of s form the stable manifold of s, which is transversal to J_s at s; so they leave s on the two sides of J_s. They do not meet J_s (distinct trajectories; they do not contain a or s). So one of them, γ, lies in D. Its α-limit is a critical point m₁ ∈ D̄, m₁ ≠ a (U is bounded below on γ near its α-end), with U(m₁) > U(s). The only critical point on J_s is s. So m₁ ∈ D, a contradiction. ∎

### 5.2 Proof of (b)

Let m be a local maximum, C a small level curve {U = U(m)−δ} around m, which every trajectory with α-limit m crosses exactly once, and W the set of all points with α-limit m, together with m. W is open and connected. B(a_i) denotes the basin of a_i, an open set. Exactly deg(m) points of C lie on ascending separatrices; all other points of C are in basins.

**Lemma 5.1.** Let G ⊂ S² be open and connected, W ⊂ G, and suppose:
(α) W̄∩A∩G = ∅; (β) if a saddle s′ has an ascending separatrix coming from m, then neither s′ nor its descending separatrices meet G. Then W = G.
*Proof.* Let x ∈ G∩W̄, x ∉ W. By (α) x ∉ A. Let m′ be the α-limit of x (or x itself, if x is critical). If m′ is a maximum, then m′ ≠ m (x ∉ W) and x lies in the open set W(m′), disjoint from W; impossible. So m′ = s′ is a saddle and x = s′ or x ∈ δ_i(s′). W̄∖A is invariant under the backward flow and W̄ is closed, so s′ ∈ W̄. Take y_n ∈ W, y_n → s′. The points y_n are not on the unstable manifold of s′ (α-limit m ≠ s′); so, followed backwards, they leave a fixed neighbourhood of s′ near one of the two ascending separatrices of s′: after passing to a subsequence, some points of their orbits converge to a point p of an ascending separatrix γ′ of s′. Let m″ be the α-limit of γ′, a maximum by the Morse–Smale condition. W(m″) is open and contains p, so y_n ∈ W(m″), m″ = m. So s′ has an ascending separatrix coming from m, while x ∈ G, against (β). Hence W is closed in G, and open; so W = G. ∎

*deg(m) = 0.* All points of C lie in basins; C is connected and the basins are open, so all lie in one basin B(a). Then W∖{m} ⊂ B(a), and no point a′ ∈ A∖{a} is in W̄ (B(a′) is a neighbourhood of a′ disjoint from B(a) and m ∉ B(a′)). So Lemma 5.1 applies to G = S²∖{a} ((β) is void) and gives W = S²∖{a}. As W∩A = ∅, A = {a}, against N ≥ 2.

*deg(m) = 1.* Let γ be the only ascending separatrix from m, s its saddle, q₀ = C∩γ. C∖{q₀} is connected and lies in basins, hence in one basin B(a). Points of C near q₀ on the two sides of γ follow γ to a neighbourhood of s and leave it near points p₁ ∈ δ₁(s), resp. p₂ ∈ δ₂(s) (linearisation at s). p_i lies in the open basin of the end point of δ_i(s) — an end point in A by the Morse–Smale condition —, so both end points are a: s is a loop saddle. m ∉ J_s; let D be the component of S²∖J_s containing m. W is connected and disjoint from J_s (points of δ_i have α-limit s), so W ⊂ D. The only saddle with an ascending separatrix from m is s, and s, δ₁(s), δ₂(s) are in J_s, not in D. Points of A∩D are different from a and are not in W̄, because W ⊂ B(a)∪γ∪{m} and a neighbourhood B(a′) of a′ ∈ A∖{a} does not meet this set (γ → s, m ∉ B(a′)). By Lemma 5.1, W = D. So D contains no point of A, which contradicts (a). ∎

---

## 6. Corollary 4

Maps (5) and (6) have a vertex of degree 1 (the end of the pendant edge), so they are excluded by Theorem 3(b). Map (4) is excluded by the accepted facts (Theorem 3(a) alone does not exclude it: both sides of its isthmus contain a loop, hence a face). So every skeleton of three points is (1), (2) or (3). In these three maps every edge lies on a cycle (a loop, or a pair of parallel edges), so there is no isthmus; by the accepted equivalence there is also no loop saddle. ∎

**Completeness of the list of six maps** (an accepted fact; independent check). (α) *At most two maxima.* Use a coordinate in which ∞ is neither critical nor in A. By the formula for |x−a| in §5, ∂_zU = ½[Σ_i1/(z−z_i) − N z̄/(1+|z|²)]. With p = Π(z−z_i) the critical points are the solutions of
 z̄ = p′(z)/(N p(z) − z p′(z)).
The right side is a rational function; numerator and denominator have no common zero (it would be a double zero of p), and for N = 3 its degree is 2 = N−1. By the theorem of Khavinson and Neumann (Proc. Amer. Math. Soc. 134 (2006), 1077–1085: z̄ = R(z), deg R = n ≥ 2, has at most 5n−5 solutions) there are at most 5 critical points. By Poincaré–Hopf #maxima − #saddles + N = 2, so #saddles = #maxima+1 and #maxima ≤ 2.
(β) *Enumeration.* K_A is connected with 3 faces, so it has one vertex and two edges or two vertices and three edges. One vertex: two loops meeting only at the vertex; the second lies on one side of the first: (1). Two vertices u, w, with n ≥ 1 edges joining them and 3−n loops: n = 3: (2). n = 2: the loop lies on one of the two (equivalent) sides of the digon: (3). n = 1: loops at different vertices: each loop has everything else on one side: (4); both loops at u: a figure-eight at u with the edge uw in one of its three faces, i.e. in the face bounded by both loops, (5) (its two corners at u are interchanged by a symmetry of the figure-eight), or in one of the two (equivalent) faces bounded by one loop, (6). So the list is complete, and the six maps are pairwise different.

---

## 7. Match with the question, tests, literature

**Question 12.6 (Nazarov–Sodin–Volberg).** Theorem 3(b): for every N ≥ 2 a skeleton that is realised by a Morse–Smale configuration has no pendant edge, no isolated vertex, all degrees ≥ 2. Theorem 3(a): an isthmus must have points of A on both sides of its curve J_s. These are necessary conditions for all N. For N = 3 Corollary 4 leaves three candidates: figure-eight (1), theta graph (2), digon with a loop (3). This is not a complete answer: for N = 3 it is not decided whether (3) occurs, and N ≥ 4 is not treated.
*Remark (not part of the statements).* (1) and (2) do occur, on open sets of configurations. (2): A = the cube roots of unity; the critical points are the solutions of z̄ = −z² and ∞, i.e. two maxima 0, ∞ and three saddles, whose ascending separatrices run along the three mirror meridians. (1): a small mirror-symmetric triangle of diameter δ → 0 with apex angle > 60°. Rescaled by δ, the critical equation near the cluster tends to p′ = 0, which has two simple zeros, symmetric to each other; so there are two nondegenerate saddles at equal height, hence not joined by a gradient curve. At distance r ≥ Cδ from a point a of the cluster ∇U differs from ∇(3 log|x−a|) by O(δ/r²), so there is only a nondegenerate maximum near the antipode. Both configurations are Morse–Smale, and this is stable under small perturbations.

**The number 2 in Theorem 3(b)** is attained for N = 2 (one vertex, one loop). For N = 6 it cannot be replaced by 3 either, according to a computation: the six points z = ±0.35^{1/2}, 0.6e^{iπ(2k+1)/4} (k = 0,…,3) give the maxima 0 and ∞ with degrees 2 and 10 (the saddles next to 0 are ±0.1166i), also after small random perturbations (numerical, not proved).

**Tests** (floating point, not used in the proofs).
1. Lemma 1.1: A₀ and J from the Taylor coefficients agree with direct quadrature to all printed digits for random rational ψ. Theorem 1 and the bound (1.1): no violation in 400 random trials.
2. *The threshold 3π is not sharp for general domains.* For ψ(η) = (0.112η+0.040η²+0.025η³)/(1−0.966η−0.037η²−0.070η³), which is univalent on 𝔻̄ according to the computation (for |w| = 1 the other solutions of ψ(z) = ψ(w) have |z| ≥ 1.25), the area of D = ψ(𝔻) is 2.96378π; composed with (η+p)/(1+pη) the quotient |J|/(2A₀) is 1.00024 for p = −0.1 and 0.974 for p = 0.5. So it equals 1 for some p in between, and by (2.3) V has a critical point for a suitable a₀ ∈ ∂D. According to this computation (values stable to 10 digits under refinement of the quadrature) the bound 2π in Theorem 2 cannot be relaxed to 2.97π; between 2π and 2.96π I know nothing.
3. Skeletons of random configurations: N = 3: 3000 triples, map (1) 2852 times, map (2) 129 times, never another map (19 not resolved); 253 further triples with two maxima: 252 times map (2), one not resolved. N = 4, 5 and samples with ≥ 2 maxima for N = 4, 6, 8 (about 3400 configurations): no vertex of degree < 3 and no isthmus (configurations for which the root finder missed critical points were discarded). This is consistent with Theorem 3, and it suggests that map (3) does not occur for N = 3; I have no proof of that.

**Corrections to the statements:** none are needed.

**Imported theorems.** Riemann mapping, Carathéodory, Kellogg–Warschawski, Koebe's ¼- and distortion theorems, Herglotz' representation of positive harmonic functions, Weyl's lemma, stable manifold theorem and local behaviour at a hyperbolic saddle, Poincaré–Hopf; for the independent check in §6 only: Khavinson–Neumann (r rational of degree n > 1: at most 5n−5 solutions of conj r(z) = z; statement compared with the published abstract).

**Literature** (short web search 00:54–00:56 PT, after §§1–6 had been saved). I did not find Theorems 1, 2, 2′, 3 or Corollary 4 in print. Nearest results: (a) absence of interior critical points for *second Neumann eigenfunctions* of simply connected domains in the plane, the hyperbolic plane and (with extra hypotheses) a hemisphere, in preprints of November 2026 (e.g. arXiv:2611.38451): another equation, no boundary sink; (b) Yamashita's sharp bound of the spherical derivative by the spherical area of the image (J. Inequal. Appl. 5 (2000)); (c) Holden–Peres–Zhai, *Gravitational allocation for uniform points on the sphere* (arXiv:1704.08238), who refer to Question 12.6 and show that the expected number of maxima is of order n/log n; nothing on the shape of skeletons in the excerpt shown.
*Disclosure.* The search engine displayed the abstract and an excerpt of (c); I did not open this or any other paper on skeletons. No copy of this repository appeared.
